# SCR Framework Implementation Reference
<!-- markdownlint-disable MD013 -->

**CACHEABLE REFERENCE** - This document contains implementation details and tool usage workflows.

**IMPORTANT**: For core policies and requirements, always refer to [SCR_SPEC.md](../SCR_SPEC.md) as the authoritative source.

**Usage Pattern**:

- Reference this document for implementation details
- Return to SCR_SPEC.md for policy compliance
- Maintain working memory of core requirements

---

## Quick Reference (Navigation & Commands)

### Document Navigation

| Section | Purpose | Key Information |
|---------|---------|-----------------|
| [Quick Reference](#quick-reference-navigation--commands) | Navigation hub and command summary | Common operations, error handling, best practices |
| [Tool Reference](#tool-reference) | Individual tool documentation | scr.py, validate_scr.py, deploy_scr.py usage |
| [Workflow Reference](#workflow-reference) | Process workflows and sequences | Document creation, validation, deployment flows |
| [Error Handling Reference](#error-handling-reference) | Error codes and recovery | F0-F10, V1-V6, deployment error scenarios |
| [Configuration Reference](#configuration-reference) | Configuration management | CLI options, environment variables, config files |
| [Integration Guide](#integration-guide-best-practices) | Best practices and maintenance | Coherence maintenance, file organization |

### Common Operations Quick Guide

| Operation | Tool | Command | Purpose |
|-----------|------|---------|---------|
| **Create Alignment SCR** | `scr.py` | `python3 tools/scr.py "<prompt>"` | Generate new Alignment document |
| **Update Existing SCR** | `scr.py` | `python3 tools/scr.py --fill <file> --scr-id <id>` | Update existing Alignment with new content |
| **Validate Document** | `validate_scr.py` | `python3 scr-framework/scripts/validate_scr.py <path>` | Validate SCR document structure |
| **Batch Validation** | `validate_scr.py` | `python3 scr-framework/scripts/validate_scr.py --batch <dir>` | Validate all SCR files in directory |
| **Deploy Framework** | `deploy_scr.py` | `python3 scr-framework/scripts/deploy_scr.py` | Create distribution package |

### Error Code Quick Reference

| Error Type | Codes | Tool | Quick Recovery |
|------------|-------|------|----------------|
| **Configuration Errors** | F0-F4 | `scr.py` | Check permissions, run `--doctor` |
| **Index/Update Errors** | F5-F8 | `scr.py` | Verify file paths, check permissions |
| **Input/Template Errors** | F9-F10 | `scr.py` | Validate input, check template syntax |
| **Validation Errors** | V1-V6 | `validate_scr.py` | Fix YAML syntax, verify schema compliance |
| **Deployment Errors** | Various | `deploy_scr.py` | Check artifacts, verify paths |

### Configuration Quick Reference

| Configuration Type | Location | Priority | Example |
|--------------------|----------|----------|---------|
| **CLI Options** | Command line | Highest | `--template <path>`, `--doctor` |
| **Environment Variables** | System/user env | High | `TEMPLATE_PATH`, `SCR_DEBUG` |
| **User Config File** | `LIVE/scr/scr_pref.yaml` | Medium | YAML configuration with defaults |
| **Internal Defaults** | Embedded code | Lowest | Fallback values when config missing |

### Quick Action Guides

#### **Need to create a new SCR document?**

1. **Quick Start**: `python3 tools/scr.py "Your prompt here"`
2. **With Template**: `python3 tools/scr.py --template ./custom.md "Your prompt"`
3. **From File**: `python3 tools/scr.py --prompt-file ./prompt.txt`

#### **Need to validate existing documents?**

1. **Single File**: `python3 scr-framework/scripts/validate_scr.py path/to/file.md`
2. **Batch Check**: `python3 scr-framework/scripts/validate_scr.py --batch ./scr-framework/`
3. **Verbose Output**: Add `--verbose` flag for detailed diagnostics

#### **Need to deploy the framework?**

1. **Auto Version**: `python3 scr-framework/scripts/deploy_scr.py`
2. **Custom Output**: `python3 scr-framework/scripts/deploy_scr.py --output-dir ./packages`
3. **Version Override**: `python3 scr-framework/scripts/deploy_scr.py --version 2.1.0`

#### **Troubleshooting common issues?**

1. **Configuration Issues**: Run `python3 tools/scr.py --doctor`
2. **Permission Problems**: Check `LIVE/scr/` directory permissions
3. **Template Issues**: Verify template path and syntax
4. **Validation Errors**: See [Error Handling Reference](#error-handling-reference)

### Cross-Reference Matrix

| Section | Related Sections | Key Dependencies |
|---------|------------------|------------------|
| **Tool Reference** | Error Handling, Configuration | Error codes, CLI options, config files |
| **Workflow Reference** | Error Handling, Configuration | Error scenarios, config precedence |
| **Error Handling** | Tool Reference, Configuration | Tool-specific errors, config validation |
| **Configuration** | Tool Reference, Error Handling | CLI options, error recovery |
| **Integration Guide** | All sections | Best practices, maintenance procedures |

### Quick Links by Task

#### **Document Creation & Management**

- **Tool Reference - scr.py** - Main document generation tool
- **Workflow Reference - Alignment Creation** - Creation process details
- **Configuration Reference - CLI Options** - Available command options

#### **Validation & Quality Assurance**

- **Tool Reference - validate_scr.py** - Document validation tool
- **Error Handling Reference - Validation Errors** - Common validation issues
- **Configuration Reference - Validation Settings** - Validation configuration

#### **Deployment & Distribution**

- **Tool Reference - deploy_scr.py** - Framework deployment tool
- **Workflow Reference - Framework Deployment** - Deployment process
- **Configuration Reference - Output Settings** - Deployment configuration

#### **Configuration & Customization**

- [Configuration Reference](#configuration-reference) - Complete configuration guide
- [Environment Variables](#environment-variables) - System-level configuration
- [Configuration File Format](#configuration-file-format) - YAML configuration structure

#### **Troubleshooting & Maintenance**

- [Error Handling Reference](#error-handling-reference) - Complete error guide
- [Configuration Reference - Error Handling](#configuration-validation-and-error-handling) - Config error recovery
- [Integration Guide - Coherence Maintenance](#coherence-maintenance) - Maintenance procedures

---

## Tool Reference

**Quick Navigation**: scr.py • validate_scr.py • deploy_scr.py

### scr.py Tool

#### scr.py Purpose and Usage

**Purpose**: Generates Alignment SCRs for `$scr:` with canonical structure and index update.

**Command Pattern:**

```bash
python3 tools/scr.py "<operator prompt>"
python3 tools/scr.py --fill <yaml_file> "<operator prompt>"
python3 tools/scr.py --prompt-file <file_path> [--fill <yaml_file>]
python3 tools/scr.py --fill <yaml_file> --scr-id <existing_scr_id>
```

#### scr.py Parameters

- `"<operator prompt>"` - Raw operator request (required for creation)
- `--fill <yaml_file>` - Pre-populate sections from YAML/JSON
- `--scr-id <existing_scr_id>` - SCR ID for updating existing Alignment (required with --fill for updates)
- `--prompt-file <file_path>` - Read prompt from file instead of argument
- `--template <path>` - Use external template (highest precedence)
- `--doctor` - Show resolved configuration
- `--version` - Display version
- `--debug` - Enable debug output

**Complete Configuration Options**: See [Configuration Reference](#configuration-reference) for all CLI options, environment variables, and configuration file settings.

#### scr.py Safety Guarantees

- Atomic writes (temp + rename) for Alignment and index
- Backups prior to in‑place edits; no destructive edits outside `LIVE/scr/`
- Idempotent indexing (no duplicate entries); never overwrite existing Alignment
- Read-only operation for configuration file creation; never modifies existing files

**Related Documentation**:

- [Alignment Creation Workflow](#alignment-creation) - Complete document creation process
- [scr.py Error Scenarios](#scrpy-error-scenarios) - Error handling and recovery procedures
- [Configuration Reference](#configuration-reference) - CLI options and configuration management

### validate_scr.py Tool

#### validate_scr.py Purpose and Usage

**Purpose**: Validates SCR documents against framework schema requirements with comprehensive error reporting.

**Command Pattern:**

```bash
python3 scr-framework/scripts/validate_scr.py <path>
python3 scr-framework/scripts/validate_scr.py --batch <directory>
python3 scr-framework/scripts/validate_scr.py --verbose <path>
python3 scr-framework/scripts/validate_scr.py --version
```

#### validate_scr.py Parameters

- `<path>` - Single file to validate (required for validation)
- `--batch <directory>` - Validate all SCR files in directory
- `--verbose` - Show detailed validation output and statistics
- `--version` - Display tool version and exit

**Complete Configuration Options**: See [Configuration Reference](#configuration-reference) for all CLI options, environment variables, and configuration file settings.

#### validate_scr.py Key Capabilities

- YAML front matter validation
- ULID format validation for `scr_id`
- ISO 8601 UTC timestamp validation
- SCR type validation (Alignment)
- Batch validation for multiple files

#### validate_scr.py Validation Rules

- `scr_id`: 26-character ULID format
- `type`: Must be Alignment (v2)
- `timestamps`: ISO 8601 UTC format (YYYY-MM-DDTHH:MM:SSZ)
- `YAML front matter`: Must start/end with ---
- `Required sections`: Alignment sections per SCR_SPEC §3.5

#### validate_scr.py Safety Guarantees

- Read-only operation; never modifies or deletes files
- Comprehensive error reporting with actionable suggestions
- Batch validation with statistics and success rate calculation
- Graceful handling of malformed YAML and missing files

**Related Documentation**:

- [Document Validation Workflow](#document-validation) - Complete validation process and best practices
- [validate_scr.py Error Scenarios](#validate_scrpy-error-scenarios) - Validation error handling and recovery
- [Configuration Reference](#configuration-reference) - Validation configuration and environment settings

### deploy_scr.py Tool

#### deploy_scr.py Purpose and Usage

**Purpose**: Creates distribution packages for SCR framework deployment with comprehensive validation and metadata generation.

**Command Pattern:**

```bash
python3 scr-framework/scripts/deploy_scr.py
python3 scr-framework/scripts/deploy_scr.py --output-dir <dir> --version <version>
python3 scr-framework/scripts/deploy_scr.py --output-dir ./packages --version 2.1.0
python3 scr-framework/scripts/deploy_scr.py --version-flag
```

#### deploy_scr.py Parameters

- `--output-dir <dir>` - Output directory for packages (default: ./dist)
- `--version <version>` - Override auto-detected version
- `--version-flag` - Display tool version and exit
- No arguments: Use auto-detected version and default output directory

**Complete Configuration Options**: See [Configuration Reference](#configuration-reference) for all CLI options, environment variables, and configuration file settings.

#### deploy_scr.py Build Precedence

1. Version detection from SCR_SPEC.md (or CLI override)
2. Required file validation (SCR_SPEC.md, schemas, tools)
3. File content validation using validate_scr.py
4. Manifest and README generation
5. ZIP package creation with metadata

#### deploy_scr.py Safety Guarantees

- Non-destructive operation; never overwrites existing packages
- Comprehensive validation before packaging
- Automatic backup of existing packages with timestamp
- Detailed error reporting with recovery suggestions

**Related Documentation**:

- [Framework Deployment Workflow](#framework-deployment) - Complete deployment process and best practices
- [deploy_scr.py Error Scenarios](#deploy_scrpy-error-scenarios) - Deployment error handling and recovery
- [Configuration Reference](#configuration-reference) - Deployment configuration and output settings

#### deploy_scr.py Key Capabilities

- Automated package creation with version detection
- Comprehensive file validation and dependency checking
- Manifest generation with build metadata
- Maintains repository directory structure
- ZIP archive creation for easy distribution

#### deploy_scr.py Package Contents

- `scr-framework/SCR_SPEC.md` (core specification)
- `scr-framework/schemas/scr.schema.json` (validation schema)
- `MANIFEST.md` (package metadata)
- `README.md` (installation instructions)
- `build_info.json` (build metadata)

---

## Workflow Reference

**Quick Navigation**: [Alignment Creation](#alignment-creation) • [Document Validation](#document-validation) • [Framework Deployment](#framework-deployment)

### Alignment Creation

#### Alignment Creation Trigger

- `$scr: <operator prompt>` issued
- Append/update when the Alignment exists and Operator requests additions

#### Alignment Creation Golden Path with Validation

```mermaid
sequenceDiagram
    participant O as Operator
    participant A as Agent
    participant S as scr.py
    participant V as validate_scr.py
    participant F as File System

    Note over O,A: Phase 1: Initial Alignment Creation
    O->>A: $scr: <operator prompt>
    A->>S: Execute scr.py with prompt
    
    S->>S: Check configuration file exists
    S->>F: Create scr_pref.yaml with defaults if missing
    S->>S: Generate scr_id (ULID)
    S->>F: Write <scr_id>_align.md with template
    S->>S: Execute: validate_scr.py <file_path>
    S->>V: Subprocess call to validate_scr.py
    V->>S: Return validation result (exit code 0)
    S->>F: Append entry to index.md
    
    Note over S,F: Index coherence: Entry added at top of Alignment Documents section with proper formatting and status
    
    S->>A: Print final output
    Note over A: [STDOUT] Created Alignment: LIVE/scr/<scr_id>_align.md<br/>scr_id: <scr_id><br/>Agent Next Actions:<br/>- Open: LIVE/scr/<scr_id>_align.md<br/>- Populate all sections per embedded Agent cues<br/>- Do not implement; alignment content only
    
    Note over A: Phase 2: Complete Alignment with --fill
    A->>A: Read template + analyze cues
    A->>S: --fill additions.yaml --scr-id <scr_id>
    
    S->>F: Read and merge additions into <scr_id>_align.md
    S->>S: Execute: validate_scr.py <file_path>
    S->>V: Subprocess call to validate_scr.py
    V->>S: Return validation result (exit code 0)
    
    S->>A: Print completion status
    Note over A: [STDOUT] Updated: LIVE/scr/<scr_id>_align.md
```

#### Alignment Creation Error Handling Scenarios

**Creation and Update Errors**: See [Error Handling Reference](#error-handling-reference) for complete details:

- **Configuration and File Creation**: F0-F4 (configuration, alignment creation, validation)
- **Index and Update Operations**: F5-F8 (index updates, concurrency, validation)
- **Input and Template Issues**: F9-F10 (prompt input, template rendering)

**Common Error Patterns**:

- **Exit Codes**: 0 (warning, continues), 1 (failure), 2 (input error), 3 (concurrency)
- **Recovery Strategy**: All errors include specific system actions and user actions
- **Fallback Behavior**: Embedded templates, default configurations, manual procedures

**Related Documentation**:

- [scr.py Tool Reference](#scrpy-tool) - Tool parameters, safety guarantees, and usage patterns
- [Configuration Reference](#configuration-reference) - CLI options, templates, and environment settings
- [Integration Guide](#integration-guide-best-practices) - Best practices for document creation workflows

### Document Validation

#### Document Validation Trigger

- Pre-change and post-change on any `scr-framework/` edits (see SCR_SPEC §3.7.1)
- CI/pre-commit; before packaging
- After cross-reference-affecting changes

#### Document Validation Golden Path with Validation

**Sequence Diagram: `validate_scr.py`**

```mermaid
sequenceDiagram
    participant A as Agent
    participant V as validate_scr.py
    participant F as File System

    A->>V: validate_scr.py <path>
    V->>F: Read file content
    V->>V: Parse YAML front matter
    V->>V: Validate schema
    V->>V: Check sections
    V->>A: Print: pass/fail + diagnostics
```

#### Document Validation Error Handling Scenarios

**Validation Errors**: See [Error Handling Reference](#error-handling-reference) for complete details:

- **Single File Validation**: V1-V4 (file access, YAML parsing, schema validation, structure compliance)
- **Batch Validation**: V5-V6 (directory access, mixed results)

**Validation Process**:

- **Exit Code**: 1 (validation failure)
- **Reporting**: Detailed error messages with line numbers and specific issues
- **Recovery**: Fix identified issues and re-run validation until all files pass

**Related Documentation**:

- [validate_scr.py Tool Reference](#validate_scrpy-tool) - Tool parameters, validation rules, and capabilities
- [Configuration Reference](#configuration-reference) - Validation configuration and batch processing settings
- [Integration Guide](#integration-guide-best-practices) - Best practices for quality assurance workflows

### Framework Deployment

#### Framework Deployment Trigger

- Release packaging; distribution build; publishing artifacts

#### Framework Deployment Golden Path with Validation

**Sequence Diagram: `deploy_scr.py`**

```mermaid
sequenceDiagram
    participant A as Agent
    participant D as deploy_scr.py
    participant F as File System
    participant V as validate_scr.py

    A->>D: deploy_scr.py [--options]
    D->>F: Check required files
    D->>V: Validate framework files
    D->>F: Create output directory
    D->>F: Generate manifest
    D->>F: Create ZIP package
    D->>A: Print: package paths + manifest
```

#### Framework Deployment Error Handling Scenarios

**Deployment Errors**: See [Error Handling Reference](#error-handling-reference) for complete details:

- **Build Process Errors**: Missing artifacts, lint/validation failures, filesystem/permission issues
- **Recovery Strategies**: Early abort, file integrity preservation, detailed error reporting

**Deployment Principles**:

- **Exit Code**: Non-zero on any failure
- **Safety**: Never overwrite existing packages without backup
- **Diagnostics**: Comprehensive error reporting with specific file/line information

**Related Documentation**:

- [deploy_scr.py Tool Reference](#deploy_scrpy-tool) - Tool parameters, build precedence, and package contents
- [Configuration Reference](#configuration-reference) - Deployment configuration and output directory settings
- [Integration Guide](#integration-guide-best-practices) - Best practices for framework distribution workflows

---

## Error Handling Reference

**Quick Navigation**: scr.py Errors • validate_scr.py Errors • deploy_scr.py Errors • Common Patterns

### scr.py Error Scenarios

#### Configuration and File Creation Errors (F0-F4)

##### F0: Configuration file creation failures

- **Description**: Cannot create configuration file (permissions/directory access)
- **Exit Code**: 0 (continues with default behavior)
- **System Action**: Print warning message; fall back to empty preferences; continue with Alignment creation
- **User Action**: Check directory permissions, ensure `LIVE/scr/` is writable; tool continues to work
- **Recovery**: Tool continues operation with defaults

##### F1: Alignment file creation failures

- **Description**: Cannot create Alignment file (path/permissions/template)
- **Exit Code**: 1 (write/validation failure)
- **System Action**: Print ERROR/HINT; show `--doctor`; fall back to embedded template if external fails
- **User Action**: Check permissions, verify template path, run `--doctor` for diagnostics
- **Recovery**: Fix permissions or template path, retry operation

##### F2: Partial/empty write issues

- **Description**: Partial/empty write (missing YAML front matter or size=0)
- **Exit Code**: 1 (write/validation failure)
- **System Action**: Delete incomplete file, retry once; if still fails, do not update index
- **User Action**: Check disk space, verify template integrity, retry with simpler input
- **Recovery**: Ensure adequate disk space, simplify input, retry

##### F3: Duplicate file conflicts

- **Description**: Duplicate `scr_id`/file exists
- **Exit Code**: 1 (write/validation failure)
- **System Action**: Do not overwrite; emit existing path
- **User Action**: Use different prompt or check existing file, delete if appropriate
- **Recovery**: Review existing file, modify prompt, or remove duplicate

##### F4: Post-creation validation failures

- **Description**: Post-create validation fails
- **Exit Code**: 1 (write/validation failure)
- **System Action**: Run `validate_scr.py`; keep file, do not index; print validator errors
- **User Action**: Fix validation errors in created file, re-run `validate_scr.py` until pass
- **Recovery**: Address validation errors, re-validate file

#### Index and Update Errors (F5-F8)

##### F5: Index write failures

- **Description**: Index write fails
- **Exit Code**: 1 (write/validation failure)
- **System Action**: Keep created Alignment; emit exact index insertion snippet/instructions
- **User Action**: Manually insert the provided snippet into `LIVE/scr/index.md`
- **Recovery**: Manual index update with provided snippet

##### F6: Concurrent update conflicts

- **Description**: Concurrent/stale update (mtime changed)
- **Exit Code**: 3 (concurrency/stale edit detected)
- **System Action**: Print divergence; write proposed edits to a temp file for manual merge; do not clobber Alignment
- **User Action**: Review temp file, manually merge changes, or resolve conflict with git
- **Recovery**: Manual merge or conflict resolution

##### F7: Update write failures

- **Description**: Update write fails (permissions/space)
- **Exit Code**: 1 (write/validation failure)
- **System Action**: Original remains intact; print diagnostics
- **User Action**: Check permissions, free disk space, retry update
- **Recovery**: Fix permissions/space, retry update

##### F8: Post-update validation failures

- **Description**: Post-update validation fails
- **Exit Code**: 1 (write/validation failure)
- **System Action**: Keep updated file; print validator errors and revert hint (backup or git restore)
- **User Action**: Fix validation errors or restore from backup/git as suggested
- **Recovery**: Fix validation errors or revert to backup

#### Input and Template Errors (F9-F10)

##### F9: Missing/empty prompt input

- **Description**: Missing/empty prompt input
- **Exit Code**: 2 (input/template/config error)
- **System Action**: Exit with usage guidance (arg/`--prompt-file`/stdin examples)
- **User Action**: Provide valid prompt input using suggested methods
- **Recovery**: Provide proper input via CLI argument, file, or stdin

##### F10: Template render errors

- **Description**: Template render error
- **Exit Code**: 2 (input/template/config error)
- **System Action**: Fall back to embedded template; print chosen template; if fallback fails, abort with `--doctor` output
- **User Action**: Fix template syntax, check template path, or use `--doctor` for configuration issues
- **Recovery**: Fix template or use embedded template fallback

**Related Documentation**:

- [scr.py Tool Reference](#scrpy-tool) - Tool parameters and safety guarantees
- [Alignment Creation Workflow](#alignment-creation) - Complete document creation process
- [Configuration Reference](#configuration-reference) - Template configuration and troubleshooting

### validate_scr.py Error Scenarios

#### Single File Validation Errors (V1-V4)

##### V1: File access issues

- **Description**: File not found or unreadable
- **Exit Code**: 1 (validation failure)
- **System Action**: Print file path error; suggest path correction or file creation
- **User Action**: Check file path, ensure file exists, verify permissions
- **Recovery**: Correct file path, create missing file, fix permissions

##### V2: YAML parsing errors

- **Description**: YAML front matter parse errors
- **Exit Code**: 1 (validation failure)
- **System Action**: Show line numbers and specific YAML syntax errors; suggest minimal fixes
- **User Action**: Fix YAML syntax, ensure proper --- delimiters, check indentation
- **Recovery**: Correct YAML syntax, validate delimiters and formatting

##### V3: Schema validation failures

- **Description**: Schema validation failures
- **Exit Code**: 1 (validation failure)
- **System Action**: List missing/invalid keys with links to SCR_SPEC §3.5/§3.10; show expected format
- **User Action**: Add missing required fields, correct field formats, reference SCR_SPEC for requirements
- **Recovery**: Add required fields, correct data types, follow SCR_SPEC

##### V4: Document structure compliance issues

- **Description**: Document structure compliance failures
- **Exit Code**: 1 (validation failure)
- **System Action**: Identify missing required sections; show section hierarchy and requirements
- **User Action**: Add missing sections, ensure proper heading levels, follow Alignment template structure
- **Recovery**: Add required sections, fix heading structure

#### Batch Validation Errors (V5-V6)

##### V5: Directory access problems

- **Description**: Directory access issues
- **Exit Code**: 1 (validation failure)
- **System Action**: Report directory path and access errors; suggest permission checks
- **User Action**: Verify directory permissions, check path validity, ensure read access
- **Recovery**: Fix directory permissions, verify path

##### V6: Mixed validation results

- **Description**: Mixed validation results (some files pass, some fail)
- **Exit Code**: 1 (validation failure when any file fails)
- **System Action**: Show validation statistics; list failed files with specific errors
- **User Action**: Fix errors in failed files individually, re-run validation until all pass
- **Recovery**: Address individual file errors, re-validate batch

**Related Documentation**:

- [validate_scr.py Tool Reference](#validate_scrpy-tool) - Tool parameters and validation rules
- [Document Validation Workflow](#document-validation) - Complete validation process
- [Configuration Reference](#configuration-reference) - Validation configuration and batch processing

### deploy_scr.py Error Scenarios

#### Build Process Errors

##### Missing Required Artifacts

- **Description**: Required files missing for package creation
- **Exit Code**: Non-zero on failure
- **System Action**: List missing files; abort operation
- **User Action**: Ensure all required files exist in correct locations
- **Recovery**: Create/restore missing files, verify file structure

##### Lint/Validation Failures

- **Description**: Validation or linting errors in source files
- **Exit Code**: Non-zero on failure
- **System Action**: Emit failing file/line; abort operation
- **User Action**: Fix linting/validation errors in identified files
- **Recovery**: Address code quality issues, re-run validation

##### Filesystem/Permission Issues

- **Description**: File system or permission problems during packaging
- **Exit Code**: Non-zero on failure
- **System Action**: Show path + hint (output directory issues)
- **User Action**: Check output directory permissions, ensure adequate disk space
- **Recovery**: Fix permissions, ensure disk space, verify paths

#### Recovery Strategies

##### General Deployment Behavior

- **Principle**: Abort early on any failure
- **File Safety**: Maintain existing file integrity
- **Diagnostics**: Provide detailed error reporting
- **Rollback**: Never overwrite existing packages without backup

**Related Documentation**:

- [deploy_scr.py Tool Reference](#deploy_scrpy-tool) - Tool parameters and build process
- [Framework Deployment Workflow](#framework-deployment) - Complete deployment process
- [Configuration Reference](#configuration-reference) - Deployment configuration and output settings

### Common Error Patterns and Solutions

#### Permission Issues

**Symptoms**:

- File/directory access errors
- Write permission failures
- Configuration file creation problems

**Diagnostic Steps**:

- Check directory and file permissions (`ls -la`)
- Ensure proper access rights for current user
- Verify user account capabilities and group membership

**Solutions**:

- Fix file permissions: `chmod 644 <file>` or `chmod 755 <directory>`
- Fix ownership: `chown <user>:<group> <path>`
- Ensure write access to required directories

#### Configuration Problems

**Symptoms**:

- Configuration loading failures
- Template resolution errors
- Default value fallback issues

**Diagnostic Steps**:

- Validate configuration file syntax (YAML/JSON)
- Check configuration file paths and existence
- Verify default value fallbacks are working

**Solutions**:

- Fix configuration syntax errors
- Correct file paths in configuration
- Reset to defaults if configuration is corrupted
- Use `--doctor` flag for configuration diagnostics

#### Validation Failures

**Symptoms**:

- Schema validation errors
- Document structure issues
- Cross-reference integrity problems

**Diagnostic Steps**:

- Run validation tools for detailed diagnostics
- Check file format compliance (YAML front matter, markdown structure)
- Verify schema requirements against SCR_SPEC

**Solutions**:

- Add missing required fields
- Fix data type mismatches
- Correct document structure and heading levels
- Update cross-references and file paths
- Follow SCR_SPEC requirements for document format

---

## Configuration Reference

**Quick Navigation**: [Sources & Precedence](#configuration-sources-and-precedence) • [CLI Options](#command-line-options) • [Environment Variables](#environment-variables) • [Config Files](#configuration-file-format) • [Auto-Creation](#configuration-auto-creation) • [Validation](#configuration-validation-and-error-handling) • [Best Practices](#configuration-best-practices) • [Compatibility](#backward-compatibility)

**Configuration Usage Context**:

- [Tool Reference](#tool-reference) - How tools use configuration options and precedence
- [Workflow Reference](#workflow-reference) - Configuration impact on document creation and validation
- [Error Handling Reference](#error-handling-reference) - Configuration-related error scenarios and recovery

### Configuration Sources and Precedence

**Configuration Resolution Order** (highest to lowest precedence):

1. **Command Line Options** - Direct CLI arguments override all other sources
2. **Environment Variables** - System-wide or user-specific environment settings
3. **User Configuration File** - `LIVE/scr/scr_pref.yaml` (user preferences)
4. **Internal Defaults** - Embedded defaults in SCR framework code

**Configuration File Location**:

- **Primary Path**: `LIVE/scr/scr_pref.yaml`
- **Auto-Creation**: Automatically created when missing with sensible defaults
- **Directory Structure**: `LIVE/scr/` directory created automatically if needed

### Command Line Options

#### scr.py Configuration Options

**Template Configuration**:

- `--template <path>` - Use external template file (highest precedence)
- `--prompt-file <path>` - Read operator prompt from file instead of CLI argument

**Diagnostic Options**:

- `--doctor` - Show resolved configuration and diagnose issues
- `--debug` - Enable debug output for troubleshooting

**Related Tool Documentation**: [scr.py Tool Reference](#scrpy-tool) - Complete tool parameters and usage patterns

**Usage Examples**:

```bash
# Use external template
python3 tools/scr.py --template ./custom_template.md "Create analysis document"

# Read prompt from file
python3 tools/scr.py --prompt-file ./prompt.txt

# Diagnose configuration issues
python3 tools/scr.py --doctor
```

#### validate_scr.py Configuration Options

**Validation Modes**:

- `--batch <directory>` - Validate all SCR files in directory
- `--verbose` - Show detailed validation output and statistics
- `--version` - Display tool version and exit

**Related Tool Documentation**: [validate_scr.py Tool Reference](#validate_scrpy-tool) - Complete tool parameters and validation rules

**Usage Examples**:

```bash
# Single file validation
python3 scr-framework/scripts/validate_scr.py path/to/file.md

# Batch validation with verbose output
python3 scr-framework/scripts/validate_scr.py --batch --verbose ./scr-framework/

# Check tool version
python3 scr-framework/scripts/validate_scr.py --version
```

#### deploy_scr.py Configuration Options

**Output Configuration**:

- `--output-dir <dir>` - Output directory for packages (default: `./dist`)
- `--version <version>` - Override auto-detected version

**Related Tool Documentation**: [deploy_scr.py Tool Reference](#deploy_scrpy-tool) - Complete tool parameters and build process

**Usage Examples**:

```bash
# Use custom output directory
python3 scr-framework/scripts/deploy_scr.py --output-dir ./packages

# Override version
python3 scr-framework/scripts/deploy_scr.py --version 2.1.0

# Use auto-detected version and default output
python3 scr-framework/scripts/deploy_scr.py
```

### Environment Variables

**Template Configuration**:

- `TEMPLATE_PATH` - Default template path (overridden by `--template` CLI option)
- `SCR_TEMPLATE_PATH` - Alternative template path variable

**Framework Configuration**:

- `SCR_DEBUG` - Enable debug mode (set to `1` or `true`)
- `SCR_VERBOSE` - Enable verbose output (set to `1` or `true`)

**Usage Examples**:

```bash
# Set default template path
export TEMPLATE_PATH=/path/to/custom/template.md

# Enable debug mode
export SCR_DEBUG=1

# Enable verbose output
export SCR_VERBOSE=1
```

### Configuration File Format

**File Structure**: YAML format with key-value pairs

**Complete Configuration Example**:

```yaml
# SCR Framework Configuration
SCR: true                    # Enable SCR Framework

# Document Generation Settings
document_detail: verbose     # Document verbosity level (minimal, standard, verbose)
question_depth: unlimited    # Maximum follow-up clarification levels (1-10, unlimited)
scr_id_format: ULID         # Identifier format for scr_id (ULID, UUID, custom)
timestamp_format: YYYY-MM-DDTHH:MM:SS.sssZ  # Timestamp format (ISO 8601)

# Template Configuration
alignment_template_path: scr-framework/templates/ALIGNMENT_SCR_TEMPLATE.md
custom_template_path: /path/to/custom/template.md

# Validation Settings
validation_strict: false     # Strict validation mode (true/false)
auto_validate: true          # Auto-validate generated documents (true/false)

# Output Settings
output_format: markdown      # Output format (markdown, html, pdf)
backup_enabled: true         # Enable automatic backups (true/false)
```

### Configuration Auto-Creation

**Purpose**: Ensures SCR framework works immediately without manual configuration setup.

**Auto-Creation Behavior**:

- **File Detection**: Checks if `LIVE/scr/scr_pref.yaml` exists before loading preferences
- **Auto-Creation**: Creates configuration file with default values from SCR_SPEC.md Section 3.4 when missing
- **Directory Creation**: Automatically creates `LIVE/scr/` directory structure if needed
- **Default Values**: Uses canonical defaults for all configurable preferences

**Auto-Created Defaults**:

```yaml
SCR: true
document_detail: verbose
question_depth: unlimited
scr_id_format: ULID
timestamp_format: YYYY-MM-DDTHH:MM:SS.sssZ
alignment_template_path: scr-framework/templates/ALIGNMENT_SCR_TEMPLATE.md
validation_strict: false
auto_validate: true
output_format: markdown
backup_enabled: true
```

### Configuration Validation and Error Handling

**Validation Process**:

- **YAML Syntax**: Validates YAML format and structure
- **Required Fields**: Ensures essential configuration fields are present
- **Path Validation**: Verifies template and output paths are accessible
- **Type Checking**: Validates data types for configuration values

**Error Handling**:

- **Permission Errors**: Gracefully falls back to existing behavior if file creation fails
- **YAML Library**: Falls back to simple key-value format if YAML library unavailable
- **Validation Failures**: Removes invalid files and recreates with defaults
- **Path Issues**: Provides clear error messages for inaccessible paths

**Recovery Strategies**:

- **Automatic Fallback**: Uses embedded defaults if configuration is corrupted
- **Manual Recovery**: Provides `--doctor` flag for configuration diagnostics
- **Reset Capability**: Can reset to defaults by removing configuration file

### Configuration Best Practices

**File Management**:

- **Version Control**: Include configuration files in version control for team consistency
- **Backup Strategy**: Regular backups of configuration files
- **Template Management**: Use version-controlled templates for consistency

**Security Considerations**:

- **File Permissions**: Ensure configuration files have appropriate read permissions
- **Path Validation**: Avoid using relative paths that could be exploited
- **Template Security**: Validate external templates before use

**Performance Optimization**:

- **Caching**: Configuration is cached after first load for performance
- **Lazy Loading**: Configuration values are loaded only when needed
- **Minimal I/O**: Configuration file is read only once per session

### Backward Compatibility

**Existing Configuration Files**:

- **Legacy Support**: Works exactly as before with existing `scr_pref.yaml` files
- **Fallback Parsing**: Maintains existing fallback parsing logic for malformed files
- **API Preservation**: No changes to existing preference loading interface

**Migration Path**:

- **Automatic Upgrade**: New configuration options are added with sensible defaults
- **Incremental Enhancement**: Existing configurations are enhanced without breaking changes
- **Deprecation Warnings**: Clear warnings for deprecated configuration options

---

## Integration Guide (Best Practices)

**Quick Navigation**: [Coherence Maintenance](#coherence-maintenance) • [File Organization](#file-organization) • [Support & Compatibility](#support-and-compatibility) • [Cursor Rules](#cursor-rules-implementation)

**Integration Context**:

- [Tool Reference](#tool-reference) - How tools implement and maintain integration standards
- [Workflow Reference](#workflow-reference) - Integration practices within document creation workflows
- [Configuration Reference](#configuration-reference) - Configuration settings that support integration requirements

### Coherence Maintenance

#### Purpose and Scope

**Purpose**: Maintain coherence between `LIVE/scr/index.md` and the actual file system state.

**Scope**: Ensures index.md accurately reflects all SCR documents, maintains proper formatting, and provides reliable navigation.

#### Coherence Requirements

#### File Reference Integrity

- **MUST** ensure all files referenced in index.md actually exist in the filesystem
- **MUST** remove orphaned references when files are deleted
- **MUST** verify file paths resolve correctly before listing in index

#### Content Consistency

- **MUST** maintain consistent formatting for all index entries
- **MUST** use standardized status indicators (Preview/Implement/Completed)
- **MUST** ensure proper markdown link syntax for all file references
- **MUST** maintain chronological ordering with newest entries at top

#### Timestamp Management

- **MUST** update index.md "Updated" timestamp when content changes
- **MUST** use ISO 8601 UTC format for all timestamps
- **MUST** reflect actual modification time, not just creation time

#### Maintenance Procedures

#### When Creating New SCRs

- **MUST** add entry to index.md at top of appropriate section
- **MUST** use consistent entry format and status
- **MUST** verify entry is properly formatted and linked

#### When Deleting Files

- **MUST** remove corresponding index.md entry
- **MUST** update index.md timestamp
- **MUST** verify no broken links remain

#### When Modifying Files

- **MUST** update index.md if file status changes
- **MUST** update index.md if file path changes
- **MUST** maintain entry consistency with actual file state

#### Validation and Error Handling

#### Pre-Commit Validation

- **SHOULD** verify all index.md links resolve to existing files
- **SHOULD** check for orphaned entries (files listed but not existing)
- **SHOULD** validate markdown syntax and formatting

#### Index Error Handling

- **MUST** gracefully handle missing files referenced in index
- **MUST** provide clear error messages for coherence violations
- **MUST** maintain index integrity even when individual files are corrupted

#### Index Maintenance Best Practices

#### Entry Format Standardization

- Use consistent bullet point format for all entries
- Include status indicator and last update information
- Maintain proper markdown link syntax
- Group entries by type and status appropriately

#### Regular Maintenance

- Periodically audit index.md for coherence
- Remove outdated or invalid entries
- Update timestamps to reflect actual changes
- Verify all cross-references remain valid

#### Tools and Automation

#### Manual Maintenance

- Use standard text editors to modify index.md
- Follow established formatting patterns
- Validate markdown syntax before committing

#### Automated Validation

- Consider implementing automated coherence checks
- Use markdownlint for syntax validation
- Implement link validation scripts where possible

### File Organization

#### Directory Structure

```text
scr-framework/
├── SCR_IMPL.md          # This file (generation & validation)
├── SCR_SPEC.md                   # Core framework specification (generation)
├── scripts/
│   ├── validate_scr.py          # Document validation script
│   └── deploy_scr.py            # Framework deployment script
└── schemas/
    └── scr.schema.json          # Validation schema
```

#### File Purposes

- **SCR_IMPL.md**: Implementation details and tool usage workflows
- **SCR_SPEC.md**: Core framework specification and policies
- **validate_scr.py**: Document validation against framework requirements
- **deploy_scr.py**: Framework distribution and packaging
- **scr.schema.json**: Validation schema for SCR documents

### Support and Compatibility

#### Documentation References

For detailed documentation of each script, refer to the individual script files which contain comprehensive Google-style docstrings optimized for AI Agent parsing.

#### Framework Information

- **Last Updated**: 2025-08-21T17:15:00Z
- **Framework Version**: As specified in SCR_SPEC.md
- **AI Agent Compatibility**: Optimized for Python 3.6+ and modern AI models

### Cursor Rules Implementation

**Purpose**: Documents the Cursor rules implementation approach and architecture decisions for AI agent behavior control.

#### Cursor Rules Overview

The SCR framework uses Cursor IDE project rules to ensure consistent AI agent behavior and maintain framework compliance across all operations. These rules are organized in a structured directory format that provides better organization, scoping, and maintainability than the legacy single-file approach.

#### Architecture Decision Record (ADR)

#### Decision Context

**Problem**: The legacy `.cursorrules` file had become monolithic and difficult to maintain, containing mixed concerns and overlapping rule sets that made it challenging to update specific aspects of AI agent behavior.

**Requirements**:

- Maintain consistent AI agent behavior across all SCR framework operations
- Ensure framework compliance and policy adherence
- Provide clear, maintainable rule organization
- Support future extensibility and rule evolution

#### Alternatives Considered

1. **Legacy Single-File Approach** (`.cursorrules`)
   - Pros: Simple, single source of truth
   - Cons: Monolithic, difficult to maintain, mixed concerns, hard to version control

2. **Hybrid Approach** (mix of single file and specific rules)
   - Pros: Flexibility in rule application
   - Cons: Inconsistent structure, potential conflicts

3. **Structured Directory Approach** (`.cursor/rules/`)
   - Pros: Clear organization, focused concerns, better maintainability, version control friendly
   - Cons: More complex initial setup, requires understanding of rule scoping

#### Decision

**Selected**: Structured directory approach using `.cursor/rules/` with individual `.mdc` files for each rule category.

**Rationale**: The structured approach provides better organization, maintainability, and future extensibility while maintaining the same level of AI agent behavior control. The initial complexity is offset by long-term maintainability benefits.

#### Consequences

**Positive**:

- Clear separation of concerns between different rule categories
- Easier to maintain and update specific rule sets
- Better version control and change tracking
- Improved rule discoverability and understanding
- Future extensibility for new rule categories

**Negative**:

- Initial setup complexity
- Requires understanding of rule scoping and application patterns
- Multiple files to manage instead of single file

**Mitigation**: Comprehensive documentation and clear rule organization structure.

#### Rule Organization Structure

#### Core Rules (Always Applied)

- **`scr-framework-compliance.mdc`** - Core SCR Framework policies and command recognition
- **`scr-document-generation.mdc`** - SCR Document Generation requirements and structure compliance
- **`criticality-scoring.mdc`** - Criticality scoring guidelines for SCR clarifying questions
- **`framework-validation.mdc`** - Framework validation requirements and cross-reference integrity

#### Operational Rules (Context-Specific)

- **`index-coherence-maintenance.mdc`** - Rules for maintaining index.md coherence and integrity
- **`python-tools-development.mdc`** - Python development standards for tools directory
- **`markdown-documentation.mdc`** - Markdown documentation standards and formatting requirements

#### Rule Application Patterns

#### Always Applied Rules

- Core framework compliance rules that apply to all operations
- SCR command recognition and processing rules
- Document generation and validation requirements

#### Auto-Attached Rules

- Rules that automatically apply when working with specific file types
- Development standards for Python and Markdown files
- Framework validation rules for SCR documents

#### Agent-Requested Rules

- Rules available to AI agents for specific contexts
- Specialized rules for complex operations
- Context-specific guidance and standards

#### Implementation Benefits

1. **Better Organization**: Rules are split into focused, manageable files
2. **Improved Scoping**: Rules can be applied based on file patterns and context
3. **Enhanced Visibility**: Rules are easier to find and maintain
4. **Future-Proof**: Uses the current Cursor standard instead of deprecated format
5. **Version Control Friendly**: Individual rule files can be tracked and reviewed separately

#### Maintenance and Evolution

- **Rule Updates**: Update rules when SCR framework requirements change
- **New Rules**: Add new rules for new development patterns or standards
- **Rule Removal**: Remove obsolete rules when they're no longer relevant
- **Testing**: Test rules by running commands that should trigger them
- **Documentation**: Keep rule documentation current with implementation changes

##### Migration from Legacy Format

The migration from `.cursorrules` to `.cursor/rules/` was completed to improve maintainability and organization. The legacy file was backed up and then removed to prevent confusion. All existing functionality has been preserved while improving the overall structure and maintainability of the rule system.

---

**Last Updated**: 2025-08-21T18:00:00Z
**Framework Version**: As specified in SCR_SPEC.md
**AI Agent Compatibility**: Optimized for Python 3.6+ and modern AI models
