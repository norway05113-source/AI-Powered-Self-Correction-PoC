from utils.logger import AgentLogger, print_separator
from utils.task import Task, TaskStatus
from agents.researcher import Researcher
from agents.coder import Coder
from agents.reviewer import Reviewer
from rich.panel import Panel
from rich.console import Console

console = Console()

class Orchestrator:
    def __init__(self):
        self.logger = AgentLogger("Orchestrator")
        self.researcher = Researcher()
        self.coder = Coder()
        self.reviewer = Reviewer()
        self.tasks = []
        self.max_correction_attempts = 3

    def chain_of_thought_decomposition(self, goal):
        self.logger.debug(f"Starting Chain-of-Thought decomposition for goal: {goal}")
        print_separator()

        self.logger.info("[Chain-of-Thought Analysis:]")
        self.logger.info(f"Goal: {goal}")
        self.logger.info("Step 1: Understanding the problem domain")
        self.logger.info("Step 2: Breaking down into logical components")
        self.logger.info("Step 3: Identifying dependencies between components")
        self.logger.info("Step 4: Prioritizing tasks by complexity and dependencies")
        self.logger.info("Step 5: Creating actionable subtasks")

        subtasks = [
            Task(
                name="Research and Analysis",
                description=f"Research requirements for: {goal}",
                agent="Researcher"
            ),
            Task(
                name="Implementation",
                description=f"Write code to implement: {goal}",
                agent="Coder"
            ),
            Task(
                name="Code Review",
                description="Review and audit the generated code",
                agent="Reviewer"
            )
        ]

        self.tasks = subtasks

        self.logger.success(f"Decomposed goal into {len(subtasks)} subtasks")
        print_separator()

        return subtasks

    def execute_task(self, task):
        self.logger.info(f"[Executing task:] {task.name}")
        task.status = TaskStatus.IN_PROGRESS

        try:
            if task.agent == "Researcher":
                result = self.researcher.analyze_requirements(task.description)
                task.result = result

            elif task.agent == "Coder":
                previous_error = task.parent_task.error if task.parent_task else None
                result = self.coder.write_code(task.result if task.result else {}, previous_error)
                task.result = result

                execution_result = self.coder.execute_code(result)
                task.result = {"code": result, "execution": execution_result}

                if execution_result["status"] == "error":
                    task.error = execution_result["error"]
                    task.status = TaskStatus.FAILED

            elif task.agent == "Reviewer":
                code = task.result["code"] if isinstance(task.result, dict) else task.result
                audit_result = self.reviewer.audit_code(code)
                task.result = audit_result

                if not audit_result["passed"]:
                    task.error = str(audit_result["issues"])
                    task.status = TaskStatus.NEEDS_REVISION
                else:
                    task.status = TaskStatus.COMPLETED

            if task.status not in [TaskStatus.FAILED, TaskStatus.NEEDS_REVISION]:
                task.status = TaskStatus.COMPLETED

            return task

        except Exception as e:
            task.error = str(e)
            task.status = TaskStatus.FAILED
            self.logger.error(f"Task failed: {e}")
            return task

    def self_correction_loop(self, coder_task, reviewer_task):
        """
        自修复循环：当 Reviewer 发现代码错误时，自动将错误信息回传给 Coder 进行修复

        这是框架的核心自愈机制，模拟了人类开发者修复 bug 的迭代过程：
        1. Reviewer 发现代码问题并报告
        2. 将错误信息传递给 Coder
        3. Coder 分析错误并生成修复后的代码
        4. 重新执行并审计代码
        5. 如果问题仍然存在，重复上述过程直到成功或达到最大重试次数

        参数:
            coder_task: Coder 角色的任务对象，包含生成的代码和可能存在的错误
            reviewer_task: Reviewer 角色的任务对象，包含审计结果和发现的问题

        返回:
            bool: 修复成功返回 True，修复失败返回 False
        """
        attempts = 0

        # 使用最大重试次数限制，防止无限循环
        while attempts < self.max_correction_attempts:
            attempts += 1
            self.logger.warning(f"[Self-correction attempt {attempts}/{self.max_correction_attempts}]")

            # 从 Reviewer 或 Coder 的错误信息中获取错误详情
            # 优先使用 Reviewer 发现的问题，因为这是代码审计的结果
            error_info = reviewer_task.error if reviewer_task.error else coder_task.error
            self.logger.info(f"Error to fix: {error_info[:200]}...")

            # 更新 Coder 任务状态为进行中
            coder_task.status = TaskStatus.IN_PROGRESS

            # 调用 Coder 的 write_code 方法，将错误信息作为 previous_error 参数传入
            # Coder 会根据错误类型（如 SyntaxError、NameError、TypeError 等）
            # 生成针对性的修复代码
            coder_task.result = self.coder.write_code({}, error_info)

            # 执行修复后的代码，验证代码是否能正常运行
            # 这里捕获的是运行时错误，如导入失败、函数调用错误等
            execution_result = self.coder.execute_code(coder_task.result)

            # 将代码和执行结果打包存储在任务结果中，供后续审计使用
            coder_task.result = {"code": coder_task.result, "execution": execution_result}

            # 检查代码执行是否出错
            if execution_result["status"] == "error":
                # 如果执行失败，将错误信息记录到 coder_task 中
                # 这里会继续循环，尝试下一次修复
                coder_task.error = execution_result["error"]
                coder_task.status = TaskStatus.FAILED
            else:
                # 代码执行成功后，调用 Reviewer 再次审计修复后的代码
                # 审计内容包括：语法检查、代码质量、安全漏洞、最佳实践遵循情况
                reviewer_task.status = TaskStatus.IN_PROGRESS
                audit_result = self.reviewer.audit_code(coder_task.result["code"])
                reviewer_task.result = audit_result

                # 如果审计通过，说明修复成功
                # 更新两个任务的状态为已完成，并记录成功日志
                if audit_result["passed"]:
                    reviewer_task.status = TaskStatus.COMPLETED
                    coder_task.status = TaskStatus.COMPLETED
                    self.logger.success(f"Self-correction successful after {attempts} attempts")
                    return True

        # 如果达到最大修复次数仍未成功，说明问题可能比较复杂
        # 需要人工介入或者重新设计解决方案
        self.logger.error(f"Self-correction failed after {attempts} attempts")
        return False

    def run(self, goal):
        self.logger.info(f"[Starting orchestration for goal:] {goal}")
        print_separator()

        subtasks = self.chain_of_thought_decomposition(goal)

        for i, task in enumerate(subtasks):
            self.logger.info(f"\n--- Task {i+1}/{len(subtasks)} ---")

            if i > 0 and subtasks[i-1].status not in [TaskStatus.COMPLETED]:
                self.logger.warning(f"Skipping task '{task.name}' because previous task failed")
                task.status = TaskStatus.FAILED
                task.error = "Previous task failed"
                continue

            if task.agent == "Coder" and subtasks[i-1].status == TaskStatus.COMPLETED:
                task.result = subtasks[i-1].result

            if task.agent == "Reviewer" and subtasks[i-1].status == TaskStatus.COMPLETED:
                task.result = subtasks[i-1].result

            executed_task = self.execute_task(task)

            if executed_task.status == TaskStatus.COMPLETED:
                self.logger.success(f"Task '{executed_task.name}' completed successfully")
            elif executed_task.status == TaskStatus.FAILED:
                self.logger.error(f"Task '{executed_task.name}' failed: {executed_task.error}")
            elif executed_task.status == TaskStatus.NEEDS_REVISION:
                self.logger.warning(f"Task '{executed_task.name}' needs revision")

                if i > 0 and subtasks[i-1].agent == "Coder":
                    self.logger.info("[Initiating self-correction loop...]")
                    success = self.self_correction_loop(subtasks[i-1], executed_task)

                    if not success:
                        self.logger.error("Self-correction loop failed. Aborting...")
                        break

        self._generate_summary()
        print_separator()

    def _generate_summary(self):
        console.print("\n")
        summary_panel = Panel(
            "\n".join([f"- {t.name}: {t.status.value.upper()}" for t in self.tasks]),
            title="[Task Summary]",
            border_style="green"
        )
        console.print(summary_panel)

        completed_count = sum(1 for t in self.tasks if t.status == TaskStatus.COMPLETED)
        self.logger.info(f"Total tasks: {len(self.tasks)}, Completed: {completed_count}")