---
scr:
  scr_id: [[ULID]]
  type: Alignment
  created_at: [[YYYY-MM-DDTHH:MM:SSZ]]
  updated_at: [[YYYY-MM-DDTHH:MM:SSZ]]
  
  
  
---

<!-- markdownlint-disable MD013 MD025 MD041 -->
# Alignment SCR Template (v2.0)

This file mirrors the canonical template in `SCR_SPEC.md` Appendix (3.11). The Appendix is the source of truth.

## Raw Operator Prompt
<!-- Include the complete, unmodified Operator request -->
[[PASTE_ORIGINAL_PROMPT]]

## Agent Rewrite of Prompt
<!-- Precise restatement of the request with clarified scope -->
[[AGENT_REWRITE]]

## Agent Contexts
<!-- Each unit must be independently understandable and include a source link -->
- [[TITLE_1]] — [[1–3 sentence standalone summary]]. Why relevant: [[1 sentence]] (link: [[repo-relative-or-URL]])
- [[TITLE_2]] — [[1–3 sentence standalone summary]]. Why relevant: [[1 sentence]] (link: [[repo-relative-or-URL]])

## Implementation Strategy
<!-- Detailed plan/methodology; no implementation during $scr: -->
[[STRATEGY_OVERVIEW]]

### Constraints and Non‑Goals [General]
<!-- Explicit boundaries, hard limits, and out-of-scope items. -->
[[CONSTRAINTS_NON_GOALS]]

### Terminology & Disambiguation [General]
<!-- Define ambiguous or overloaded terms for this context. -->
[[TERMINOLOGY]]

### Change Control & Escalation [General]
<!-- Criteria for re-alignment, scope changes, or escalation. -->
[[CHANGE_CONTROL]]

### Risks & Assumptions [General]
<!-- Key assumptions and risks with brief mitigations. -->
[[RISKS_ASSUMPTIONS]]

### Non‑Functional Requirements [Specific]
<!-- Performance, latency, resource limits, or other non-functional aspects (omit if N/A). -->
[[NON_FUNCTIONAL_REQUIREMENTS]]

## Proposed Output Details
<!-- Bulleted list only: artifact + repo-relative path + one-sentence rationale -->

### Acceptance Criteria & Definition of Done [General]
<!-- Clear, verifiable conditions for success. -->
[[ACCEPTANCE_CRITERIA]]

### Style & Format Requirements (paths, schemas, lint/tests) [General]
<!-- File naming, formatting, schema/lint/test requirements. -->
[[STYLE_REQUIREMENTS]]

### Evaluation Plan (metrics, test cases, thresholds) [Specific]
<!-- How outputs will be measured/tested (omit if N/A). -->
[[EVALUATION_PLAN]]

- [[Artifact Name]] — `[[repo/path.ext]]`: [[rationale]]
- [[Artifact Name]] — `[[repo/path.ext]]`: [[rationale]]

## Other Considerations

### Context Provenance & Freshness [General]
<!-- Freshness/validity windows and update policy for context. -->
[[CONTEXT_PROVENANCE]]

### Safety/Privacy Constraints [General]
<!-- Policy/privacy boundaries relevant to the work. -->
[[SAFETY_PRIVACY]]

## Agent Clarifying Questions
<!-- Two-decimal criticalities; answers nested under their questions. -->
- Q1 [0.70]: [[Question text]]
  A1: [[Agent assumed answer]]
- Q1.1 [0.55]: [[Follow-up question]]
  A1.1: [[Agent assumed answer]]
- Q2 [0.60]: [[Question text]]
  A2: [[Agent assumed answer]]
