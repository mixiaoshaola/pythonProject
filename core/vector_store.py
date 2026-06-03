import asyncio
import selectors
import sys

# 修复 Windows 上 psycopg 异步驱动的事件循环兼容性问题
# 必须在任何异步数据库操作之前执行
if sys.platform == 'win32':
    loop = asyncio.SelectorEventLoop(selectors.SelectSelector())
    asyncio.set_event_loop(loop)

from langchain_postgres import PGEngine, PGVectorStore
from core.llm_factory import LLMFactory

class VectorStoreManager:
    """
    VectorStoreManager：单例模式
    连接PostgreSQL + pgvector + Embedding模型
    """
    _instance = {}

    _VECTOR_SIZE = 1024  # 请根据你的 embedding 模型实际维度修改
    _CONNECTION_STRING = "postgresql+psycopg://postgres:123456@localhost:5432/warehouse"
    # 创建引擎
    engine = PGEngine.from_connection_string(url=_CONNECTION_STRING)

    @classmethod
    def get_vector_store(cls, table_name: str):
        embedding_model = LLMFactory.get_embedding_model()

        # 创建向量存储实例
        if table_name not in cls._instance:
            cls._instance[table_name] = PGVectorStore.create_sync(
                engine=cls.engine,
                table_name=table_name,
                embedding_service=embedding_model,
                metadata_json_column="metadata",
            )

        return cls._instance[table_name]

    @classmethod
    def get_shipment_memory_store(cls):

        # if sys.platform == 'win32':
        #     loop = asyncio.get_event_loop()
        #     print(f"当前事件循环类型: {type(loop).__name__}")  # 应该输出 SelectorEventLoop
        #     if 'Proactor' in str(type(loop)):
        #         raise RuntimeError("事件循环仍然是 ProactorEventLoop，策略未生效！")

        return cls.get_vector_store("shipment_memory")

    @classmethod
    def get_knowledge_vector_store(cls):
        table_name = "knowledge_base"
        embedding_model = LLMFactory.get_embedding_model()
        if table_name not in cls._instance:
            cls._instance[table_name] = PGVectorStore.create_sync(
                engine=cls.engine,
                table_name=table_name,
                embedding_service=embedding_model,
                metadata_columns=["title", "category", "source", "version"],
                metadata_json_column="metadata"
            )
        return cls._instance[table_name]
