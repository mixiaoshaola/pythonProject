from langchain_core.tools import tool


@tool
def calculate_cost_tool(distance: int, amount: int, memory):
    """
    计算运输成本
    :param distance: 距离
    :param amount: 运输的数量
    :return: 运输成本
    """
    total = distance * amount * 0.5

    return total