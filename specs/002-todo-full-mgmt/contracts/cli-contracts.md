# CLI Command Contracts: Full In-Memory Todo Management

## Command: Add Task (Maintained from Iteration 1)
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

## Command: List Tasks (Enhanced from Iteration 1)
```
Usage: todo list
```

### Input
- Command: `list`

### Output
- Success: List of all tasks in creation order with enhanced details
- Format: One task per line with ID, title, description (if present), and completion status
- Empty state: "No tasks found"

### Example
```
$ todo list
1. [ ] Buy groceries - Important weekly task
2. [x] Walk the dog
3. [ ] Call mom
```

## Command: Update Task (New in Iteration 2)
```
Usage: todo update <task-id> [--title NEW_TITLE] [--description NEW_DESCRIPTION]
```

### Input
- Command: `update`
- Argument: `<task-id>` (string/number, required, must exist)
- Optional: `--title` (string, new title for the task)
- Optional: `--description` (string, new description for the task)

### Output
- Success: "Task updated successfully" message
- Success: Shows updated task details
- Error: "Error: Task with ID <id> not found" if task doesn't exist
- Error: "Error: Task title cannot be empty" if title is empty

### Example
```
$ todo update 1 --title "Buy food"
Task 'Buy food' updated successfully

$ todo update 2 --description "Morning routine" --title "Morning walk the dog"
Task 'Morning walk the dog' updated successfully
```

## Command: Delete Task (New in Iteration 2)
```
Usage: todo delete <task-id>
```

### Input
- Command: `delete`
- Argument: `<task-id>` (string/number, required, must exist)

### Output
- Success: "Task deleted successfully" message
- Success: Shows which task was deleted
- Error: "Error: Task with ID <id> not found" if task doesn't exist

### Example
```
$ todo delete 1
Task 'Buy groceries' deleted successfully
```

## Command: Mark Complete (New in Iteration 2)
```
Usage: todo complete <task-id>
```

### Input
- Command: `complete`
- Argument: `<task-id>` (string/number, required, must exist)

### Output
- Success: "Task marked as complete" message
- Success: Shows which task was marked complete
- Error: "Error: Task with ID <id> not found" if task doesn't exist

### Example
```
$ todo complete 2
Task 'Walk the dog' marked as complete
```

## Command: Mark Incomplete (New in Iteration 2)
```
Usage: todo incomplete <task-id>
```

### Input
- Command: `incomplete`
- Argument: `<task-id>` (string/number, required, must exist)

### Output
- Success: "Task marked as incomplete" message
- Success: Shows which task was marked incomplete
- Error: "Error: Task with ID <id> not found" if task doesn't exist

### Example
```
$ todo incomplete 2
Task 'Walk the dog' marked as incomplete
```

## Command: Exit Application (Maintained from Iteration 1)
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

## Command: Help (Maintained from Iteration 1)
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
  todo add <title>              Add a new task
  todo list                     List all tasks
  todo update <id> [options]    Update an existing task
  todo delete <id>              Delete a task
  todo complete <id>            Mark task as complete
  todo incomplete <id>          Mark task as incomplete
  todo exit                     Exit the application
  todo --help                   Show this help message
```