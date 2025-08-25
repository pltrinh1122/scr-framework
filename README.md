# SCR Framework

Created: 2025-08-13T23:56:08Z
Updated: 2025-08-14T00:02:18Z

---

## Schema

- `schemas/scr_docs.schema.json`: JSON Schema for SCR document front matter fields as defined in `scr-framework/SCR_SPEC.md`.
- Enforcement: loose (allows additionalProperties). Validates required keys and types.

## Usage

- Validate SCR instance front matter by extracting YAML front matter and checking against the JSON Schema (tooling to be wired later per VIBE_CODING).
