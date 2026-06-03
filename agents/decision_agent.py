# 最终决策agent
from agents.base.base_agent import BaseAgent


class DecisionAgent(BaseAgent):

    def run(self, state):
        inventory_info = state.get("inventory_info"),
        if "库存: 0" in inventory_info:
            return "库存不足，禁止调度"

        memory_decision = state.get("memory_decision", {})
        reason = memory_decision.get("reason", "")
        result = f"""
    运输方案已生成

    路线:
    {state.get("route_info")}

    风险:
    {state.get("risk_info")}

    成本:
    {state.get("cost_info")}
    
    参考历史经验: {reason}
    """

        return {
            "result": result,
        }
