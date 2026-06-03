import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from core.tongyi_embeddings import TongyiEmbeddings

load_dotenv()

BASE_URL = os.getenv("DASHSCOPE_BASE_URL")
API_KEY = os.getenv("DASHSCOPE_API_KEY")

if not API_KEY:
    raise ValueError("没有找到 DASHSCOPE_API_KEY")

if not BASE_URL:
    raise ValueError("没有找到 DASHSCOPE_BASE_URL")

class LLMFactory:

    _instances = {}

    @classmethod
    def get_llm(
        cls,
        model_name="qwen3.5-plus"
    ):

        if model_name not in cls._instances:

            cls._instances[model_name] = (
                ChatOpenAI(
                    model=model_name,
                    temperature=0.7,
                    base_url=BASE_URL,
                    api_key=API_KEY
                )
            )

        return cls._instances[model_name]

    @classmethod
    def get_embedding_model(cls, model_name="text-embedding-v4", dimensions=1024):
        """
        返回 embedding 模型实例，用于 pgvector / 语义记忆
        """
        if model_name not in cls._instances:
            cls._instances[model_name] = TongyiEmbeddings(
                model=model_name,
                base_url=BASE_URL,
                api_key=API_KEY,
                dimensions=dimensions
            )
        return cls._instances[model_name]

