#!/usr/bin/env python
"""
Script to run all tests for the Task Management API
"""

import subprocess
import sys
import os

def run_tests():
    """Run all tests using pytest"""
    print("Running tests...")

    # Change to the project directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # Run pytest with verbose output
    result = subprocess.run([
        sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"
    ], capture_output=True, text=True)

    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)

    return result.returncode

if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)