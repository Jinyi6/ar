import datasets

from src.benchmark.dataset import Dataset, Item

GENERATE_BOXED_PROMPT = r"Your final answer should be in this form:'The final answer is \boxed{XX}'."

def get_aime():
    aime = datasets.load_dataset("qq8933/AIME_1983_2024", cache_dir='download/data')["train"]
    data: list[Item] = []
    for i, item in enumerate(aime):
        question, golden_answers = item["Question"], [item["Answer"]]
        data.append(Item(id=i, question=question + GENERATE_BOXED_PROMPT, golden_answers=golden_answers, metadata={}))
    dataset = Dataset(name="aime", data=data)
    return dataset