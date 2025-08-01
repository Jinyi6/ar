from src.evaluate import evaluate_zebra_grid, evaluate_zebra_mc                     #
# from src.atomic_reasoning.meta_promting_v1_bm import run_meta_prompting             #
import random
import csv

import os
import sys
import datetime

# Add the parent directory (project root) to sys.path to ensure module importing works
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.benchmark import get_dataset

def experiment_init(model_name, temp, experient_des, sampled_data_count=-1, max_rounds=12, parallel_count=6, log_dir="logs", subset_id=0):
    dataset_name = "zebra_grid"
    evaluator = evaluate_zebra_grid                                                           #
    dataset = get_dataset(dataset_name)
    # sampled_data_count = 250
    # parallel_count = 6             # 并行执行的数量
    experient_v = "basic"         # 实验描述，反映在log文件夹名称中，可以作为唯一标识符
    meta_prompting_sys_prompt_path=f"./prompts/genius_0shot_{experient_v}.md"                  #
    solver_sys_prompt_path=f"./prompts/solver_{experient_v}.md"                                 #
    # max_rounds = 12                                                                     #
    # # model_name = "Qwen/Qwen2.5-7B-Instruct"
    # model_name = "gpt-4o-mini"                                                          #
    # temp = 0.0                                                                         #

    # 针对任务，加载这个任务的子集，然后按照batch的格式，保存这些数据的加载顺序
    with open(f'src/benchmark/sampled_order/{subset_id}/{dataset_name}.csv', 'r') as file:
        reader = csv.reader(file)
        indices = next(reader) 
    # indices = [int(item) for item in indices[1:2]]                            #
    indices = [int(item) for item in indices[:sampled_data_count]]                            #
    # Slice the indices into smaller lists based on the parallel count
    sliced_indices = [indices[i:i + parallel_count] for i in range(0, len(indices), parallel_count)]

    # 实验文件夹初始化
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.datetime.now().strftime("%H%M%S")
    model_name_ = model_name.split('/')[-1]
    base_log_path = f"./{log_dir}/{dataset_name}/{subset_id}_{sampled_data_count}_{model_name_}_{temp}_{max_rounds}_{experient_des}_{date_str}_{current_time}"
    if not os.path.exists(base_log_path):
        os.makedirs(base_log_path)
        print(f"Directory created at {base_log_path}\n\t", "dataset_name", "evaluator", "sampled_data_count", "parallel_count", "meta_prompting_sys_prompt_path", "solver_sys_prompt_path", "max_rounds", "model_name", "temp\n\t", dataset_name, evaluator, sampled_data_count, parallel_count, meta_prompting_sys_prompt_path, solver_sys_prompt_path, max_rounds, model_name, temp)

    return max_rounds, evaluator, meta_prompting_sys_prompt_path, solver_sys_prompt_path, model_name, temp, dataset, base_log_path, sliced_indices