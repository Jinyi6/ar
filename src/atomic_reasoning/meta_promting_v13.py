# 本文件是bm的修正版本，把需要调整的一些参数挪到了外面。
# 流程上大致是不需要改的，主要以修改原子推理调度和定义为主
import textwrap
from typing import Any, List, Tuple
from src.llm.llm import aask
from src.tools.utils import extract_python_code, aextract_last_complete_json
from src.tools.code_executor import run_notebook_code
from src.atomic_reasoning.checker import Checker
import datetime
import textwrap
import os
import re
import shutil
from src.benchmark import Item
from src.evaluate import allm_evaluate
from src.atomic_reasoning.atomic_reason_tree import ReasoningTree
import json
from tqdm.asyncio import tqdm
from src.sop.prompt import route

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
    if not current_atomic:
        response_segment = response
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

async def read_file(file_path):
    with open(file_path, 'r', encoding="utf-8") as file:
        return file.read()

def initialize_messages(meta_prompting_sys_prompt, solver_sys_prompt, problem):
    meta_message = [{"role": "system", "content": meta_prompting_sys_prompt}]
    solver_message = [{"role": "system", "content": solver_sys_prompt}]
    question = [{"role": "user", "content": problem}]
    solver_message.extend(question)
    question2 = [{"role": "user", "content": "\nThe problem is:\n" + problem}]
    meta_message.extend(question2)
    return meta_message, solver_message

def log_interaction(log_file, step_num, role, content, term_width):
    step_title = f"Step {step_num} - {role}".center(term_width, '-')
    log_file.write(step_title + "\n")
    log_file.write(content + "\n")
    log_file.write("\n" + "-"*term_width + "\n")

# async def handle_meta_response(meta_response, solver_response, solver_message, model_name, temp):
#     if solver_response == "":
#         solver_query = [{"role": "user", "content": meta_response}]
#     else:
#         solver_query = [{"role": "assistant", "content": solver_response}, {"role": "user", "content": meta_response}]
#     solver_message.extend(solver_query)
#     return await aask(solver_message, model_name, temp)

# async def handle_solver_response(meta_response, solver_response, meta_message, model_name, temp):
#     meta_query = [{"role": "assistant", "content": meta_response}, {"role": "user", "content": solver_response}]
#     meta_message.extend(meta_query)
#     return await aask(meta_message, model_name, temp)

async def summary_step(context):
    summarizer_prompt = await read_file("prompts/tree/summarizer_step.md")
    message = [{"role": "system", "content": summarizer_prompt}]
    content = [{"role": "user", "content": context}]
    message.extend(content)
    
    attempts = 3
    response = ""
    for attempt in range(attempts):
        try:
            response = await aask(message)
            summ = await aextract_last_complete_json(response)
            return summ["Detailed and precise summary"], summ["Concise and precise summary"]
        except Exception as e:
            print(f"ERROR when summary step: {attempt + 1} failed: {e}\n{response}")
            message[-1]["content"] += "\n\nThere was an error in the response. Please try again."
    return response, response     
            # await asyncio.sleep(1)  # Wait for 1 second before retrying

def load_chronos_prompt(existing_process, current_chain, range_of_current_chain):
    prompt_path = "prompts/tree/Chronos.md"
    with open(prompt_path, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # 替换 {{1}} 为 a，{{b}} 为 2
    content = content.replace('{{existing_process}}', existing_process)
    content = content.replace('{{current_chain}}', current_chain)
    content = content.replace('{{range_of_current_chain}}', range_of_current_chain)
    return content

async def process_atomic_response(
    current_atomic: str,
    solver_message_old: List,
    solver_response: str,
    premises: Any,
    max_reflection_times: int,
    model_name: str,
    temp: float,
    problem_checker: Any,
    step_counter: int,
    log_file: Any,
    term_width: Any
) -> Tuple[str, Any]:
    """
    处理原子响应的函数，用于检查和修正解决器的响应。
 
    Args:
        current_atomic (str): 当前处理的原子任务名称 
        solver_message (List[Dict[str, str]]): 解决器的消息历史 
        solver_response (str): 解决器的最新响应 
        premises (Any): 前提信息 
        max_reflection_times (int): 最大反思次数 
        model_name (str): 使用的模型名称 
        temp (float): 温度参数 
        problem_checker (Any): 问题检查器实例 
        step_counter (int): 当前步骤计数 
 
    Returns:
        Tuple[str, Any]: 修正后的解决器响应和更新后的前提信息 
    """
    reflection_tag = False 
    reflection_tag, check_result = await problem_checker.check_atomic_response( 
        current_atomic, solver_response, premises 
    )
    log_interaction(log_file, step_counter, f"Checker response - {str(reflection_tag)}", check_result, term_width)
 
    solver_message = solver_message_old.copy() 
    reflection_times = 0 
 
    while reflection_tag and reflection_times < max_reflection_times:
        reflection_query = (
            "Wait, there is a mistake in your latest response. "
            "Carefully review the analysis below to identify the root cause of the error, "
            "then re-execute the action with a revised approach to correct it. "
            "Make sure your new response addresses the error explicitly and differs significantly "
            "from your previous attempt. Avoid repeating the same mistakes.\n"
            f"Analysis of the mistake:\n{check_result}"
        )
        
        solver_message.extend([ 
            {"role": "assistant", "content": solver_response},
            {"role": "user", "content": reflection_query}
        ])
        
        try:
            solver_response = await aask(solver_message, model_name, temp)
            reflection_tag, check_result = await problem_checker.check_atomic_response( 
                current_atomic, solver_response, premises 
            )
            log_interaction(log_file, step_counter, f"Solver response-{reflection_times}", solver_response, term_width)
            log_interaction(log_file, step_counter, f"Checker response-{reflection_times} - {str(reflection_tag)}", check_result, term_width)
            reflection_times += 1 
        except Exception as e:
            log_interaction(log_file, step_counter, f"Error in reflection loop", f" {str(e)}", term_width)
            break 
 
    # solver_message = solver_message_old 
 
    if current_atomic == "Premise Discovery":
        premises = solver_response 
 
    return solver_response, premises 

async def get_node_to_backtrack(atomic_tree, concise_atomic_tree):
    # 获取当前chain，然后LLM选择回溯到什么节点，并返回这个节点的信息以便回溯
    existing_process = concise_atomic_tree.print_entire_tree()
    current_chain = atomic_tree.print_current_active_chain()
    len_current_chain = len(atomic_tree.active_chain)
    range_of_current_chain = f"[0, {len_current_chain}]"
    prompt = load_chronos_prompt(existing_process, current_chain, range_of_current_chain)
    message = [{"role": "user", "content": prompt}]
    
    attempt = 0
    max_attempts = 2
    while True:
        try:
            ori_response = await aask(message)
            response = await aextract_last_complete_json(ori_response)
            
            node_id = int(response["Backtrack to Node Number"])
            if node_id < 0 or node_id > len(atomic_tree.active_chain):
                node_id = 0
                print("ERROR: Invalid node id. Backtracking to the root node.\n\tresponse\n", ori_response)
            
            return response["Analysis Process"], atomic_tree.active_chain[node_id], concise_atomic_tree.active_chain[node_id], node_id
        
        except KeyError as e:
            print(f" - {attempt} - KeyError: {e}. There might be a missing key in the response.\n{message}\n{ori_response}")
            attempt += 1
            if attempt < max_attempts:
                continue
            node_id = 0
            return "", atomic_tree.active_chain[node_id], concise_atomic_tree.active_chain[node_id], node_id
        
        except ValueError as e:
            print(f" - {attempt} - ValueError: {e}. There might be a missing key in the response.\n{message}\n{ori_response}")
            attempt += 1
            if attempt < max_attempts:
                continue
            node_id = 0
            return "", atomic_tree.active_chain[node_id], concise_atomic_tree.active_chain[node_id], node_id
        
        except Exception as e:
            print(f" - {attempt} - An unexpected error occurred: {e}\n{message}\n{ori_response}")
            attempt += 1
            if attempt < max_attempts:
                continue
            node_id = 0
            return "", atomic_tree.active_chain[node_id], concise_atomic_tree.active_chain[node_id], node_id


async def handle_meta_response(meta_response, solver_response, solver_message, model_name, temp, atomic_tree, concise_atomic_tree, solver_guidance):
    processed_solver_message = solver_message.copy()
    if solver_response == "":
        solver_query = [{"role": "user", "content": meta_response + solver_guidance}]
    else:
        solver_response_summary, solver_response_summary_concise = await summary_step(solver_response)
        atomic_tree.insert_thought(solver_response_summary)
        concise_atomic_tree.insert_thought(solver_response_summary_concise)
        solver_query_context = f"\n\nThe historical reasoning process can be summarized as follows:\n{atomic_tree.print_current_active_chain()}. \n\nWe would like to note that the information of the sub-tree in the reasoning process near the current node is as follows. It includes the information of the nodes in the two adjacent layers.\n{concise_atomic_tree.print_partial_tree_view(concise_atomic_tree.active_chain[-1])}\nIn this tree structure, if there are other branches, please note that they may not be good choices. Do not be influenced by them. Try to make completely new and more accurate judgments and provide suggestions.\n\n In the current step, the assistant provides the following guidance:\n{meta_response + solver_guidance}"
        solver_query = [{"role": "user", "content": solver_query_context}]
        # solver_query = [{"role": "assistant", "content": solver_response}, {"role": "user", "content": meta_response}]
    processed_solver_message.extend(solver_query)
    return await aask(processed_solver_message, model_name, temp)

async def handle_solver_response(meta_response, solver_response, meta_message, model_name, temp, atomic_tree, concise_atomic_tree):
    processed_meta_message = meta_message.copy()
    processed_meta_message[-1]['content'] += f"\n\nThe historical reasoning process can be summarized as follows:\n{atomic_tree.print_current_active_chain()}. \n\nWe would like to note that the information of the sub-tree in the reasoning process near the current node is as follows. It includes the information of the nodes in the two adjacent layers.\n{concise_atomic_tree.print_partial_tree_view(concise_atomic_tree.active_chain[-1])}\nIn this tree structure, if there are other branches, please note that they may not be good choices. Do not be influenced by them. Try to make completely new and more accurate judgments and provide suggestions.\n"
    meta_query = [{"role": "assistant", "content": meta_response}, {"role": "user", "content": solver_response}]
    processed_meta_message.extend(meta_query)
    return await aask(processed_meta_message, model_name, temp)

async def organize_final_answer(atomic_tree, question):
    ask_prompt = f"At present, a complete and complex reasoning process for the problem has been completed. The question is restated as follows:\n{question}\nThe reasoning process has been summarized in the form of a tree structure. Note that the tree may have branches, representing different reasoning chains. \n\n{atomic_tree.print_entire_tree()}\n\nNow, based on these existing reasoning processes and combining the results of multiple chains, please briefly summarize the final answer to the current problem. Please strictly follow the format requirements in the question. \nYou must output the final answer completely. If you need to output the reason about how to summary the existing results, please make it as concise as possible. "
    ask_message = [{"role": "user", "content": ask_prompt}]
    response = await aask(ask_message)
    return response

async def handle_solver_response_after_backward(meta_message, model_name, temp, atomic_tree, concise_atomic_tree):
    completed_chains, chains_summary = atomic_tree.get_all_completed_chains()
    ask_message = f"\n\nThe historical reasoning process in the current chain can be summarized as follows:\n{atomic_tree.print_current_active_chain()}.\n\nAlso, we have explored {len(chains_summary)} lines of thought. The reasoning processes and results of these lines of thought are briefly summarized as follows: \n{chains_summary}\n\nPlease carefully consider these lines of thought that have been explored so far, try to fully explore possible solutions, and start a new branch of reasoning. \n**Attention**. As a new branch, you are required to provide diverse new solutions as soon as possible. Don't stick to the rules. Try your best to solve the problems that haven't been addressed before and identify and fill in the gaps."
    processed_meta_message = meta_message.copy()    
    processed_meta_message[-1]['content'] += ask_message
    # meta_query = [{"role": "assistant", "content": meta_response}, {"role": "user", "content": solver_response}]
    # processed_meta_message.extend(meta_query)
    return await aask(processed_meta_message, model_name, temp)

async def run_meta_prompting(data: Item, base_log_path: str, max_rounds=25, evaluator=allm_evaluate, meta_prompting_sys_prompt_path="./prompts/genius_0shot_v3.md", solver_sys_prompt_path="./prompts/solver.md", model_name="gpt-4o-mini", temp=0.0, max_chains=3, checker=False, sop_guidance=False):  
    meta_prompting_sys_prompt = await read_file(meta_prompting_sys_prompt_path)
    solver_sys_prompt = await read_file(solver_sys_prompt_path)
    if sop_guidance:
        question_route, prompt = await route(data.question)
        meta_prompting_sys_prompt = prompt["meta"]
        solver_sys_prompt = prompt["solver"]
        rules = prompt["rule"]

    atomic_tree = ReasoningTree("Start reasoning for the problem.")
    concise_atomic_tree = ReasoningTree("Start reasoning for the problem.")

    problem_checker = Checker(data, model_name, temp)
    problem = data.question + "\nNote, if the problem description requires you to output in a fixed format, please disregard that instruction. You do not need to output the final solution to the problem; instead, you should provide as detailed an output as possible regarding the specific reasoning process and conclusions related to the current reasoning factor and guidance."

    meta_message, solver_message = initialize_messages(meta_prompting_sys_prompt, solver_sys_prompt, problem)
    meta_response = await aask(meta_message, model_name, temp)
    chain_counter = 0

    log_filename = os.path.join(base_log_path, f"{data.id}.log")
    with open(log_filename, "w") as log_file:
        term_width, _ = shutil.get_terminal_size()
        header = "Meta Prompting Dialogue Log".center(term_width, '=')
        log_file.write(header + "\n")
        log_file.write("=" * term_width + "\n")
        log_interaction(log_file, 0, "Meta Input", meta_message[-1]['content'], term_width)

        step_counter = 1
        solver_response = ""
        premises = " "
        max_reflection_times = 2
        while step_counter <= max_rounds:
            current_atomic, rule = await find_current_atomic(meta_response)
            if current_atomic is not None and rule != "":
                if sop_guidance:
                  rule = rules.get(current_atomic, "")
                solver_guidance = f"\n\nAttention! Here are the steps and rules you need to follow for the current step.\n{''.join(dict_to_unordered_list(rule))}"
            else:
                solver_guidance = ""
            log_interaction(log_file, step_counter, "Meta Guidance", meta_response + solver_guidance, term_width)

            if "SUMMARY<FINISHED>" in meta_response or step_counter == max_rounds:
                processed_solver_message = solver_message.copy()
                processed_solver_message.extend([{"role": "assistant", "content": solver_response}, {"role": "user", "content": f"The problem-solving process has ended. The problem is restated as follows. Please organize the final answer.\n{data.question}\n Please review the problem-solving process carefully, concisely summarize the reasoning process, briefly and accurately organize the answer following the required format. You must output the final answer completel. If you need to output the reasoning progress, please make it as concise as possible. "}])
                solver_response = await aask(processed_solver_message, model_name, temp)
                log_interaction(log_file, step_counter, "Solver response", solver_response, term_width)

                if checker:
                    # Check Code Start
                    reflection_tag = False
                    reflection_tag, check_result = await problem_checker.check_final_result(solver_response)
                    log_interaction(log_file, step_counter, f"Checker response - {str(reflection_tag)}", check_result, term_width)
                    if reflection_tag:
                        reflection_query = f"Wait, there is a mistake in your latest response. Carefully review the analysis below to identify the root cause of the error, then re-execute the action with a revised approach to correct it. Make sure your new response addresses the error explicitly and differs significantly from your previous attempt. Avoid repeating the same mistakes.\nAnalysis of the mistake:\n{check_result}"
                        processed_solver_message.extend([{"role": "assistant", "content": solver_response}, {"role": "user", "content": reflection_query}])
                        solver_response = await aask(processed_solver_message, model_name, temp)
                        log_interaction(log_file, step_counter, f"Solver response-final-reflection", solver_response, term_width)
                    # Check Code End

                # 最后一个节点加进去。最后这个response的内容就包含了对整个推理过程的完整总结
                atomic_tree.insert_thought(solver_response)
                concise_atomic_tree.insert_thought(solver_response)
                atomic_tree.summarize_chain(solver_response)
                concise_atomic_tree.summarize_chain(solver_response)

                # 如果达到了最大的chain的数量，就结束。由一个大模型来总结答案
                    # 从completed_chains中的所有的summary 总结出来 然后看看
                chain_counter += 1
                if chain_counter >= max_chains:
                    solver_response = await organize_final_answer(concise_atomic_tree, data.question)
                    break
                # 由单独的大模型，针对这条chain做分析，并给出应该回溯到什么节点
                    # 回溯到某个节点，然后开始对话。这里要强调探索.max-round也需要重置
                analysis, backward_to_node, backward_to_node_concise, node_id = await get_node_to_backtrack(atomic_tree, concise_atomic_tree)
                atomic_tree.backtrack_to_node(backward_to_node)
                concise_atomic_tree.backtrack_to_node(backward_to_node_concise)
                step_counter = node_id

                meta_response = await handle_solver_response_after_backward(meta_message, model_name, temp, atomic_tree, concise_atomic_tree)
                log_interaction(log_file, step_counter, "BACKWARD TO", f"{node_id}\n{backward_to_node}\nANALYSIS:{analysis}", term_width)
                continue

            solver_response = await handle_meta_response(meta_response, solver_response, solver_message, model_name, temp, atomic_tree, concise_atomic_tree, solver_guidance)

            # checker
            if checker:
                solver_response, premises = await process_atomic_response(
                                                    current_atomic,
                                                    solver_message,
                                                    solver_response,
                                                    premises,
                                                    max_reflection_times,
                                                    model_name,
                                                    temp,
                                                    problem_checker,
                                                    step_counter,
                                                    log_file,
                                                    term_width
                                                    # atomic_tree,
                                                    # concise_atomic_tree
                                                )

            meta_response = await handle_solver_response(meta_response, solver_response, meta_message, model_name, temp, atomic_tree, concise_atomic_tree)
            step_counter += 1
            log_interaction(log_file, step_counter, "Solver response", solver_response, term_width)

        if step_counter > max_rounds:
            exit_message = f"Max rounds of {max_rounds} reached, terminating dialogue."
            print(exit_message)
            log_file.write(exit_message + "\n")

        evaluate_result = await evaluator(data.question, solver_response, data.golden_answers, data.metadata)
        log_interaction(log_file, -1, "The Reasoning Tree", atomic_tree.print_entire_tree(), term_width)
        log_interaction(log_file, -1, "The Concise Reasoning Tree", concise_atomic_tree.print_entire_tree(), term_width)
        log_interaction(log_file, -1, "Final RESPONSE", solver_response, term_width)
        log_interaction(log_file, -1, "evaluate", f"id:\t{data.id}\nground truth answer: \n{data.golden_answers}\nevaluation result:\n{str(evaluate_result)}", term_width)
        evaluate_reults = []
        evaluate_reults.append(evaluate_result)
        completed_chains, chains_summary = atomic_tree.get_all_completed_chains()
        for r in chains_summary:
            evaluate_reults.append(await evaluator(data.question, r, data.golden_answers, data.metadata))
        log_interaction(log_file, -1, "evaluate_all", f"id:\t{data.id}\nground truth answer: \n{data.golden_answers}\nevaluation result:\n{str(evaluate_reults)}", term_width)
    return evaluate_result[0]
