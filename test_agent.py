import asyncio
import logging

from agents.control_center import ControlCenter


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


async def test_agent() -> None:
    control_center = ControlCenter()
    control_center.initialize()

    cases = [
        "计算 23 * 45 的结果。",
        "请搜索多 Agent 系统工业化落地的最佳实践。",
        "请生成一份关于基于自然语言模型的多 Agent 系统设计说明。",
        "先计算 100 * 12 ，再补充工业化改造建议，并形成一份简短报告。",
    ]

    for index, case in enumerate(cases, start=1):
        logger.info("Running case %s", index)
        response = await control_center.process_message(case, session_id="test-agent")
        print(f"\nCase {index}")
        print(f"Question: {case}")
        print(f"Mode: {response.mode}")
        print("Answer:")
        print(response.answer)


if __name__ == "__main__":
    asyncio.run(test_agent())
