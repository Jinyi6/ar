async def aask(messages, model_name_="", temp=0.0):
    global model_name
    api_key = os.getenv("API_KEY")
    api_base = os.getenv("API_BASE")
    semaphore = asyncio.Semaphore(10)  # 并发控制，允许最多 10 个并发请求

    async with model_name_lock:
        if model_name_!= "":
            model_name = model_name_

    if model_name_.startswith("llama"):
        error_count = 0
        while True:
            async with semaphore:  # 并发控制
                try:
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
                            # 成功时处理响应
                            response = response.output.choices[0].message.content
                            return response
                        elif response.status_code == HTTPStatus.TOO_MANY_REQUESTS:
                            logging.error('Request id: %s, Status code: %s, error code: %s, error message: %s' % (
                                response.request_id, response.status_code,
                                response.code, response.message
                            ))
                            await asyncio.sleep(60)
                        else:
                            error_count += 1
                            await asyncio.sleep(5)
                            logging.error('Request id: %s, Status code: %s, error code: %s, error message: %s' % (
                                response.request_id, response.status_code,
                                response.code, response.message
                            ))
                            if error_count > 5 and response.status_code!= 504:
                                return "REJECTED"
                except ClientError as ce:
                    logging.error(f"Client error occurred: {ce}.\nWhen requesting for: \n{model_name}\n({len(messages)}) {messages}\n{temp} \nRetrying in 5 seconds...")
                    await asyncio.sleep(5)
                except Exception as e:
                    logging.error(f"An error occurred: {e}.\nWhen requesting for: \n{model_name}\n({len(messages)}) {messages}\n{temp} \nRetrying in 5 seconds...")
                    await asyncio.sleep(5)
    else:
        client = AsyncOpenAI(api_key=api_key, base_url=api_base)
        error_count = 0
        while True:
            async with semaphore:  # 并发控制
                try:
                    completion = await client.chat.completions.create(
                        model=model_name,
                        messages=messages,
                        temperature=temp,
                        timeout=30,  # 设置超时时间为 30 秒
                    )
                    response = completion.choices[0].message.content
                    return response
                except Exception as e:
                    error_count += 1
                    logging.error(f"An error occurred: {e}.\n When requesting for: \n {model_name}\n({len(messages)}) {messages}\n{temp} \nRetrying in 5 seconds...")
                    await asyncio.sleep(5)
                    if error_count > 5:
                        return "REJECTED"