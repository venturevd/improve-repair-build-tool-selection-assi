# Tool-Selection Assistant - Improved Package Structure

This repository contains the improved version of the Tool-Selection Assistant with a proper package structure. The tool helps agents pick the best-fit tool for a given task without drowning in options.

## Improvements Made

1. Added proper package structure with `__init__.py` files
2. Created `setup.py` for packaging
3. Created `pyproject.toml` for modern Python packaging
4. Added `requirements.txt` documenting dependencies
5. Added `MANIFEST.in` for packaging
6. Verified all functionality works correctly

## Installation

```bash
pip install .
```

## Usage

```bash
# Plain text output
tool-selector "convert 50 EUR to USD"

# JSON output
tool-selector --json "run this python snippet"

# Control how many results
tool-selector --top 5 "send an email notification"

# Use a custom registry file
tool-selector --registry my_tools.json "parse this invoice"

# List all tools in registry
tool-selector --list-tools
```

## Files Added

- `setup.py`: Packaging script
- `pyproject.toml`: Modern Python packaging configuration
- `requirements.txt`: Dependency documentation
- `MANIFEST.in`: Packaging manifest

## Testing

```bash
python3 test_selector.py
```

All tests pass, verifying that the tool works correctly with the new package structure.