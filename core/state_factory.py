def create_state(
    user_id,
    task
):
    return {

        "user_id": user_id,

        "task": task,

        "workflow_status": "RUNNING",

        "completed_steps": [],

        "failed_steps": [],

        "retry_count": 0,

        "thoughts": [],

        "observations": [],

        "decision_history": [],

        "replan_count": 0,

        "current_stage": 0,

        "execution_plan": [],

        "execution_results": {},

        "max_replan": 3,

        "memory_decision": {},

        "retrieved_memories": []
    }