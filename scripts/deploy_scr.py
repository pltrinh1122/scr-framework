#!/usr/bin/env python3
"""
SCR Framework Deployment Script (atomic)

CLI:
  python3 scr-framework/scripts/deploy_scr.py
  python3 scr-framework/scripts/deploy_scr.py --output-dir ./packages
  python3 scr-framework/scripts/deploy_scr.py --version 1.2.3

Behavior:
  - Creates ZIP archive containing SCR framework components
  - Automatically detects version from SCR_SPEC.md
  - Validates all required files exist before packaging
  - Generates MANIFEST.md and README.md with metadata
  - Maintains repository directory structure in package
  - Configurable output directory and version specification
"""



import sys
import zipfile
import argparse
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Dict, Any, Optional

# Package configuration
PACKAGE_NAME = "scr_install"
REQUIRED_FILES = [
    "scr-framework/SCR_SPEC.md",
    "tools/new_loop.py",
    "scr-framework/schemas/scr.schema.json"
]

# Package structure (maintains repository directory structure)
PACKAGE_STRUCTURE = {
    "scr-framework/SCR_SPEC.md": "scr-framework/SCR_SPEC.md",
    "tools/new_loop.py": "tools/new_loop.py",
    "scr-framework/schemas/scr.schema.json": "scr-framework/schemas/scr.schema.json"
}

def get_timestamp() -> str:
    """
    Generate ISO 8601 UTC timestamp for package metadata.
    
    This function creates a standardized timestamp in UTC timezone
    for inclusion in package manifests and build information.
    
    Args:
        None
        
    Returns:
        ISO 8601 formatted UTC timestamp string
        
    Example:
        >>> get_timestamp()
        '2025-08-19T18:30:00Z'
    """
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def extract_version_from_spec() -> str:
    """
    Extract version number from SCR_SPEC.md document.
    
    This function parses the SCR_SPEC.md file to automatically
    detect the current framework version for package naming.
    
    Args:
        None
        
    Returns:
        Version string from specification, or "unknown" if not found
        
    Example:
        >>> extract_version_from_spec()
        '1.2.3'
    """
    spec_path = Path("scr-framework/SCR_SPEC.md")
    if not spec_path.exists():
        return "unknown"
    
    try:
        with open(spec_path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.startswith("Version:"):
                    return line.split(":", 1)[1].strip()
    except Exception:
        pass
    
    return "unknown"

def validate_files() -> List[str]:
    """
    Validate that all required files exist for package creation.
    
    This function checks that all essential framework files are present
    before attempting to create the deployment package.
    
    Args:
        None
        
    Returns:
        List of missing file paths (empty if all files exist)
        
    Example:
        >>> missing = validate_files()
        >>> len(missing)
        0
    """
    missing_files = []
    
    for file_path in REQUIRED_FILES:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    return missing_files

def create_manifest(version: str, build_timestamp: str) -> str:
    """
    Create MANIFEST.md content for the package.
    
    This function generates comprehensive package metadata including
    version information, build timestamp, and installation instructions.
    
    Args:
        version: The framework version being packaged
        build_timestamp: ISO 8601 timestamp when package was built
        
    Returns:
        Formatted MANIFEST.md content as string
        
    Example:
        >>> manifest = create_manifest("1.2.3", "2025-08-19T18:30:00Z")
        >>> "Version: 1.2.3" in manifest
        True
    """
    return f"""# SCR Framework Package Manifest

## Package Information
- **Package Name**: {PACKAGE_NAME}
- **Version**: {version}
- **Build Timestamp**: {build_timestamp}
- **Framework**: SCR (Shared Context Record) Framework

## Contents
- `SCR_SPEC.md` - Core framework specification document
- `new_loop.py` - Loop creation automation script
- `scr.schema.json` - JSON schema for SCR document validation
- `README.md` - Installation and usage instructions

## Installation
1. Extract the package contents
2. Review `SCR_SPEC.md` for framework documentation
3. Use `new_loop.py` to create new SCR loops
4. Validate SCR documents using `scr.schema.json`

## Framework Overview
The SCR Framework provides a structured approach to creating and managing
Shared Context Records between human Operators and AI Agents, ensuring
alignment and traceability in collaborative workflows.

## Support
For questions or issues, refer to the SCR_SPEC.md documentation.
"""

def create_readme(version: str) -> str:
    """
    Create README.md content for the package.
    
    This function generates comprehensive installation and usage instructions
    for the SCR framework package, including directory structure and examples.
    
    Args:
        version: The framework version being packaged
        
    Returns:
        Formatted README.md content as string
        
    Example:
        >>> readme = create_readme("1.2.3")
        >>> "SCR Framework v1.2.3" in readme
        True
    """
    return f"""# SCR Framework v{version}

## Overview
The SCR (Shared Context Record) Framework is a comprehensive system for creating
and managing structured documentation that ensures alignment between human Operators
and AI Agents.

## Installation
1. **Extract Package**: Unzip the package to your desired installation directory
2. **Review Framework**: Read `SCR_SPEC.md` to understand the framework
3. **Create Loops**: Use `new_loop.py` to generate new SCR loops
4. **Validate Documents**: Use `scr.schema.json` for document validation

## Important Installation Notes

### Path References
The framework maintains its natural directory structure:
- **All path references** in SCR_SPEC.md work immediately without modification
- **Schema references** (e.g., `schemas/scr.schema.json`) work naturally
- **Tool references** (e.g., `tools/new_loop.py`) work as documented
- **Output paths** (e.g., `LIVE/scr/$loop_id/`) can be adapted to your environment as needed

### Configuration Files
You may need to create these files for full functionality:
- `scr_pref.yaml` - Framework preferences (see SCR_SPEC.md for format)
- `index.md` - Repository index for tracking loops

### Directory Structure
After installation, your directory should look like:
```
your-installation/
├── scr-framework/
│   ├── SCR_SPEC.md          # Framework specification
│   └── schemas/
│       └── scr.schema.json  # Validation schema
├── tools/
│   └── new_loop.py          # Loop creation script
├── MANIFEST.md              # Package manifest
├── README.md                # This file
└── build_info.json          # Build metadata
```

## Core Components

### SCR_SPEC.md
The complete framework specification including:
- Framework principles and concepts
- Document structure requirements
- Agent and Operator responsibilities
- Validation rules and examples

### new_loop.py
Automated script for creating new SCR loops with:
- Standardized file generation
- Preference-based configuration
- Framework compliance validation

### scr.schema.json
JSON schema for validating SCR documents:
- Field validation rules
- Required metadata checking
- Format compliance verification

## Usage Examples

### Creating a New Loop
```bash
python3 new_loop.py "loop-description"
```

### Validating SCR Documents
```bash
python3 validate_scr.py document.md
```

## Framework Benefits
- **Alignment**: Ensures consistent understanding between parties
- **Traceability**: Maintains clear audit trail of decisions
- **Structure**: Provides standardized document formats
- **Automation**: Reduces manual setup and validation effort

## Documentation
For complete documentation, see `SCR_SPEC.md`.

## Support
For questions or issues, refer to the SCR_SPEC.md documentation.
"""



def create_package(output_dir: Path, version: str, build_timestamp: str) -> str:
    """
    Create the distribution package ZIP file.
    
    This function creates a compressed ZIP archive containing all framework
    components, maintaining the directory structure and including metadata files.
    
    Args:
        output_dir: Directory where the package should be created
        version: The framework version being packaged
        build_timestamp: ISO 8601 timestamp when package was built
        
    Returns:
        Path to the created package file
        
    Example:
        >>> from pathlib import Path
        >>> output_dir = Path("./dist")
        >>> package_path = create_package(output_dir, "1.2.3", "2025-08-19T18:30:00Z")
        >>> package_path.exists()
        True
    """
    
    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Package filename
    package_filename = f"{PACKAGE_NAME}-v{version}.zip"
    package_path = output_dir / package_filename
    
    # Create zip package
    with zipfile.ZipFile(package_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        
        # Add main files maintaining repository directory structure
        for zip_path, source_path in PACKAGE_STRUCTURE.items():
            if Path(source_path).exists():
                zipf.write(source_path, zip_path)
                print(f"  Added: {zip_path}")
        
        # Add manifest
        manifest_content = create_manifest(version, build_timestamp)
        zipf.writestr("MANIFEST.md", manifest_content)
        print(f"  Added: MANIFEST.md")
        
        # Add README
        readme_content = create_readme(version)
        zipf.writestr("README.md", readme_content)
        print(f"  Added: README.md")
        
        # Add build metadata
        metadata = {
            "version": version,
            "build_timestamp": build_timestamp,
            "package_name": PACKAGE_NAME,
            "files_included": list(PACKAGE_STRUCTURE.keys()) + ["MANIFEST.md", "README.md"]
        }
        
        import json
        zipf.writestr("build_info.json", json.dumps(metadata, indent=2))
        print(f"  Added: build_info.json")
    
    return str(package_path)

def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Create SCR Framework distribution package")
    parser.add_argument("--output-dir", default="./dist", help="Output directory for package")
    parser.add_argument("--version", help="Package version (default: auto-detected)")
    parser.add_argument("--version-flag", action='store_true', help='Print tool version and exit')
    
    args = parser.parse_args(argv[1:])
    
    if args.version_flag:
        print("deploy_scr.py version: 2.0.0")
        return 0
    
    print("SCR Framework Deployment Script")
    print("=" * 40)
    
    # Validate required files
    print("Validating required files...")
    missing_files = validate_files()
    
    if missing_files:
        print("Error: Missing required files:")
        for file_path in missing_files:
            print(f"  - {file_path}")
        print("\nPlease ensure all required files exist before creating the package.")
        return 1
    
    print("All required files found")
    
    # Get version and build info
    version = args.version or extract_version_from_spec()
    build_timestamp = get_timestamp()
    
    print(f"Package Version: {version}")
    print(f"Build Timestamp: {build_timestamp}")
    
    # Create output directory
    output_dir = Path(args.output_dir)
    print(f"Output Directory: {output_dir.absolute()}")
    
    # Create package
    print("\nCreating distribution package...")
    try:
        package_path = create_package(output_dir, version, build_timestamp)
        print(f"\nPackage created successfully!")
        print(f"Package: {package_path}")
        print(f"Size: {Path(package_path).stat().st_size / 1024:.1f} KB")
        
        # Show package contents
        print(f"\nPackage Contents:")
        with zipfile.ZipFile(package_path, 'r') as zipf:
            for info in zipf.infolist():
                print(f"  - {info.filename}")
        
        print(f"\nSCR Framework v{version} is ready for distribution!")
        
    except Exception as e:
        print(f"Error creating package: {e}")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
