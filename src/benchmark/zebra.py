import datasets
import json
from src.benchmark.dataset import Dataset, Item

# Multiple Choice Question Answer Template
# modified for zebra
MCQA = """
## Puzzle: 

{puzzle}

## Question

{question}

## Choices:

{choices}

## Instruction 

Please answer this question by first reasoning and then selecting the correct choice. 
Present your reasoning and solution in the following json format. 
Please show your choice in the `answer` field with only the choice letter, e.g.,`"answer": "C"`.

```json
{
    "reasoning": "___",
    "answer": "___"
}
```
"""

ZEBRA_GRID = """
# Example Puzzle 

There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics:
 - Each person has a unique name: `Peter`, `Eric`, `Arnold`.
 - Each person has a unique favorite drink: `tea`, `water`, `milk`

## Clues for the Example Puzzle

1. Peter is in the second house.
2. Arnold is directly left of the one who only drinks water.
3. The one who only drinks water is directly left of the person who likes milk.

## Answer to the Example Puzzle

{
    "reasoning": "Given Clue 1, we know Peter is in House 2. According to Clue 2, Arnold is directly left of the one who only drinks water. The person in House 3 cannot be on the left of anyone, so Arnold must be in House 1. Thus, Peter drinks water, and Eric lives in House 3. Then, according to Clue 3, Eric drinks milk. Therefore, Arnold drinks tea.",
    "solution": {
        "House 1": {
            "Name": "Arnold",
            "Drink": "tea"
        },
        "House 2": {
            "Name": "Peter",
            "Drink": "water"
        },
        "House 3": {
            "Name": "Eric",
            "Drink": "milk"
        }
    }
}

# Puzzle to Solve 

{puzzle}


# Instruction

Now please solve the above puzzle. Present your reasoning and solution in the following json format:

{json_template}

"""

def generate_choice_string(choices):
    choice_string = ""
    for i, choice in enumerate(choices):
        choice_string += f"- ({chr(65 + i)}) {choice}\n"
    return choice_string

def get_zebra_mc():
    data_files_mc = {
        'test': 'download/data/allenai/ZebraLogicBench-private/mc_mode/test-00000-of-00001.parquet'
    }

    private_zebra_data_mc = datasets.load_dataset('parquet', data_files=data_files_mc, split="test")
    data: list[Item] = []
    for i, item in enumerate(private_zebra_data_mc):
        prompt_str = MCQA[:]
        prompt_str = prompt_str.replace("{puzzle}", item["puzzle"])
        prompt_str = prompt_str.replace("{question}", item["question"])
        prompt_str = prompt_str.replace("{choices}", generate_choice_string(item["choices"]))
        question = prompt_str
        golden_answers = [item['answer']]
        data.append(Item(id=item["id"], question=question, golden_answers=golden_answers, metadata={"choices":  item["choices"]}))
    dataset = Dataset(name="zebra_mc", data=data)
    return dataset

def get_zebra_grid():
    data_files_grid = {
        'test': 'download/data/allenai/ZebraLogicBench-private/grid_mode/test-00000-of-00001.parquet'
    }

    private_zebra_data_grid = datasets.load_dataset('parquet', data_files=data_files_grid, split="test")
    data: list[Item] = []
    for i, item in enumerate(private_zebra_data_grid):
        prompt_str = ZEBRA_GRID[:]
        prompt_str = prompt_str.replace("{puzzle}", item["puzzle"])
        num_houses = len(item["solution"]["rows"])
        columns = item["solution"]["header"]
        assert columns[0] == "House"
        json_template = {"reasoning": "___", "solution": {}}
        for i in range(num_houses):
            json_template["solution"][f'House {i+1}'] = {columns[j]: "___" for j in range(1, len(columns))}
        json_str = json.dumps(json_template, indent=4)
        prompt_str = prompt_str.replace("{json_template}", json_str)

        golden_answers = [item['solution']]
        data.append(Item(id=item["id"], question=prompt_str, golden_answers=golden_answers, metadata={}))
    dataset = Dataset(name="zebra_grid", data=data)
    return dataset

