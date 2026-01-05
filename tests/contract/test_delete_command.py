"""
Contract tests for delete command functionality.
"""
import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.cli.todo_cli import TodoCLI


class TestDeleteCommand:
    """Tests for the delete command contract."""

    def test_delete_command_removes_task(self):
        """Test that delete command removes a task."""
        cli = TodoCLI()

        # Add a task first
        cli.run(["add", "Task to delete"])

        # Verify it exists
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output_before = captured_output.getvalue().strip()
            assert "Task to delete" in list_output_before
        finally:
            sys.stdout = sys.__stdout__

        # Capture stdout for delete
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["delete", "1"])
            output = captured_output.getvalue().strip()

            # Check that output contains expected format
            assert "Task 'Task to delete' deleted successfully" in output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

        # Verify the task was actually deleted
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output_after = captured_output.getvalue().strip()
            assert list_output_after == "No tasks found"
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_delete_command_fails_with_nonexistent_id(self):
        """Test that delete command with non-existent ID fails gracefully."""
        cli = TodoCLI()

        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            cli.run(["delete", "999"])
            error_output = captured_output.getvalue().strip()

            # Check that error message is displayed
            assert "Error: Task with ID '999' does not exist" in error_output
        finally:
            sys.stderr = sys.__stderr__  # Restore stderr

    def test_delete_command_with_multiple_tasks(self):
        """Test that delete command works with multiple tasks."""
        cli = TodoCLI()

        # Add multiple tasks
        cli.run(["add", "First task"])
        cli.run(["add", "Second task"])
        cli.run(["add", "Third task"])

        # Verify all tasks exist
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output_before = captured_output.getvalue().strip()
            assert "First task" in list_output_before
            assert "Second task" in list_output_before
            assert "Third task" in list_output_before
            lines = list_output_before.split('\n')
            assert len(lines) == 3
        finally:
            sys.stdout = sys.__stdout__

        # Delete the second task
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["delete", "2"])
            output = captured_output.getvalue().strip()
            assert "Task 'Second task' deleted successfully" in output
        finally:
            sys.stdout = sys.__stdout__

        # Verify only first and third tasks remain
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output_after = captured_output.getvalue().strip()
            assert "First task" in list_output_after
            assert "Second task" not in list_output_after
            assert "Third task" in list_output_after
            lines = list_output_after.split('\n')
            assert len(lines) == 2
        finally:
            sys.stdout = sys.__stdout__