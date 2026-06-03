from langchain_core.documents import Document

from core.vector_store import (
    VectorStoreManager
)

class MemoryService:

    def __init__(self):

        self.store = (
            VectorStoreManager
            .get_shipment_memory_store()
        )
        # 在 get_store 后添加
        # print(dir(self.store))  # 查看有哪些方法
        # print(self.store.similarity_search.__doc__)  # 查看方法文档
        #
        # # 尝试不带 filter 的搜索
        # docs = self.store.similarity_search(query="测试", k=1)
        # print(f"搜索结果类型: {type(docs)}")
        # if docs:
        #     print(f"第一个文档: {docs[0]}")
        #     print(f"文档属性: {dir(docs[0])}")

    def save_memory(

            self,

            text,

            metadata

    ):

        doc = Document(
            page_content=text,
            metadata=metadata
        )

        self.store.add_documents(
            [doc]
        )

    def retrieve_memory(
            self,
            query,
            user_id,
            k=5
    ):
        try:
            docs = self.store.similarity_search(
                query=query,
                k=k,
                filter={
                    "type": "shipment",  # ✅ 直接等值匹配
                    "user_id": user_id  # ✅ 直接等值匹配
                }
            )
        except Exception as e:
            print(f"搜索记忆失败: {e}")
            return []
        return docs