from orchestrator import Orchestrator
from rich.console import Console
from rich.text import Text
from utils.logger import print_separator

console = Console()

def main():
    print_separator()
    
    title = Text("[ Multi-Agent Collaboration Framework ]")
    title.stylize("bold magenta")
    console.print(title)
    
    subtitle = Text("A prototype framework for orchestrating AI agents")
    subtitle.stylize("italic blue")
    console.print(subtitle)
    
    print_separator()
    
    demo_goal = "Create a data processing application that handles CSV files and generates reports"
    
    console.print(f"\n[bold green][Target Goal:][/bold green]")
    console.print(f"  {demo_goal}")
    
    orchestrator = Orchestrator()
    orchestrator.run(demo_goal)
    
    console.print("\n[bold green][Framework demonstration completed!]")
    print_separator()

if __name__ == "__main__":
    main()