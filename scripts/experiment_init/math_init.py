# 加载数据集子集，并返回实验所需要的一些变量。
# 修改指南：参考zebra_grid_init进行修改

from src.evaluate import evaluate_math
from src.benchmark import get_dataset
import datetime
import os

def experiment_init(model_name, temp, experient_des, sampled_data_count=-1, max_rounds=12, parallel_count=6, log_dir="logs", subset_id=0):
    dataset_name = "math"
    evaluator = evaluate_math                   # 修改评估函数
    dataset = get_dataset(dataset_name)         # 加载数据集
    # sampled_data_count = -1
    # parallel_count = 6             # 并行执行的数量
    experient_v = "basic"         # 实验描述，反映在log文件夹名称中，可以作为唯一标识符
    meta_prompting_sys_prompt_path=f"./prompts/genius_0shot_{experient_v}.md"                  #
    solver_sys_prompt_path=f"./prompts/solver_{experient_v}.md"                      
    # max_rounds = 12                                                      
    # model_name = "gpt-4o-mini"                                            
    # temp = 0.0                                                             

    # 针对任务，加载这个任务的子集，然后按照batch的格式，保存这些数据的加载顺序。注意，这里加载子集的方式自行定义。
    # 打开文件并逐行读取
    indices = []
    with open(f'src/benchmark/sampled_order/{subset_id}/{dataset_name}.txt', 'r') as file:
        for line in file:
            # 去除行首尾的空白字符（如换行符）
            line = line.strip()
            # 分割路径，提取相应部分
            parts = line.split('/')  # 按照斜杠分割路径
            if len(parts) >= 5:
                # 提取目录名称和文件名
                category = parts[3]  # 如 'intermediate_algebra'
                file_name = parts[4]  # 如 '377.json'
                # 去掉文件扩展名并构造新格式
                new_format = f"test{category}{file_name.removesuffix('.json')}"
                for item in dataset.data:
                    if new_format == item.id:
                        # print(item.id, item.question)
                        indices.append(item)
    indices = [item for item in indices[:sampled_data_count]]                            #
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

