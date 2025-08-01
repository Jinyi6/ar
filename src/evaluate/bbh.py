import re
import os
import openai
import asyncio
from src.evaluate import allm_score
from src.llm.llm import aask

async def option_judge(answer, ground_truth):
    pattern = r"correct answer is (\([A-Z]\))"
    match = re.search(pattern, answer)
    if match:
        if match.group(1) == ground_truth:
            return 1.0
        else:
            return 0.0
    else:
        messages = [
            {"role": "system", "content": """The following is an answer to a question, but it may not strictly follow the required format. Please extract the answer and output it in the format of \"The correct answer is (insert answer here)\"."""},
            {"role": "user", "content": answer}
        ]
        answer = await aask(messages)
        match = re.search(pattern, answer)
        if match:
            if match.group(1) == ground_truth:
                return 1.0
            else:
                return 0.0
        else:
            return 0.0
    
async def bool_judge(answer, ground_truth):
    pattern = r"correct answer is: (Yes|No|True|False)"
    match = re.search(pattern, answer)
    if match:
        if match.group(1) == ground_truth:
            return 1.0
        else:
            return 0.0
    else:
        messages = [
            {"role": "system", "content": """The following is an answer to a question, but it may not strictly follow the required format. Please extract the answer and output it in the format of \"The correct answer is:\"."""},
            {"role": "user", "content": answer}
        ]
        answer = await aask(messages)
        match = re.search(pattern, answer)
        if match:
            if match.group(1) == ground_truth:
                return 1.0
            else:
                return 0.0
        else:
            return 0.0
        
async def str_list_judge(answer, ground_truth):
    word_list = ground_truth.strip().split()
    ground_truth = [word.strip() for word in word_list]

    pattern = r"correct answer is: ([a-zA-Z0-9&',-]+(?:\s+[a-zA-Z0-9&',-]+)*)"
    match = re.search(pattern, answer)
    if match:
        word_string = match.group(1).strip()
        if word_string == ' '.join(ground_truth):
            return 1.0
        answer = [word.strip() for word in word_string.split(',')]
        if len(answer) != len(ground_truth):
            return 0.0
        for i in range(len(ground_truth)):
            if answer[i] != ground_truth[i]:
                return 0.0
        return 1.0
    else:
        messages = [
            {"role": "system", "content": """The following is an answer to a question, but it may not strictly follow the required format. Please extract the answer and output it in the format of \"The correct answer is:\"."""},
            {"role": "user", "content": answer}
        ]
        answer = await aask(messages)
        match = re.search(pattern, answer)
        if match:
            word_string = match.group(1).strip()
            answer = [word.strip() for word in word_string.split(',')]
            if len(answer) != len(ground_truth):
                return 0.0
            for i in range(len(ground_truth)):
                if answer[i] != ground_truth[i]:
                    return 0.0
            return 1.0
        else:
            return 0.0

async def evaluate(question, answer, ground_truth, category):
    if category == "logical_deduction_seven_objects":
        score = await option_judge(answer, ground_truth)
    elif category == "word_sorting":
        score = await str_list_judge(answer, ground_truth)
    elif category == "causal_judgement":
        score = await bool_judge(answer, ground_truth)
    return score

async def evaluate_bbh(question: str, response: str, correct_answer: list[str], meta_data: any):
    corr = await evaluate(question, response, correct_answer[0], meta_data["category"])
    return [corr]