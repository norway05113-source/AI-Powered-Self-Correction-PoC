from enum import Enum
from dataclasses import dataclass, field
from typing import Optional, Any, List

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    NEEDS_REVISION = "needs_revision"

@dataclass
class Task:
    name: str
    description: str
    agent: str
    status: TaskStatus = field(default=TaskStatus.PENDING)
    result: Optional[Any] = None
    error: Optional[str] = None
    parent_task: Optional["Task"] = None
    children: List["Task"] = field(default_factory=list)

    def add_child(self, child_task: "Task"):
        child_task.parent_task = self
        self.children.append(child_task)

    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "agent": self.agent,
            "status": self.status.value,
            "result": str(self.result) if self.result else None,
            "error": self.error
        }

    def __repr__(self):
        return f"Task(name='{self.name}', agent='{self.agent}', status='{self.status.value}')"