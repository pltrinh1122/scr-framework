# SCR Workflow Scripts Index
<!-- markdownlint-disable MD013 -->

**CACHEABLE REFERENCE** - This document indexes workflow tooling and iteration behaviors. For framework policy and generation details, see `SCR_SPEC.md` and `SCR_IMPL.md`.

**Important**: Workflow commands, state management, and iteration behaviors are specified in `SCRW_SPEC.md`.

## 1. Overview

This index consolidates workflow-related tools and procedures that operate on existing SCR loops, including follow-up question management, content updates, and cross-document synchronization.

## 2. Quick Navigation

- [Loop Management](#3-loop-management)
- [Workflow Execution](#4-workflow-execution)
- [$scrw Dispatcher](#5-scrw-dispatcher)
- [Validation](#6-validation)
- [AI Agent Quick Reference](#7-ai-agent-quick-reference)

---

## 3. Loop Management

### `tools/iterate_loop.py`

**Purpose**: Manages follow-up questions and content in existing SCR loops

**SPEC Compliance**: Implements `$scrw: <loop_id>` requirements and workflow tool usage policies defined in `SCRW_SPEC.md`. (Deprecated: `$scr: <loop_id>`)

**Key Capabilities**:

- Question hierarchy management (Q3.1, Q3.2, Q3.3 pattern recognition)
- Depth preference enforcement (Level 2, 3, unlimited)
- Cross-document coordination and question deprecation
- Agent Understanding and Interpretation Strategy updates
- Content revision and versioning

**Command Pattern**:

```bash
python3 tools/iterate_loop.py <loop_id> <question_hierarchy> <action> [content]
```

**Core Actions**:

- `add`: Add new follow-up question (requires content)
- `modify`: Modify existing answer (requires content)
- `update-understanding`: Update Agent Understanding section
- `update-strategy`: Update Interpretation Strategy section
- `list-questions`: Show all questions with states
- `show-states`: Generate detailed question state report
- `check-dependencies`: Analyze question dependencies
- `sync-documents`: Synchronize across all SCR documents

**Example Usage**:

```bash
# Add a follow-up question
python3 tools/iterate_loop.py MW4QQ13K10GSG321429BBDY45H Q3.1 add \
  "What specific aspects need clarification?"

# Update Agent Understanding
python3 tools/iterate_loop.py MW4QQ13K10GSG321429BBDY45H content \
  update-understanding \
  "Updated understanding based on feedback"
```

---

## 4. Workflow Execution

### Loop Management Workflow (Deprecated `$scr: <loop_id>` → `$scrw: <loop_id>`)

1. **Loop Iteration**: When `$scrw: <loop_id>` is received, Agent MUST invoke `iterate_loop.py`.
2. **Content Updates**: Tool manages updates to existing SCR documents based on Operator clarifications.

### `$scrw: <scr_id>` Execution

- **Input**: Alignment SCR `LIVE/scr/<scr_id>_align.md`
- **Output**: Output SCR `LIVE/scr/<scr_id>_output.md`
- **Rules**:
  - Limit implementation to “Proposed Output Details” scope unless explicitly aligned to expand
  - Run declared lint/tests; update `output_paths` accordingly
  - Update index to link the Output SCR

1. **Question Management**: Tool handles follow-up questions, answers, and content modifications.
2. **Cross-Document Sync**: Tool maintains consistency across all SCR documents in the loop.
3. **Validation**: All updates automatically comply with framework requirements and maintain document integrity.

### Prompt-Specific Behaviors

#### For `$scrw: <loop_id>`

- **MUST** validate loop existence before proceeding
- **MUST** apply preference changes from `scr_pref.yaml` if modified since loop creation
- **MUST** regenerate affected SCRs when Prompt SCR modifications impact Response/Output
- **MUST** maintain cross-document consistency across the loop
- **MUST** use `iterate_loop.py` for updating existing SCR documents based on Operator clarifications
- **MUST** use `iterate_loop.py` for managing follow-up questions and content updates
- **MUST** use `iterate_loop.py` for maintaining append-only Q&A policy
- **MUST** use `iterate_loop.py` for cross-document synchronization and state consistency

---

## 5. $scrw Dispatcher

### `tools/scrw.py`

**Purpose**: Route `$scrw` invocations to the correct tool based on argument type.

**Routing Rules**:

- `$scrw: <scr_id>` (ULID/UUIDv4) → create/execute from Alignment via `tools/new_loop.py` (aliasing only; execution semantics per SCRW_SPEC)
- `$scrw: <loop_id>` (legacy/existing) → iterate via `tools/iterate_loop.py <loop_id> show-states`

**Example**:

```bash
python3 tools/scrw.py 01J7M6Z3Q4R5S6T7V8W9XYZABC  # scr_id → new_loop.py alias
python3 tools/scrw.py MW4QQ13K10GSG321429BBDY45H  # loop_id → iterate_loop.py show-states
```

---

## 6. Validation

### Tool Usage Validation (Workflow)

- **Trigger Event**: After using workflow tools (`iterate_loop.py`)
- **Execution Command**: Validate updates against framework and workflow requirements
- **Required Actions**:
  - Verify changes comply with SCR document requirements (SCR_SPEC.md)
  - Check workflow state transitions and policies (SCRW_SPEC.md)
  - Validate cross-references and navigation
  - Confirm tool operation success

---

## 7. AI Agent Quick Reference

### Common Patterns (Workflow)

1. **Question Management**: Use `iterate_loop.py` to manage follow-up questions
2. **Loop Iteration**: Use `$scr: <loop_id>` to iterate on existing loops per `SCRW_SPEC.md`
3. **Compliance**: Validate both framework (SCR_SPEC.md) and workflow (SCRW_SPEC.md) requirements

---

## 7. File Locations

```text
scr-framework/
├── SCRW_SCRIPTS_INDEX.md         # This file (workflow tools index)
├── SCRW_SPEC.md                  # Workflow specification (iteration & state)
└── ../tools/
    └── iterate_loop.py           # Loop management script
```

---

**Last Updated**: 2025-08-20T05:18:00Z
