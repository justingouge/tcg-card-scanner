#!/usr/bin/env python3
"""
Test runner script for TCG Card Scanner backend.
Run tests with various options.
"""

import subprocess
import sys
import os

def run_tests(args=None):
    """Run pytest with given arguments."""
    if args is None:
        args = []

    cmd = [sys.executable, "-m", "pytest"] + args
    print(f"Running: {' '.join(cmd)}")
    return subprocess.run(cmd, cwd=os.path.dirname(__file__))

def main():
    """Main entry point."""
    if len(sys.argv) == 1:
        # Run all tests
        print("Running all tests...")
        result = run_tests()
    else:
        # Pass through arguments to pytest
        result = run_tests(sys.argv[1:])

    sys.exit(result.returncode)

if __name__ == "__main__":
    main()