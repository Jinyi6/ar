import os
import sys
import asyncio
import pandas as pd
from tqdm import tqdm
from copy import deepcopy
import argparse

# Add the parent directory (project root) to sys.path to ensure module importing works
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.cot.cot import acot, run_cot
from src.benchmark.dataset import Item
from scripts.experiment_init import experiment_init_zebragrid, experiment_init_theoremqa, experiment_init_aime, experiment_init_math, experiment_init_bbh

# Dictionary to manage initialization functions
init_functions = {
    'zebragrid': experiment_init_zebragrid,
    'theoremqa': experiment_init_theoremqa,
    'aime': experiment_init_aime,
    'math': experiment_init_math,
    'bbh': experiment_init_bbh
}

# Parse command line arguments
parser = argparse.ArgumentParser(description='Run meta prompting benchmark')
parser.add_argument('--init', type=str, required=True, choices=init_functions.keys(), help='Initialization function to use')
parser.add_argument('--model_name', type=str, required=True, help='')
parser.add_argument('--temp', type=float, default=0.0, help='')
parser.add_argument('--subset_id', type=int, default=0, help='')
args = parser.parse_args()

# Get the selected initialization function
experiment_init = init_functions[args.init]

sampled_data_count = -1
parallel_count = 5             # 并行执行的数量
experient_des = "cot"         # 实验描述，反映在log文件夹名称中，可以作为唯一标识符                             #
max_rounds = 12                                                                     #
model_name = args.model_name                                                           #
temp = args.temp                
subset_id = args.subset_id
max_rounds, evaluator, meta_prompting_sys_prompt_path, solver_sys_prompt_path, model_name, temp, dataset, base_log_path, sliced_indices = experiment_init(model_name, temp, experient_des, sampled_data_count, max_rounds, parallel_count, subset_id=subset_id, log_dir="logs02")
# Call the meta prompting function
async def arun_one(data, base_log_path, evaluate_df):
    score = await run_cot(data, base_log_path, evaluator, model_name, temp)
    evaluate_df.loc[len(evaluate_df)] = [data.id, score]
    
async def arun_batch(data_li, base_log_path, evaluate_df):
    tasks = [arun_one(data, base_log_path, evaluate_df) for data in data_li]
    await asyncio.gather(*tasks)

async def arun():
    evaluate_df = pd.DataFrame(columns=["id", "judge"])
    count = 0
    with tqdm(sliced_indices) as t:
        for index_slice in t:
            if type(index_slice[0]) == Item:
                t.set_postfix_str(f"Processing {count}")
                await arun_batch([i for i in index_slice], base_log_path, evaluate_df)
            else:   
                t.set_postfix_str(f"Processing {index_slice}")
                await arun_batch([dataset[i] for i in index_slice], base_log_path, evaluate_df)
            evaluate_df = evaluate_df.sort_values(by="id")
            save(evaluate_df, base_log_path)
            count += len(sliced_indices)

def save(evaluate_df, base_log_path):
    csv_df = deepcopy(evaluate_df)
    csv_df.loc[len(csv_df)] = evaluate_mean(evaluate_df)
    csv_df.to_csv(f"{base_log_path}/00evaluate.csv", index=False)

def evaluate_mean(evaluate_df):
    return ['mean'] + evaluate_df[["judge"]].mean().tolist()

asyncio.run(arun())











