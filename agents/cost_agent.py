from agents.base.base_agent import BaseAgent
from tools.cost_tool import calculate_cost_tool


class CostAgent(BaseAgent):
    tools = [
        calculate_cost_tool
    ]

    def run(self, state):
        distance = state.get("distance", 0)
        amount = state.get("amount", 0)

        response = self.llm_with_tools.invoke(
            f"""
                必须调用工具计算运输成本。
    
                距离:
                {distance}
                
                数量:
                {amount}
    
                """
        )

        cost_result = None

        memory_decision = state.get("memory_decision", {})

        tool_input = {"distance": distance, "amount": amount}
        tool_input.update({"memory":memory_decision})

        if response.tool_calls:

            for tool_call in response.tool_calls:

                if tool_call["name"] == "calculate_cost_tool":
                    cost_result = calculate_cost_tool.invoke(
                        tool_input
                    )

        return {
            "cost_info": cost_result
        }
