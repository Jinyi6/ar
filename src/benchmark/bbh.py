import datasets
import json
from src.benchmark.dataset import Dataset, Item

def get_bbh():
    categories = ["logical_deduction_seven_objects", "word_sorting", "causal_judgement"]

    data: list[Item] = []

    for i, category in enumerate(categories):
        path = f"download/data/bbh/{category}.json"
        with open(path, 'r') as f:
            f_content = json.load(f)

        for j, item in enumerate(f_content["examples"]):
            if category == "logical_deduction_seven_objects":
                question = item["input"]
                answer = item["target"]
                question_prompt = "Solve the logical deduction task which requires deducing the order of a sequence of objects:\n"
                question_prompt += f"{question}\n"
                question_prompt += """Your final answer should follow this format: \"The correct answer is (insert answer here)\".\n"""
            elif category == "word_sorting":
                question = item["input"]
                answer = item["target"]
                question_prompt = f"{question}\n"
                question_prompt += """Your final answer should follow this format: \"The correct answer is:\".\n"""
            elif category == "causal_judgement":
                question = item["input"]
                answer = item["target"]
                question_prompt = "Answer the question about causal attribution:\n"
                question_prompt += f"{question}\n"
                question_prompt += """Your final answer should follow this format: \"The correct answer is:\".\n"""
            data.append(Item(id=(i * len(f_content["examples"]) + j), question=question_prompt, golden_answers=[answer], metadata={"category": category}))
    
    dataset = Dataset(name="bbh", data=data)
    return dataset