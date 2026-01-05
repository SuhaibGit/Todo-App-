"""
Contract tests for complete and incomplete command functionality.
"""
import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.cli.todo_cli import TodoCLI


class TestCompleteCommand:
    """Tests for the complete and incomplete command contracts."""

    def test_complete_command_marks_task_as_complete(self):
        """Test that complete command marks a task as complete."""
        cli = TodoCLI()

        # Add a task first
        cli.run(["add", "Incomplete task"])

        # Verify it starts as incomplete
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output_before = captured_output.getvalue().strip()
            assert "[ ] Incomplete task" in list_output_before  # Incomplete marker
        finally:
            sys.stdout = sys.__stdout__

        # Capture stdout for complete
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["complete", "1"])
            output = captured_output.getvalue().strip()

            # Check that output contains expected format
            assert "Task 'Incomplete task' marked as complete" in output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

        # Verify the task was marked as complete
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output_after = captured_output.getvalue().strip()
            assert "[x] Incomplete task" in list_output_after  # Complete marker
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_complete_command_fails_with_nonexistent_id(self):
        """Test that complete command with non-existent ID fails gracefully."""
        cli = TodoCLI()

        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            cli.run(["complete", "999"])
            error_output = captured_output.getvalue().strip()

            # Check that error message is displayed
            assert "Error: Task with ID '999' does not exist" in error_output
        finally:
            sys.stderr = sys.__stderr__  # Restore stderr

    def test_incomplete_command_marks_task_as_incomplete(self):
        """Test that incomplete command marks a task as incomplete."""
        cli = TodoCLI()

        # Add and complete a task
        cli.run(["add", "Complete task"])
        cli.run(["complete", "1"])

        # Verify it's complete
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output_before = captured_output.getvalue().strip()
            assert "[x] Complete task" in list_output_before  # Complete marker
        finally:
            sys.stdout = sys.__stdout__

        # Capture stdout for incomplete
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["incomplete", "1"])
            output = captured_output.getvalue().strip()

            # Check that output contains expected format
            assert "Task 'Complete task' marked as incomplete" in output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

        # Verify the task was marked as incomplete
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output_after = captured_output.getvalue().strip()
            assert "[ ] Complete task" in list_output_after  # Incomplete marker
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_incomplete_command_fails_with_nonexistent_id(self):
        """Test that incomplete command with non-existent ID fails gracefully."""
        cli = TodoCLI()

        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            cli.run(["incomplete", "999"])
            error_output = captured_output.getvalue().strip()

            # Check that error message is displayed
            assert "Error: Task with ID '999' does not exist" in error_output
        finally:
            sys.stderr = sys.__stderr__  # Restore stderr

    def test_complete_and_incomplete_commands_with_multiple_tasks(self):
        """Test that complete and incomplete commands work with multiple tasks."""
        cli = TodoCLI()

        # Add multiple tasks
        cli.run(["add", "Task 1"])
        cli.run(["add", "Task 2"])
        cli.run(["add", "Task 3"])

        # Complete the second task
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["complete", "2"])
            output = captured_output.getvalue().strip()
            assert "Task 'Task 2' marked as complete" in output
        finally:
            sys.stdout = sys.__stdout__

        # Verify the state: Task 1 and 3 incomplete, Task 2 complete
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output = captured_output.getvalue().strip()
            lines = list_output.split('\n')
            assert len(lines) == 3
            assert "[ ] Task 1" in list_output
            assert "[x] Task 2" in list_output
            assert "[ ] Task 3" in list_output
        finally:
            sys.stdout = sys.__stdout__

        # Mark Task 2 as incomplete again
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["incomplete", "2"])
            output = captured_output.getvalue().strip()
            assert "Task 'Task 2' marked as incomplete" in output
        finally:
            sys.stdout = sys.__stdout__

        # Verify all tasks are now incomplete
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output = captured_output.getvalue().strip()
            lines = list_output.split('\n')
            assert len(lines) == 3
            assert "[ ] Task 1" in list_output
            assert "[ ] Task 2" in list_output  # Now incomplete
            assert "[ ] Task 3" in list_output
        finally:
            sys.stdout = sys.__stdout__