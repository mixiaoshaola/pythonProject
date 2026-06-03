# 库存工具

from langchain.tools import tool

warehouse_inventory = {
    "仓库A": {
        "电视机": 500,
        "冰箱": 200
    }
}

@tool
def check_inventory_tool(warehouse: str, product: str):

    """
    查询仓库库存
    """

    amount = warehouse_inventory.get(
        warehouse,
        {}
    ).get(product, 0)

    return f"{warehouse} 当前 {product} 库存: {amount}"