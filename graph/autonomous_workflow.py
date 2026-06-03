import asyncio

from langgraph.graph import StateGraph, END
from agents.base.registry import AGENT_REGISTRY
from core.agent_context import AgentContext
from graph.warehouse_state import WarehouseState

agent_context = AgentContext()


async def planner_node(state):
    try:
        print("开始执行planner_agent")
        result = await agent_context.planner_agent.arun(state)
        print("===Planner result===", result)
        plan = result.get("execution_plan")
        if not plan:
            raise ValueError("Planner未生成计划")
        state["execution_plan"] = plan
        state["current_stage"] = 0
        state["workflow_status"] = "RUNNING"
        return state
    except Exception as e:
        state["workflow_status"] = "FAILED"
        state["error"] = str(e)
        return state

# 原地修改 state 并行，使用 asyncio 锁避免冲突

state_lock = asyncio.Lock()

async def executor_node(state):
    plan = state.get("execution_plan", [])
    stage = state.get("current_stage", 0)

    if not plan or stage >= len(plan):
        state["workflow_status"] = "FAILED"
        state["error"] = f"Invalid execution_plan or stage out of range: stage={stage}, plan={plan}"
        return state

    current_layer = plan[stage]

    if isinstance(current_layer, str):
        current_layer = [current_layer]

    tasks = []
    for agent_name in current_layer:
        instance_name = AGENT_REGISTRY[agent_name]["instance_name"]
        tasks.append(execute_agent(state, agent_name, instance_name))

    results = await asyncio.gather(*tasks, return_exceptions=True)

    for result in results:
        if isinstance(result, dict) and "_agent_error" in result:
            state["workflow_status"] = "FAILED"
            state["error"] = result["_agent_error"]
            return state
        else:
            # 将 agent 结果合并到 state
            async with state_lock:
                state["completed_steps"].append(result["agent_name"])
                state.update(result)

    state["current_stage"] += 1
    return state


async def execute_agent(
    state,
    agent_name,
    instance_name
):
    print(f"开始执行{instance_name}")
    try:

        agent = getattr(
            agent_context,
            instance_name
        )

        if hasattr(
            agent,
            "arun"
        ):

            result = await agent.arun(
                state
            )

        else:

            loop = (
                asyncio.get_running_loop()
            )

            result = await (
                loop.run_in_executor(
                    None,
                    agent.run,
                    state
                )
            )
        result.update({"agent_name": agent_name})
        return result

    except Exception as e:
        print(e)
        return {
            "_agent_error": {
                "agent": agent_name,
                "error": str(e)
            }
        }


async def parser_node(state):

    result = await execute_agent(
        state,
        "parser",
        "parser_agent"
    )

    if "_agent_error" in result:

        state["workflow_status"] = (
            "FAILED"
        )

        state["error"] = result[
            "_agent_error"
        ]

        return state

    state.update(result)

    state["completed_steps"].append(
        "parser"
    )

    return state

# 目前只做阶段监控
async def supervisor_node(state):
    if state.get(
            "workflow_status"
    ) == "FAILED":
        return state

    plan = state[
        "execution_plan"
    ]

    stage = state[
        "current_stage"
    ]

    if stage >= len(plan):
        state[
            "workflow_status"
        ] = "SUCCESS"

        return state

    return state


def route_after_supervisor(
        state
):
    if (
            state.get(
                "workflow_status"
            )
            == "SUCCESS"
    ):
        return END

    if (
            state.get(
                "workflow_status"
            )
            == "FAILED"
    ):
        return END

    return "executor"


workflow = StateGraph(
    WarehouseState
)

workflow.add_node(
    "parser",
    parser_node
)

workflow.add_node(
    "planner",
    planner_node
)

workflow.add_node(
    "executor",
    executor_node
)

workflow.add_node(
    "supervisor",
    supervisor_node
)

workflow.set_entry_point(
    "parser"
)

workflow.add_edge(
    "parser",
    "planner"
)

workflow.add_edge(
    "planner",
    "executor"
)

workflow.add_edge(
    "executor",
    "supervisor"
)

workflow.add_conditional_edges(
    "supervisor",
    route_after_supervisor
)

app = workflow.compile()
