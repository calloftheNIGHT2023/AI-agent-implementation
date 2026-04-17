# 基于自然语言模型的多 Agent 交互设计与实现

这是一个偏工程化的多 Agent 示例项目，目标不是只展示“能对话”，而是把一个自然语言任务如何经过任务分解、角色路由、工具执行、结果汇总和会话持久化这条链路明确落下来。

## 项目定位

项目当前提供一个可直接运行的最小工业化骨架：

- `FastAPI` 作为统一接入层，提供健康检查、会话查询、消息处理接口
- `ControlCenter` 作为编排核心，负责任务分解、依赖处理和 Agent 调度
- `TaskDecomposer` 将自然语言任务转成结构化子任务
- 多个专业 Agent 分别处理计算、调研、写作和综合总结
- `Tools` 层封装工具能力，隔离业务逻辑与 Agent 角色
- `ConversationRepository` 将会话历史持久化到 JSON，便于审计和追踪
- `LLM Gateway` 支持真实模型接入，也支持无密钥时的本地 Mock 降级

## 目录结构

```text
.
├─ agents/
│  ├─ agents.py
│  ├─ config.py
│  ├─ control_center.py
│  ├─ llm.py
│  ├─ memory.py
│  ├─ models.py
│  ├─ task_decomposer.py
│  └─ tools.py
├─ templates/
│  └─ index.html
├─ main.py
├─ requirements.txt
├─ test_agent.py
├─ simple_test.py
├─ interactive_test.py
└─ comprehensive_test.py
```

## 运行方式

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

`.env` 可选，示例：

```env
APP_NAME=Industrial Multi-Agent System
LOG_LEVEL=INFO
CONVERSATION_STORE=conversation_history.json
OPENAI_API_KEY=
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

说明：

- 不配置 `OPENAI_API_KEY` 时，系统会运行在 `mock` 模式
- 配置真实密钥后，会通过 OpenAI 兼容接口调用模型

### 3. 启动服务

```bash
python main.py
```

启动后访问：

- 首页：`http://127.0.0.1:8000/`
- 健康检查：`http://127.0.0.1:8000/health`

## 示例脚本

- `python simple_test.py`：验证工具层
- `python test_agent.py`：验证控制中心的端到端处理
- `python comprehensive_test.py`：打印子任务、Agent 结果和最终输出
- `python interactive_test.py`：命令行交互体验

## 工业化改进点

相较于单文件原型，这个版本重点做了几件事：

1. 把“多 Agent”从口号变成结构化协议
2. 把外部模型调用抽象成可替换网关，而不是散落在业务代码里
3. 把会话历史纳入持久化，保留最基本的可追踪性
4. 把 API、Agent、工具、模型、存储分层，降低后续扩展成本
5. 提供无真实模型时的降级路径，保证项目开箱可运行

## 后续可扩展方向

- 接入真实检索模块和向量数据库
- 为每个 Agent 引入独立提示词模板与输出约束
- 增加任务状态机、重试机制和超时控制
- 接入结构化日志、指标监控与链路追踪
- 增加单元测试与集成测试，替代当前演示脚本
