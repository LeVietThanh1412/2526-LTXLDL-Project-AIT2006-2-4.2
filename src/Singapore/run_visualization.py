#!/usr/bin/env python3
"""
Script to run Singapore visualization notebook
Run this after KPI calculation is complete
"""

import subprocess
import sys
from pathlib import Path

# Configuration
VIZ_NOTEBOOK = "visualization_code/visualization.ipynb"

def run_notebook(notebook_path):
    """Execute a Jupyter notebook using nbconvert"""
    print(f"\n{'='*80}")
    print(f"Running: {notebook_path.name}")
    print(f"{'='*80}\n")
    
    cmd = [
        "jupyter", "nbconvert",
        "--to", "notebook",
        "--execute",
        "--inplace",
        "--ExecutePreprocessor.timeout=600",
        str(notebook_path)
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"ERROR running {notebook_path.name}")
        print(f"STDERR: {result.stderr}")
        return False
    else:
        print(f"SUCCESS: {notebook_path.name}")
        return True

def main():
    # Get the script directory
    script_dir = Path(__file__).parent
    notebook_path = script_dir / VIZ_NOTEBOOK
    
    if not notebook_path.exists():
        print(f"ERROR: Visualization notebook not found: {notebook_path}")
        sys.exit(1)
    
    print(f"Processing Singapore Visualization")
    print(f"Location: {notebook_path}")
    
    success = run_notebook(notebook_path)
    
    # Summary
    print(f"\n{'='*80}")
    print("EXECUTION SUMMARY")
    print(f"{'='*80}")
    
    if not success:
        print(f"\nFailed to execute visualization")
        sys.exit(1)
    else:
        print(f"\nVisualization completed successfully!")
        print(f"Check figures/Singapore/ for generated charts")
        sys.exit(0)

if __name__ == "__main__":
    main()
