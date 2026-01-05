"""
Unit tests for the extended TodoService functionality.
"""
import pytest
from src.models.task import Task
from src.services.todo_service import TodoService
from src.lib.storage.in_memory_storage import InMemoryStorage


class TestTodoServiceExtended:
    """Tests for the extended TodoService functionality."""

    def setup_method(self):
        """Set up a fresh service instance for each test."""
        self.storage = InMemoryStorage()
        self.service = TodoService(self.storage)

    def test_update_task_with_new_title(self):
        """Test updating a task with a new title."""
        # Add a task first
        original_task = self.service.add_task("Original task")

        # Update the task
        updated_task = self.service.update_task(original_task.id, title="Updated task")

        # Verify the update
        assert updated_task.id == original_task.id
        assert updated_task.title == "Updated task"
        assert updated_task.description is None

    def test_update_task_with_new_description(self):
        """Test updating a task with a new description."""
        # Add a task first
        original_task = self.service.add_task("Original task")

        # Update the task
        updated_task = self.service.update_task(original_task.id, description="Updated description")

        # Verify the update
        assert updated_task.id == original_task.id
        assert updated_task.title == "Original task"
        assert updated_task.description == "Updated description"

    def test_update_task_with_both_title_and_description(self):
        """Test updating a task with both title and description."""
        # Add a task first
        original_task = self.service.add_task("Original task")

        # Update the task
        updated_task = self.service.update_task(
            original_task.id,
            title="Updated task",
            description="Updated description"
        )

        # Verify the update
        assert updated_task.id == original_task.id
        assert updated_task.title == "Updated task"
        assert updated_task.description == "Updated description"

    def test_update_task_fails_with_empty_title(self):
        """Test that updating a task with empty title raises ValueError."""
        # Add a task first
        original_task = self.service.add_task("Original task")

        # Try to update with empty title
        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            self.service.update_task(original_task.id, title="")

    def test_update_task_fails_with_whitespace_only_title(self):
        """Test that updating a task with whitespace-only title raises ValueError."""
        # Add a task first
        original_task = self.service.add_task("Original task")

        # Try to update with whitespace-only title
        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            self.service.update_task(original_task.id, title="   ")

    def test_update_task_fails_with_nonexistent_id(self):
        """Test that updating a task with non-existent ID raises ValueError."""
        with pytest.raises(ValueError, match="Task with ID '999' does not exist"):
            self.service.update_task("999", title="New title")

    def test_delete_task_removes_task_from_storage(self):
        """Test that deleting a task removes it from storage."""
        # Add a task first
        task = self.service.add_task("Task to delete")

        # Verify it exists
        tasks_before = self.service.get_all_tasks()
        assert len(tasks_before) == 1

        # Delete the task
        deleted_task = self.service.delete_task(task.id)

        # Verify it's deleted
        tasks_after = self.service.get_all_tasks()
        assert len(tasks_after) == 0

        # Verify the returned task is the same as the original
        assert deleted_task.id == task.id
        assert deleted_task.title == task.title

    def test_delete_task_fails_with_nonexistent_id(self):
        """Test that deleting a task with non-existent ID raises ValueError."""
        with pytest.raises(ValueError, match="Task with ID '999' does not exist"):
            self.service.delete_task("999")

    def test_complete_task_marks_task_as_complete(self):
        """Test that completing a task marks it as complete."""
        # Add a task first
        task = self.service.add_task("Incomplete task")

        # Verify it starts as incomplete
        assert not task.completed

        # Complete the task
        completed_task = self.service.complete_task(task.id)

        # Verify it's now complete
        assert completed_task.completed

    def test_complete_task_fails_with_nonexistent_id(self):
        """Test that completing a task with non-existent ID raises ValueError."""
        with pytest.raises(ValueError, match="Task with ID '999' does not exist"):
            self.service.complete_task("999")

    def test_incomplete_task_marks_task_as_incomplete(self):
        """Test that marking a task as incomplete works."""
        # Add and complete a task
        task = self.service.add_task("Complete task")
        completed_task = self.service.complete_task(task.id)
        assert completed_task.completed  # Verify it's complete

        # Mark as incomplete
        incomplete_task = self.service.incomplete_task(task.id)

        # Verify it's now incomplete
        assert not incomplete_task.completed

    def test_incomplete_task_fails_with_nonexistent_id(self):
        """Test that marking a task as incomplete with non-existent ID raises ValueError."""
        with pytest.raises(ValueError, match="Task with ID '999' does not exist"):
            self.service.incomplete_task("999")

    def test_get_task_by_id_returns_task_when_exists(self):
        """Test that get_task_by_id returns the correct task when it exists."""
        # Add a task first
        original_task = self.service.add_task("Test task")

        # Get the task by ID
        retrieved_task = self.service.get_task_by_id(original_task.id)

        # Verify it's the same task
        assert retrieved_task.id == original_task.id
        assert retrieved_task.title == original_task.title
        assert retrieved_task.description == original_task.description
        assert retrieved_task.completed == original_task.completed

    def test_get_task_by_id_returns_none_when_not_exists(self):
        """Test that get_task_by_id returns None when task doesn't exist."""
        result = self.service.get_task_by_id("999")
        assert result is None

    def test_add_task_with_description(self):
        """Test adding a task with a description."""
        task = self.service.add_task("Test task", description="Test description")

        assert task.title == "Test task"
        assert task.description == "Test description"
        assert not task.completed  # Should default to False

    def test_add_task_strips_whitespace_from_title(self):
        """Test that adding a task strips leading/trailing whitespace from title."""
        task = self.service.add_task("  Test task with spaces  ")

        assert task.title == "Test task with spaces"