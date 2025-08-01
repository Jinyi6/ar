import os
import json

from src.benchmark.dataset import Dataset, Item

GENERATE_BOXED_PROMPT = r"Your final answer should be in this form:'The final answer is \boxed{XX}'."


def get_math():
    base_path = "download/data/hendrycks/competition_math/data/MATH"
    splits = ["train", "test"]
    categories = ["algebra", "counting_and_probability", "geometry", "intermediate_algebra", "number_theory", "prealgebra", "precalculus"]
    data: list[Item] = []
    for i in range(0,7):
        split, category = splits[1], categories[i]
        path = f"{base_path}/{split}/{category}"
        # 列举path 下所有json文件
        json_files = [f for f in os.listdir(path) if f.endswith('.json')]


        for file in json_files:
            with open(f"{path}/{file}", 'r') as f:
                item = json.load(f)
                question, golden_answers = item['problem'], [item['solution']]
                metadata = {"level": item['level'], "type": item['type']}
                data.append(Item(id=f"{split}{category}"+file.removesuffix(".json"), question=question + GENERATE_BOXED_PROMPT, golden_answers=golden_answers, metadata=metadata))


    dataset = Dataset(name=f"math-test-all", data=data)
    return dataset
