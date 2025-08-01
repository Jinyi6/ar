import json

from src.benchmark.dataset import Dataset, Item


def get_svamp():
    base_path = "download/data/curt-tigges/SVAMP"
    splits = ["train", "test"]
    split = splits[1]
    path = f"{base_path}/{split}.json"
    # 读取 jsonl 文件 （上面的 json 文件其实是 jsonl 文件）
    with open(path, 'r') as f:
        items = [json.loads(line) for line in f]
    data: list[Item] = [
        Item(id=item["ID"], question=f"{item['Body']}\n{item['Question']}\n", golden_answers=[item['Answer']], metadata={"Equation": item["Equation"], "Type": item["Type"]})
        for item in items
    ]
    dataset = Dataset(name=f"svamp-{split}", data=data)
    return dataset
