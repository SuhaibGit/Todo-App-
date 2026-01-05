# Data Model: Minimal In-Memory Todo CLI

## Task Entity

### Definition
```python
class Task:
    id: str (unique, immutable)
    title: str (non-empty string)
```

### Fields
- **id**: Unique identifier assigned when task is created (string format)
  - Generated as UUID or sequential number
  - Immutable once assigned
  - Required field
- **title**: User-provided title for the task (string)
  - Non-empty validation required
  - User can provide any text
  - Required field

### Validation Rules
- Task ID must be unique within the system
- Task title must not be empty or whitespace-only
- Task ID cannot be modified after creation
- Task title can contain any printable characters

### Relationships
- No relationships with other entities in this iteration
- Tasks exist independently in memory

### State Transitions
- No state transitions in this iteration (no completion status)
- Tasks remain in created state until application exits