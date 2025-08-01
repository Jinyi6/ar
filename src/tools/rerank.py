import requests
import aiohttp
import time

from src.tools.utils import retry_post, retry_post_async


@retry_post(max_interval=10)
def rerank(query: str, idxs: list[int], documents: list[str], k: int = 5, filter: bool = True) -> tuple[list[str], list[float], list[int]]:
    data = {
        "query": query,
        "documents": documents,
    }
    start = time.time()
    scores = requests.post("http://localhost:8002/rerank/", json=data, proxies=None).json()
    ranked_docs = sorted(zip(idxs, documents, scores), key=lambda x: x[2], reverse=True)
    if filter:
        ranked_docs = [doc for doc in ranked_docs if doc[2] > 0]
    idxs = [idx for idx, _, _ in ranked_docs[:k]]
    scores = [score for _, _, score in ranked_docs[:k]]
    docs = [doc for _, doc, _ in ranked_docs[:k]]
    rsp_time = time.time() - start
    return docs, scores, idxs


@retry_post_async(max_interval=10)
async def arerank(query: str, idxs: list[int], documents: list[str], k: int = 5, filter: bool = True) -> tuple[list[str], list[float], list[int]]:
    async with aiohttp.ClientSession() as session:
        data = {
            "query": query,
            "documents": documents,
        }
        start = time.time()
        async with session.post("http://localhost:8002/rerank/", json=data) as response:
            scores = await response.json()
            ranked_docs = sorted(zip(idxs, documents, scores), key=lambda x: x[2], reverse=True)
            if filter:
                ranked_docs = [doc for doc in ranked_docs if doc[2] > 0]
            idxs = [idx for idx, _, _ in ranked_docs[:k]]
            scores = [score for _, _, score in ranked_docs[:k]]
            docs = [doc for _, doc, _ in ranked_docs[:k]]
            rsp_time = time.time() - start
            return docs, scores, idxs
