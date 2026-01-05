#!/usr/bin/env python3
"""
Test script to verify the complete workflow in a single run.
"""
from src.cli.todo_cli import TodoCLI

def test_workflow():
    """Test the complete workflow."""
    print("Testing complete workflow...")

    # Create a single CLI instance to maintain state
    cli = TodoCLI()

    # Add tasks
    print("\n1. Adding tasks:")
    cli.run(['add', 'Buy groceries'])
    cli.run(['add', 'Walk the dog'])
    cli.run(['add', 'Call mom'])

    # List tasks
    print("\n2. Listing all tasks:")
    cli.run(['list'])

    # Test empty list after clearing
    print("\n3. Clearing tasks and testing empty list:")
    cli.service.clear_all_tasks()
    cli.run(['list'])

    # Add one more task
    print("\n4. Adding one more task:")
    cli.run(['add', 'Final test task'])
    cli.run(['list'])

    print("\nWorkflow test completed successfully!")

if __name__ == "__main__":
    test_workflow()