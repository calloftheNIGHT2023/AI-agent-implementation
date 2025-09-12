import asyncio
import logging
import sys
from agents.control_center import ControlCenter

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def interactive_test():
    """交互式测试代理功能"""
    try:
        # 创建控制中心实例
        control_center = ControlCenter()
        
        print("智能助手交互式测试")
        print("输入 'exit' 或 'quit' 退出测试")
        print("输入 'help' 查看帮助信息")

        while True:
            # 获取用户输入
            user_input = input("\n请输入你的问题: ")
            
            # 检查是否退出
            if user_input.lower() in ['exit', 'quit']:
                print("测试结束，再见！")
                break
                
            # 检查是否请求帮助
            if user_input.lower() == 'help':
                print("\n可用命令:")
                print("- exit/quit: 退出测试")
                print("- help: 显示此帮助信息")
                print("\n示例问题:")
                print("- 计算 23 * 45 的结果")
                print("- 生成一个关于Python编程的教程文档")
                print("- 搜索Python编程的最佳实践")
                print("- 计算 100 的阶乘，然后生成一个关于阶乘的数学文档")
                continue
                
            # 处理用户输入
            try:
                print("\n处理中...")
                result = await control_center.process_message(user_input)
                print("\n回答:")
                print(result)
            except Exception as e:
                logger.error(f"处理消息时出错: {str(e)}")
                print(f"\n错误: {str(e)}")
                
    except Exception as e:
        logger.error(f"测试过程中出错: {str(e)}")
        print(f"错误: {str(e)}")

if __name__ == "__main__":
    # 运行交互式测试
    asyncio.run(interactive_test()) 