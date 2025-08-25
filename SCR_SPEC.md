# SCR Framework Specification
<!-- markdownlint-disable MD013 MD036 -->

**GLOBAL POLICY SOURCE** - This document contains all Agent policies and requirements that must remain in working memory. For implementation details and tool usage, refer to SCR_IMPL.md.

Created: 2025-08-13T19:01:46Z
Updated: 2025-08-21T00:01:34Z
Status: DRAFT
Version: 2.1.0

---

## 1. For Operator

Framework overview, principles, and basic usage

### 1.1 What is SCR?

SCR (Shared Context Record) is a framework that supports alignment between human Operators and AI Agents through structured document creation and content requirements, enabling transparency and traceability in collaborative workflows.

**Core Benefit**: Early alignment prevents downstream misalignment and reduces wasted effort.

### 1.2 Key SCR Principles

**Core Principle:**
"Establish alignment early and maintain alignment continuously."

**Why This Matters:**
Misalignment between Operators and Agents compounds exponentially throughout complex workflows, leading to wasted effort and poor outcomes. SCR transforms reactive course-correction into proactive alignment maintenance.

**Key Principles:**

1. **Early Alignment Prevents Downstream Misalignment**
   - Small misunderstandings early in a workflow can compound into major problems later
   - The cost of early alignment is always less than the cost of downstream misalignment

2. **Continuous Alignment Maintains Workflow Integrity**
   - Alignment is not a one-time event but an ongoing process
   - Each workflow stage requires explicit confirmation and validation

3. **Structured Communication Ensures Traceability**
   - Every decision and clarification is documented and preserved
   - Complete audit trail maintains context throughout the workflow

4. **Proactive Prevention Beats Reactive Correction**
   - SCR focuses on preventing misalignment rather than fixing problems after they occur
   - Structured checkpoints catch issues before they compound

### 1.3 How to Use SCR Framework

#### 1.3.1 Get started with SCR Framework

1. **Initialize Agent**: Prompt Agent as follow

   ```bash
   Read, understand, and comply with all framework requirements in SCR_SPEC.md before proceeding with any SCR framework usage.
   ```

2. **Enable SCR Framework**: Preface your prompt to engage the SCR Framework in Alignment mode

   ```bash
   $scr: <operator prompt>
   ```

3. **Review and Align**: after $scr: prompt, review the generated Alignment SCR and optionally answer Agent's clarifying questions (with criticality scores 0.0-1.0). No implementation occurs during `$scr:`.

4. **Confirm Alignment**: Communicate your updates in the Alignment document for the Agent to implement with updated context during execution phases.

5. **Review Deliverables**: Check final output and provide feedback.

### 1.4 How to Personalize SCR Framework

**Framework Customization Options:**

The SCR Framework is designed to be flexible and adaptable to different Operator preferences and workflow needs. While the core structure remains consistent, you can personalize your experience through several mechanisms.

### 1.5 Operator Preferences

Supported keys (see Reference §3.4 for details, defaults, and examples):

- `SCR`
- `document_detail`
- `question_depth`
- `scr_id_format`
- `timestamp_format`

### 1.6 Available Framework Tools

The SCR Framework provides tools for SCR document generation and validation:

- **scr.py**: Generates Alignment SCRs for `$scr:`. Supports reading the raw prompt from an argument, `--prompt-file`, or stdin; and `--fill` to pre-populate sections from JSON/YAML. Supports external templates via `--template`, env `TEMPLATE_PATH`, or `LIVE/scr/scr_pref.yaml` (`alignment_template_path` | `template_path`); falls back to internal skeleton. Prints created path, `scr_id`, and Agent Next Actions. Diagnostics: `--doctor`, `--version`, optional `--debug`.
- **validate_scr.py**: Validates SCR documents against framework schema
- **deploy_scr.py**: Creates distribution packages for framework deployment

For generation/validation usage details, see SCR_IMPL.md.

- **scr_id_format: ULID** - Use ULID format for SCR instance identifiers
- **timestamp_format: YYYY-MM-DDTHH:MM:SS.sssZ** - ISO 8601 format with milliseconds

**Setting Preferences:** See Reference §3.4.

**Getting Started with Personalization:**

1. **Start Simple**: Begin with default settings to understand the framework
2. **Identify Pain Points**: Note areas where the default behavior doesn't match your needs
3. **Adjust Preferences**: Modify settings based on your workflow requirements
4. **Iterate and Refine**: Use feedback from completed loops to improve settings
5. **Share Best Practices**: Document successful configurations for team adoption

<!-- Workflow preferences are out of scope for this framework specification. -->

### 1.7 For More Information

**Technical Details:**

- **Document Structure**: See Section 3.5 for implementation and validation rules
- **Agent Requirements**: See Section 2.1 for framework-scoped agent responsibilities
- **File Structure**: See Section 3.2 for storage and layout details

---

## 2. For Agent

Framework-scoped responsibilities and defaults

### 2.1 Scope and Non-Goals

This section defines framework policies for SCR document generation only. Implementation details and tool usage for generation are indexed in SCR_IMPL.md.

### 2.2 Generation Responsibilities

- MUST generate Alignment SCRs for `$scr:` following Section 3.5 (Alignment) structure and Section 3.3/3.10 schema rules
- MUST include criticality scores (0.0-1.0) for all clarifying questions
- MUST include Agent assumed answers for all clarifying questions using the A-numbered format under each question (see Section 3.5.6)
- MUST keep Q&A append-only (do not overwrite prior entries)
- MUST update `updated_at` when modifying content or metadata
- MUST use Universal IDs (ULID/UUIDv4) and ISO 8601 UTC timestamps (Section 3.8)

*For detailed tool usage workflows and implementation procedures, see SCR_IMPL.md*

### 2.2 Operator Prompt Handling

**`$scr: <operator prompt>` Command (Alignment Mode):**

- MUST generate a single Alignment SCR (no implementation) at a flat path: `LIVE/scr/<scr_id>_align.md`
- MUST include required sections defined in Section 3.5 (Alignment)
- MUST include criticality scores and assumed answers using Q/A hierarchical numbering (Q1 → A1, Q1.1 → A1.1)
- MUST update repository index at `LIVE/scr/index.md`

### 2.3 Document Relationships

- Alignment SCRs SHOULD NOT reference other SCRs directly within the body. External references belong in body “Agent Contexts”.

### 2.4 Output Defaults

- Proposed outputs are documented in the Alignment doc under “Proposed Output Details”; no artifacts are created during `$scr:`.

### 2.5 Expected Agent Response

Agent MUST acknowledge and confirm compliance with framework document structure, schema, and validation standards when generating SCR documents.

<!-- Section removed: Agent Behavior Expectations (covered by declarative policies in §2.2 and §3.5.6). -->

<!-- Section removed: Operator Question and Feedback Handling (workflow; out of scope). -->

### 2.8 Tool Usage Requirements

Out of scope for framework policy; see `SCR_IMPL.md` for generation tooling details.

### 2.9 Framework Validation Requirements

- Maintain policy compliance with SCR_SPEC.md at all times
- Keep strict content separation: policy in `SCR_SPEC.md`, implementation in `SCR_IMPL.md`
- Ensure cross-reference integrity (links resolve and are bidirectional)
- Preserve document integrity (no duplication/overlap)
\- Validate before and after any framework file changes and verify cross-references

<!-- Section 2.10 removed; see Reference §3.7.1 for validation triggers. -->

*For detailed validation implementation workflows and technical procedures, see SCR_IMPL.md*

---

## 3. Reference

Framework specifications, document structure, and supporting information

### 3.1 Glossary

**Agent** — The AI or system responding to prompts, generating SCRs, and requesting clarifications.

**Criticality Score** — A numerical value from 0.0 to 1.0 indicating the importance of a clarifying question, where higher scores represent greater criticality.

**Operator** — The human initiating prompts, reviewing SCRs, and providing alignment decisions.

**Alignment SCR** — The single-document SCR produced by `$scr:` that captures intent, contexts, implementation strategy, proposed outputs, and clarifying Q/A; no implementation occurs.

**SCR (Shared Context Record)** — A structured record capturing mutual understanding at a specific stage, including clarifying questions and aligned content.

### 3.2 Canonical Storage and Layout

**Storage Structure (v2 Alignment):**

- SCR instances MUST be stored as Markdown files with YAML front matter.
- Alignment SCRs created by `$scr:` MUST live under `LIVE/scr/` with a flat filename convention: `LIVE/scr/<scr_id>_align.md`.

**Configuration and Index Files:**

- A repository-wide index MUST be maintained at `LIVE/scr/index.md` listing Alignment docs with status (Preview/Implement) and last update time.
- New Alignment entries created via `tools/scr.py` are inserted at the top of the "Alignment Documents (Preview/Implement)" list.
- Repository-wide preferences MUST be stored at `LIVE/scr/scr_pref.yaml` as defined in Section 1.5 (Operator Preferences).

**Preference-Driven Paths:**

- The `scr_id_format` preference determines identifier formats used in filenames
- The `timestamp_format` preference affects timestamp formatting in file metadata

### 3.3 YAML Front Matter Specification

This section defines all YAML front matter fields for SCR documents, including mandatory and optional framework fields.

#### 3.3.1 Field Overview

**Mandatory Framework Fields (Alignment):**

- `scr_id` — Unique Universal ID for the SCR instance
- `type` — Document type. For Alignment docs: `Alignment`.
- `created_at` — ISO 8601 UTC timestamp of document creation
- `updated_at` — ISO 8601 UTC timestamp of last modification

**Optional Framework Fields:**

(None for Alignment-only framework scope.)

#### 3.3.2 Field Specifications

**`scr_id`**

- **Type**: String
- **Format**: Universal ID (ULID preferred, UUIDv4 allowed)
- **Purpose**: Unique identifier for the SCR instance
- **Validation**: Must match Universal ID standard (see Section 3.8)
- **Example**: `01J7M6Z3Q4R5S6T7V8W9XYZABC`

**`type`**

- **Type**: String
- **Values**: `Alignment`
- **Purpose**: Identifies the SCR document type and role
- **Validation**: Must be one of the allowed values
- **Example**: `Alignment`

**`created_at`**

- **Type**: String
- **Format**: ISO 8601 UTC timestamp
- **Purpose**: Records when the SCR was first created
- **Validation**: Must be valid ISO 8601 UTC format
- **Example**: `2025-08-13T00:00:00Z`

**`updated_at`**

- **Type**: String
- **Format**: ISO 8601 UTC timestamp
- **Purpose**: Records when the SCR was last modified
- **Validation**: Must be valid ISO 8601 UTC format
- **Example**: `2025-08-13T00:00:00Z`

#### 3.3.3 YAML Front Matter Structure

YAML front matter MUST appear at the top of the file, delimited by `---` lines. All mandatory fields MUST be present. Optional fields MAY be included as needed.

**Timestamp Authority**: The `created_at` and `updated_at` values in the YAML front matter are the authoritative timestamps for SCR instances. Markdown header timestamps (if present) are advisory only.

**Example Structure (Alignment)**:

```yaml
---
scr:
  scr_id: 01J7M6Z3Q4R5S6T7V8W9XYZABC
  type: Alignment
  created_at: 2025-08-20T00:00:00Z
  updated_at: 2025-08-20T00:00:00Z
---
```

<!-- Section removed: Targeted/Referenced Deliverables (legacy-centric). -->

### 3.4 Operator Preferences & Personalization

This section provides the canonical reference for Operator preferences and personalization of the framework.

**Preference Keys**

- `SCR`
  - Purpose: Enable/disable the SCR Framework
  - Values: `true` | `false`
  - Default: `true`

- `document_detail`
  - Purpose: Controls document verbosity
  - Values: `concise` | `normal` | `verbose`
  - Default: `verbose`

- `question_depth`
  - Purpose: Maximum follow-up clarification levels
  - Values: `2` | `3` | `unlimited`
  - Default: `unlimited`
  - Note: Uses hierarchical numbering (Q1, Q1.1, Q1.1.1, ...)

- `scr_id_format`
  - Purpose: Identifier format for `scr_id`
  - Values: `ULID` | `UUIDv4`
  - Default: `ULID`

- `timestamp_format`
  - Purpose: Timestamp format used in SCR YAML
  - Values: ISO 8601 format string
  - Default: `YYYY-MM-DDTHH:MM:SS.sssZ`

**Non-Configurable Behaviors**

- Question numbering is hierarchical when `question_depth > 1`.

**Preference File Structure (Repository-wide)**

```yaml
# LIVE/scr/scr_pref.yaml
---
SCR: true
document_detail: verbose
question_depth: unlimited
scr_id_format: ULID
timestamp_format: YYYY-MM-DDTHH:MM:SS.sssZ
```

**Preference Hierarchy**

- Repository preferences provide global defaults
- Framework defaults apply when no preferences are specified

**Getting Started**

- For a quick-start orientation, see Section 1.6 “Getting Started with Personalization”.

### 3.5 SCR Document Structure and Content Requirements

This section defines the mandatory and optional content structure for each SCR document type, ensuring consistency and completeness across all SCR implementations.

#### 3.5.1 Document Purpose and Structure Role

Each SCR document type serves a specific purpose in the document structure and plays a distinct role in ensuring alignment between Operators and Agents.

Alignment focuses the Agent on alignment (intent, context, strategy, and proposed outputs) without performing implementation.

#### 3.5.2 Document Structure Standards

**Required Sections (Alignment)**: Alignment SCRs MUST include the following sections in the specified order:

1. **YAML Front Matter** (Section 3.3)
2. **Raw Operator Prompt**
3. **Agent Rewrite of Prompt**
4. **Agent Contexts**
5. **Implementation Strategy**
6. **Proposed Output Details**
7. **Agent Clarifying Questions**

**Section Ordering**: Sections MUST appear in the order listed above. Additional sections MAY be added after the required sections.

**Formatting Standards**:

- Use ATX-style headers (`# Section Name`)
- Maintain consistent heading hierarchy
- Use bullet points for lists and questions
- Include criticality scores for all clarifying questions

Note: Regardless of the tool used, the resulting document MUST comply with the structure and content requirements above.

#### 3.5.3 Alignment SCR Structure

**Required Sections and Content**:

```markdown
# Raw Operator Prompt
[Complete, unmodified Operator request]

# Agent Rewrite of Prompt
[Agent’s distilled, precise restatement of the Operator request]

# Agent Contexts
- [Context unit 1 — brief description] (link-to-source)
- [Context unit 2 — brief description] (link-to-source)

# Implementation Strategy
[Detailed plan, methodology, or approach for addressing the request]

# Proposed Output Details
[Anticipated artifacts and expected output_paths description]

# Agent Clarifying Questions
- Q1 [0.X]: [Question text]
  A1: [Agent assumed answer]
- Q1.1 [0.X]: [Follow-up question]
  A1.1: [Agent assumed answer]
- Q2 [0.X]: [Question text]
  A2: [Agent assumed answer]
```

Agent Contexts requirements:

- Each context unit MUST be independently understandable without opening the source link.
- Each context unit MUST include:
  - A concise title or identifier
  - A standalone summary (1–3 sentences) of the relevant information
  - Why this context is relevant to the prompt (1 sentence)
  - A link to the reference source (repo-relative path or external URL). Robust/permalink is NOT required
  - Optional: retrieved_at (ISO 8601 UTC) for external URLs
- Context units MUST be prioritized and ordered by criticality (highest first). Include an optional criticality annotation per unit if helpful.

Proposed Output Details requirements:

- Use a bulleted list only (no tables) enumerating intended artifacts.
- For each intended artifact, include:
  - Artifact name and repo-relative path (e.g., `scr-framework/SCR_SPEC.md`)
  - A one-sentence rationale for inclusion
- The list MUST remain within intended scope.
- No implementation occurs during `$scr:`; these are proposed outputs only.

<!-- Legacy Response/Output structures removed in Alignment-only framework. -->

#### 3.5.4 Clarifying Questions Format

**Standard Format (Alignment)**:

```markdown
# Agent Clarifying Questions
- Q1 [0.70]: [Question text]
  A1: [Agent assumed answer]
- Q1.1 [0.55]: [Follow-up question]
  A1.1: [Agent assumed answer]
```

Requirements:

- All questions MUST include criticality scores with two decimals (e.g., [0.70])
- Q/A MUST be visually nested: the answer line is indented under its corresponding question; sub-questions (e.g., Q1.1) are at the same indentation as their parent question, and their answers (A1.1) are indented under them
- All answers MUST use A-numbering mirroring the Q-numbering hierarchy (Q1 → A1, Q1.1 → A1.1)

**Criticality Scoring**:

- **0.0-0.3**: Low criticality - helpful but not essential
- **0.4-0.6**: Medium criticality - important for quality
- **0.7-1.0**: High criticality - essential for success

**Question Requirements**:

- All questions MUST include criticality scores
- All questions MUST include Agent assumed answers using the A-numbering format
- Questions MUST be specific and actionable
- Questions MUST be numbered sequentially with hierarchical notation when applicable (Q1, Q1.1, Q2, etc.)

#### 3.5.7 Operator Feedback Format

**Standard Format**:

```markdown
# Operator Feedbacks and Questions
- Q1: [Operator's answer or feedback]
- Q2: [Operator's answer or feedback]
```

**Feedback Requirements**:

- Feedback MUST correspond to numbered questions
- Feedback MUST be clear and actionable
- Additional questions from Operator MAY be included

### 3.6 Minimal Examples

#### Alignment SCR (example)

```markdown
---
scr:
  scr_id: 01J7MZ3Q4R5S6T7V8W9XYZABC
  type: Alignment
  created_at: 2025-08-20T00:00:00Z
  updated_at: 2025-08-20T00:00:00Z
---

# Raw Operator Prompt
Adopt a single Alignment document for `$scr:` and update the specification accordingly.

# Agent Rewrite of Prompt
Define and adopt a single Alignment SCR type for `$scr:`, specify required sections and storage path.

# Agent Contexts
- SCR_SPEC.md (current) — Framework roles and document structures (`scr-framework/SCR_SPEC.md`)

# Implementation Strategy
1. Update SCR_SPEC.md to v2.1.
2. Define Alignment structure and storage.
3. Update schema to include `type: Alignment`.
4. Update index format.

# Proposed Output Details
- Documentation — `scr-framework/SCR_SPEC.md`: Update to v2.1 with Alignment definitions
- Schema — `scr-framework/schemas/scr.schema.json`: Confirm `type: Alignment`
- Index — `LIVE/scr/index.md`: Add Alignment section/status

# Agent Clarifying Questions
- Q1 [0.90]: Should any non-Alignment structures remain?
  A1: No; Alignment-only.
- Q2 [0.60]: Keep criticality scores for all questions?
  A2: Yes
```

<!-- Legacy Response/Output examples removed. -->

---

### 3.7 Validation Notes

#### 3.7.1 Validation Triggers (Reference)

- Pre-change: Before modifying any framework files under `scr-framework/`
- Post-change: After modifying any framework files under `scr-framework/`
- Cross-reference: After any content change, verify all links resolve bidirectionally
- External changes: When external processes modify framework files, revalidate

- Pre-commit checks for SCR instances are deferred. Future checks SHOULD validate presence and format of required front matter and timestamp format.
- Documents created by `tools/scr.py` include authoritative YAML timestamps (`scr.created_at`, `scr.updated_at`) and follow the canonical layout, which aligns with repository validation and pre-commit expectations.

---

### 3.8 Identifiers and Universal ID Standard

Universal ID requirement:

- `scr_id` MUST be a Universal ID using one of the following formats:
  - ULID (preferred): 26-character Crockford Base32, uppercase, excluding I, L, O, U.
    - Regex: `^[0-9A-HJKMNP-TV-Z]{26}$`
  - UUIDv4 (allowed): canonical lowercase hex with hyphens.
    - Regex: `^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$`

Filesystem considerations:

- Alignment docs use flat filenames: `LIVE/scr/<scr_id>_align.md`.

Examples:

```text
LIVE/scr/01J7M6Z3Q4R5S6T7V8W9XYZABC_align.md
```

---

<!-- Section removed: Source Mapping (low value after legacy removal). -->

## Enhancements for Consideration

This section documents policy considerations that may be implemented in future versions of the SCR Framework specification.

### Document Structure and Validation

- **Enhanced Document Validation**: Future versions may implement stricter validation of SCR document structure, content requirements, and metadata completeness.
- **Template Standardization**: Enhanced template systems may be developed to ensure consistent SCR document structure across different use cases and organizations.
- **Automated Compliance Checking**: Tools may be developed to automatically verify SCR document compliance and report violations of framework requirements.

### Framework Extensibility

- **Custom Document Types**: Future versions may support extensible document types beyond the core Prompt/Response/Output structure.
- **Enhanced Metadata**: Additional metadata fields may be standardized for specific use cases and integration requirements.
- **Versioning Support**: Enhanced versioning capabilities may be implemented for SCR documents and framework specifications.

### Integration and Standards

- **External Tool Integration**: APIs and interfaces may be developed for integrating SCR framework with external documentation and project management tools.
- **Industry Standards**: SCR framework may be aligned with industry standards for document management and traceability.
- **Cross-Platform Support**: Enhanced support for different platforms and environments may be implemented.

---

### 3.10 Schema and Validation

#### 3.10.1 Framework Schema Structure

The SCR Framework validates framework fields using a single schema and namespace.

**Schema File:**

- `scr.schema.json` - Validates SCR framework fields (`scr.*`)

#### 3.10.2 Framework Field Validation

**Required Framework Fields:**

- `scr.scr_id` - Unique identifier for the SCR document
- `scr.type` - Type of SCR document: `Alignment`
- `scr.created_at` - Timestamp when document was created
- `scr.updated_at` - Timestamp when document was last updated

**Optional Framework Fields:**

(None)

**Validation Rules:**

- All framework fields MUST be under `scr.*` namespace
- Required fields MUST be present and properly formatted
- Timestamps MUST follow ISO 8601 format
- IDs MUST follow ULID or UUIDv4 patterns

---

### 3.11 Alignment SCR Template (Appendix)

The following copy-paste template provides a complete Alignment SCR skeleton. It uses placeholder tokens and inline comments for guidance. Replace all bracketed placeholders before saving.

```markdown
---
scr:
  scr_id: [[ULID]]
  type: Alignment
  created_at: [[YYYY-MM-DDTHH:MM:SSZ]]
  updated_at: [[YYYY-MM-DDTHH:MM:SSZ]]
---

# Raw Operator Prompt
<!-- Include the complete, unmodified Operator request -->
[[PASTE_ORIGINAL_PROMPT]]

# Agent Rewrite of Prompt
<!-- Precise restatement of the request with clarified scope -->
[[AGENT_REWRITE]]

# Agent Contexts
<!-- Each unit must be independently understandable and include a source link -->
- [[TITLE_1]] — [[1–3 sentence standalone summary]]. Why relevant: [[1 sentence]] (link: [[repo-relative-or-URL]])
- [[TITLE_2]] — [[1–3 sentence standalone summary]]. Why relevant: [[1 sentence]] (link: [[repo-relative-or-URL]])

# Implementation Strategy
<!-- Detailed plan/methodology; no implementation during $scr: -->
[[STRATEGY_OVERVIEW]]

## Constraints and Non‑Goals [General]
<!-- Explicit boundaries, hard limits, and out-of-scope items. -->
[[CONSTRAINTS_NON_GOALS]]

## Terminology & Disambiguation [General]
<!-- Define ambiguous or overloaded terms for this context. -->
[[TERMINOLOGY]]

## Change Control & Escalation [General]
<!-- Criteria for re-alignment, scope changes, or escalation. -->
[[CHANGE_CONTROL]]

## Risks & Assumptions [General]
<!-- Key assumptions and risks with brief mitigations. -->
[[RISKS_ASSUMPTIONS]]

## Non‑Functional Requirements [Specific]
<!-- Performance, latency, resource limits, or other non-functional aspects (omit if N/A). -->
[[NON_FUNCTIONAL_REQUIREMENTS]]

# Proposed Output Details
<!-- Bulleted list only: artifact + repo-relative path + one-sentence rationale -->

## Acceptance Criteria & Definition of Done [General]
<!-- Clear, verifiable conditions for success. -->
[[ACCEPTANCE_CRITERIA]]

## Style & Format Requirements (paths, schemas, lint/tests) [General]
<!-- File naming, formatting, schema/lint/test requirements. -->
[[STYLE_REQUIREMENTS]]

## Evaluation Plan (metrics, test cases, thresholds) [Specific]
<!-- How outputs will be measured/tested (omit if N/A). -->
[[EVALUATION_PLAN]]

- [[Artifact Name]] — `[[repo/path.ext]]`: [[rationale]]
- [[Artifact Name]] — `[[repo/path.ext]]`: [[rationale]]

# Other Considerations

## Context Provenance & Freshness [General]
<!-- Freshness/validity windows and update policy for context. -->
[[CONTEXT_PROVENANCE]]

## Safety/Privacy Constraints [General]
<!-- Policy/privacy boundaries relevant to the work. -->
[[SAFETY_PRIVACY]]

# Agent Clarifying Questions
<!-- Two-decimal criticalities; answers nested under their questions. -->
- Q1 [0.70]: [[Question text]]
  A1: [[Agent assumed answer]]
- Q1.1 [0.55]: [[Follow-up question]]
  A1.1: [[Agent assumed answer]]
- Q2 [0.60]: [[Question text]]
  A2: [[Agent assumed answer]]
```

## Change Log

This section documents framework and document structure changes that have been implemented in the SCR Framework specification.

### Framework Foundation and Structure

- [2025-08-13T19:01:46Z] Initial draft created.
- [2025-08-13T19:03:23Z] Fix ordered list prefixes to satisfy MD029; update timestamp; remove trailing blank line.
- [2025-08-13T20:27:09Z] Add normative sections (Conformance, Canonical storage, Front matter, Examples, Validation notes); document file layout and agent/operator behaviors.
- [2025-08-14T00:26:41Z] Add explicit append-only policy for Clarifying Questions and Answers; update timestamp.
- [2025-08-15T02:10:00Z] Add criticality scoring requirements to Alignment Rules, Agent Responsibilities, and Operator Interaction sections; improve document coherence and consistency.
- [2025-08-15T16:40:00Z] Add Implementation Strategy under Response Key Fields; update timestamp.
- [2025-08-15T17:00:00Z] Resolve policy conflicts: clarify SCR modes (ON/OFF for engagement switching), make index.md mandatory, add Future Policy Considerations section.
- [2025-08-15T18:40:00Z] Integrate comprehensive misalignment context into Executive Summary and Overview sections, including concrete examples and framework comparison table.
- [2025-08-15T19:00:00Z] Convert Definitions section to Glossary and move to Appendix B for better document organization.
- [2025-08-15T20:45:00Z] Restructure document into two major sections: For Operator (Section 1) and Reference (Section 3); reorganize content by audience and purpose for improved usability.
- [2025-08-15T21:00:00Z] Add Quickstart section (1.3) to Section 1: For Operator; provide immediate actionable steps and essential commands for Operators to get started with SCR; update section numbering throughout Section 1.

### Document Structure and Content Requirements

- [2025-08-16T02:00:00Z] Replace "Why is SCR Needed?" with "Key SCR Principles" section (1.2); establish core principle "Establish alignment early and maintain alignment continuously"; add four key principles explaining early alignment, continuous alignment, structured communication, and proactive prevention; improve framework understanding by stating principles before implementation details.
- [2025-08-16T01:45:00Z] Add comprehensive Document Purpose and Structure Role section (3.5.1); explain why each SCR document type exists, what it accomplishes, when it's used, and its structure role; improve understanding of document purpose beyond just structure requirements.
- [2025-08-16T01:20:00Z] Add comprehensive SCR Document Structure and Content Requirements section (3.5); define mandatory and optional sections for each document type; establish formatting standards and content requirements; provide complete examples with proper structure; improve clarity on document organization and consistency.
- [2025-08-16T00:15:00Z] Restructure document sections: renumber Reference to Section 3 with subsections 3.1-3.9; move Future Policy Considerations to meta-footer; create clean section structure with logical grouping; improve document organization and navigation.

### Major Refactoring and Separation

- [2025-08-16T16:30:00Z] Major refactoring: Separate SCR_SPEC.md into framework focus and create SCRW_SPEC.md for workflow focus; move workflow content (CLI commands, state management, lifecycle) to SCRW_SPEC.md; reorganize Future Policy Considerations for framework vs workflow focus; complete major content migration for SCR/SCRW separation.
- [2025-08-16T17:00:00Z] Complete framework reformatting: normalize section numbering, remove workflow commands, update cross-references, clean up workflow terminology, and finalize framework-only focus.
- [2025-08-16T18:00:00Z] Complete framework cleanup: add framework-scoped For Agent section, remove workflow preferences, renumber Reference to Section 3 with cross-reference updates, simplify overview content, and finalize framework-only focus.

### Schema and Namespace Implementation

- [2025-08-16T18:30:00Z] Implement hierarchical namespacing: rename `scr_docs.schema.json` to `scr.schema.json`, create `scrw.schema.json` for workflow fields, implement `scr.*` and `scrw.*` namespace separation to prevent field collisions, update all YAML examples in documentation to use new namespace structure, add comprehensive schema documentation to both SCR_SPEC.md and SCRW_SPEC.md.

### v1.0.0 Release - Production Ready

- [2025-08-19T01:39:48Z] **v1.0.0 RELEASE**: Complete framework validation and production readiness. Added Agent assumption requirements for clarifying questions, integrated new_loop.py automation, comprehensive schema validation, and quality assurance. Framework is now production-ready for external distribution and use.

### Tool Usage Requirements Enhancement

- [2025-08-20T05:30:00Z] Refactor "For Agent" to generation-only: add Scope/Non-Goals, consolidate generation responsibilities, keep Expected Agent Response concise.
- [2025-08-20T05:10:00Z] Move all `$scr: <loop_id>` and iteration tool references to `SCRW_SPEC.md`/`SCRW_SCRIPTS_INDEX.md`; scope this document to generation, structure, and validation of SCR documents.
- [2025-08-20T04:45:00Z] Move SILENT mode references to `SCRW_SPEC.md`; update Section 1.6 note to avoid mentioning SILENT in framework spec.

### v2.0.0 Alignment Mode

- [2025-08-20T20:45:00Z] Introduce single Alignment SCR for `$scr:`; no implementation during `$scr:`. Define required sections (Raw Operator Prompt, Agent Rewrite of Prompt, Agent Contexts, Implementation Strategy, Proposed Output Details, Agent Clarifying Questions). Update clarifying question format to Q/A hierarchical numbering with assumed answers. Define flat storage path `LIVE/scr/<scr_id>_align.md`. Update schema guidance to include `type: Alignment` and make `loop_id` optional for Alignment. Update index requirements to list Alignment docs with status (Preview/Implement). Legacy Prompt/Response/Output retained for backward compatibility and marked deprecated for new work.
