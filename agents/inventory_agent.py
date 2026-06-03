# 检查库存agent
from agents.base.base_agent import BaseAgent
from tools.inventory_tool import check_inventory_tool


class InventoryAgent(BaseAgent):
    tools = [
        check_inventory_tool
    ]


    def run(self, state):

        warehouse = state.get("from_warehouse", "")

        product = state.get("product", "")

        response = self.llm_with_tools.invoke(
            f"""
                    必须调用工具检查库存。
    
                    仓库:
                    {warehouse}
    
                    商品:
                    {product}
                    """
        )


        inventory_result = None

        if response.tool_calls:

            for tool_call in response.tool_calls:

                if tool_call["name"] == "check_inventory_tool":
                    inventory_result = check_inventory_tool.invoke(
                        {"warehouse": warehouse, "product": product}
                    )

        return {
            "inventory_info": inventory_result
        }