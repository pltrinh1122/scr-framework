#!/usr/bin/env python3
"""
SCR Document Validator (atomic)

CLI:
  python3 scr-framework/scripts/validate_scr.py <file_path>
  python3 scr-framework/scripts/validate_scr.py --batch <directory_path>

Behavior:
  - Validates YAML front matter structure and syntax
  - Checks required SCR fields: scr_id, type, created_at, updated_at
  - Validates ULID format for identifiers
  - Validates ISO 8601 UTC timestamps
  - Checks SCR type values (Alignment, Prompt, Response, Output)
  - Validates deliverable class and optional fields
  - Ensures document structure compliance
  - Supports single file and batch directory validation
"""



import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple, Optional

# Schema validation patterns based on SCR_SPEC.md (v2.0 Alignment)
SCR_SCHEMA_PATTERNS = {
    'scr_id': r'^[0-9A-HJKMNP-TV-Z]{26}$',  # ULID format
    'loop_id': r'^[0-9A-HJKMNP-TV-Z]{26}$',  # ULID format
    'type': r'^(Alignment|Prompt|Response|Output)$',
    'created_at': r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$',  # ISO 8601 UTC
    'updated_at': r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$',  # ISO 8601 UTC
    'deliverable_class': r'^(Plan|Documentation|Code|Config|Data)$'
}

# Required fields per SCR_SPEC.md Section 3.3.1 (loop_id optional for Alignment)
BASE_REQUIRED_SCR_FIELDS = ['scr_id', 'type', 'created_at', 'updated_at']

# Optional fields
OPTIONAL_SCR_FIELDS = ['source_refs', 'target_paths', 'deliverable_class', 'output_paths']

def validate_ulid(ulid: str) -> bool:
    """
    Validate ULID format according to SCR_SPEC.md Section 3.8.
    
    This function checks if a string conforms to the ULID (Universally Unique
    Lexicographically Sortable Identifier) format used by the SCR framework.
    
    Args:
        ulid: The ULID string to validate
        
    Returns:
        True if the ULID is valid, False otherwise
        
    Example:
        >>> validate_ulid("01J7M6Z3Q4R5S6T7V8W9XYZABE")
        True
        >>> validate_ulid("invalid-ulid")
        False
    """
    if not re.match(SCR_SCHEMA_PATTERNS['scr_id'], ulid):
        return False
    
    # Check for excessive zeros in random part (last 16 characters)
    random_part = ulid[10:]
    zero_count = random_part.count('0')
    if zero_count > 8:  # More than 8 zeros suggests poor randomness
        return False
    
    return True

def validate_timestamp(timestamp) -> bool:
    """
    Validate ISO 8601 UTC timestamp format.
    
    This function validates timestamps in both string and datetime object formats,
    ensuring they conform to the ISO 8601 UTC standard required by the SCR framework.
    
    Args:
        timestamp: The timestamp to validate (string or datetime object)
        
    Returns:
        True if the timestamp is valid, False otherwise
        
    Example:
        >>> validate_timestamp("2025-08-16T18:30:00Z")
        True
        >>> validate_timestamp("2025-08-16T18:30:00+00:00")
        True
        >>> validate_timestamp("invalid-timestamp")
        False
    """
    # Handle both string and datetime objects
    if isinstance(timestamp, str):
        # Handle both formats: 2025-08-16T18:30:00Z and 2025-08-16T18:30:00+00:00
        if re.match(SCR_SCHEMA_PATTERNS['created_at'], timestamp):
            return True
        
        # Also accept ISO 8601 with timezone offset
        if re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2}$', timestamp):
            return True
    
    elif hasattr(timestamp, 'isoformat'):
        # Handle datetime objects by converting to string
        timestamp_str = timestamp.isoformat()
        if timestamp_str.endswith('+00:00'):
            timestamp_str = timestamp_str.replace('+00:00', 'Z')
        return validate_timestamp(timestamp_str)
    
    return False

def validate_scr_type(scr_type: str) -> bool:
    """
    Validate SCR document type.
    
    Ensures that the SCR type field contains one of the valid values:
    Alignment, Prompt, Response, or Output.
    
    Args:
        scr_type: The SCR type string to validate
        
    Returns:
        True if the type is valid, False otherwise
        
    Example:
        >>> validate_scr_type("Prompt")
        True
        >>> validate_scr_type("Invalid")
        False
    """
    return bool(re.match(SCR_SCHEMA_PATTERNS['type'], scr_type))

def validate_deliverable_class(deliverable_class: str) -> bool:
    """
    Validate deliverable class.
    
    Ensures that the deliverable class field contains one of the valid values:
    Plan, Documentation, Code, Config, or Data.
    
    Args:
        deliverable_class: The deliverable class string to validate
        
    Returns:
        True if the class is valid, False otherwise
        
    Example:
        >>> validate_deliverable_class("Documentation")
        True
        >>> validate_deliverable_class("Invalid")
        False
    """
    return bool(re.match(SCR_SCHEMA_PATTERNS['deliverable_class'], deliverable_class))

def validate_source_refs(source_refs) -> bool:
    """
    Validate source references array.
    
    Ensures that source references is a list containing only string values.
    
    Args:
        source_refs: The source references to validate
        
    Returns:
        True if the references are valid, False otherwise
        
    Example:
        >>> validate_source_refs(["ref1", "ref2"])
        True
        >>> validate_source_refs("not-a-list")
        False
    """
    if not isinstance(source_refs, list):
        return False
    
    # All items should be strings
    return all(isinstance(ref, str) for ref in source_refs)

def validate_target_paths(target_paths) -> bool:
    """
    Validate target paths array.
    
    Ensures that target paths is a list containing only string values.
    
    Args:
        target_paths: The target paths to validate
        
    Returns:
        True if the paths are valid, False otherwise
        
    Example:
        >>> validate_target_paths(["path1", "path2"])
        True
        >>> validate_target_paths("not-a-list")
        False
    """
    if not isinstance(target_paths, list):
        return False
    
    # All items should be strings
    return all(isinstance(path, str) for path in target_paths)

def validate_output_paths(output_paths) -> bool:
    """
    Validate output paths.
    
    Ensures that output paths is either a valid string or a list of strings.
    
    Args:
        output_paths: The output paths to validate
        
    Returns:
        True if the paths are valid, False otherwise
        
    Example:
        >>> validate_output_paths("output.md")
        True
        >>> validate_output_paths(["output1.md", "output2.md"])
        True
        >>> validate_output_paths(123)
        False
    """
    if isinstance(output_paths, str):
        # Should be a valid path string
        return len(output_paths) > 0
    elif isinstance(output_paths, list):
        # Should be a valid array of paths
        return len(output_paths) > 0 and all(isinstance(path, str) and len(path) > 0 for path in output_paths)
    
    return False

def validate_yaml_front_matter(content: str) -> Tuple[bool, Dict, List[str]]:
    """
    Validate YAML front matter in SCR document.
    
    This function checks for the presence and validity of YAML front matter
    at the beginning of SCR documents, ensuring proper structure and format.
    
    Args:
        content: The raw content of the SCR document
        
    Returns:
        Tuple containing:
            - Boolean indicating if validation passed
            - Dictionary of parsed YAML data (empty if validation failed)
            - List of error messages (empty if validation passed)
            
    Example:
        >>> content = "---\\nscr:\\n  scr_id: 01J7M6Z3Q4R5S6T7V8W9XYZABE\\n---\\nContent"
        >>> valid, data, errors = validate_yaml_front_matter(content)
        >>> valid
        True
        >>> len(errors)
        0
    """
    errors = []
    
    # Check for YAML front matter delimiters
    if not content.startswith('---'):
        errors.append("Missing opening YAML front matter delimiter (---) - document must start with '---'")
        return False, {}, errors
    
    # Find YAML content
    lines = content.split('\n')
    yaml_lines = []
    in_yaml = False
    yaml_end = -1
    
    for i, line in enumerate(lines):
        if line.strip() == '---':
            if not in_yaml:
                in_yaml = True
            else:
                yaml_end = i
                break
        elif in_yaml:
            yaml_lines.append(line)
    
    if yaml_end == -1:
        errors.append("Missing closing YAML front matter delimiter (---) - YAML section must end with '---'")
        return False, {}, errors
    
    # Parse YAML
    try:
        import yaml  # type: ignore
        yaml_content = '\n'.join(yaml_lines)
        data = yaml.safe_load(yaml_content)
    except ImportError:
        errors.append("YAML library not available - cannot parse front matter")
        return False, {}, errors
    except yaml.YAMLError as e:
        errors.append(f"Invalid YAML syntax in front matter: {e}")
        return False, {}, errors
    
    if not data or 'scr' not in data:
        errors.append("Missing 'scr' namespace in YAML front matter - document must contain 'scr:' section")
        return False, {}, errors
    
    return True, data, errors

def validate_scr_namespace(scr_data: Dict) -> List[str]:
    """
    Validate SCR namespace data structure.
    
    This function validates the structure and content of the SCR namespace
    within the YAML front matter, checking for required fields and data types.
    
    Args:
        scr_data: The SCR namespace data from YAML front matter
        
    Returns:
        List of error messages (empty if validation passed)
        
    Example:
        >>> scr_data = {"scr_id": "01J7M6Z3Q4R5S6T7V8W9XYZABE", "type": "Prompt"}
        >>> errors = validate_scr_namespace(scr_data)
        >>> len(errors)
        0
    """
    errors = []
    
    # Check required fields (loop_id is optional for Alignment)
    required_fields = list(BASE_REQUIRED_SCR_FIELDS)
    is_alignment = scr_data.get('type') == 'Alignment'
    if not is_alignment:
        required_fields.append('loop_id')
    for field in required_fields:
        if field not in scr_data:
            errors.append(f"Missing required field: {field} - this field is mandatory for SCR documents")
        elif not scr_data[field]:
            errors.append(f"Required field is empty: {field} - field exists but contains no value")
    
    # Validate field values
    if 'scr_id' in scr_data:
        if not validate_ulid(scr_data['scr_id']):
            errors.append(f"Invalid scr_id format: {scr_data['scr_id']}")
    
    if 'loop_id' in scr_data:
        if not validate_ulid(scr_data['loop_id']):
            errors.append(f"Invalid loop_id format: {scr_data['loop_id']}")
    
    if 'type' in scr_data:
        if not validate_scr_type(scr_data['type']):
            errors.append(f"Invalid type: {scr_data['type']}")
    
    if 'created_at' in scr_data:
        if not validate_timestamp(scr_data['created_at']):
            errors.append(f"Invalid created_at format: {scr_data['created_at']}")
    
    if 'updated_at' in scr_data:
        if not validate_timestamp(scr_data['updated_at']):
            errors.append(f"Invalid updated_at format: {scr_data['updated_at']}")
    
    # Validate optional fields if present
    if 'deliverable_class' in scr_data:
        if not validate_deliverable_class(scr_data['deliverable_class']):
            errors.append(f"Invalid deliverable_class: {scr_data['deliverable_class']}")
    
    if 'source_refs' in scr_data:
        if not validate_source_refs(scr_data['source_refs']):
            errors.append("Invalid source_refs format")
    
    if 'target_paths' in scr_data:
        if not validate_target_paths(scr_data['target_paths']):
            errors.append("Invalid target_paths format")
    
    if 'output_paths' in scr_data:
        if not validate_output_paths(scr_data['output_paths']):
            errors.append("Invalid output_paths format")
    
    return errors

def validate_document_structure(content: str, scr_type: str) -> List[str]:
    """
    Validate document structure according to SCR_SPEC.md Section 3.5.
    
    This function checks that the document content contains the required
    sections based on the SCR document type (Prompt, Response, or Output).
    
    Args:
        content: The raw content of the SCR document
        scr_type: The type of SCR document being validated
        
    Returns:
        List of error messages (empty if validation passed)
        
    Example:
        >>> content = "# Raw Operator Prompt\\n# Agent Understanding\\nContent"
        >>> errors = validate_document_structure(content, "Prompt")
        >>> len(errors)
        0
    """
    errors = []
    
    # Check for required sections based on type (Alignment v2)
    if scr_type == 'Alignment':
        required_sections = [
            '# Raw Operator Prompt',
            '# Agent Rewrite of Prompt',
            '# Agent Contexts',
            '# Implementation Strategy',
            '# Proposed Output Details',
            '# Agent Clarifying Questions',
        ]
        for section in required_sections:
            if section not in content:
                errors.append(f"Missing required section: {section}")

    elif scr_type == 'Prompt':
        required_sections = ['# Raw Operator Prompt', '# Agent Understanding']
        for section in required_sections:
            if section not in content:
                errors.append(f"Missing required section: {section}")
    
    elif scr_type == 'Response':
        required_sections = ['# Agent Response', '# Implementation Strategy']
        for section in required_sections:
            if section not in content:
                errors.append(f"Missing required section: {section}")
    
    elif scr_type == 'Output':
        required_sections = ['# Deliverable', '# Implementation Summary']
        for section in required_sections:
            if section not in content:
                errors.append(f"Missing required section: {section}")
    
    return errors

def validate_scr_document(file_path: Path) -> Tuple[bool, List[str]]:
    """
    Validate a single SCR document file.
    
    This function performs comprehensive validation of an SCR document,
    checking YAML front matter, required fields, data types, and document structure.
    
    Args:
        file_path: Path to the SCR document file to validate
        
    Returns:
        Tuple containing:
            - Boolean indicating if validation passed
            - List of error messages (empty if validation passed)
            
    Example:
        >>> from pathlib import Path
        >>> file_path = Path("LIVE/scr/loop_id/prompt.md")
        >>> valid, errors = validate_scr_document(file_path)
        >>> valid
        True
        >>> len(errors)
        0
    """
    errors = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        return False, [f"File not found: {file_path}"]
    except Exception as e:
        return False, [f"Error reading file: {e}"]
    
    # Validate YAML front matter
    yaml_valid, yaml_data, yaml_errors = validate_yaml_front_matter(content)
    if not yaml_valid:
        errors.extend(yaml_errors)
        return False, errors
    
    # Validate SCR namespace
    scr_errors = validate_scr_namespace(yaml_data['scr'])
    if scr_errors:
        errors.extend(scr_errors)
    
    # Validate document structure
    if 'type' in yaml_data['scr']:
        structure_errors = validate_document_structure(content, yaml_data['scr']['type'])
        if structure_errors:
            errors.extend(structure_errors)
    
    return len(errors) == 0, errors

def validate_scr_directory(directory_path: Path) -> Dict[str, Tuple[bool, List[str]]]:
    """
    Validate all SCR documents in a directory.
    
    This function recursively searches for SCR documents in the specified
    directory and validates each one, returning results for all files.
    
    Args:
        directory_path: Path to the directory containing SCR documents
        
    Returns:
        Dictionary mapping file paths to validation results:
            - Key: File path as string
            - Value: Tuple of (valid, errors)
            
    Example:
        >>> from pathlib import Path
        >>> dir_path = Path("LIVE/scr/loop_id")
        >>> results = validate_scr_directory(dir_path)
        >>> len(results)
        3
    """
    results = {}
    
    # Find all .md files in the directory
    md_files = list(directory_path.glob("*.md"))
    
    for file_path in md_files:
        valid, errors = validate_scr_document(file_path)
        results[str(file_path)] = (valid, errors)
    
    return results

def print_validation_results(results: Dict[str, Tuple[bool, List[str]]], verbose: bool = False):
    """
    Print validation results in a formatted manner.
    
    This function displays the results of SCR document validation,
    showing which files passed validation and which failed with details.
    
    Args:
        results: Dictionary of validation results from validate_scr_directory
        verbose: If True, show detailed error information
        
    Returns:
        None (prints to stdout)
        
    Example:
        >>> results = {"file1.md": (True, []), "file2.md": (False, ["Error"])}
        >>> print_validation_results(results, verbose=True)
        # Prints formatted validation results
    """
    total_files = len(results)
    valid_files = sum(1 for valid, _ in results.values())
    invalid_files = total_files - valid_files
    
    print(f"\nSCR Document Validation Results")
    print(f"Total files: {total_files}")
    print(f"Valid: {valid_files}")
    print(f"Invalid: {invalid_files}")
    print(f"Success rate: {(valid_files/total_files)*100:.1f}%")
    
    if invalid_files > 0:
        print(f"\nInvalid files:")
        for file_path, (valid, errors) in results.items():
            if not valid:
                print(f"  {file_path}:")
                for error in errors:
                    print(f"    - {error}")
    
    if verbose and valid_files > 0:
        print(f"\nValid files:")
        for file_path, (valid, errors) in results.items():
            if valid:
                print(f"  {file_path}")

def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description='Validate SCR Framework documents')
    parser.add_argument('path', nargs='?', help='File or directory path to validate')
    parser.add_argument('--batch', action='store_true', help='Process directory in batch mode')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    parser.add_argument('--version', action='store_true', help='Print tool version and exit')
    
    args = parser.parse_args(argv[1:])
    
    if args.version:
        print("validate_scr.py version: 2.0.0")
        return 0
    
    if not args.path:
        print("Error: Path is required. Use --help for usage information.")
        return 2
    
    path = Path(args.path)
    
    if not path.exists():
        print(f"Error: Path does not exist: {path}")
        return 1
    
    if path.is_file():
        # Validate single file
        is_valid, errors = validate_scr_document(path)
        if is_valid:
            print(f"✓ {path}: Valid SCR document")
            return 0
        else:
            print(f"✗ {path}: Invalid SCR document")
            for error in errors:
                print(f"  - {error}")
            return 1
    
    elif path.is_dir() and args.batch:
        # Validate directory
        results = validate_scr_directory(path)
        print_validation_results(results, args.verbose)
        
        if any(not valid for valid, _ in results.values()):
            return 1
        else:
            return 0
    
    else:
        print("Error: Use --batch flag for directory validation")
        return 1

if __name__ == '__main__':
    sys.exit(main(sys.argv))
