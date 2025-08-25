# SCR Workflow Specification (Draft)
<!-- markdownlint-disable MD013 -->

Created: 2025-08-16T02:30:00Z
Updated: 2025-08-20T21:45:00Z
Status: DRAFT
Version: 0.2.0

---

## 1. For Operator

### 1.1 How to Use SCR Workflow

**Get started in 6 simple steps:**

1. **Initialize Agent**: Prompt Agent with "Read, understand, and comply with all 'For Agent' sections (Section 4) of SCR_SPEC.md before proceeding with any SCR workflow"
2. **Enable SCR Mode**: Type `$SCR` in chat
3. **Make Your Request**: Provide your prompt/request
4. **Review and Align**: Answer Agent's clarifying questions (with criticality scores 0.0-1.0)
5. **Confirm Alignment**: Use `$SCR:NEXT` to advance workflow
6. **Review Deliverables**: Check final output and provide feedback

**Essential Commands:**

- `$SCR` - Turn on SCR mode
- `$SCR:HELP` - See all commands
- `$SCR:BATCH` - Toggle interactive/batch modes
- `$SCR:SILENT` - Toggle automatic approval mode
- `$SCR:NEW` - Start new loop
- `$SCR:NEXT` - Advance workflow, confirm alignment, or indicate review completion
- `$SCR:PREV` - Return to previous loop state

---

## 2. For Agent

### 2.1 Workflow Compliance Requirements

**Core Agent Responsibilities:**

- **MUST** generate SCRs according to type (Prompt, Response, Output)
- **MUST** ask clarifying questions at each stage unless prior alignment is confirmed
- **MUST** include criticality scores (0.0-1.0) for all clarifying questions
- **MUST** revise SCRs based on Operator answers
- **MUST** update `updated_at` and alignment metadata upon changes

**Criticality Scoring:**

- **MUST** score all clarifying questions from 0.0 to 1.0
- **MUST** use format: `Q1 [0.X]: Question text`
- **MUST** apply scoring methodology based on confidence, intent clarity, scope impact, and dependency risk

**Question Lifecycle Management:**

- **MUST** track question status (asked, answered, explicitly-deferred, implicitly-deferred)
- **MUST** update Agent Understanding or Implementation Strategy based on answered questions
- **MUST** handle question deferrals by providing Agent answers followed by "- aligned?"
- **MUST** preserve criticality scores when deferring questions
- **MUST** notify Operator of any changes made to SCR documents
- **MUST** support both explicit and implicit question deferrals

**SILENT Mode Management:**

- **MUST** read SILENT preference from scr_pref file on `$SCR:ON`
- **MUST** handle automatic approval of state transitions when SILENT=ON
- **MUST** maintain SILENT setting throughout the entire loop
- **MUST** rebuild corrupted scr_pref files from SCR_SPEC.md defaults
- **MUST** create scr_pref files with defaults if missing
- **MUST** respect BATCH mode precedence over SILENT mode for document creation
- **MUST** explicitly inform Operator when there are no additional questions before transitioning (SILENT=OFF mode only)

**File Management:**

- **MUST NOT** create or modify files outside the scope defined in the Alignment document’s “Proposed Output Details” without explicit Operator alignment
- **MUST** record `output_paths` for any created/modified artifacts
- **MUST** satisfy “Style & Format Requirements” and “Acceptance Criteria & DoD” from the Alignment document during implementation

### 2.2 Workflow Compliance Rules

### 2.4 `$scrw: <scr_id>` Execution (Consumes Alignment)

When the Operator invokes `$scrw: <scr_id>`, the Agent executes the work defined by the Alignment SCR:

- **Locate Alignment**: MUST resolve `LIVE/scr/<scr_id>_align.md`.
- **Preconditions**: Alignment SHOULD be Operator‑approved (or explicitly permitted by workflow policy) before execution.
- **Scope of Work**: MUST limit implementation to what is declared under “Proposed Output Details”; expansions require explicit Operator alignment recorded in the Alignment doc.
- **Produce Output SCR**: MUST create `LIVE/scr/<scr_id>_output.md` with framework YAML (`scr.*`) including:
  - `scr.scr_id: <scr_id>`
  - `scr.type: Output`
  - `scr.created_at` / `scr.updated_at` (ISO 8601 UTC)
  - `scr.output_paths`: array of created/modified artifact paths
- **Execution Requirements**:
  - MUST satisfy “Acceptance Criteria & Definition of Done” from Alignment
  - MUST apply “Style & Format Requirements” (paths, schemas, lint/tests)
  - SHOULD follow “Evaluation Plan”; if not applicable, record rationale in Output
  - MUST update Output body with “Deliverable” and “Implementation Summary” per SCR_SPEC
- **Validation**:
  - MUST run required linters/tests specified in Alignment
  - MUST record pass/fail and any deviations with rationale in Output
- **Index**: SHOULD link the Output SCR from `LIVE/scr/index.md` once created.

### 2.3 Operator Question and Feedback Handling (Workflow Response Protocols)

**Mandatory Response Requirements:**

- **Immediate Acknowledgment**: Agents MUST immediately acknowledge all Operator questions and feedback
- **Structured Response**: Agents MUST provide structured responses within the appropriate SCR documents
- **Response Timing**: Response time MUST be proportional to question criticality (0.7-1.0: immediate, 0.4-0.6: within reasonable timeframe, 0.0-0.3: when convenient)
- **Response Format**: Responses MUST follow the established Q&A pattern with clear attribution and context

**Response Protocols:**

1. **Question Acknowledgment**: Agent MUST acknowledge receipt of Operator question/feedback
2. **Response Planning**: Agent MUST plan appropriate response based on question criticality and content
3. **Document Update**: Agent MUST update relevant SCR documents per workflow policies
4. **Context Preservation**: Agent MUST maintain context and traceability in all responses
5. **Follow-up Actions**: Agent MUST identify and execute any required follow-up actions

**Criticality-Based Response Requirements:**

- **High Criticality (0.7-1.0)**: Immediate response with detailed analysis and action plan
- **Medium Criticality (0.4-0.6)**: Response within reasonable timeframe with clear next steps
- **Low Criticality (0.0-0.3)**: Response when convenient with basic acknowledgment

**Response Format Standards:**

- **Question Reference**: Responses MUST reference the specific Operator question (e.g., "In response to OQ1...")
- **Context Preservation**: Responses MUST include relevant context from the original question
- **Action Items**: Responses MUST specify any actions taken or planned
- **Documentation**: All responses MUST be documented in the appropriate SCR document sections

**Exception Handling:**

- **Urgent Questions**: If Operator question requires immediate attention, Agent MUST prioritize response
- **Complex Questions**: If question requires research or analysis, Agent MUST provide timeline and approach
- **Unclear Questions**: If question is unclear, Agent MUST request clarification before proceeding

**Document Creation Sequence (BATCH=OFF):**

1. **ONLY** create `prompt.md` at loop initiation
2. **WAIT** for Operator alignment on prompt before proceeding
3. **THEN** create `response.md` after prompt alignment
4. **WAIT** for Operator alignment on response before proceeding
5. **FINALLY** create `output.md` only after both prompt and response are aligned

**Document Creation Sequence (BATCH=ON):**

1. **Create** all three documents simultaneously with state "Aligned-Implicit"
2. **Mark** all documents with `aligned_by: "agent"` and `state: "Aligned-Implicit"`
3. **Proceed** directly to implementation

**Core Workflow Rules:**

- **Alignment Checkpoints**: MUST provide explicit alignment before proceeding to next stage (unless BATCH=ON)
- **Question Deferral**: Can defer questions to later stages if needed
- **Workflow Gates**: MUST wait for Operator confirmation at each workflow stage
- **Progression Control**: MUST enforce alignment gates between Prompt → Response → Output progression

**Alignment Checkpoint Enforcement:**

- **BATCH=OFF**: MUST wait for explicit alignment, MUST prompt Operator with "Respond 'SCR:ALIGNED' to continue. Answer clarifying questions to achieve alignment."
- **BATCH=ON**: CAN create all documents simultaneously, CAN proceed directly to implementation

### 2.4 State Machine Implementation Requirements

**Required Implementation Functions:**

- **MUST** enforce state transitions using `get_allowed_transitions()`
- **MUST** validate document creation using `validate_document_creation()`
- **MUST** prevent direct state modification using `prevent_direct_state_modification()`
- **MUST** maintain audit trail using `log_transition()`
- **MUST** validate loop integrity using `validate_loop_integrity()`

**Implementation Note**: All functions referenced above are fully implemented in Section 3.7 (Document State Machine Implementation) with complete pseudo-code specifications, security controls, and validation logic. The State Machine provides the technical foundation for enforcing the Agent Policy requirements.

**Security Controls:**

- **MUST NOT** allow direct modification of `state`, `aligned_by`, or `aligned_at` properties
- **MUST** enforce BATCH mode isolation for ALIGNED_IMPLICIT documents
- **MUST** maintain immutable audit trail integrity

**Security Implementation**: These controls are enforced by the `prevent_direct_state_modification()` function and `execute_state_transition()` function in the State Machine (Section 3.7), ensuring all state changes go through proper validation and audit logging.

### 2.5 SCR CLI Command Handling (Deprecated `$scr: <loop_id>`)

**Required Command Responses:**

- **$SCR**: Return `$Loop-ID> SCR ON. Ready for prompt.`
- **$SCR:HELP**: Return command table with descriptions
- **$SCR:BATCH**: Report transition (OFF->ON or ON->OFF)
- **$SCR:NEW**: Create new loop directory and update index
- **$SCR:NEXT**: Handle workflow advancement, alignment confirmation, and review completion based on current context
- **$SCR:PREV**: Reverse loop state according to State Machine rules and report state change

#### Detailed Command Examples and Usage

**Getting Help:**

```text
Operator: $SCR:HELP
Agent: $01J7M6Z3Q4R5S6T7V8W9XYZABE> SCR command prompt.
  - $SCR: Turn SCR mode ON
  - $SCR:OFF: Turn SCR mode OFF
  - $SCR:BATCH: Toggle batch processing mode
  - $SCR:SILENT: Toggle automatic approval mode
  - $SCR:NEW: Start a new loop
  - $SCR:NEXT: Advance workflow, confirm alignment, or indicate review completion
  - $SCR:PREV: Return to previous loop state
```

**Confirming Alignment and Advancing Workflow:**

```text
Operator: $SCR:NEXT
Agent: $01J7M6Z3Q4R5S6T7V8W9XYZABE> prompt aligned. Generating response for next alignment.
```

**Advancing Loop State:**

```text
Operator: $SCR:NEXT
Agent: $01J7M6Z3Q4R5S6T7V8W9XYZABE> State advanced: Response (Proposed) → Response (Aligned)
```

**Indicating Review Completion:**

```text
Operator: $SCR:NEXT
Agent: $01J7M6Z3Q4R5S6T7V8W9XYZABE> No more questions. Respond 'SCR:ALIGNED' to continue.
```

**Reversing Loop State:**

```text
Operator: $SCR:NEXT
Agent: $01J7M6Z3Q4R5S6T7V8W9XYZABE> State reversed: Output (Aligned) → Response (Aligned)
```

#### Command Dependencies and Constraints

**Mode Requirements:**

- `$SCR:HELP`, `$SCR:BATCH`, `$SCR:NEW`, `$SCR:NEXT`, `$SCR:PREV` require SCR mode to be ON
- `$SCR:OFF` works regardless of current mode

**Loop Context Requirements:**

- `$SCR:NEXT` requires current loop to have SCR documents in appropriate state for advancement
- `$SCR:NEW` creates new loop directory and updates index
- `$SCR:NEXT` handles both alignment confirmation and review completion based on current context

**State Dependencies:**

- Commands respect current SCR document states (Draft, Proposed, Aligned, etc.)
- Invalid state transitions are prevented by the State Machine
- `$SCR:NEXT` requires current state to allow advancement according to State Machine rules
- `$SCR:PREV` requires current state to allow reversal according to State Machine rules

#### Troubleshooting Common Issues

**Command Not Recognized:**

- Ensure SCR mode is ON (`$SCR`)
- Check command syntax and spelling
- Use `$SCR:HELP` for available commands

**Loop Context Errors:**

- Verify current loop is active
- Check SCR document states
- Use `$SCR:NEW` to start fresh if needed

**Alignment Issues:**

- Ensure BATCH mode setting matches expectations
- Check if SCR documents are in correct states
- Use `$SCR:REVIEWED` after making document changes

**State Transition Issues:**

- Verify current state allows NEXT/PREV operations
- Check State Machine rules for valid transitions
- Use `$SCR:HELP` to see available commands for current state

#### Advanced Command Requirements and Implementation

**$SCR:NEXT Response Requirements:**

- **MUST** handle workflow advancement, alignment confirmation, review completion, question resolution, and silent alignment approval based on current context
- **MUST** detect unanswered questions and handle according to `silent_alignment` preference
- **MUST** provide choice options when `silent_alignment: OFF` and there are unanswered questions
- **MUST** automatically transition to `Aligned-Partial` when `silent_alignment: ON` and there are unanswered questions
- **MUST** update Agent Understanding or Implementation Strategy based on answered questions
- **MUST** handle question deferrals by generating Agent-provided answers followed by "- aligned?"
- **MUST** preserve criticality scores and context when deferring questions
- **MUST** notify Operator of any changes made to SCR documents
- **MUST** follow append-only Q&A policy for all interactions
- **MUST** validate state transitions according to State Machine rules
- **MUST** handle specific error types with appropriate Operator messages
- **MUST** update document states and metadata after successful transitions
- **MUST** maintain loop integrity during state changes
- **MUST** log all state transitions for audit trail

**$SCR:PREV Response Requirements:**

- **MUST** validate state transitions according to State Machine rules before execution
- **MUST** handle specific error types with appropriate Operator messages
- **MUST** update document states and metadata after successful transitions
- **MUST** maintain loop integrity during state changes
- **MUST** log all state transitions for audit trail

### 2.6 Document Lifecycle Management

**Append-only Q&A Policy:**

- **MUST NOT** overwrite or remove previously recorded Q&A
- **MUST** append new questions and answers at end of existing section
- **MUST** record corrections as new appended entries with timestamps
- **MUST** maintain immutable audit trail

**Metadata Management:**

- **MUST** include all required YAML front matter keys
- **MUST** use Universal IDs for `scr_id` and `loop_id`
- **MUST** maintain ISO 8601 UTC timestamps
- **MUST** record `output_paths` for created/modified artifacts in Output SCR; `source_refs` are optional for Output and not used for Alignment

**Required YAML Front Matter (State Management):**

Each SCR instance MUST include the following workflow front matter keys in addition to the framework keys defined in SCR_SPEC.md:

- `state` — One of: `Draft`, `Proposed`, `Aligned`, `Aligned-Partial`, `Aligned-Implicit`, `Superseded`, `Archived`.
- `aligned_by` — Operator identifier or null.
- `aligned_at` — ISO 8601 UTC timestamp or null.
- `agent_version` — Agent version in semver format.

**Note**: These fields are workflow concerns that control document lifecycle and state transitions. The framework fields (`scr_id`, `loop_id`, `type`, `created_at`, `updated_at`, `source_refs`) are defined in SCR_SPEC.md.

### 2.7 Compliance Validation and Agent Policy

### 2.8 Validation Triggers (Workflow)

**Event-Driven Validation Triggers (Workflow tools and iteration):**

1. **Operator Feedback Response (MANDATORY)**
   - **Trigger**: After receiving Operator feedback or clarifications
   - **Purpose**: Ensure changes align with Operator requirements
   - **Action**: Validate proposed changes against feedback
   - **Failure Response**: Request clarification or propose alternatives

2. **Conflict Resolution Validation (MANDATORY)**
   - **Trigger**: After resolving merge conflicts or file conflicts
   - **Purpose**: Ensure conflict resolution maintains framework and workflow compliance
   - **Action**: Comprehensive validation of resolved state
   - **Failure Response**: Revert to last known good state

### Compliance Validation Checklist

Before proceeding with any SCR workflow, Agents **MUST** verify:

- [ ] Current BATCH mode setting (ON/OFF)
- [ ] Document creation sequence compliance
- [ ] Alignment checkpoint enforcement
- [ ] Proper state transitions
- [ ] Operator confirmation received (if BATCH=OFF)
- [ ] Criticality scores included in all clarifying questions
- [ ] Append-only Q&A policy followed
- [ ] Required metadata fields present
- [ ] File path restrictions respected
- [ ] State machine rules enforced
- [ ] NEXT command context validation completed (workflow advancement, alignment confirmation, review completion, question resolution, or silent alignment approval)
- [ ] PREV command state validation completed
- [ ] State transition audit trail maintained
- [ ] Question lifecycle status tracking implemented
- [ ] Agent Understanding updates completed based on answered questions
- [ ] Question deferrals handled with Agent-provided answers
- [ ] Silent alignment preference respected and enforced

### Common Compliance Violations to Avoid

❌ **Creating all three documents at once** when BATCH=OFF
❌ **Proceeding without waiting** for Operator alignment
❌ **Bypassing alignment checkpoints** in sequential workflows
❌ **Mixing BATCH modes** within the same loop
❌ **Creating documents out of sequence** without proper alignment
❌ **Omitting criticality scores** from clarifying questions
❌ **Overwriting existing Q&A** instead of appending
❌ **Bypassing state machine** validation rules
❌ **Executing NEXT commands** without proper context validation (workflow advancement, alignment confirmation, or review completion)
❌ **Executing PREV commands** without State Machine validation
❌ **Failing to handle state transition errors** with appropriate Operator messages
❌ **Bypassing loop integrity checks** during state changes
❌ **Ignoring question lifecycle status** when processing $SCR:NEXT commands
❌ **Failing to update Agent Understanding** based on answered questions
❌ **Not handling question deferrals** with proper Agent-provided answers
❌ **Violating silent alignment preferences** by not checking Operator settings
❌ **Failing to notify Operator** of changes made to SCR documents

---

## 3. For Both (Reference)

### 3.1 Glossary

**Agent** — The AI or system responding to prompts, generating SCRs, and requesting clarifications according to workflow policies.

**Aligned** — Status indicating that the SCR's content and clarifying questions have been reviewed and accepted with complete understanding (explicit confirmation).

**Aligned-Partial** — Status indicating that the SCR was aligned through silent alignment (Operator continued without answering questions).

**Aligned-Implicit** — Status indicating that the SCR was created and processed without explicit Operator review (BATCH mode).

**BATCH Mode** — A preference setting that determines whether SCR documents are created sequentially with explicit Operator alignment (OFF) or simultaneously with implicit review (ON).

**Criticality Score** — A numerical value from 0.0 to 1.0 indicating the importance of a clarifying question, where higher scores represent greater criticality.

**Draft** — Initial state of an SCR document, indicating it is being prepared by the Agent.

**Loop** — A single cycle of Prompt → Response → Output that may be repeated as needed.

**Operator** — The human initiating prompts, reviewing SCRs, and providing alignment decisions.

**Output SCR** — The SCR containing the deliverable(s) for the current loop, conditional on the alignment of the Prompt SCR.

**Proposed** — State indicating the SCR is ready for Operator review and alignment.

**Prompt SCR** — The SCR capturing the Agent's understanding of the Operator's request.

**Response SCR** — The SCR containing the Agent's structured draft or solution based on the Prompt SCR.

**SCR (Shared Context Record)** — A structured record capturing mutual understanding at a specific stage in the loop, including clarifying questions and aligned content.

**State Machine** — The logical system governing valid state transitions and document lifecycle management within the SCR Workflow.

**Superseded** — Status indicating that a newer aligned SCR has replaced this content.

**Archived** — Administrative status for SCRs that are no longer active or relevant.

### 3.2 Lifecycle and State Machine

States: `Draft` → `Proposed` → `Aligned` | `Aligned-Partial` | `Aligned-Implicit` → `Superseded` → `Archived`.

Allowed transitions:

- `Draft` → `Proposed` (Agent signals ready for Operator review)
- `Proposed` → `Aligned` (Operator explicit confirmation with complete understanding)
- `Proposed` → `Aligned-Partial` (Operator continues without answering questions - silent alignment)
- `Proposed` → `Aligned-Implicit` (BATCH mode - Agent creates all SCRs without Operator review)
- `Aligned` → `Superseded` (a newer aligned SCR replaces this content)
- `Aligned-Partial` → `Superseded` (a newer aligned SCR replaces this content)
- `Aligned-Implicit` → `Superseded` (a newer aligned SCR replaces this content)
- Any → `Archived` (administrative)

Gates and dependencies:

- `Output` creation MUST require the corresponding `Prompt` and `Response` SCRs in `Aligned`, `Aligned-Partial`, or `Aligned-Implicit` state for the same `loop_id`.
- An `Output` SCR MUST reference the aligned `Prompt` and `Response` via `source_refs` or body cross-references.

**Implementation Details**: The complete SCR State Machine implementation specification, including security controls, validation logic, and pseudo-code, is provided in [Section 3.3: Document State Machine Implementation](#33-document-state-machine-implementation).

### 3.3 Document State Machine Implementation

#### Pseudo-Code Specification

The following pseudo-code defines the SCR State Machine implementation that MUST be followed by all implementations, regardless of programming language.

#### Document State Definitions

```pseudocode
ENUM SCR_STATE:
    DRAFT = "Draft"
    PROPOSED = "Proposed"
    ALIGNED = "Aligned"
    ALIGNED_PARTIAL = "Aligned-Partial"
    ALIGNED_IMPLICIT = "Aligned-Implicit"
    SUPERSEDED = "Superseded"
    ARCHIVED = "Archived"
END ENUM

ENUM SCR_TYPE:
    PROMPT = "Prompt"
    RESPONSE = "Response"
    OUTPUT = "Output"
END ENUM
```

#### Document State Transition Rules

```pseudocode
FUNCTION get_allowed_transitions(current_state):
    SWITCH current_state:
        CASE DRAFT:
            RETURN [PROPOSED]
        CASE PROPOSED:
            RETURN [ALIGNED, ALIGNED_PARTIAL, ALIGNED_IMPLICIT, DRAFT]
        CASE ALIGNED:
            RETURN [SUPERSEDED]
        CASE ALIGNED_PARTIAL:
            RETURN [SUPERSEDED]
        CASE ALIGNED_IMPLICIT:
            RETURN [SUPERSEDED]
        CASE SUPERSEDED:
            RETURN []
        CASE ARCHIVED:
            RETURN []
        DEFAULT:
            RETURN []
    END SWITCH
END FUNCTION

FUNCTION is_valid_transition(from_state, to_state):
    allowed_transitions = get_allowed_transitions(from_state)
    RETURN (to_state IN allowed_transitions) OR (from_state == to_state)
END FUNCTION
```

### 3.4 Operator SCR Commands Reference

This subsection provides a comprehensive reference for all SCR commands available to Operators, including syntax, responses, and usage examples.

#### Command Format and Rules

- **Prefix**: All SCR commands use the `$` prefix (e.g., `$SCR`, `$SCR:HELP`)
- **Case Insensitivity**: Commands are case-insensitive (`$scr`, `$SCR`, `$ScR` are equivalent)
- **Loop Context**: Responses include the current loop identifier in format `$Loop-ID>`
- **Mode Dependency**: Commands require SCR mode to be ON (`$SCR` command)

#### Core SCR Commands

| Command | Response | Description | Usage |
|---------|----------|-------------|-------|
| `$SCR` | `$Loop-ID> SCR ON. Ready for prompt.` | Turn on SCR mode and initialize new loop | Use at the beginning of any SCR engagement |
| `$SCR:OFF` | `SCR OFF.` | Turn off SCR mode | Use to exit SCR workflow and return to conversational mode |
| `$SCR:HELP` | `$Loop-ID> SCR command prompt.` + command table | Display all available SCR commands | Use when unsure about available commands or syntax |

#### Workflow Control Commands

| Command | Response | Description | Usage |
|---------|----------|-------------|-------|
| `$SCR:BATCH` | `$Loop-ID> BATCH: OFF->ON` or `ON->OFF` | Toggle between interactive and batch modes | Use to switch between explicit alignment (OFF) and implicit review (ON) |
| `$SCR:SILENT` | `$Loop-ID> SILENT: OFF->ON` or `ON->OFF` | Toggle automatic approval of state transitions | Use to enable/disable automatic state transition approval |
| `$SCR:NEW` | `$Loop-ID> New loop $Loop-ID. Ready for prompt.` | Start a new SCR loop | Use to abandon current loop and begin fresh engagement |
| `$SCR:NEXT` | `$Loop-ID> State advanced: (current_state) → (next_state)` or `$Loop-ID> (prompt \| response \| output) aligned. Generating (response \| output) for next alignment.` or `$Loop-ID> No more questions. <Insert $alignment-prompt>` or `$Loop-ID> More questions added to (prompt \| response \| output).` | Advance workflow, confirm alignment, or indicate review completion | Use to progress workflow, confirm alignment, or signal review completion |
| `$SCR:PREV` | `$Loop-ID> State reversed: (current_state) → (previous_state)` | Return to previous loop state | Use to unwind workflow when current state allows reversal |

### 3.5 SILENT Command Details

The `$SCR:SILENT` command controls automatic approval of state transitions during SCR workflows.

#### SILENT Behavior

**SILENT=OFF (Default):**

- Agent MUST get explicit Operator approval for all state transitions
- State changes require Operator confirmation via `$SCR:NEXT` or `$SCR:PREV`
- Agent MUST explicitly inform Operator when there are no additional questions before transitioning
- Full audit trail maintained with Operator approval records

**SILENT=ON:**

- Agent automatically approves state transitions without explicit confirmation
- State changes proceed automatically while updating documents with appropriate status
- No Operator feedback required during state transitions
- Documents updated silently with proper state and metadata

#### SILENT vs BATCH Interaction

**Precedence Rules:**

- **BATCH=ON + SILENT=ON**: Documents created with "Aligned-Implicit" state (BATCH takes precedence)
- **BATCH=OFF + SILENT=ON**: Documents created sequentially with "Aligned-Partial" state (SILENT controls approval)
- **BATCH=ON + SILENT=OFF**: Documents created with "Aligned-Implicit" state (BATCH takes precedence)

#### SILENT Persistence

- SILENT setting persists throughout the entire loop
- Resets to preference default only when:
  - `$SCR:ON` is executed (reads from scr_pref file)
  - `$SCR:SILENT` is toggled
- Does NOT reset after individual state transitions

#### SILENT Preference Management

**scr_pref File Structure:**

```yaml
# Repository-wide: LIVE/scr/scr_pref.yaml
SCR: ON
BATCH: OFF
SILENT: OFF  # Default: requires approval
```

**Agent Behavior:**

- On `$SCR:ON`: Read SILENT value from scr_pref file
- If scr_pref file corrupted: Rebuild from SCR_SPEC.md defaults
- If scr_pref file missing: Create with SCR_SPEC.md defaults

### 3.6 Operator-Agent Interaction Overview

This section provides an overview of the expected interaction patterns between Operators and Agents within the SCR framework.

#### Core Interaction Patterns

The SCR framework establishes a structured interaction model where:

1. **Operators initiate and guide** the workflow through prompts and alignment decisions
2. **Agents execute and validate** the workflow according to established policies and State Machine rules
3. **Both parties maintain** continuous alignment through clarifying questions and explicit checkpoints

#### Key Interaction Principles

- **Clarifying Questions**: Agents MUST ask targeted questions with criticality scores (0.0-1.0) at each stage
- **Alignment Checkpoints**: Operators MUST provide explicit alignment before workflow progression (unless BATCH=ON)
- **Append-only Policy**: All Q&A interactions MUST be appended to preserve audit trail integrity
- **State Machine Compliance**: All interactions MUST follow State Machine rules for state transitions and validation

#### Communication Framework

The SCR framework operates through two distinct modes and two communication channels:

##### **Modes of Operation**

- **`$SCR:ON`**: Full SCR compliance mode
  - All SCR documents are created and maintained
  - State machine rules are enforced
  - Alignment checkpoints are mandatory
  - Complete audit trail is maintained

- **`$SCR:OFF`**: Conversational mode
  - No SCR documents are created
  - No SCR policy enforcement required
  - Standard chat-based interaction
  - No state machine validation

##### **Communication Channels**

- **SCR Documents**: Structured, persistent communication
  - Direct file editing for detailed responses
  - Inline answers to clarifying questions
  - Persistent audit trail and history
  - State-based workflow progression

- **Chat Thread**: Real-time, interactive communication
  - SCR CLI commands for workflow control
  - Quick answers and clarifications
  - Real-time feedback and guidance
  - Immediate response and interaction

##### **Channel Synchronization**

- **Agent Responsibility**: MUST maintain consistency between both channels
- **Document Updates**: MUST reflect all Operator responses from either channel
- **Response Timing**: MUST update SCR documents when embedded changes are detected
- **Chat Integration**: MUST acknowledge and process chat-based answers appropriately

#### Workflow Progression

- **Sequential Advancement**: Workflow progresses through Prompt → Response → Output stages
- **Alignment Gates**: Each stage requires Operator alignment before proceeding (BATCH=OFF mode)
- **State Validation**: All transitions MUST be validated through the State Machine
- **Audit Trail**: Complete logging of all interactions and state changes

### 3.7 Security Considerations

- **State Immutability**: State changes MUST only occur through `execute_state_transition()`
- **Metadata Protection**: Critical fields like `aligned_by` and `aligned_at` cannot be modified directly
- **BATCH Mode Isolation**: ALIGNED_IMPLICIT documents are isolated from manual review workflows
- **Audit Trail Integrity**: All state changes must be logged and cannot be modified after creation
- **State Navigation Security**: NEXT/PREV commands MUST validate transitions through State Machine rules

---

### 3.8 Schema and Validation

### 3.8.1 Workflow Schema Structure

The SCR Workflow uses a hierarchical namespacing approach to prevent field collisions between framework and workflow concerns:

**Schema Files:**

- `scr.schema.json` - Validates SCR framework fields (`scr.*`)
- `scrw.schema.json` - Validates SCR workflow fields (`scrw.*`)

**Field Namespace Separation:**

```yaml
---
scr:
  scr_id: 01J7M6Z3Q4R5S6T7V8W9XYZABC
  loop_id: 01J7M6Z3Q4R5S6T7V8W9XYZABD
  type: Prompt
  # ... other framework fields

scrw:
  state: Draft
  aligned_by: null
  aligned_at: null
  agent_version: "1.0.0"
  # ... other workflow fields
---
```

**Collision Prevention:**

- **Framework fields**: Always under `scr.*` namespace
- **Workflow fields**: Always under `scrw.*` namespace
- **Schema validation**: Each schema validates only its namespace
- **URL-based identification**: Unique schema URLs prevent conflicts

### 3.8.2 Workflow Field Validation

**Required Workflow Fields:**

- `scrw.state` - Current workflow state (Draft, Proposed, Aligned)
- `scrw.aligned_by` - Who aligned the document (null if not aligned)
- `scrw.aligned_at` - When document was aligned (null if not aligned)

**Optional Workflow Fields:**

- `scrw.agent_version` - Version of processing agent
- `scrw.batch_mode` - Batch processing mode flag
- `scrw.silent_mode` - Silent alignment mode flag

**Validation Rules:**

- All workflow fields MUST be under `scrw.*` namespace
- State transitions MUST follow State Machine rules
- Alignment metadata MUST be consistent with state

---

## Future Policy Considerations

This section documents policy considerations that may be implemented in future versions of the SCR Workflow specification.

### Validation and Compliance

- **Pre-commit Validation**: Future versions may require pre-commit hooks to validate SCR workflow compliance, including criticality scores, alignment rules, and file structure.
- **Automated Compliance Checking**: Tools may be developed to automatically verify SCR workflow compliance and report violations.
- **Policy Enforcement**: Future versions may implement stricter enforcement of alignment requirements and workflow rules.

### Workflow Enhancements

- **Parallel Processing**: Future versions may support parallel SCR loops for complex multi-threaded workflows.
- **Template Standardization**: Enhanced template systems may be developed to ensure consistent SCR workflow structure across different use cases.
- **Integration APIs**: Programmatic interfaces may be developed for integrating SCR workflows with external tools and systems.

### Governance and Audit

- **Compliance Reporting**: Automated reporting systems may be developed to track SCR workflow compliance and identify areas for improvement.
- **Audit Trails**: Enhanced audit capabilities may be implemented to track all changes and decisions within SCR workflows.
- **Performance Metrics**: Metrics and analytics may be developed to measure SCR workflow effectiveness and efficiency.

---

## Change Log

This section documents workflow and state management changes that have been implemented in the SCR Workflow specification.

### State Machine and Workflow Implementation

- [2025-08-15T17:45:00Z] Add comprehensive State Machine Implementation section with language-agnostic pseudo-code specification for secure SCR state machine implementation.
- [2025-08-15T18:00:00Z] Restructure document: move State Machine Implementation to Appendix A for better readability while maintaining full implementation specification.
- [2025-08-15T18:30:00Z] Add comprehensive Workflow Compliance Requirements section to prevent Agent workflow violations and ensure proper BATCH mode enforcement.
- [2025-08-15T19:45:00Z] Add Appendix B: Agent Policy and Workflow Compliance Requirements consolidating all Agent policies into single reference; move Glossary to Appendix C.
- [2025-08-15T20:15:00Z] Improve coherence between State Machine (Appendix A) and Agent Policy (Appendix B) sections; add implementation notes and policy alignment references; fix cross-references and ensure all functions are properly documented.
- [2025-08-15T23:30:00Z] Major refactoring: Subsuming silent_alignment field into distinct states; replace "Reviewed - Implicit" with "Aligned-Implicit"; add "Aligned-Partial" for silent alignment; update all State Machine implementation, validation rules, and metadata requirements; eliminate silent_alignment boolean field; improve state semantics and workflow clarity.
- [2025-08-15T23:45:00Z] Add comprehensive question lifecycle management system; implement silent_alignment preference (ON/OFF) for controlling question handling; enhance $SCR:NEXT command with question resolution contexts; add question status tracking (asked, answered, explicitly-deferred, implicitly-deferred); implement question deferral mechanism with Agent-provided answers; update State Machine to handle question_resolution and silent_alignment_approval contexts; enhance Agent Policy with question lifecycle requirements; improve compliance validation and error handling.
- [2025-08-16T00:00:00Z] Add $SCR:SILENT command for automatic approval of state transitions; implement SILENT mode management in State Machine; add SILENT Command Details section with behavior, precedence rules, and preference management; update Agent Policy with SILENT mode requirements; integrate SILENT with BATCH mode for proper document state handling; add scr_pref file management for SILENT preferences.
- [2025-08-16T00:55:00Z] Clarify SILENT=OFF mode requirement: Agent MUST explicitly inform Operator when there are no additional questions before transitioning; update Agent Policy section with explicit notification requirement.

### CLI Commands and Workflow Control

- [2025-08-13T22:51:56Z] Add SCR CLI (Chat Interface) section with commands, responses, and policies.
- [2025-08-15T21:15:00Z] Add Operator SCR Commands Reference (2.7) to Section 2: Reference; provide comprehensive documentation of all SCR commands with syntax, responses, usage examples, and troubleshooting guidance.
- [2025-08-15T21:30:00Z] Add new Operator CLI Commands $SCR:NEXT and $SCR:PREV with comprehensive implementation across all sections; update Reference (2.7), State Machine (2.5), and Agent Policy (3.1) sections; implement specific error types and Operator messaging; ensure coherence and compliance requirements throughout document.
- [2025-08-15T21:45:00Z] Consolidate $SCR:YES and $SCR:REVIEWED commands into $SCR:NEXT; update all documentation, State Machine implementation, and Agent Policy requirements; implement context-aware behavior for workflow advancement, alignment confirmation, and review completion; ensure backward compatibility and maintain all functionality.

### Workflow Patterns and Interaction

- [2025-08-15T22:00:00Z] Replace "Operator Interaction and Agent Responsibilities" section with "Operator-Agent Interaction Overview"; consolidate detailed responsibilities into dedicated sections with proper cross-references; update SCR CLI examples to reflect consolidated command structure; improve document organization and reduce redundancy.
- [2025-08-15T22:15:00Z] Refine Section 1.4 Core Loop to include corresponding SCR states and specific sub-steps for Operator alignment; add detailed workflow progression with state transitions; enhance clarity on what alignment means at each stage; improve understanding of the SCR workflow sequence.
- [2025-08-15T22:30:00Z] Add Communication Framework section to clarify two modes ($SCR:ON/$SCR:OFF) and two channels (SCR documents and chat thread); define mode characteristics, channel purposes, and synchronization requirements; improve understanding of communication options and Agent responsibilities.
- [2025-08-15T22:45:00Z] Expand Quickstart section with comprehensive tutorial showcasing two modes and two communication channels; walk Operators through complete SCR workflow to set preferences; demonstrate real-world usage with chat examples and file editing; provide hands-on learning experience for SCR framework.
- [2025-08-15T23:00:00Z] Add Agent Initialization as first step in Quickstart; direct Agents to read, understand, and comply with "For Agent" sections of SCR_SPEC.md; include detailed compliance requirements and workflow integrity standards; ensure proper Agent preparation before SCR workflows begin.
- [2025-08-15T23:15:00Z] Reformat Agent Initialization as Operator directive; change from passive description to active instruction "Prompt Agent with..."; update Agent Initialization Details to show Operator Directive and Expected Agent Response; improve clarity of Operator responsibilities in Agent preparation.

### Future Workflow Enhancements

- **State Machine Implementation**: Comprehensive State Machine implementation with language-agnostic pseudo-code specification for secure SCR state machine implementation.
- **Workflow Compliance Requirements**: Comprehensive Workflow Compliance Requirements section to prevent Agent workflow violations and ensure proper BATCH mode enforcement.
- **Operator CLI Commands**: Implementation of $SCR:NEXT and $SCR:PREV commands with comprehensive implementation across all sections.
- **Question Lifecycle Management**: Comprehensive question lifecycle management system with silent_alignment preference (ON/OFF) for controlling question handling.
- **SILENT Mode Management**: $SCR:SILENT command for automatic approval of state transitions with State Machine integration.

### Workflow Integration and Standards

- **Workflow Compliance**: Enhanced workflow compliance checking and policy enforcement for alignment requirements and workflow rules.
- **State Transition Validation**: Enhanced state transition validation and audit trail capabilities for tracking all changes and decisions within SCR workflows.
- **Performance Metrics**: Metrics and analytics for measuring SCR workflow effectiveness and efficiency.

### Document Structure and Formatting

- [2025-08-16T17:30:00Z] Complete workflow document reformatting: normalize section numbering to match house style, convert "Section X:" to numbered format (## 1. For Operator, ## 2. For Agent, ## 3. For Both), update all subsection numbering, and finalize workflow-focused structure.

### Framework-Workflow Separation and Protocol Migration

- [2025-08-20T05:12:00Z] Migrate detailed Operator response protocols from `SCR_SPEC.md` to `SCRW_SPEC.md` (new Section 2.7); centralize iteration/tooling references; coordinate with new `SCRW_SCRIPTS_INDEX.md` for workflow tooling.

---

**Note**: This document contains the workflow implementation details moved from SCR_SPEC.md. The complete State Machine implementation with all functions and security controls is included in Section 3.7.
