# CLI Command Contracts: Minimal In-Memory Todo CLI

## Command: Add Task
```
Usage: todo add <task-title>
```

### Input
- Command: `add`
- Argument: `<task-title>` (string, required, non-empty)

### Output
- Success: "Task added successfully" message
- Success: Shows assigned task ID
- Error: "Error: Task title cannot be empty" if title is empty

### Example
```
$ todo add "Buy groceries"
Task 'Buy groceries' added with ID: 1
```

## Command: List Tasks
```
Usage: todo list
```

### Input
- Command: `list`

### Output
- Success: List of all tasks in creation order
- Format: One task per line with ID and title
- Empty state: "No tasks found"

### Example
```
$ todo list
1. Buy groceries
2. Walk the dog
3. Call mom
```

## Command: Exit Application
```
Usage: todo exit
```

### Input
- Command: `exit`

### Output
- Success: Clean application termination
- No output to stdout before exit

### Example
```
$ todo exit
$
```

## Command: Help
```
Usage: todo --help
```

### Input
- Flag: `--help` or `-h`

### Output
- Success: Display help information for all commands

### Example
```
$ todo --help
Todo CLI Application

Usage:
  todo add <title>    Add a new task
  todo list           List all tasks
  todo exit           Exit the application
  todo --help         Show this help message
```