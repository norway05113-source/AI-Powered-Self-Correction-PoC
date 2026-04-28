"""
Multi-Agent Collaboration Framework
A prototype framework for orchestrating AI agents with Chain-of-Thought reasoning
"""

__version__ = "1.0.0"
__author__ = "Multi-Agent Framework Team"

from .orchestrator import Orchestrator
from .agents.researcher import Researcher
from .agents.coder import Coder
from .agents.reviewer import Reviewer

__all__ = ["Orchestrator", "Researcher", "Coder", "Reviewer"]