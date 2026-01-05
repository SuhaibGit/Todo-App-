"""
Unit tests for the TodoService.
"""
import pytest
from src.models.task import Task
from src.services.todo_service import TodoService
from src.lib.storage.in_memory_storage import InMemoryStorage


class TestTodoService:
    """Tests for the TodoService."""

    def setup_method(self):
        """Set up a fresh service instance for each test."""
        self.storage = InMemoryStorage()
        self.service = TodoService(self.storage)

    def test_add_task_with_valid_title(self):
        """Test adding a task with a valid title."""
        task = self.service.add_task("Test task")

        assert task.id == "1"
        assert task.title == "Test task"

        # Verify the task was stored
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == "1"
        assert tasks[0].title == "Test task"

    def test_add_task_generates_unique_sequential_ids(self):
        """Test that multiple tasks get unique sequential IDs."""
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")

        assert task1.id == "1"
        assert task2.id == "2"

        tasks = self.service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == "1"
        assert tasks[1].id == "2"

    def test_add_task_fails_with_empty_title(self):
        """Test that adding a task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            self.service.add_task("")

    def test_add_task_fails_with_whitespace_only_title(self):
        """Test that adding a task with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            self.service.add_task("   ")

    def test_add_task_strips_whitespace_from_title(self):
        """Test that adding a task strips leading/trailing whitespace from title."""
        task = self.service.add_task("  Test task with spaces  ")

        assert task.title == "Test task with spaces"

    def test_get_all_tasks_returns_empty_list_when_no_tasks(self):
        """Test that get_all_tasks returns an empty list when no tasks exist."""
        tasks = self.service.get_all_tasks()

        assert tasks == []

    def test_get_all_tasks_returns_all_tasks_in_creation_order(self):
        """Test that get_all_tasks returns all tasks in creation order."""
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")
        task3 = self.service.add_task("Third task")

        tasks = self.service.get_all_tasks()

        assert len(tasks) == 3
        assert tasks[0].id == "1"
        assert tasks[0].title == "First task"
        assert tasks[1].id == "2"
        assert tasks[1].title == "Second task"
        assert tasks[2].id == "3"
        assert tasks[2].title == "Third task"