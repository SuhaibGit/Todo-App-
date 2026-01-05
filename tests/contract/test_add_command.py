"""
Contract test for add command functionality.
"""
import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.cli.todo_cli import TodoCLI


class TestAddCommand:
    """Tests for the add command contract."""

    def test_add_command_creates_task_with_unique_id(self):
        """Test that add command creates a task with a unique ID."""
        cli = TodoCLI()

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["add", "Test task"])
            output = captured_output.getvalue().strip()

            # Check that output contains expected format
            assert "Task 'Test task' added with ID:" in output
            assert "1" in output  # First task should have ID 1
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_add_command_with_empty_title_fails(self):
        """Test that add command with empty title fails gracefully."""
        cli = TodoCLI()

        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            cli.run(["add", ""])
            error_output = captured_output.getvalue().strip()

            # Check that error message is displayed
            assert "Error: Task title cannot be empty" in error_output
        finally:
            sys.stderr = sys.__stderr__  # Restore stderr