import json

from src.benchmark.dataset import Dataset, Item


def get_multiarith():
    base_path = "download/data/ChilleD/MultiArith"
    splits = ["train", "test"]
    split = splits[1]
    path = f"{base_path}/{split}.json"
    
    with open(path, 'r') as f:
        f_content = json.load(f)
    data: list[Item] = [Item(id=i, question=item['question'], golden_answers=[item['final_ans']], metadata={}) for i, item in enumerate(f_content)]
    dataset = Dataset(name=f"multiarith-{split}", data=data)
    return dataset
