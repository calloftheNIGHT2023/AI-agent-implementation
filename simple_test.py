import asyncio
import logging

from agents.config import get_settings
from agents.llm import build_llm_client
from agents.tools import Tools


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


async def main() -> None:
    tools = Tools(llm_client=build_llm_client(get_settings()))

    logger.info("Testing calculator")
    print(await tools.calculate("23 * 45"))

    logger.info("Testing search")
    print(await tools.search("多agent 工业化 最佳实践"))

    logger.info("Testing document generation")
    print(await tools.generate_document("多 Agent 工业化设计", "markdown"))


if __name__ == "__main__":
    asyncio.run(main())
