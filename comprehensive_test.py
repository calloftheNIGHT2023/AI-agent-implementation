import asyncio
import json

from agents.control_center import ControlCenter


async def main() -> None:
    control_center = ControlCenter()
    control_center.initialize()

    message = "请分析一个工业化的多 Agent 系统需要哪些模块，补充最佳实践，并输出一份技术方案。"
    response = await control_center.process_message(message, session_id="comprehensive")

    print("=== Final Answer ===")
    print(response.answer)

    print("\n=== Subtasks ===")
    print(json.dumps([task.model_dump() for task in response.subtasks], ensure_ascii=False, indent=2))

    print("\n=== Agent Results ===")
    print(json.dumps([result.model_dump() for result in response.agent_results], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
