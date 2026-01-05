"""
Contract test for list command functionality.
"""
import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.cli.todo_cli import TodoCLI


class TestListCommand:
    """Tests for the list command contract."""

    def test_list_command_shows_all_tasks_in_creation_order(self):
        """Test that list command shows all tasks in creation order."""
        cli = TodoCLI()

        # Add some tasks first
        cli.run(["add", "First task"])
        cli.run(["add", "Second task"])

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["list"])
            output = captured_output.getvalue().strip()

            # Check that both tasks are listed in order
            lines = output.split('\n')
            assert len(lines) == 2
            assert "1. [ ] First task" in output
            assert "2. [ ] Second task" in output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_list_command_shows_no_tasks_message_when_empty(self):
        """Test that list command shows 'No tasks found' when empty."""
        cli = TodoCLI()

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["list"])
            output = captured_output.getvalue().strip()

            # Check that no tasks message is displayed
            assert output == "No tasks found"
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout