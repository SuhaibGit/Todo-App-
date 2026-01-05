"""
Contract test for exit command functionality.
"""
import sys
from unittest.mock import patch
import pytest
from src.cli.todo_cli import TodoCLI


class TestExitCommand:
    """Tests for the exit command contract."""

    def test_exit_command_exits_cleanly(self):
        """Test that exit command terminates the application cleanly."""
        cli = TodoCLI()

        # Mock sys.exit to prevent actual exit during testing
        with patch('sys.exit') as mock_exit:
            cli.run(["exit"])
            # Verify that sys.exit was called
            mock_exit.assert_called_once_with(0)