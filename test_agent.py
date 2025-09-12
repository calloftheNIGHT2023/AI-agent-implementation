import asyncio
import logging
from agents.control_center import ControlCenter

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def test_agent():
    """测试代理功能"""
    try:
        # 创建控制中心实例
        control_center = ControlCenter()
        
        # 测试计算功能
        logger.info("测试计算功能...")
        result = await control_center.process_message("计算 23 * 45 的结果")
        print("\n计算结果:")
        print(result)
        
        # 测试文档生成功能
        logger.info("\n测试文档生成功能...")
        result = await control_center.process_message("生成一个关于Python编程的教程文档")
        print("\n生成的文档:")
        print(result)
        
        # 测试搜索功能（模拟）
        logger.info("\n测试搜索功能...")
        result = await control_center.process_message("搜索Python编程的最佳实践")
        print("\n搜索结果:")
        print(result)
        
        # 测试复杂任务
        logger.info("\n测试复杂任务...")
        result = await control_center.process_message("计算 100 的阶乘，然后生成一个关于阶乘的数学文档")
        print("\n复杂任务结果:")
        print(result)
        
    except Exception as e:
        logger.error(f"测试过程中出错: {str(e)}")

if __name__ == "__main__":
    # 运行测试
    asyncio.run(test_agent()) 