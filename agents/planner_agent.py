# planner_agent.py

from typing import Dict, Any

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel

from agents.base.base_agent import BaseAgent
from service.memory_service import MemoryService


class PlannerOutput(BaseModel):

    execution_plan: list


class PlannerAgent(BaseAgent):
    def __init__(self, llm):
        super().__init__(llm)
        self.memory_service = (
            MemoryService()
        )

    # 意图识别
    async def detect_intent(
            self,
            task
    ):
        prompt = ChatPromptTemplate.from_template("""
        判断任务类型:

        1 shipment

        2 knowledge

        返回json

        {{
            "intent":"shipment"
        }}

        用户任务:

        {task}
        """)

        chain = prompt | self.llm | JsonOutputParser()
        result = await chain.ainvoke({
            "task": task
        })

        return result

    # 记忆检索
    async def retrieve_memory(
            self,
            state
    ):

        task = state["task"]

        user_id = state[
            "user_id"
        ]

        return self.memory_service.retrieve_memory(task,user_id,k=5)

    async def build_plan(
            self,
            state
    ):
        task = state.get("task")

        intent = await self.detect_intent(
            task
        )

        if intent["intent"]== "knowledge":
            return ["knowledge"]

        memories = await self.retrieve_memory(state)
        print(f"==========memories:{memories}")
        if memories:

            state[ "retrieved_memories"] = [m.page_content for m in memories]

            prompt = ChatPromptTemplate.from_template("""
            历史经验:

            {retrieved_memories}
            
            当前任务:

            {task}
            
            请分析：
            
            1 是否存在可复用经验
            
            2 推荐路线
            
            3 经验可信度
            
            返回JSON:
            
            {{
              "reuse_route":true,
              "preferred_route":"高速路线",
              "average_cost":500,
              "confidence":0.95,
              "reason":"过去10次电视机运输均成功"
            }}
            """)

            chain = prompt | self.llm | JsonOutputParser()

            result = await chain.ainvoke({
                "task": task,
                "retrieved_memories":state[ "retrieved_memories"]
            })


            reuse = result

            if reuse["reuse_route"]:
                state["memory_decision"] = reuse

                state["preferred_route"] = (
                    reuse.get("preferred_route")
                )

                state["historical_cost"] = (
                    reuse.get("average_cost")
                )

        return [
            ["inventory","risk"],
            "route",
            "cost",
            "decision",
            "memory"

        ]


    async def arun(self, state: Dict[str, Any]) -> Dict[str, Any]:

        plan = await self.build_plan(state)

        print("===Planner execution_plan===", plan)
        return {"execution_plan": plan, "memory_decision": state.get("memory_decision")}
