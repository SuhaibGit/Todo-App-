"""
Contract tests for update command functionality.
"""
import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.cli.todo_cli import TodoCLI


class TestUpdateCommand:
    """Tests for the update command contract."""

    def test_update_command_updates_task_title(self):
        """Test that update command updates a task's title."""
        cli = TodoCLI()

        # Add a task first
        cli.run(["add", "Original task"])

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["update", "1", "--title", "Updated task"])
            output = captured_output.getvalue().strip()

            # Check that output contains expected format
            assert "Task '1' updated successfully" in output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

        # Verify the task was actually updated
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output = captured_output.getvalue().strip()
            assert "1. [ ] Updated task" in list_output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_update_command_updates_task_description(self):
        """Test that update command updates a task's description."""
        cli = TodoCLI()

        # Add a task first
        cli.run(["add", "Test task"])

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["update", "1", "--description", "Updated description"])
            output = captured_output.getvalue().strip()

            # Check that output contains expected format
            assert "Task '1' updated successfully" in output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

        # Verify the task was actually updated
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output = captured_output.getvalue().strip()
            assert "Updated description" in list_output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_update_command_updates_both_title_and_description(self):
        """Test that update command updates both title and description."""
        cli = TodoCLI()

        # Add a task first
        cli.run(["add", "Original task"])

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            cli.run(["update", "1", "--title", "New title", "--description", "New description"])
            output = captured_output.getvalue().strip()

            # Check that output contains expected format
            assert "Task '1' updated successfully" in output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

        # Verify the task was actually updated
        captured_output = StringIO()
        sys.stdout = captured_output
        try:
            cli.run(["list"])
            list_output = captured_output.getvalue().strip()
            assert "New title" in list_output
            assert "New description" in list_output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_update_command_fails_with_nonexistent_id(self):
        """Test that update command with non-existent ID fails gracefully."""
        cli = TodoCLI()

        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            cli.run(["update", "999", "--title", "New title"])
            error_output = captured_output.getvalue().strip()

            # Check that error message is displayed
            assert "Error: Task with ID '999' does not exist" in error_output
        finally:
            sys.stderr = sys.__stderr__  # Restore stderr

    def test_update_command_fails_with_empty_title(self):
        """Test that update command with empty title fails gracefully."""
        cli = TodoCLI()

        # Add a task first
        cli.run(["add", "Test task"])

        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            cli.run(["update", "1", "--title", ""])
            error_output = captured_output.getvalue().strip()

            # Check that error message is displayed
            assert "Error: Task title cannot be empty or whitespace-only" in error_output
        finally:
            sys.stderr = sys.__stderr__  # Restore stderr