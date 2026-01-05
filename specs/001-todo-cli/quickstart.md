# Quickstart Guide: Minimal In-Memory Todo CLI

## Getting Started

This guide will help you set up and run the Minimal In-Memory Todo CLI application.

## Prerequisites

- Python 3.11 or higher
- Command-line interface (Terminal on macOS/Linux, Command Prompt or PowerShell on Windows)

## Installation

1. Clone or copy the application source code
2. Navigate to the project directory
3. No additional dependencies needed - the application uses only Python standard library

## Running the Application

Execute the main application file:

```bash
python -m src.cli.todo_cli
```

## Basic Usage

### Add a Task
```bash
python -m src.cli.todo_cli add "Your task title here"
```

Example:
```bash
python -m src.cli.todo_cli add "Buy groceries"
# Output: Task 'Buy groceries' added with ID: 1
```

### List All Tasks
```bash
python -m src.cli.todo_cli list
```

Example:
```bash
python -m src.cli.todo_cli list
# Output:
# 1. Buy groceries
# 2. Walk the dog
```

### Exit the Application
```bash
python -m src.cli.todo_cli exit
```

### Get Help
```bash
python -m src.cli.todo_cli --help
```

## Example Workflow

```bash
# Add some tasks
python -m src.cli.todo_cli add "Complete project proposal"
python -m src.cli.todo_cli add "Schedule team meeting"
python -m src.cli.todo_cli add "Review documentation"

# List all tasks
python -m src.cli.todo_cli list
# Output:
# 1. Complete project proposal
# 2. Schedule team meeting
# 3. Review documentation

# Exit the application
python -m src.cli.todo_cli exit
```

## Important Notes

- Tasks are stored only in memory and will be lost when the application exits
- Task IDs are assigned sequentially starting from 1
- The application does not support task deletion or modification in this iteration
- All data is lost when the application terminates