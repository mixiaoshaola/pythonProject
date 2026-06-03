# 规划路线agent
from agents.base.base_agent import BaseAgent
from tools.route_tool import calculate_route_tool


class RouteAgent(BaseAgent):
    tools = [
        calculate_route_tool
    ]


    def run(self, state):
        start = state.get("from_warehouse", "")
        end = state.get("to_warehouse", "")

        memory_decision = state.get("memory_decision", {})
        # 如果 confidence > 0.8，则参考历史值。
        # if memory_decision.get("confidence", 0) > 0.8:

        tool_input = {"start": start, "end": end}
        tool_input.update({"memory":memory_decision})

        response = self.llm_with_tools.invoke(
            f"""
                        必须调用工具获得路线!

                        起始仓库:
                        {start}
                        目标仓库:
                        {end}

                        """
        )

        route_result = None

        if response.tool_calls:

            for tool_call in response.tool_calls:

                if tool_call["name"] == "calculate_route_tool":
                    # 不能让llm自己猜参数
                    route_result = calculate_route_tool.invoke(tool_input)

        return {
            "route_info": route_result.get("route"),
            "distance": route_result.get("distance"),
            "travel_time": route_result.get("time"),
            "route_risk": route_result.get("risk")
        }