"""
Business logic for todo operations.
"""
from typing import List, Optional
from src.models.task import Task
from src.lib.storage.in_memory_storage import InMemoryStorage


class TodoService:
    """
    Service class that handles business logic for todo operations.
    """
    def __init__(self, storage: InMemoryStorage):
        """
        Initialize the service with a storage instance.

        Args:
            storage: The storage implementation to use
        """
        self.storage = storage

    def add_task(self, title: str, description: str = None) -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            The created Task object with a unique ID

        Raises:
            ValueError: If the title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")

        task_id = self.storage.generate_next_id()
        task = Task(id=task_id, title=title.strip(), description=description)
        self.storage.add_task(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in creation order.

        Returns:
            List of all tasks in the order they were created
        """
        return self.storage.get_all_tasks()

    def get_task_by_id(self, task_id: str) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self.storage.get_task_by_id(task_id)

    def update_task(self, task_id: str, title: str = None, description: str = None) -> Task:
        """
        Update a task with new title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)

        Returns:
            The updated Task object

        Raises:
            ValueError: If the task with the given ID doesn't exist
        """
        # Validate the new title if provided
        if title is not None and (not title or not title.strip()):
            raise ValueError("Task title cannot be empty or whitespace-only")

        # Check if the task exists
        existing_task = self.storage.get_task_by_id(task_id)
        if existing_task is None:
            raise ValueError(f"Task with ID '{task_id}' does not exist")

        # Perform the update
        success = self.storage.update_task(task_id, title, description)
        if not success:
            raise ValueError(f"Task with ID '{task_id}' does not exist")

        # Return the updated task
        return self.storage.get_task_by_id(task_id)

    def delete_task(self, task_id: str) -> Task:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            The deleted Task object

        Raises:
            ValueError: If the task with the given ID doesn't exist
        """
        # Get the task before deletion to return it
        task = self.storage.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID '{task_id}' does not exist")

        # Perform the deletion
        success = self.storage.delete_task(task_id)
        if not success:
            raise ValueError(f"Task with ID '{task_id}' does not exist")

        return task

    def complete_task(self, task_id: str) -> Task:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark as complete

        Returns:
            The updated Task object

        Raises:
            ValueError: If the task with the given ID doesn't exist
        """
        # Check if the task exists
        existing_task = self.storage.get_task_by_id(task_id)
        if existing_task is None:
            raise ValueError(f"Task with ID '{task_id}' does not exist")

        # Update the completion status
        success = self.storage.toggle_task_completion(task_id, True)
        if not success:
            raise ValueError(f"Task with ID '{task_id}' does not exist")

        # Return the updated task
        return self.storage.get_task_by_id(task_id)

    def incomplete_task(self, task_id: str) -> Task:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark as incomplete

        Returns:
            The updated Task object

        Raises:
            ValueError: If the task with the given ID doesn't exist
        """
        # Check if the task exists
        existing_task = self.storage.get_task_by_id(task_id)
        if existing_task is None:
            raise ValueError(f"Task with ID '{task_id}' does not exist")

        # Update the completion status
        success = self.storage.toggle_task_completion(task_id, False)
        if not success:
            raise ValueError(f"Task with ID '{task_id}' does not exist")

        # Return the updated task
        return self.storage.get_task_by_id(task_id)

    def clear_all_tasks(self) -> None:
        """
        Clear all tasks from storage.
        """
        self.storage.clear_all_tasks()