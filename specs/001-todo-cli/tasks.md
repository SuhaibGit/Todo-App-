---
description: "Task list for Minimal In-Memory Todo CLI implementation"
---

# Tasks: Minimal In-Memory Todo CLI

**Input**: Design documents from `/specs/001-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included based on the requirement for pytest mentioned in the plan.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 Initialize Python project with proper directory structure
- [x] T003 [P] Configure pytest for testing in project root

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/models/task.py
- [x] T005 Create in-memory storage implementation in src/lib/storage/in_memory_storage.py
- [x] T006 Create todo service in src/services/todo_service.py
- [x] T007 Setup CLI argument parsing framework in src/cli/todo_cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks to their todo list with unique IDs

**Independent Test**: Can be fully tested by running the CLI with an 'add' command and verifying a task is created with a unique ID.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T008 [P] [US1] Contract test for add command in tests/contract/test_add_command.py
- [x] T009 [P] [US1] Unit test for Task model validation in tests/unit/models/test_task.py
- [x] T010 [P] [US1] Unit test for add task functionality in tests/unit/services/test_todo_service.py

### Implementation for User Story 1

- [x] T011 [US1] Implement Task model with id and title validation in src/models/task.py
- [x] T012 [US1] Implement in-memory storage for tasks in src/lib/storage/in_memory_storage.py
- [x] T013 [US1] Implement add_task method in src/services/todo_service.py
- [x] T014 [US1] Implement add command in src/cli/todo_cli.py
- [x] T015 [US1] Add validation for non-empty task titles in src/services/todo_service.py

**Checkpoint**: At this point, users can add tasks with unique IDs - User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List Tasks (Priority: P2)

**Goal**: Enable users to view all their tasks in creation order

**Independent Test**: Can be tested by adding tasks and then running the 'list' command to see all tasks.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T016 [P] [US2] Contract test for list command in tests/contract/test_list_command.py
- [x] T017 [P] [US2] Unit test for list tasks functionality in tests/unit/services/test_todo_service.py

### Implementation for User Story 2

- [x] T018 [US2] Implement get_all_tasks method in src/services/todo_service.py
- [x] T019 [US2] Implement list command in src/cli/todo_cli.py
- [x] T020 [US2] Add proper formatting for task display in src/cli/todo_cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Exit Application (Priority: P3)

**Goal**: Enable users to exit the application cleanly

**Independent Test**: Can be tested by running the 'exit' command and verifying the application terminates without errors.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T021 [P] [US3] Contract test for exit command in tests/contract/test_exit_command.py

### Implementation for User Story 3

- [x] T022 [US3] Implement exit command in src/cli/todo_cli.py
- [x] T023 [US3] Add proper application termination logic in src/cli/todo_cli.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T024 [P] Documentation updates in README.md
- [x] T025 Code cleanup and refactoring
- [x] T026 [P] Additional unit tests in tests/unit/
- [x] T027 Error handling improvements across all components
- [x] T028 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for add command in tests/contract/test_add_command.py"
Task: "Unit test for Task model validation in tests/unit/models/test_task.py"
Task: "Unit test for add task functionality in tests/unit/services/test_todo_service.py"

# Launch implementation tasks together:
Task: "Implement Task model with id and title validation in src/models/task.py"
Task: "Implement in-memory storage for tasks in src/lib/storage/in_memory_storage.py"
Task: "Implement add_task method in src/services/todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence