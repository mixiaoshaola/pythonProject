from agents.cost_agent import CostAgent
from agents.decision_agent import DecisionAgent
from agents.inventory_agent import InventoryAgent
from agents.knowledge_agent import KnowledgeAgent
from agents.memory_agent import MemoryAgent
from agents.parser_agent import ParseTaskAgent
from agents.planner_agent import PlannerAgent
from agents.risk_agent import RiskAgent
from agents.route_agent import RouteAgent
from core.llm_factory import LLMFactory
from tools.cost_tool import calculate_cost_tool
from tools.inventory_tool import check_inventory_tool
from tools.route_tool import calculate_route_tool


class AgentContext:

    def __init__(self):

        self.planner_llm = (
            LLMFactory.get_llm()
        )

        self.supervisor_llm = (
            LLMFactory.get_llm()
        )

        self.executor_llm = (
            LLMFactory.get_llm()
        )

        self.critic_llm = (
            LLMFactory.get_llm()
        )

        # Embedding 用于 Memory
        self.embedding_model = LLMFactory.get_embedding_model()

        # 直接缓存agent

        self.planner_agent = PlannerAgent(self.planner_llm)
        self.memory_agent = MemoryAgent(self.executor_llm)
        self.knowledge_agent = KnowledgeAgent(self.executor_llm)

        self.parser_agent = ParseTaskAgent(
            self.executor_llm
        )

        self.inventory_agent = InventoryAgent(
            self.executor_llm
        )

        self.route_agent = RouteAgent(
            self.executor_llm
        )
        self.risk_agent = RiskAgent(
            self.executor_llm
        )
        self.cost_agent = CostAgent(
            self.executor_llm
        )
        self.decision_agent = DecisionAgent(
            self.executor_llm
        )

        self.tools = {
            "inventory": [
                check_inventory_tool
            ],

            "route": [
                calculate_route_tool
            ],

            "cost": [
                calculate_cost_tool
            ]
        }