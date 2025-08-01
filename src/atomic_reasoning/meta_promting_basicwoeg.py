# 本文件是bm的修正版本，把需要调整的一些参数挪到了外面。
# 流程上大致是不需要改的，主要以修改原子推理调度和定义为主
import textwrap
from src.llm.llm import aask
from src.tools.utils import extract_python_code
from src.tools.code_executor import run_notebook_code
import datetime
import textwrap
import os
import shutil
from src.benchmark import Item
from src.evaluate import allm_evaluate
import json

# 从JSON文件读取数据并保存为字典
async def read_json_to_dict(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data

# 查找response中最靠前出现的list_of_atomic元素
async def find_current_atomic(response):
    rules = await read_json_to_dict("prompts/ruleswoeg.json")
    list_of_atomic = rules.keys()
    # 只检查response的前100个字符
    response_segment = response[-100:]
    current_atomic = None
    min_index = len(response_segment)  # 初始化为最大值

    for atomic in list_of_atomic:
        index = response_segment.find(atomic)
        if index != -1 and index < min_index:
            min_index = index
            current_atomic = atomic

    return current_atomic, rules.get(current_atomic, "")

def dict_to_unordered_list(data):
    # 创建一个列表来存储每个键值对的列表项
    unordered_list = []
    for key, value in data.items():
        # 将每个键值对转换为列表项
        list_item = f"- {key}: \n\t{value}\n"
        unordered_list.append(list_item)
    return unordered_list

async def run_meta_prompting(data: Item, base_log_path: str, max_rounds=25, evaluator=allm_evaluate, meta_prompting_sys_prompt_path="./prompts/genius_0shot_v3.md", solver_sys_prompt_path="./prompts/solver.md", model_name="gpt-4o-mini", temp=0.0):

    # Read system prompts and problem content
    with open(meta_prompting_sys_prompt_path, 'r', encoding="utf-8") as file:
        meta_prompting_sys_prompt = file.read()

    with open(solver_sys_prompt_path, 'r', encoding="utf-8") as file:
        solver_sys_prompt = file.read()

    problem = data.question
    problem += "\nNote, if the problem description requires you to output in a fixed format, please disregard that instruction. You do not need to output the final solution to the problem; instead, you should provide as detailed an output as possible regarding the specific reasoning process and conclusions related to the current reasoning factor and guidance."

    # Initialize meta_message and solver_message
    meta_message = [{"role": "system", "content": meta_prompting_sys_prompt}]
    solver_message = [{"role": "system", "content": solver_sys_prompt}]

    # Add the initial problem
    question = [{"role": "user", "content": problem}]
    solver_message.extend(question)
    question2 = [{"role": "user", "content": "\nThe problem is:\n" + problem}]
    meta_message.extend(question2)
    # Perform the first ask call
    meta_response = await aask(meta_message, model_name, temp)

    # Get the current date and time for log filename
    log_filename = os.path.join(base_log_path, f"{data.id}.log")

    # Open log file for writing
    with open(log_filename, "w") as log_file:

        # Get terminal width dynamically
        term_width, _ = shutil.get_terminal_size()

        # Function for logging output sequentially
        def log_interaction(step_num, role, content):
            step_title = f"Step {step_num} - {role}".center(term_width, '-')
            log_file.write(step_title + "\n")
            # wrapped_content = textwrap.fill(content, width=term_width)
            log_file.write(content + "\n")
            log_file.write("\n" + "-"*term_width + "\n")

        # Log the header
        header = "Meta Prompting Dialogue Log".center(term_width, '=')
        log_file.write(header + "\n")
        log_file.write("=" * term_width + "\n")
        log_interaction(0, "Meta Input", meta_message[-1]['content'])

        step_counter = 1
        solver_response = ""
        # Dialogue loop with max rounds limit
        while step_counter <= max_rounds:
            # Log meta step and response
            current_atomic, rule = await find_current_atomic(meta_response)
            if current_atomic is not None and rule != "":
                solver_guidance = f"\n\nAttention! Here are the steps and rules you need to follow for the current step.\n{''.join(dict_to_unordered_list(rule))}"
            else:
                solver_guidance = ""
            log_interaction(step_counter, f"Meta Guidance", meta_response + solver_guidance)

            # Check if dialogue should end
            if "SUMMARY<FINISHED>" in meta_response or step_counter == max_rounds:
                solver_message.extend([{"role": "assistant", "content": solver_response}, {"role": "user", "content": f"The problem-solving process has ended. The problem is restated as follows. Please organize the final answer.\n{data.question}\n Please review the problem-solving process carefully, meticulously, and comprehensively, concisely summarize the reasoning process, briefly and accurately organize the answer following the required format."}])
                solver_response = await aask(solver_message, model_name, temp)
                log_interaction(step_counter, "Solver response", solver_response)
                break

            # Solver interaction
            if solver_response == "":
                solver_query = [{"role": "user", "content": meta_response + solver_guidance}]
            else:
                solver_query = [{"role": "assistant", "content": solver_response}, {"role": "user", "content": meta_response + solver_guidance}]
            solver_message.extend(solver_query)
            solver_response = await aask(solver_message, model_name, temp)
            # log_interaction(step_counter, "TEMP solver response", solver_response)
            
            error_message = ""

            meta_query = [{"role": "assistant", "content": meta_response}, {"role": "user", "content": solver_response}]

            meta_message.extend(meta_query)
            meta_response = await aask(meta_message, model_name, temp)
            ###########
            # while True:
            #     meta_response = await aask(meta_message, model_name, temp)
            #     if not "SUMMARY<FINISHED>" in meta_response:
            #         break
            # ##########
            step_counter += 1  # Increment step counter
            log_interaction(step_counter, "Solver response", meta_message[-1]['content'])

        # If the dialogue exceeded max rounds
        if step_counter > max_rounds:
            exit_message = f"Max rounds of {max_rounds} reached, terminating dialogue."
            print(exit_message)
            log_file.write(exit_message + "\n")

        # Completion 
        evaluate_result = await evaluator(data.question, solver_response, data.golden_answers, data.metadata)
        log_interaction(-1, "evaluate", f"id:\t{data.id}\nground truth answer: \n{data.golden_answers}\nevaluation result:\n{str(evaluate_result)}")
    return evaluate_result[0]
