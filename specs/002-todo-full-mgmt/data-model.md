# Data Model: Full In-Memory Todo Management

## Extended Task Entity

### Definition
```python
class Task:
    id: str (unique, immutable)
    title: str (non-empty string)
    description: str (optional string)
    completed: bool (boolean, default False)
```

### Fields
- **id**: Unique identifier assigned when task is created (string format)
  - Generated as sequential number
  - Immutable once assigned
  - Required field
- **title**: User-provided title for the task (string)
  - Non-empty validation required
  - User can provide any text
  - Required field
- **description**: User-provided description for the task (string, optional)
  - Optional field, can be empty or None
  - User can provide additional details
  - Optional field
- **completed**: Boolean indicating completion status
  - Default value: False
  - Can be toggled between True and False
  - Required field (with default)

### Validation Rules
- Task ID must be unique within the system
- Task title must not be empty or whitespace-only
- Task ID cannot be modified after creation
- Task title can contain any printable characters
- Description can be empty or None
- Completed status can be True or False

### Relationships
- No relationships with other entities in this iteration
- Tasks exist independently in memory

### State Transitions
- **completed**: Can transition between False (incomplete) and True (complete)
- **title**: Can be updated (with same ID preserved)
- **description**: Can be updated (with same ID preserved)
- **id**: Immutable (no transitions allowed)