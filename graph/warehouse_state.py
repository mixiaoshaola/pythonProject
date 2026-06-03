from typing import TypedDict


class WarehouseState(TypedDict, total=False):
    task: str

    # 记忆相关
    user_id: int
    intent: str
    retrieved_memories: list #历史经验
    memory_saved: bool
    memory_decision: dict
    preferred_route: str #偏好的路线

    knowledge_context: list
    knowledge_answer: str

    from_warehouse: str
    to_warehouse: str
    product: str
    amount: int
    distance: int
    travel_time: int
    route_risk: str

    inventory_info: str
    route_info: str
    risk_info: str
    cost_info: str

    distance: int

    result: str

    next_agent: str

    workflow_status: str  # 工作流状态
    completed_steps: list  # 成功节点
    failed_steps: list  # 失败节点
    error: str

    retry_count: int

    replan_count: int

    current_goal: str

    thoughts: list

    observations: list

    actions: list

    tool_history: list

    decision_history: list

    execution_plan: list

    current_stage: int

    execution_results: dict

    max_replan: int