from agents.knowledge_agent import KnowledgeAgent
from agents.memory_agent import MemoryAgent
from agents.parser_agent import ParseTaskAgent
from agents.inventory_agent import InventoryAgent
from agents.planner_agent import PlannerAgent
from agents.route_agent import RouteAgent
from agents.risk_agent import RiskAgent
from agents.cost_agent import CostAgent
from agents.decision_agent import DecisionAgent


AGENT_REGISTRY = {

    "memory": {
        "agent": MemoryAgent,
        "instance_name":"memory_agent",
        "capability": "memory_management",
        "description": "管理记忆"
    },
    "knowledge": {
        "agent": KnowledgeAgent,
        "instance_name":"knowledge_agent",
        "capability": "knowledge_query",
        "description": "检索知识库"
    },
    "planner":{
        "agent": PlannerAgent,
        "instance_name":"planner_agent",
        "capability": "plan_generate",
        "description": "Intent识别 + Memory驱动动态流程"
    },
    "parser": {
        "llm_role": "executor_llm",
        "agent": ParseTaskAgent,
        "instance_name": "parser_agent",
        "capability": "task_parsing",
        "description": "解析运输任务"
    },

    "inventory": {
        "llm_role": "executor_llm",
        "agent": InventoryAgent,
        "instance_name": "inventory_agent",
        "capability": "inventory_check",
        "description": "检查仓库库存"
    },

    "route": {
        "llm_role": "executor_llm",
        "agent": RouteAgent,
        "instance_name": "route_agent", # AgentContext中获取实例
        "capability": "route_planning",
        "description": "规划运输路线"
    },

    "risk": {
        "llm_role": "executor_llm",
        "agent": RiskAgent,
        "instance_name": "risk_agent",
        "capability": "risk_analysis",
        "description": "分析运输风险"
    },

    "cost": {
        "llm_role": "executor_llm",
        "agent": CostAgent,
        "instance_name": "cost_agent",
        "capability": "cost_calculation",
        "description": "计算运输成本"
    },

    "decision": {
        "llm_role": "executor_llm",
        "agent": DecisionAgent,
        "instance_name": "decision_agent",
        "capability": "final_decision",
        "description": "生成最终决策"
    }
}
# cost依赖route, risk参与route的设计,decision依赖其他的agent

AGENT_DEPENDENCIES = {
    "cost": ["route"],

    "route": ["risk"],

    "decision": [
        "inventory",
        "route",
        "cost",
        "risk"
    ]
}