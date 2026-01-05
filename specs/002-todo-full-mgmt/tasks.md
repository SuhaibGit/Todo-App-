---
description: "Task list for Full In-Memory Todo Management implementation"
---

# Tasks: Full In-Memory Todo Management

**Input**: Design documents from `/specs/002-todo-full-mgmt/`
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

- [ ] T001 Update Task data model to include description and completion status in src/models/task.py
- [ ] T002 Update in-memory storage to support update and delete operations in src/lib/storage/in_memory_storage.py
- [ ] T003 [P] Update todo service to support update, delete, and completion operations in src/services/todo_service.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Enhance Task model with description and completion status in src/models/task.py
- [ ] T005 Implement update_task and delete_task methods in src/lib/storage/in_memory_storage.py
- [ ] T006 Implement update_task, delete_task, complete_task, and incomplete_task methods in src/services/todo_service.py
- [ ] T007 Update CLI argument parsing framework to support new commands in src/cli/todo_cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Update Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to update existing task's title and description while keeping the ID unchanged

**Independent Test**: Can be fully tested by running the CLI with an 'update' command and verifying a task's title and/or description can be changed while keeping the same ID.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Contract test for update command in tests/contract/test_update_command.py
- [ ] T009 [P] [US1] Unit test for Task model update validation in tests/unit/models/test_task.py
- [ ] T010 [P] [US1] Unit test for update task functionality in tests/unit/services/test_todo_service.py

### Implementation for User Story 1

- [ ] T011 [US1] Implement update_task method in src/services/todo_service.py
- [ ] T012 [US1] Implement update command in src/cli/todo_cli.py
- [ ] T013 [US1] Add validation for non-empty task titles in src/services/todo_service.py
- [ ] T014 [US1] Add error handling for non-existent task IDs in src/services/todo_service.py

**Checkpoint**: At this point, users can update task titles and descriptions while preserving IDs - User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Delete Task (Priority: P2)

**Goal**: Enable users to remove tasks using their IDs

**Independent Test**: Can be tested by adding tasks, deleting one by ID, and verifying it no longer appears in listings.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T015 [P] [US2] Contract test for delete command in tests/contract/test_delete_command.py
- [ ] T016 [P] [US2] Unit test for delete task functionality in tests/unit/services/test_todo_service.py

### Implementation for User Story 2

- [ ] T017 [US2] Implement delete_task method in src/services/todo_service.py
- [ ] T018 [US2] Implement delete command in src/cli/todo_cli.py
- [ ] T019 [US2] Add error handling for non-existent task IDs in src/services/todo_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Toggle Task Completion (Priority: P3)

**Goal**: Enable users to mark tasks as complete and incomplete

**Independent Test**: Can be tested by adding tasks, marking them complete/incomplete, and verifying status in listings.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T020 [P] [US3] Contract test for complete command in tests/contract/test_complete_command.py
- [ ] T021 [P] [US3] Contract test for incomplete command in tests/contract/test_incomplete_command.py
- [ ] T022 [P] [US3] Unit test for toggle completion functionality in tests/unit/services/test_todo_service.py

### Implementation for User Story 3

- [ ] T023 [US3] Implement complete_task method in src/services/todo_service.py
- [ ] T024 [US3] Implement incomplete_task method in src/services/todo_service.py
- [ ] T025 [US3] Implement complete command in src/cli/todo_cli.py
- [ ] T026 [US3] Implement incomplete command in src/cli/todo_cli.py
- [ ] T027 [US3] Add error handling for non-existent task IDs in src/services/todo_service.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Enhanced Task View (Priority: P4)

**Goal**: Enable users to see enhanced task details including description and completion status

**Independent Test**: Can be tested by adding tasks with descriptions, completing some, and verifying all details are shown in listings.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US4] Contract test for enhanced list command in tests/contract/test_enhanced_list_command.py
- [ ] T029 [P] [US4] Unit test for enhanced task display functionality in tests/unit/services/test_todo_service.py

### Implementation for User Story 4

- [ ] T030 [US4] Update get_all_tasks method to return full task details in src/services/todo_service.py
- [ ] T031 [US4] Update list command to display description and completion status in src/cli/todo_cli.py
- [ ] T032 [US4] Add proper formatting for enhanced task display in src/cli/todo_cli.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T033 [P] Documentation updates in README.md
- [ ] T034 Code cleanup and refactoring
- [ ] T035 [P] Additional unit tests in tests/unit/
- [ ] T036 Error handling improvements across all components
- [ ] T037 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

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
Task: "Contract test for update command in tests/contract/test_update_command.py"
Task: "Unit test for Task model update validation in tests/unit/models/test_task.py"
Task: "Unit test for update task functionality in tests/unit/services/test_todo_service.py"

# Launch implementation tasks together:
Task: "Implement update_task method in src/services/todo_service.py"
Task: "Implement update command in src/cli/todo_cli.py"
Task: "Add validation for non-empty task titles in src/services/todo_service.py"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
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