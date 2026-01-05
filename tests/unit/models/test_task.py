"""
Unit tests for the Task model.
"""
import pytest
from src.models.task import Task


class TestTask:
    """Tests for the Task model."""

    def test_task_creation_with_valid_data(self):
        """Test creating a task with valid ID and title."""
        task = Task(id="1", title="Test task")
        assert task.id == "1"
        assert task.title == "Test task"

    def test_task_creation_fails_with_empty_id(self):
        """Test that creating a task with empty ID raises ValueError."""
        with pytest.raises(ValueError, match="Task ID cannot be empty"):
            Task(id="", title="Test task")

    def test_task_creation_fails_with_empty_title(self):
        """Test that creating a task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            Task(id="1", title="")

    def test_task_creation_fails_with_whitespace_only_title(self):
        """Test that creating a task with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            Task(id="1", title="   ")

    def test_task_string_representation(self):
        """Test the string representation of a task."""
        task = Task(id="1", title="Test task")
        assert str(task) == "1. [ ] Test task"