import re
import json
import time
import requests
import asyncio
from functools import wraps

def extract_python_code(content):
    code_block_regex = re.compile(r"```python(.*?)```", re.DOTALL)
    code_blocks = code_block_regex.findall(content)
    if code_blocks:
        full_code = "\n".join(code_blocks)

        if full_code.startswith("python")or full_code.startswith("Python"):
            full_code = full_code[7:]
        return full_code
    else:
        return None
    
async def aextract_last_complete_json(s):
    # Stack to keep track of opening and closing braces
    stack = []
    last_json_start = None
    last_json_str = None
    
    for i, char in enumerate(s):
        if char == '{':
            stack.append(i)
            if last_json_start is None:
                last_json_start = i
        elif char == '}':
            if stack:
                start = stack.pop()
                if not stack:
                    # Complete JSON object found
                    last_json_str = s[last_json_start:i+1]
                    last_json_start = None
    
    # Load the last JSON object
    if last_json_str:
        try:
            last_json_str = re.sub(r'(?<!\\)\\(?!\\)',  r'\\\\', last_json_str) 
            return json.loads(last_json_str.replace("\n", ""))
        except json.JSONDecodeError:
            pass
    return None

def get_problem_type(problem: str):
    if "Solve the logical deduction task which requires deducing the order of a sequence of objects" in problem:
        return "LOGICAL DEDUCTION"
    elif "Sort the following words alphabetically" in problem:
        return "WORD SORTING"
    elif "Answer the question about causal attribution" in problem:
        return "CAUSAL JUDGEMENT"

    return None



def retry_post(max_interval=10):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            retry_interval = 1  # 重试间隔
            while True:
                try:
                    response = func(*args, **kwargs)
                    return response
                except requests.exceptions.Timeout:
                    print(f"{func.__name__}(Retrying {retry_interval}...): Timeout occurred.")
                    time.sleep(retry_interval)
                    retry_interval = retry_interval * 2 if retry_interval * 2 < max_interval else 1
                except requests.exceptions.RequestException as e:
                    print(f"{func.__name__}(Retrying {retry_interval}...): An RequestException occurred: {e}")
                    time.sleep(retry_interval)
                    retry_interval = retry_interval * 2 if retry_interval * 2 < max_interval else 1
                except Exception as e:
                    print(f"{func.__name__}(Retrying {retry_interval}...): An Exception occurred: {e}")
                    time.sleep(retry_interval)
                    retry_interval = retry_interval * 2 if retry_interval * 2 < max_interval else 1
        return wrapper
    return decorator


def retry_post_async(max_interval=10):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            retry_interval = 1  # 重试间隔
            while True:
                try:
                    response = await func(*args, **kwargs)
                    return response
                except asyncio.TimeoutError:
                    print(f"{func.__name__}(Retrying {retry_interval}...): Timeout occurred.")
                    await asyncio.sleep(retry_interval)
                    retry_interval = retry_interval * 2 if retry_interval * 2 < max_interval else 1
                except Exception as e:
                    print(f"{func.__name__}(Retrying {retry_interval}...): An Exception occurred: {e}")
                    await asyncio.sleep(retry_interval)
                    retry_interval = retry_interval * 2 if retry_interval * 2 < max_interval else 1
        return wrapper
    return decorator