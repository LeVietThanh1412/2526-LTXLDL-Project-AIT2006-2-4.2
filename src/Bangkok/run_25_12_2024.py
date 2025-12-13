#!/usr/bin/env python3
"""
Script to run Bangkok data processing notebooks for 25 December 2024 snapshot
Execution order follows dependency chain
"""

import subprocess
import sys
from pathlib import Path

# Configuration
SNAPSHOT_DIR = "25 December, 2024"
NOTEBOOKS = [
    "data_processing_bangkok_neighbourhoods.ipynb",
    "data_processing_bangkok_neighbourhoods_geojson.ipynb",
    "data_processing_bangkok_listings.ipynb",
    "data_processing_bangkok_listings_gz.ipynb",
    "data_processing_bangkok_reviews.ipynb",
    "data_processing_bangkok_reviews_gz.ipynb",
    "data_processing_bangkok_calendar.ipynb"
]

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
    snapshot_dir = script_dir / SNAPSHOT_DIR
    
    if not snapshot_dir.exists():
        print(f"ERROR: Snapshot directory not found: {snapshot_dir}")
        sys.exit(1)
    
    print(f"Processing Bangkok snapshot: {SNAPSHOT_DIR}")
    print(f"Total notebooks: {len(NOTEBOOKS)}")
    
    success_count = 0
    failed_notebooks = []
    
    for notebook in NOTEBOOKS:
        notebook_path = snapshot_dir / notebook
        
        if not notebook_path.exists():
            print(f"WARNING: Notebook not found: {notebook}")
            continue
        
        if run_notebook(notebook_path):
            success_count += 1
        else:
            failed_notebooks.append(notebook)
            print(f"\nStopping execution due to error in {notebook}")
            break
    
    # Summary
    print(f"\n{'='*80}")
    print("EXECUTION SUMMARY")
    print(f"{'='*80}")
    print(f"Successful: {success_count}/{len(NOTEBOOKS)}")
    
    if failed_notebooks:
        print(f"\nFailed notebooks:")
        for nb in failed_notebooks:
            print(f"  - {nb}")
        sys.exit(1)
    else:
        print(f"\nAll notebooks executed successfully!")
        sys.exit(0)

if __name__ == "__main__":
    main()
