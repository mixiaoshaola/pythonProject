from langchain.tools import tool


@tool
def calculate_route_tool(start: str, end: str, memory):
    """
    总结运输路线
    :param start: 起始仓库
    :param end: 目标仓库
    :return: 路线结果
    """

    return {
        "route": f"{start}->{end}",
        "distance": 12,
        "time": 30,
        "risk": "LOW"
    }