import os
import logging
from datetime import datetime
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.syntax import Syntax

console = Console()

class AgentLogger:
    def __init__(self, agent_name):
        self.agent_name = agent_name
        self.log_file = os.path.join(os.path.dirname(__file__), '..', 'logs', f'{agent_name.lower()}_{datetime.now().strftime("%Y%m%d")}.log')
        self._setup_file_logger()
        
    def _setup_file_logger(self):
        self.file_logger = logging.getLogger(f'{self.agent_name}_logger')
        self.file_logger.setLevel(logging.DEBUG)
        
        if not self.file_logger.handlers:
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            file_handler = logging.FileHandler(self.log_file, encoding='utf-8')
            file_handler.setFormatter(formatter)
            self.file_logger.addHandler(file_handler)
    
    def info(self, message, color="blue"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        text = Text(f"[{timestamp}] [{self.agent_name}] {message}")
        text.stylize(f"bold {color}")
        console.print(text)
        self.file_logger.info(message)
    
    def success(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        text = Text(f"[{timestamp}] [{self.agent_name}] [OK] {message}")
        text.stylize("bold green")
        console.print(text)
        self.file_logger.info(f"SUCCESS: {message}")
    
    def warning(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        text = Text(f"[{timestamp}] [{self.agent_name}] [WARN] {message}")
        text.stylize("bold yellow")
        console.print(text)
        self.file_logger.warning(message)
    
    def error(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        text = Text(f"[{timestamp}] [{self.agent_name}] [ERR] {message}")
        text.stylize("bold red")
        console.print(text)
        self.file_logger.error(message)
    
    def debug(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        text = Text(f"[{timestamp}] [{self.agent_name}] [THINK] {message}")
        text.stylize("bold cyan")
        console.print(text)
        self.file_logger.debug(message)
    
    def code(self, code, language="python"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        console.print(f"[bold cyan][{timestamp}] [{self.agent_name}] [CODE] Generated Code:[/bold cyan]")
        syntax = Syntax(code, language, theme="monokai", line_numbers=True)
        console.print(syntax)
        self.file_logger.info(f"Generated code:\n{code}")
    
    def panel(self, title, content, border_color="blue"):
        panel = Panel(content, title=title, border_style=border_color)
        console.print(panel)
        self.file_logger.info(f"Panel: {title}\n{content}")


def print_separator():
    console.print("─" * 80, style="dim")


def print_task(task):
    console.print(f"\n[bold magenta]📋 Task: {task.name}[/bold magenta]")
    console.print(f"[italic]Description: {task.description}[/italic]")
    console.print(f"[italic]Status: {task.status}[/italic]")
    console.print(f"[italic]Assigned to: {task.agent}[/italic]")
    if task.result:
        console.print(f"[italic]Result: {task.result[:100]}...[/italic]")