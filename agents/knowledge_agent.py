# agents/knowledge_agent.py

from typing import Dict, Any

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from agents.base.base_agent import BaseAgent
from core.vector_store import VectorStoreManager


class KnowledgeAgent(BaseAgent):

    def __init__(self, llm):
        super().__init__(llm)
        self.store = VectorStoreManager.get_knowledge_vector_store()

    async def arun(self, state: Dict[str, Any]):

        task = state.get("task")

        if not task:
            return {"knowledge_context": []}

        # 1️⃣ 检索知识
        docs = self.store.similarity_search(
            query=task,
            k=5
        )

        knowledge_context = [
            d.page_content for d in docs
        ]

        state["knowledge_context"] = knowledge_context

        # 2️⃣ RAG生成解释（可选但推荐）
        if knowledge_context:

            prompt = ChatPromptTemplate.from_template("""
            你是仓储调度知识专家，请基于知识库回答问题。
            
            【知识库】
            {knowledge_context}
            
            【用户问题】
            {task}
            
            要求：
            - 必须基于知识库回答
            - 不允许编造
            - 输出结构化解释
            """)
            chain = (
                    prompt
                    | self.llm
                    | StrOutputParser()
            )
            result = await chain.ainvoke({
                "knowledge_context": knowledge_context,
                "task": task
            })

            return {
                "knowledge_context": knowledge_context,
                "knowledge_answer": result
            }

        return {
            "knowledge_context": [],
            "knowledge_answer": ""
        }