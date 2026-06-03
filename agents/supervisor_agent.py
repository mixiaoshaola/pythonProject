# 动态调度多agent
# 仓储任务解析，理解用户任务

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import json

from pydantic import BaseModel

from agents.base.base_agent import BaseAgent
from agents.base.registry import AGENT_REGISTRY


prompt = ChatPromptTemplate.from_template("""
你是 Autonomous Warehouse Supervisor。

你是整个系统的大脑。

你的职责：

1. 分析当前状态
2. 推理当前缺少什么信息
3. 决定下一步行动
4. 如果失败，尝试重新规划
5. 避免重复调用Agent
6. 保持任务推进直到完成

你必须使用 ReAct 思维方式：

Thought:
分析当前情况

Action:
决定调用哪个Agent

Observation:
根据Agent结果继续推理

--------------------------------

当前状态:
{state}

可用Agent:
{agents}

请返回JSON:

{{
    "thought": "",
    "next_agent": "",
    "reason": "",
    "current_goal": "",
    "need_replan": false
}}
""")

class SupervisorDecision(BaseModel):
    thought: str

    next_agent: str

    reason: str

    current_goal: str

    need_replan: bool

class SupervisorAgent(BaseAgent):
    def __init__(self, llm):
        super().__init__(llm)
        self.structured_llm = (
            self.llm_with_tools.with_structured_output(
                SupervisorDecision
            )
        )

    def decide_next(self, state):
        agents = []

        for name, info in AGENT_REGISTRY.items():
            agents.append({
                "name": name,
                "capability": info["capability"],
                "description": info["description"]
            })


        chain = prompt | self.structured_llm

        result = chain.invoke({
            "state": json.dumps(state, ensure_ascii=False),
            "agents": json.dumps(agents, ensure_ascii=False)
        })

        state["thoughts"].append(
            result.thought
        )

        state["decision_history"].append({
            "thought": result.thought,
            "action": result.next_agent,
            "goal": result.current_goal
        })

        return result.model_dump()