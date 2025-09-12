import asyncio
import logging
from agents.tools import Tools

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def test_calculate():
    """测试计算功能"""
    try:
        # 创建工具集实例
        tools = Tools()
        
        # 测试计算功能
        logger.info("测试计算功能...")
        result = await tools.calculate("23 * 45")
        print("\n计算结果:")
        print(result)
        
        return "计算功能测试完成"
    except Exception as e:
        logger.error(f"测试过程中出错: {str(e)}")
        return f"测试失败: {str(e)}"

async def test_generate_document():
    """测试文档生成功能"""
    try:
        # 创建工具集实例
        tools = Tools()
        
        # 测试文档生成功能
        logger.info("测试文档生成功能...")
        result = await tools.generate_document("Python编程基础", "markdown")
        print("\n生成的文档:")
        print(result)
        
        return "文档生成功能测试完成"
    except Exception as e:
        logger.error(f"测试过程中出错: {str(e)}")
        return f"测试失败: {str(e)}"

async def test_search():
    """测试搜索功能"""
    try:
        # 创建工具集实例
        tools = Tools()
        
        # 测试搜索功能
        logger.info("测试搜索功能...")
        result = await tools.search("Python编程最佳实践")
        print("\n搜索结果:")
        print(result)
        
        return "搜索功能测试完成"
    except Exception as e:
        logger.error(f"测试过程中出错: {str(e)}")
        return f"测试失败: {str(e)}"

async def main():
    """主函数"""
    print("=" * 50)
    print("简单功能测试")
    print("=" * 50)
    
    # 选择要测试的功能
    print("\n请选择要测试的功能:")
    print("1. 计算功能")
    print("2. 文档生成功能")
    print("3. 搜索功能")
    print("4. 全部测试")
    print("0. 退出")
    
    choice = input("\n请输入选项 (0-4): ")
    
    if choice == "0":
        print("测试结束，再见！")
        return
    
    if choice == "1" or choice == "4":
        result = await test_calculate()
        print(result)
    
    if choice == "2" or choice == "4":
        result = await test_generate_document()
        print(result)
    
    if choice == "3" or choice == "4":
        result = await test_search()
        print(result)
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)

if __name__ == "__main__":
    # 运行测试
    asyncio.run(main()) 