import openai
from src.llm.llm import aask
import os
import asyncio
from src.benchmark import Item
from src.evaluate import allm_evaluate
import shutil
from dotenv import load_dotenv
load_dotenv()

async def acot(question, model_name, temp):
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": question+" Let's think step by step."},
    ]
    response = await aask(messages, model_name, temp)
    return response

async def run_cot(data: Item, base_log_path: str, evaluator=allm_evaluate, model_name="gpt-4o-mini", temp=0.0):
    problem = data.question
    # Get the current date and time for log filename
    log_filename = os.path.join(base_log_path, f"{data.id}.log")
    with open(log_filename, "w", encoding="utf-8") as log_file:
        # Get terminal width dynamically
        term_width, _ = shutil.get_terminal_size()
         # Function for logging output sequentially
        def log_interaction(role, content):
            step_title = f"{role}".center(term_width, '-')
            log_file.write(step_title + "\n")
            # wrapped_content = textwrap.fill(content, width=term_width)
            log_file.write(content + "\n")
            log_file.write("\n" + "-"*term_width + "\n")

        log_interaction("Problem", problem)

        response = await acot(problem, model_name, temp)
        log_interaction("Response", response)

        # if model refuse to answer, try again
        if not '"solution": {' in response:
            messages = [
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": problem + " Let's think step by step."},
                    {"role": "assistant", "content": response},
                    {"role": "user", "content": "Now your response time has expired. Please summarize the historical information in your responses and aggregate your final answers according to the format requirements. Note that you don't need to have any reasoning. Just output the answers according to the format requirements."},
                ]
            response = await aask(messages, model_name, temp)
            log_interaction("Response - Summary", response)

        # Completion 
        evaluate_result = await evaluator(data.question, response, data.golden_answers, data.metadata)

        log_interaction("Evaluate", f"id:\t{data.id}\nground truth answer: \n{data.golden_answers}\nevaluation result:\n{str(evaluate_result)}")
    return evaluate_result[0]