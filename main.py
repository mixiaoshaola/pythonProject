# main.py
# === 金牌解决方案：在所有业务导入之前修复事件循环 ===
import asyncio
import selectors
import sys

from core.llm_factory import LLMFactory


# 终极修复：替换 Windows 上 asyncio 的默认事件循环策略
if sys.platform == 'win32':
    class SelectorEventLoopPolicy(asyncio.DefaultEventLoopPolicy):
        def new_event_loop(self):
            return asyncio.SelectorEventLoop(selectors.SelectSelector())

    # 这行代码会彻底替换默认策略，影响所有后续的 get_event_loop() 调用
    asyncio.set_event_loop_policy(SelectorEventLoopPolicy())

# ===================================================
# 现在，再进行所有的业务逻辑导入
# 此时，全局事件循环已经是 SelectorEventLoop 了
from core.state_factory import create_state
from graph.autonomous_workflow import app

request = {
    "user_id": 1001,
    "task": """
    说一下仓库消防安全规定
    """
}

async def main():
    result = await app.ainvoke(
        create_state(
            user_id=request["user_id"],
            task=request["task"]
        )
    )
    print("\n========================")
    print("最终结果")
    print("========================")
    print(result)
    return result

asyncio.run(main())