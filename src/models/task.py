"""
Task entity definition for the todo CLI application.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with an ID, title, description, and completion status.

    Attributes:
        id: Unique identifier (immutable)
        title: Non-empty string representing the task
        description: Optional string with additional details about the task
        completed: Boolean indicating whether the task is completed
    """
    id: str
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.id:
            raise ValueError("Task ID cannot be empty")
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")

    def __str__(self) -> str:
        """String representation of the task."""
        status = "[x]" if self.completed else "[ ]"
        result = f"{self.id}. {status} {self.title}"
        if self.description:
            result += f" - {self.description}"
        return result