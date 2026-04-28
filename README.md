# Multi-Agent 协作任务编排框架

一个基于 Python 的多智能体协作任务编排框架原型，支持 Chain-of-Thought 任务拆解和 Self-Correction 自修复机制。

## 项目简介

本项目实现了一个模拟人类开发团队协作模式的 AI 代理框架。通过 Researcher（研究分析）、Coder（代码实现）、Reviewer（代码审计）三个专业角色的协同工作，配合 Orchestrator 的智能编排，可以完成复杂任务的自动分解、执行和验证。

## 核心特性

### 1. Chain-of-Thought 任务拆解
Orchestrator 通过思维链（CoT）分析，将复杂目标逐步分解为可执行的子任务：
- 理解问题领域
- 拆解为逻辑组件
- 识别组件间依赖关系
- 按优先级排序任务

### 2. 多智能体协作
三个专业 Agent 各司其职：

| Agent | 职责 | 能力 |
|-------|------|------|
| **Researcher** | 搜索与分析 | 需求分析、最佳实践研究、关键组件识别 |
| **Coder** | 逻辑实现 | 代码生成、代码执行、错误修复 |
| **Reviewer** | 自动化审计 | 语法验证、质量分析、安全检查、最佳实践评估 |

### 3. Self-Correction 自修复机制
框架具备自动纠错能力：
- Reviewer 发现代码问题后自动触发修复流程
- 将错误 Traceback 回传给 Coder 进行针对性修复
- 支持最多 3 次自动修复尝试
- 模拟人类开发者修复 bug 的迭代过程

### 4. 视觉效果
- 使用 `rich` 库实现彩色终端输出
- 实时显示 Agent 之间的"思考"和"对话"过程
- 语法高亮显示生成的代码
- 任务执行摘要面板

### 5. 日志系统
- 每个 Agent 的活动独立记录
- 按日期自动归档
- 支持调试级别的详细日志

## 安装步骤

### 环境要求
- Python 3.8+
- pip 包管理器

### 安装依赖

```bash
pip install -r requirements.txt
```

## 运行示例

### 快速开始

```bash
python main.py
```

### 自定义任务

修改 [main.py](main.py) 中的 `demo_goal` 变量：

```python
demo_goal = "创建一个人工智能聊天机器人应用"
orchestrator = Orchestrator()
orchestrator.run(demo_goal)
```

### 运行效果

```
[ Multi-Agent Collaboration Framework ]
[Target Goal:]
  创建一个人工智能聊天机器人应用

[19:28:48] [Orchestrator] [Chain-of-Thought Analysis:]
[19:28:48] [Orchestrator] Step 1: Understanding the problem domain
[19:28:48] [Orchestrator] Step 2: Breaking down into logical components
...

--- Task 1/3 ---
[19:28:48] [Orchestrator] [Executing task:] Research and Analysis
[19:28:48] [Researcher] [OK] Research analysis completed

--- Task 2/3 ---
[19:28:48] [Orchestrator] [Executing task:] Implementation
[19:28:48] [Coder] [CODE] Generated Code:
   1 def main():
   2     ...

--- Task 3/3 ---
[19:28:48] [Orchestrator] [Executing task:] Code Review
[19:28:48] [Reviewer] [OK] No issues found - code passed all checks

+------------------------------ [Task Summary] -------------------------------+
| - Research and Analysis: COMPLETED                                          |
| - Implementation: COMPLETED                                                 |
| - Code Review: COMPLETED                                                    |
+-----------------------------------------------------------------------------+
```

## 项目结构

```
.
├── agents/                  # Agent 实现模块
│   ├── __init__.py
│   ├── researcher.py       # Researcher Agent
│   ├── coder.py            # Coder Agent
│   └── reviewer.py         # Reviewer Agent
├── utils/                   # 工具模块
│   ├── __init__.py
│   ├── logger.py           # 日志输出工具
│   └── task.py             # 任务数据结构
├── logs/                    # 日志文件目录
├── tests/                   # 测试目录
├── orchestrator.py          # 核心编排器
├── main.py                  # 程序入口
└── requirements.txt         # 依赖列表
```

## API 基础用法

### 基本调用

```python
from orchestrator import Orchestrator

# 创建编排器实例
orchestrator = Orchestrator()

# 执行任务
orchestrator.run("你的任务描述")
```

### 访问任务结果

```python
orchestrator.run("数据分析任务")

# 查看所有任务状态
for task in orchestrator.tasks:
    print(f"{task.name}: {task.status.value}")
    print(f"结果: {task.result}")
```

## 扩展开发

### 添加新的 Agent

1. 在 `agents/` 目录下创建新的 Agent 类
2. 继承基础接口并实现 `execute()` 方法
3. 在 `Orchestrator` 中注册新 Agent

### 自定义任务流程

修改 `orchestrator.py` 中的 `chain_of_thought_decomposition()` 方法来自定义任务拆解逻辑。

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
