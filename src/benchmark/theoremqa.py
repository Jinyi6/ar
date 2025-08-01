import os
import json

from src.benchmark.dataset import Dataset, Item


def get_theoremqa():
    base_path = "download/data/TIGER-Lab/TheoremQA/theoremqa_test.json"

    data: list[Item] = []
    with open(base_path, "r") as f:
        dataset_js = json.load(f)
    rsp_format = """

After you give the answer, you need to give the final answer again in json format:


```json
{
    "answer": str
}
```


The answer can only be one of the following forms:
1. a numerical value like 0.1, no symbol and no unit at all.
2. a list of number like [2, 3, 4].
3. True/False.
4. an option like (a), (b), (c), (d).


Examples:

```json
{
    "answer": "0.1"
}
```

```json
{
    "answer": "True"
}
```


Note that comments are not allowed in json.

"""
    data: list[Item] = [
        Item(
            id=i, question=item["Question"] + rsp_format, golden_answers=item["Answer"],
            metadata={k: v for k, v in item.items() if k not in ["Question", "Answer"]}
        )
        for i, item in enumerate(dataset_js)
        # if item["Picture"] is None
    ]
    dataset = Dataset(name=f"theoremqa", data=data)
    return dataset
