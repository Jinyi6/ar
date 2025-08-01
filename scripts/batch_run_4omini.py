import subprocess
import time
import asyncio


# 定义要运行的初始化函数环境
environments = ['zebragrid', 'theoremqa', 'aime', 'math', 'bbh']
# environments = ['aime']
# subsets = [1, 2, 3, 4]
subsets = {
    "zebragrid": [1, 2, 4],
    "theoremqa": [2, 3],
    "aime": [3, 4],
    "math": [2, 4],
    "bbh": [2, 3],
}

subsets = {
    "zebragrid": [2],
    "theoremqa": [3],
    "aime": [3],
    "math": [2],
    "bbh": [3],
}
# 每个环境下并行运行1次
runs_per_env = 1
interval_between_runs = 10  # 10秒间隔

async def run_command(command):
    process = await asyncio.create_subprocess_shell(command)
    await process.communicate()

async def run_environment(env):
    tasks = []
    for _ in range(runs_per_env):
        for subset_id in subsets[env]:
            # command = f'python scripts/run_llm.py --init {env}  --model_name gpt-4o-mini --temp 0.0 --subset_id {subset_id}'
            # command = f'python scripts/run_cot.py --init {env}  --model_name gpt-4o-mini --temp 0.0 --subset_id {subset_id}'
            # # command = f'python scripts/run_meta_promting_bm_basic.py --init {env} --model_name gpt-4o-mini --max_rounds 25 --temp 0.0 --subset_id {subset_id}'
            # command = f'python scripts/run_meta_promting_bm_basic_woeg.py --init {env} --model_name  gpt-4o-mini --max_rounds 12 --temp 0.0 --subset_id {subset_id}'
            command = f'python scripts/run_meta_promting_bm_basic_woeg.py --init {env} --model_name  gpt-4o-mini --experient_des basic --max_rounds 12 --temp 0.0 --subset_id {subset_id}'
            command = f'python scripts/run_meta_promting_bm_v15.py --init {env} --model_name  gpt-4o-mini  --experient_des final --max_rounds 4 --temp 0.0 --subset_id {subset_id} --max_chains 3'
            command = f'python scripts/run_meta_promting_bm_v15.py --init {env} --model_name  gpt-4o-mini --experient_des nosop --max_rounds 4 --temp 0.0 --subset_id {subset_id} --max_chains 3 --nosop'
            command = f'python scripts/run_meta_promting_bm_v15.py --init {env} --model_name  gpt-4o-mini --experient_des nochecker --max_rounds 4 --temp 0.0 --subset_id {subset_id} --max_chains 3 --nochecker'
            
            print(f"Running command: {command}")
            tasks.append(asyncio.create_task(run_command(command)))
            await asyncio.sleep(interval_between_runs)
            await asyncio.gather(*tasks)  # 等待当前环境的所有命令完成

async def main():
    for env in environments:
        await run_environment(env)  # 等待当前环境的所有命令完成

if __name__ == "__main__":
    asyncio.run(main())