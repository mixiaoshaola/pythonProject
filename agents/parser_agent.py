# 仓储任务解析，理解用户任务
from langchain_core.output_parsers import JsonOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from agents.base.base_agent import BaseAgent


prompt = ChatPromptTemplate.from_template("""
    你是仓储任务解析Agent。

    请提取：

    1. 发货仓库
    2. 收货仓库
    3. 商品
    4. 数量

    返回JSON：

    {{
        "from_warehouse": "",
        "to_warehouse": "",
        "product": "",
        "amount": 0
    }}

    用户任务:
    {task}
    """)

def normalize(result):

    result["from_warehouse"] = (
        result["from_warehouse"]
        .replace(" ", "")
        .strip()
    )

    result["to_warehouse"] = (
        result["to_warehouse"]
        .replace(" ", "")
        .strip()
    )
    return result
class ParseTaskAgent(BaseAgent):

    def parse_task(self, task: str):

        chain = prompt | self.llm | JsonOutputParser()

        result = chain.invoke({
            "task": task
        })

        return normalize(result)

    def run(self, state):
        result = self.parse_task(
            state.get("task", "")
        )

        return result