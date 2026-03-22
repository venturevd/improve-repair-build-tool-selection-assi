#!/usr/bin/env python3

import subprocess
import sys
import json

def test_tool_selector():
    """Test the tool-selector command line interface."""
    print("Testing tool-selector...")

    # Test 1: Basic functionality
    print("\nTest 1: Basic functionality")
    result = subprocess.run(
        ["python3", "-m", "tool_selector.main", "convert 50 EUR to USD"],
        capture_output=True,
        text=True
    )
    print(f"Output:\n{result.stdout}")
    assert "Recommended tools:" in result.stdout
    assert "currency_converter" in result.stdout

    # Test 2: JSON output
    print("\nTest 2: JSON output")
    result = subprocess.run(
        ["python3", "-m", "tool_selector.main", "--json", "run this python snippet"],
        capture_output=True,
        text=True
    )
    print(f"Output:\n{result.stdout}")
    data = json.loads(result.stdout)
    assert "selected_tools" in data
    assert "run this python snippet" == data["task"]

    # Test 3: List tools
    print("\nTest 3: List tools")
    result = subprocess.run(
        ["python3", "-m", "tool_selector.main", "--list-tools"],
        capture_output=True,
        text=True
    )
    print(f"Output:\n{result.stdout}")
    assert "Available tools:" in result.stdout

    # Test 4: Top N tools
    print("\nTest 4: Top N tools")
    result = subprocess.run(
        ["python3", "-m", "tool_selector.main", "--top", "2", "send an email notification"],
        capture_output=True,
        text=True
    )
    print(f"Output:\n{result.stdout}")
    lines = result.stdout.strip().split('\n')
    tool_lines = [line for line in lines if line.startswith('  - ')]
    assert len(tool_lines) == 2

    print("\nAll tests passed!")

if __name__ == "__main__":
    test_tool_selector()