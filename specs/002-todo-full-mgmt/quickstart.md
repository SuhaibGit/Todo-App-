# Quickstart Guide: Full In-Memory Todo Management

## Getting Started

This guide will help you set up and run the extended Full In-Memory Todo Management application.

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

### List All Tasks (Enhanced)
```bash
python -m src.cli.todo_cli list
```

Example:
```bash
python -m src.cli.todo_cli list
# Output:
# 1. [ ] Buy groceries - Important weekly task
# 2. [x] Walk the dog
# 3. [ ] Call mom
```

### Update a Task
```bash
python -m src.cli.todo_cli update <task-id> --title "New title" --description "New description"
```

Examples:
```bash
# Update only the title
python -m src.cli.todo_cli update 1 --title "Buy food"

# Update only the description
python -m src.cli.todo_cli update 1 --description "Important weekly shopping"

# Update both title and description
python -m src.cli.todo_cli update 1 --title "Buy food" --description "Important weekly shopping"
```

### Delete a Task
```bash
python -m src.cli.todo_cli delete <task-id>
```

Example:
```bash
python -m src.cli.todo_cli delete 1
# Output: Task 'Buy groceries' deleted successfully
```

### Mark Task as Complete
```bash
python -m src.cli.todo_cli complete <task-id>
```

Example:
```bash
python -m src.cli.todo_cli complete 2
# Output: Task 'Walk the dog' marked as complete
```

### Mark Task as Incomplete
```bash
python -m src.cli.todo_cli incomplete <task-id>
```

Example:
```bash
python -m src.cli.todo_cli incomplete 2
# Output: Task 'Walk the dog' marked as incomplete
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
# 1. [ ] Complete project proposal
# 2. [ ] Schedule team meeting
# 3. [ ] Review documentation

# Update a task
python -m src.cli.todo_cli update 1 --description "Important client deliverable"

# Mark a task as complete
python -m src.cli.todo_cli complete 2

# List all tasks again to see changes
python -m src.cli.todo_cli list
# Output:
# 1. [ ] Complete project proposal - Important client deliverable
# 2. [x] Schedule team meeting
# 3. [ ] Review documentation

# Delete a task
python -m src.cli.todo_cli delete 3

# Final list
python -m src.cli.todo_cli list
# Output:
# 1. [ ] Complete project proposal - Important client deliverable
# 2. [x] Schedule team meeting

# Exit the application
python -m src.cli.todo_cli exit
```

## Important Notes

- Tasks are stored only in memory and will be lost when the application exits
- Task IDs are assigned sequentially starting from 1 and remain unchanged when tasks are updated
- The application maintains backward compatibility with all Iteration 1 functionality
- All data is lost when the application terminates
- Operations on non-existent task IDs will fail gracefully with error messages