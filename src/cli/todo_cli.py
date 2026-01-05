"""
Command-line interface for the todo CLI application.
"""
import argparse
import sys
from src.services.todo_service import TodoService
from src.lib.storage.in_memory_storage import InMemoryStorage


class TodoCLI:
    """
    Command-line interface for the todo application.
    """
    def __init__(self):
        """Initialize the CLI with service and storage."""
        self.storage = InMemoryStorage()
        self.service = TodoService(self.storage)

    def run(self, args=None):
        """
        Run the CLI application with the given arguments.

        Args:
            args: Command line arguments (if None, uses sys.argv)
        """
        # Check if no arguments provided - start interactive mode
        if args is None:
            args = sys.argv[1:]

        if not args:
            # Start interactive mode
            self.run_interactive()
            return

        # Parse and execute command-line arguments
        parser = argparse.ArgumentParser(
            description="Todo CLI Application",
            prog="todo"
        )
        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        # Add command
        add_parser = subparsers.add_parser("add", help="Add a new task")
        add_parser.add_argument("title", nargs="*", help="Title of the task")

        # List command
        list_parser = subparsers.add_parser("list", help="List all tasks")

        # Update command
        update_parser = subparsers.add_parser("update", help="Update an existing task")
        update_parser.add_argument("task_id", help="ID of the task to update")
        update_parser.add_argument("--title", help="New title for the task")
        update_parser.add_argument("--description", help="New description for the task")

        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a task")
        delete_parser.add_argument("task_id", help="ID of the task to delete")

        # Complete command
        complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
        complete_parser.add_argument("task_id", help="ID of the task to mark as complete")

        # Incomplete command
        incomplete_parser = subparsers.add_parser("incomplete", help="Mark a task as incomplete")
        incomplete_parser.add_argument("task_id", help="ID of the task to mark as incomplete")

        # Exit command (for consistency, though argparse will handle exit)
        subparsers.add_parser("exit", help="Exit the application")

        # Interactive command
        subparsers.add_parser("interactive", help="Run in interactive mode")

        # Help is automatically available with -h/--help

        parsed_args = parser.parse_args(args)

        # Execute based on command
        if parsed_args.command == "add":
            self._handle_add(parsed_args)
        elif parsed_args.command == "list":
            self._handle_list()
        elif parsed_args.command == "update":
            self._handle_update(parsed_args)
        elif parsed_args.command == "delete":
            self._handle_delete(parsed_args)
        elif parsed_args.command == "complete":
            self._handle_complete(parsed_args)
        elif parsed_args.command == "incomplete":
            self._handle_incomplete(parsed_args)
        elif parsed_args.command == "exit":
            self._handle_exit()
        elif parsed_args.command == "interactive":
            self.run_interactive()
        else:
            parser.print_help()

    def _handle_add(self, args):
        """Handle the add command."""
        title = " ".join(args.title) if args.title else ""

        if not title.strip():
            print("Error: Task title cannot be empty", file=sys.stderr)
            return

        try:
            task = self.service.add_task(title)
            print(f"Task '{task.title}' added with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)

    def _handle_list(self):
        """Handle the list command."""
        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks found")
        else:
            for task in tasks:
                print(task)

    def _handle_update(self, args):
        """Handle the update command."""
        try:
            task = self.service.update_task(args.task_id, args.title, args.description)
            print(f"Task '{task.id}' updated successfully")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)

    def _handle_delete(self, args):
        """Handle the delete command."""
        try:
            task = self.service.delete_task(args.task_id)
            print(f"Task '{task.title}' deleted successfully")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)

    def _handle_complete(self, args):
        """Handle the complete command."""
        try:
            task = self.service.complete_task(args.task_id)
            print(f"Task '{task.title}' marked as complete")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)

    def _handle_incomplete(self, args):
        """Handle the incomplete command."""
        try:
            task = self.service.incomplete_task(args.task_id)
            print(f"Task '{task.title}' marked as incomplete")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)

    def _handle_exit(self):
        """Handle the exit command."""
        sys.exit(0)

    def run_interactive(self):
        """Run the interactive CLI application."""
        print("Welcome to the Todo CLI Application!")
        print("Type 'help' for available commands or 'exit' to quit.\n")

        while True:
            try:
                command = input("What would you like to do? (add/list/update/delete/complete/incomplete/exit): ").strip().lower()

                if command == "add":
                    self._handle_add_interactive()
                elif command == "list":
                    self._handle_list_interactive()
                elif command == "update":
                    self._handle_update_interactive()
                elif command == "delete":
                    self._handle_delete_interactive()
                elif command == "complete":
                    self._handle_complete_interactive()
                elif command == "incomplete":
                    self._handle_incomplete_interactive()
                elif command == "exit" or command == "quit":
                    print("Goodbye!")
                    break
                elif command == "help":
                    self._show_help()
                else:
                    print(f"Unknown command: '{command}'. Type 'help' for available commands.\n")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def _handle_add_interactive(self):
        """Handle adding a task in interactive mode."""
        try:
            title = input("Enter the task: ").strip()

            if not title:
                print("Task cannot be empty!\n")
                return

            task = self.service.add_task(title)
            print(f"Task '{task.title}' added with ID: {task.id}\n")
        except ValueError as e:
            print(f"Error: {e}\n")

    def _handle_list_interactive(self):
        """Handle listing tasks in interactive mode."""
        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks found\n")
        else:
            print("Your tasks:")
            for task in tasks:
                print(f"  {task}")
            print()

    def _handle_update_interactive(self):
        """Handle updating a task in interactive mode."""
        try:
            task_id = input("Enter the task ID to update: ").strip()
            if not task_id:
                print("Task ID cannot be empty!\n")
                return

            # Check if task exists
            task = self.service.get_task_by_id(task_id)
            if task is None:
                print(f"Task with ID '{task_id}' does not exist\n")
                return

            print(f"Current task: {task}")
            new_title = input("Enter new title (or press Enter to keep current): ").strip()
            new_description = input("Enter new description (or press Enter to keep current): ").strip()

            # Only update if user provided new values
            title_to_update = new_title if new_title else None
            description_to_update = new_description if new_description else None

            # If both are empty strings (user pressed Enter), keep original values
            if title_to_update == "":
                title_to_update = task.title
            if description_to_update == "":
                description_to_update = task.description

            updated_task = self.service.update_task(task_id, title_to_update, description_to_update)
            print(f"Task '{updated_task.id}' updated successfully\n")
        except ValueError as e:
            print(f"Error: {e}\n")

    def _handle_delete_interactive(self):
        """Handle deleting a task in interactive mode."""
        try:
            task_id = input("Enter the task ID to delete: ").strip()
            if not task_id:
                print("Task ID cannot be empty!\n")
                return

            task = self.service.delete_task(task_id)
            print(f"Task '{task.title}' deleted successfully\n")
        except ValueError as e:
            print(f"Error: {e}\n")

    def _handle_complete_interactive(self):
        """Handle marking a task as complete in interactive mode."""
        try:
            task_id = input("Enter the task ID to mark as complete: ").strip()
            if not task_id:
                print("Task ID cannot be empty!\n")
                return

            task = self.service.complete_task(task_id)
            print(f"Task '{task.title}' marked as complete\n")
        except ValueError as e:
            print(f"Error: {e}\n")

    def _handle_incomplete_interactive(self):
        """Handle marking a task as incomplete in interactive mode."""
        try:
            task_id = input("Enter the task ID to mark as incomplete: ").strip()
            if not task_id:
                print("Task ID cannot be empty!\n")
                return

            task = self.service.incomplete_task(task_id)
            print(f"Task '{task.title}' marked as incomplete\n")
        except ValueError as e:
            print(f"Error: {e}\n")

    def _show_help(self):
        """Show help information."""
        print("Available commands:")
        print("  add        - Add a new task")
        print("  list       - List all tasks")
        print("  update     - Update an existing task")
        print("  delete     - Delete a task")
        print("  complete   - Mark a task as complete")
        print("  incomplete - Mark a task as incomplete")
        print("  exit       - Exit the application")
        print("  help       - Show this help message\n")


def main():
    """Main entry point for the CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()