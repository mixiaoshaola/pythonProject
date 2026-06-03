from agents.base.base_agent import BaseAgent


class RiskAgent(BaseAgent):

    def run(self, state):

        amount = state.get("amount", 0)
        route_info = state.get("route_info", "")

        risk_level = "LOW"

        if amount > 1000:
            risk_level = "HIGH"

        if "危险" in route_info:
            risk_level = "HIGH"

        return {"risk_info":risk_level}