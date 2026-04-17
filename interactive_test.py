import asyncio

from agents.control_center import ControlCenter


async def interactive_test() -> None:
    control_center = ControlCenter()
    control_center.initialize()

    print("多 Agent 交互式测试")
    print("输入 exit 或 quit 退出")

    while True:
        user_input = input("\n请输入任务: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        if not user_input:
            continue

        response = await control_center.process_message(user_input, session_id="interactive")
        print("\n系统回答:")
        print(response.answer)


if __name__ == "__main__":
    asyncio.run(interactive_test())
