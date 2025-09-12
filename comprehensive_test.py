import asyncio
import logging
import json
from agents.control_center import ControlCenter
from agents.tools import Tools
from agents.task_decomposer import TaskDecomposer

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def test_tools():
    """测试工具集"""
    logger.info("测试工具集...")
    tools = Tools()
    
    # 测试搜索工具
    logger.info("测试搜索工具...")
    result = await tools.search("Python编程")
    print("\n搜索结果:")
    print(result)
    
    # 测试文档生成工具
    logger.info("\n测试文档生成工具...")
    result = await tools.generate_document("Python基础教程", "markdown")
    print("\n生成的文档:")
    print(result)
    
    # 测试计算工具
    logger.info("\n测试计算工具...")
    result = await tools.calculate("23 * 45")
    print("\n计算结果:")
    print(result)
    
    return "工具集测试完成"

async def test_task_decomposer():
    """测试任务分解器"""
    logger.info("测试任务分解器...")
    decomposer = TaskDecomposer()
    
    # 测试简单任务
    logger.info("测试简单任务...")
    subtasks = decomposer.decompose_task("计算 23 * 45 的结果")
    print("\n简单任务分解结果:")
    print(json.dumps(subtasks, ensure_ascii=False, indent=2))
    
    # 测试复杂任务
    logger.info("\n测试复杂任务...")
    subtasks = decomposer.decompose_task("计算 100 的阶乘，然后生成一个关于阶乘的数学文档")
    print("\n复杂任务分解结果:")
    print(json.dumps(subtasks, ensure_ascii=False, indent=2))
    
    # 测试结果合并
    logger.info("\n测试结果合并...")
    results = ["计算结果: 1035", "生成的文档内容..."]
    final_result = decomposer.concatenate_results(results)
    print("\n合并结果:")
    print(final_result)
    
    return "任务分解器测试完成"

async def test_control_center():
    """测试控制中心"""
    logger.info("测试控制中心...")
    control_center = ControlCenter()
    
    # 测试简单任务
    logger.info("测试简单任务...")
    result = await control_center.process_message("计算 23 * 45 的结果")
    print("\n简单任务结果:")
    print(result)
    
    # 测试复杂任务
    logger.info("\n测试复杂任务...")
    result = await control_center.process_message("计算 100 的阶乘，然后生成一个关于阶乘的数学文档")
    print("\n复杂任务结果:")
    print(result)
    
    return "控制中心测试完成"

async def run_all_tests():
    """运行所有测试"""
    try:
        print("=" * 50)
        print("开始全面测试")
        print("=" * 50)
        
        # 测试工具集
        print("\n" + "=" * 20 + " 测试工具集 " + "=" * 20)
        result = await test_tools()
        print(result)
        
        # 测试任务分解器
        print("\n" + "=" * 20 + " 测试任务分解器 " + "=" * 20)
        result = await test_task_decomposer()
        print(result)
        
        # 测试控制中心
        print("\n" + "=" * 20 + " 测试控制中心 " + "=" * 20)
        result = await test_control_center()
        print(result)
        
        print("\n" + "=" * 50)
        print("所有测试完成")
        print("=" * 50)
        
    except Exception as e:
        logger.error(f"测试过程中出错: {str(e)}")
        print(f"错误: {str(e)}")

if __name__ == "__main__":
    # 运行所有测试
    asyncio.run(run_all_tests()) 