import asyncio
import openai 
from dotenv import load_dotenv
import os
from dashscope.aigc.generation import AioGeneration
from http import HTTPStatus



load_dotenv()
model_name = "Qwen/Qwen2.5-7B-Instruct"
model_name_lock = asyncio.Lock()

def single_ask(sysprompt, question):
    api_key = os.getenv("API_KEY")
    api_base = os.getenv("API_BASE")

    client = openai.OpenAI(api_key=api_key, base_url=api_base)

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        # model="qwen2.5",
        messages=[
            {"role": "system", "content": sysprompt},
            {
                "role": "user",
                "content": f"{question}."
            }
        ],
        temperature=0.2
    )
    resposne = completion.choices[0].message.content    
    return resposne

def ask(messages):
    api_key = os.getenv("API_KEY")
    api_base = os.getenv("API_BASE")

    client = openai.OpenAI(api_key=api_key, base_url=api_base)

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        # model="qwen2.5",
        messages=messages,
        temperature=0.2
    )
    resposne = completion.choices[0].message.content    
    return resposne

async def aask(messages, model_name_="", temp=0.0):
    global model_name
    api_key = os.getenv("API_KEY")
    api_base = os.getenv("API_BASE")
    semaphore = asyncio.Semaphore(10)  # 并发控制，允许最多 10 个并发请求

    async with model_name_lock:
        if model_name_ != "":
            model_name = model_name_

    if model_name_.startswith("llama"):
        error_count = 0
        while True:
            async with semaphore:  # 并发控制
            # try:
                async with AioGeneration.call(
                        # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx",
                        api_key=api_key,
                        model=model_name,
                        messages=messages,
                        temperature=temp,
                        result_format='message',  # set the result to be "message" format.
                        timeout=30,  # 设置超时时间为 30 秒
                    ) as response:
                    if response.status_code == HTTPStatus.OK:
                        # print(response)
                        response = response.output.choices[0].message.content
                        # print(response)
                        return response
                    elif response.status_code == HTTPStatus.TOO_MANY_REQUESTS:
                        print('Request id: %s, Status code: %s, error code: %s, error message: %s' % (
                            response.request_id, response.status_code,
                            response.code, response.message
                        ))
                        await asyncio.sleep(60)
                    else:
                        error_count += 1
                        await asyncio.sleep(5)
                        print('Request id: %s, Status code: %s, error code: %s, error message: %s' % (
                            response.request_id, response.status_code,
                            response.code, response.message
                        ))
                        if error_count > 5 and not "504" in str(e):
                            return "REJECTED"
            # except Exception as e:
            #     print(f"An error occurred: {e}.\nWhen requesting for: \n{model_name}\n({len(messages)}) {messages}\n{temp} \nRetrying in 5 seconds...")
            #     await asyncio.sleep(5)
            #     if "reduce the length" in str(e):
            #         messages = {key: value for index, (key, value) in enumerate(messages.items()) if index >= 1}
    else:
        client = openai.AsyncOpenAI(api_key=api_key, base_url=api_base)
        error_count = 0
        while True:
            async with semaphore:  # 并发控制
                try:
                    completion = await client.chat.completions.create(
                        model=model_name,
                        messages=messages,
                        temperature=temp,
                        timeout=120,
                    )
                    response = completion.choices[0].message.content
                    return response
                except Exception as e:
                    error_count += 1
                    print(f"An error occurred: {e}.\n When requesting for: \n {model_name}\n({len(messages)}) {messages}\n{temp} \nRetrying in 5 seconds...")
                    if "reduce the length" in str(e):
                        messages.pop(0)
                    if error_count > 5 and not "504" in str(e) and not "429" in str(e) and not "502" in str(e) and not "RequestTimeOut" in str(e) and not "due to rate limiting" in str(e) and not "已欠费" in str(e) and not "并发数过高" in str(e) and not "timeout" in str(e) and not "Connection error.." in str(e):
                        return "REJECTED"
                    await asyncio.sleep(30)
