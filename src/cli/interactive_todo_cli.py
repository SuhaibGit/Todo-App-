"""
Interactive command-line interface for the todo CLI application.
"""
import sys
from src.services.todo_service import TodoService
from src.lib.storage.in_memory_storage import InMemoryStorage


class InteractiveTodoCLI:
    """
    Interactive command-line interface for the todo application.
    Runs continuously and prompts the user for actions.
    """
    def __init__(self):
        """Initialize the interactive CLI with service and storage."""
        self.storage = InMemoryStorage()
        self.service = TodoService(self.storage)

    def run(self):
        """Run the interactive CLI application."""
        print("Welcome to the Todo CLI Application!")
        print("Type 'help' for available commands or 'exit' to quit.\n")

        while True:
            try:
                command = input("What would you like to do? (add/list/exit): ").strip().lower()

                if command == "add":
                    self._handle_add_interactive()
                elif command == "list":
                    self._handle_list_interactive()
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

    def _show_help(self):
        """Show help information."""
        print("Available commands:")
        print("  add  - Add a new task")
        print("  list - List all tasks")
        print("  exit - Exit the application")
        print("  help - Show this help message\n")


def main():
    """Main entry point for the interactive CLI application."""
    cli = InteractiveTodoCLI()
    cli.run()


if __name__ == "__main__":
    main()