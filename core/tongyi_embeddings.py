# core/tongyi_embeddings.py
from langchain_core.embeddings import Embeddings
from typing import List
import requests
import asyncio


class TongyiEmbeddings(Embeddings):
    """通义千问专用 Embedding 类，适配 text-embedding-v4 模型"""

    def __init__(self, api_key: str, base_url: str, model: str = "text-embedding-v4", dimensions: int = 1024):
        self.api_key = api_key
        self.base_url = base_url.rstrip('/')
        self.model_name = model
        self.dimensions = dimensions

    def _embed(self, texts: List[str]) -> List[List[float]]:
        """同步调用通义千问 embedding API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        # 修正：通义千问的正确请求格式
        # 确保 texts 不为空
        if not texts or all(not text for text in texts):
            raise ValueError("texts 不能为空")

        payload = {
            "model": self.model_name,
            "input": texts,  # 修正：直接传入列表，不是 {"texts": texts}
            "parameters": {
                "dimensions": self.dimensions
            }
        }

        response = requests.post(
            f"{self.base_url}/embeddings",
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code != 200:
            raise Exception(f"Embedding API 错误: {response.status_code} - {response.text}")

        result = response.json()

        # 解析返回结果
        embeddings = []
        for item in result.get("data", []):
            embeddings.append(item.get("embedding", []))

        return embeddings

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """批量嵌入文档"""
        return self._embed(texts)

    def embed_query(self, text: str) -> List[float]:
        """嵌入单个查询"""
        return self._embed([text])[0]

    async def aembed_documents(self, texts: List[str]) -> List[List[float]]:
        """异步批量嵌入文档"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.embed_documents, texts)

    async def aembed_query(self, text: str) -> List[float]:
        """异步嵌入单个查询"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.embed_query, text)