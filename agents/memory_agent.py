from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from agents.base.base_agent import BaseAgent

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from config.db_config import DBConfig
from core.vector_store import VectorStoreManager
from db.models.shipment_history import ShipmentHistory
from service.memory_service import MemoryService


class MemoryAgent(BaseAgent):

    name = "memory"

    def __init__(self, llm):

        super().__init__(llm)
        self.memory_service = (
            MemoryService()
        )

        self.engine = DBConfig.engine

        self.Session = sessionmaker(
            bind=self.engine
        )

        self.vector_store = VectorStoreManager.get_shipment_memory_store()

    async def arun(
            self,
            state
    ):

        session = self.Session()

        try:

            shipment = ShipmentHistory(

                user_id=state.get(
                    "user_id"
                ),

                goods=state.get(
                    "product"
                ),

                from_warehouse=state.get(
                    "from_warehouse"
                ),

                to_warehouse=state.get(
                    "to_warehouse"
                ),

                route=state.get(
                    "route_info"
                ),

                cost=state.get(
                    "cost_info"
                ),

                risk=state.get(
                    "risk_info"
                ),

                success=True

            )

            session.add(
                shipment
            )

            session.commit()
            session.refresh(shipment)

            prompt = ChatPromptTemplate.from_template("""
            你是智能仓储调度系统。

            请根据本次运输结果沉淀一条可复用的运输经验。
            
            任务信息：
            
            货物:
            {product}
            
            起点:
            {from_warehouse}
            
            终点:
            {to_warehouse}
            
            路线:
            {route_info}
            
            风险:
            {route_risk}
            
            成本:
            {cost_info}
            
            数量:
            {amount}
            
            要求：
            
            1. 不要复述任务
            2. 提炼可复用经验
            3. 未来相似运输任务能够参考
            4. 50~100字
            5. 输出一段经验总结
            
            经验：

            """)

            chain = (
                    prompt
                    | self.llm
                    | StrOutputParser()
            )

            memory_text = await chain.ainvoke({
                "task": state.get("task"),
                "product": state.get("product"),

                "from_warehouse": state.get("from_warehouse"),

                "to_warehouse": state.get("to_warehouse"),

                "route_info": state.get("route_info"),

                "route_risk": state.get("route_risk"),

                "cost_info": state.get("cost_info"),

                "amount": state.get("amount")
            })

            print("MemoryAgent state:", state)
            self.memory_service.save_memory(

                text=memory_text,

                metadata={

                    "type":"shipment",

                    "task":state.get("task"),

                    "user_id":state.get("user_id"),

                    "goods":state.get("product"),

                    "shipment_id":shipment.id,

                    "route":state.get("route_info")

                }
            )

            return {"memory_saved": True, "agent_name": "memory"}

        finally:

            session.close()