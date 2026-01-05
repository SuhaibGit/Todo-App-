# Feature Specification: Extended Todo Application with Full Task Management

**Feature Branch**: `002-todo-full-mgmt`
**Created**: 2026-01-05
**Status**: Draft
**Input**: User description: "Extend the minimal todo application to support full task management while keeping the system console-based and in-memory.

Scope

This iteration builds on Phase 1 – Iteration 1.
All functionality from Iteration 1 remains unchanged and supported.

Functional Requirements

Update Task

The user can modify an existing task's title.

The user can modify an existing task's description.

Task ID remains unchanged.

Delete Task

The user can remove a task using its ID.

Deleted tasks are no longer visible in listings.

Task Completion

The user can mark a task as complete.

The user can mark a completed task as incomplete.

Enhanced View

Task listing shows:

task ID

title

description

completion status

Data Model Extensions

A task now includes:

description (string, optional)

completed (boolean)

Behavior Rules

Operations referencing a non-existent task ID must fail gracefully.

Task ordering remains based on creation time.

Completion state does not affect task visibility.

Constraints

Tasks remain in-memory only.

No persistence or external storage.

CLI remains the only interface.

No advanced validation beyond basic checks.

Acceptance Criteria

Tasks can be added, updated, deleted, and listed.

Task completion state can be toggled.

Invalid task operations do not crash the application.

All behavior aligns with this specification."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Update Task (Priority: P1)

As a user, I want to update my tasks so that I can correct mistakes or modify details without having to recreate them.

**Why this priority**: This is essential functionality for task management that allows users to maintain their todo lists over time.

**Independent Test**: Can be fully tested by running the CLI with an 'update' command and verifying a task's title and/or description can be changed while keeping the same ID.

**Acceptance Scenarios**:
1. **Given** I have a task with ID "1" and title "Buy groceries", **When** I run `todo update 1 --title "Buy food"`, **Then** the task's title changes to "Buy food" while keeping ID "1"
2. **Given** I have a task with ID "2" and no description, **When** I run `todo update 2 --description "Important errand"`, **Then** the task gets the description "Important errand"
3. **Given** I have a task with ID "3", **When** I run `todo update 3 --title "Updated title" --description "Updated description"`, **Then** both the title and description are updated

---
### User Story 2 - Delete Task (Priority: P2)

As a user, I want to delete tasks so that I can remove completed or unwanted tasks from my list.

**Why this priority**: Essential for keeping the todo list manageable and only showing relevant tasks.

**Independent Test**: Can be tested by adding tasks, deleting one by ID, and verifying it no longer appears in listings.

**Acceptance Scenarios**:
1. **Given** I have tasks in my list, **When** I run `todo delete 1`, **Then** the task with ID "1" is removed and no longer appears in listings
2. **Given** I have tasks in my list, **When** I run `todo delete 999` (non-existent ID), **Then** the system fails gracefully with an error message
3. **Given** I have tasks [1, 2, 3], **When** I delete task "2", **Then** I can still see tasks "1" and "3" in the list

---
### User Story 3 - Toggle Task Completion (Priority: P3)

As a user, I want to mark tasks as complete so that I can track my progress and identify what's done.

**Why this priority**: This provides important visibility into task completion status and helps with productivity tracking.

**Independent Test**: Can be tested by adding tasks, marking them complete/incomplete, and verifying status in listings.

**Acceptance Scenarios**:
1. **Given** I have an incomplete task with ID "1", **When** I run `todo complete 1`, **Then** the task's status changes to completed
2. **Given** I have a completed task with ID "2", **When** I run `todo incomplete 2`, **Then** the task's status changes to incomplete
3. **Given** I have mixed completed/incomplete tasks, **When** I run `todo list`, **Then** the completion status is clearly shown for each task

---
### User Story 4 - Enhanced Task View (Priority: P4)

As a user, I want to see enhanced task details so that I can better manage my tasks with more information.

**Why this priority**: Provides richer context for tasks with descriptions and completion status, improving task management capability.

**Independent Test**: Can be tested by adding tasks with descriptions, completing some, and verifying all details are shown in listings.

**Acceptance Scenarios**:
1. **Given** I have tasks with and without descriptions, **When** I run `todo list`, **Then** each task shows ID, title, description (if present), and completion status
2. **Given** I have both completed and incomplete tasks, **When** I run `todo list`, **Then** the completion status is clearly distinguishable

### Edge Cases

- What happens when a user tries to update a non-existent task ID?
- How does the system handle deletion of a non-existent task ID?
- What happens when a user tries to mark a non-existent task as complete?
- How does the system handle invalid command inputs?
- What happens when updating a task with empty title or description values?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to update existing task titles by ID
- **FR-002**: System MUST allow users to update existing task descriptions by ID
- **FR-003**: System MUST allow users to delete tasks by ID
- **FR-004**: System MUST allow users to mark tasks as complete by ID
- **FR-005**: System MUST allow users to mark completed tasks as incomplete by ID
- **FR-006**: System MUST display task completion status in listings
- **FR-007**: System MUST display task descriptions in listings (when available)
- **FR-008**: System MUST preserve task IDs during updates
- **FR-009**: System MUST fail gracefully when referencing non-existent task IDs
- **FR-010**: System MUST maintain task creation order in listings regardless of completion status
- **FR-011**: System MUST support updating both title and description in a single command
- **FR-012**: System MUST validate that deleted tasks are no longer visible in listings

### Key Entities

- **Task**: Represents a single todo item with an ID, title, description, and completion status
  - id: unique identifier (immutable, string)
  - title: non-empty string representing the task
  - description: optional string with additional task details
  - completed: boolean indicating completion status

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can update task titles and descriptions without changing the task ID
- **SC-002**: Users can delete tasks by ID and they disappear from listings
- **SC-003**: Users can toggle task completion status by ID
- **SC-004**: Task listings display ID, title, description, and completion status
- **SC-005**: Operations on non-existent tasks fail gracefully without crashing the application
- **SC-006**: Task ordering remains based on creation time regardless of completion state
- **SC-007**: All extended functionality integrates seamlessly with existing todo CLI functionality
