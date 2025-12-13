#!/usr/bin/env python3
"""
Script to run all Singapore data processing notebooks for 28 September, 2025
Order: neighbourhoods -> neighbourhoods_geojson -> listings -> listings_gz -> reviews -> reviews_gz -> calendar
"""

import subprocess
import sys
from pathlib import Path

# Configuration
SNAPSHOT_FOLDER = "28 September, 2025"
NOTEBOOKS = [
    "data_processing_singapore_neighbourhoods.ipynb",
    "data_processing_singapore_neighbourhoods_json.ipynb",
    "data_processing_singapore_listings.ipynb",
    "data_processing_singapore_listings_gz.ipynb",
    "data_processing_singapore_reviews.ipynb",
    "data_processing_singapore_reviews_gz.ipynb",
    "data_processing_singapore_calendar.ipynb",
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
    snapshot_dir = script_dir / SNAPSHOT_FOLDER
    
    if not snapshot_dir.exists():
        print(f"ERROR: Snapshot folder not found: {snapshot_dir}")
        sys.exit(1)
    
    print(f"Processing snapshot: {SNAPSHOT_FOLDER}")
    print(f"Location: {snapshot_dir}")
    
    # Run each notebook in order
    failed = []
    for notebook_name in NOTEBOOKS:
        notebook_path = snapshot_dir / notebook_name
        
        if not notebook_path.exists():
            print(f"WARNING: Notebook not found: {notebook_name}")
            failed.append(notebook_name)
            continue
        
        success = run_notebook(notebook_path)
        if not success:
            failed.append(notebook_name)
            print(f"\nFailed to execute: {notebook_name}")
            print("Stopping execution due to error.")
            sys.exit(1)
    
    # Summary
    print(f"\n{'='*80}")
    print("EXECUTION SUMMARY")
    print(f"{'='*80}")
    print(f"Total notebooks: {len(NOTEBOOKS)}")
    print(f"Successfully executed: {len(NOTEBOOKS) - len(failed)}")
    print(f"Failed: {len(failed)}")
    
    if failed:
        print(f"\nFailed notebooks:")
        for nb in failed:
            print(f"  - {nb}")
        sys.exit(1)
    else:
        print(f"\nAll notebooks executed successfully for {SNAPSHOT_FOLDER}!")
        sys.exit(0)

if __name__ == "__main__":
    main()
