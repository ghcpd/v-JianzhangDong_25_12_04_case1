#!/usr/bin/env python3
"""
quick_test.py - Quick test runner without full environment setup

Runs tests directly with current Python environment.
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime


def run_tests():
    """Execute all test files"""
    project_root = Path(__file__).parent.resolve()
    logs_dir = project_root / "logs"
    log_file = logs_dir / "test_run.log"
    tests_dir = project_root / "tests"
    
    # Add project root to Python path so imports work
    sys.path.insert(0, str(project_root))
    
    # Create logs directory
    logs_dir.mkdir(exist_ok=True)
    
    # Clear previous log
    with open(log_file, "w", encoding="utf-8") as f:
        f.write(f"Test Run: {datetime.now().isoformat()}\n")
        f.write("=" * 70 + "\n\n")
    
    test_files = sorted(tests_dir.glob("*.py"))
    results = {}
    
    print("=" * 70)
    print("Running Tests")
    print("=" * 70)
    
    for test_file in test_files:
        print(f"\nRunning {test_file.name}...")
        
        try:
            result = subprocess.run(
                [sys.executable, str(test_file)],
                capture_output=True,
                text=True,
                timeout=30,
                cwd=project_root,
                env={**os.environ, "PYTHONPATH": str(project_root)}
            )
            
            # Log output
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"Test: {test_file.name}\n")
                f.write("-" * 70 + "\n")
                if result.stdout:
                    f.write(f"STDOUT:\n{result.stdout}\n")
                if result.stderr:
                    f.write(f"STDERR:\n{result.stderr}\n")
                f.write("\n")
            
            if result.returncode == 0:
                print(f"  [PASS] {test_file.name}")
                results[test_file.name] = "PASS"
            else:
                print(f"  [FAIL] {test_file.name} (exit code: {result.returncode})")
                results[test_file.name] = "FAIL"
                
        except subprocess.TimeoutExpired:
            print(f"  [FAIL] {test_file.name} timed out")
            results[test_file.name] = "TIMEOUT"
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"Test: {test_file.name}\n")
                f.write("Status: TIMEOUT\n\n")
        except Exception as e:
            print(f"  [FAIL] {test_file.name} error: {e}")
            results[test_file.name] = "ERROR"
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"Test: {test_file.name}\n")
                f.write(f"Error: {e}\n\n")
    
    # Summary
    print("\n" + "=" * 70)
    print("Test Summary")
    print("=" * 70)
    for test_name, status in results.items():
        status_str = f"[{status}]" if status in ["PASS", "FAIL"] else f"[{status}]"
        print(f"  {test_name}: {status_str}")
    
    passed = sum(1 for s in results.values() if s == "PASS")
    total = len(results)
    print(f"\nPassed: {passed}/{total}")
    print(f"Logs: {log_file}")
    print("=" * 70)
    
    return all(s == "PASS" for s in results.values())


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
