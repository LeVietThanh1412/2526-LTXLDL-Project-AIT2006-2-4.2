#!/usr/bin/env python3
"""
RUN ALL PIPELINE
Chay toan bo pipeline xu ly du lieu, tinh KPI, truc quan hoa cho 3 thanh pho
Thu tu: Bangkok -> Singapore -> Taipei -> Advance (Forecasting + Maps)
"""

import subprocess
import sys
import os
from datetime import datetime

def print_header(message):
    """In header dep"""
    print("\n" + "="*80)
    print(f"  {message}")
    print("="*80)

def print_section(message):
    """In section"""
    print("\n" + "-"*80)
    print(f"  {message}")
    print("-"*80)

def run_script(script_path, description):
    """Chay mot Python script"""
    print_section(f"Dang chay: {description}")
    print(f"  Script: {script_path}")
    
    try:
        result = subprocess.run(
            [sys.executable, script_path],
            check=True,
            capture_output=False,
            text=True
        )
        print(f"  [OK] {description} - THANH CONG")
        return True
    except subprocess.CalledProcessError as e:
        print(f"  [X] {description} - THAT BAI")
        print(f"  Loi: {e}")
        return False
    except FileNotFoundError:
        print(f"  [X] Khong tim thay file: {script_path}")
        return False

def main():
    start_time = datetime.now()
    print_header("BAT DAU PIPELINE - AIRBNB DATA ANALYSIS")
    print(f"Thoi gian bat dau: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Track thanh cong/that bai
    results = []
    
    # =========================================================================
    # BANGKOK PIPELINE
    # =========================================================================
    print_header("BANGKOK PIPELINE")
    
    bangkok_steps = [
        ("Bangkok/run_25_12_2024.py", "Bangkok - Xu ly du lieu 25 Dec 2024"),
        ("Bangkok/run_19_03_2025.py", "Bangkok - Xu ly du lieu 19 Mar 2025"),
        ("Bangkok/run_24_06_2025.py", "Bangkok - Xu ly du lieu 24 Jun 2025"),
        ("Bangkok/run_kpi.py", "Bangkok - Tinh toan KPI"),
        ("Bangkok/run_visualization.py", "Bangkok - Tao bieu do truc quan"),
    ]
    
    for script, desc in bangkok_steps:
        success = run_script(script, desc)
        results.append((desc, success))
    
    # =========================================================================
    # SINGAPORE PIPELINE
    # =========================================================================
    print_header("SINGAPORE PIPELINE")
    
    singapore_steps = [
        ("Singapore/run_28_12_2024.py", "Singapore - Xu ly du lieu 28 Dec 2024"),
        ("Singapore/run_21_03_2025.py", "Singapore - Xu ly du lieu 21 Mar 2025"),
        ("Singapore/run_25_06_2025.py", "Singapore - Xu ly du lieu 25 Jun 2025"),
        ("Singapore/run_28_09_2025.py", "Singapore - Xu ly du lieu 28 Sep 2025"),
        ("Singapore/run_kpi.py", "Singapore - Tinh toan KPI"),
        ("Singapore/run_visualization.py", "Singapore - Tao bieu do truc quan"),
    ]
    
    for script, desc in singapore_steps:
        success = run_script(script, desc)
        results.append((desc, success))
    
    # =========================================================================
    # TAIPEI PIPELINE
    # =========================================================================
    print_header("TAIPEI PIPELINE")
    
    taipei_steps = [
        ("Taipei/run_31_12_2024.py", "Taipei - Xu ly du lieu 31 Dec 2024"),
        ("Taipei/run_28_03_2025.py", "Taipei - Xu ly du lieu 28 Mar 2025"),
        ("Taipei/run_29_06_2025.py", "Taipei - Xu ly du lieu 29 Jun 2025"),
        ("Taipei/run_kpi.py", "Taipei - Tinh toan KPI"),
        ("Taipei/run_visualization.py", "Taipei - Tao bieu do truc quan"),
    ]
    
    for script, desc in taipei_steps:
        success = run_script(script, desc)
        results.append((desc, success))
    
    # =========================================================================
    # ADVANCE ANALYTICS
    # =========================================================================
    print_header("ADVANCE ANALYTICS")
    
    advance_steps = [
        ("Advance/Kepler.py", "Advance - Tao Kepler Heatmaps"),
        ("Advance/Folium_Choropleth.py", "Advance - Tao Folium Choropleth Maps"),
    ]
    
    for script, desc in advance_steps:
        success = run_script(script, desc)
        results.append((desc, success))
    
    # NOTE: Forecasting model la Jupyter Notebook, khong chay tu dong
    print_section("Advance - Forecasting Model (Jupyter Notebook)")
    print("  [INFO] File: Advance/forecasting_model.ipynb")
    print("  [INFO] Vui long chay notebook thu cong de tao du bao")
    results.append(("Advance - Forecasting Model", None))
    
    # =========================================================================
    # TONG KET
    # =========================================================================
    end_time = datetime.now()
    duration = end_time - start_time
    
    print_header("TONG KET KET QUA")
    print(f"Thoi gian ket thuc: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Tong thoi gian: {duration}")
    print()
    
    success_count = sum(1 for _, status in results if status is True)
    fail_count = sum(1 for _, status in results if status is False)
    skip_count = sum(1 for _, status in results if status is None)
    
    print(f"Tong so buoc: {len(results)}")
    print(f"  [OK] Thanh cong: {success_count}")
    print(f"  [X] That bai:   {fail_count}")
    print(f"  [INFO] Bo qua:  {skip_count}")
    print()
    
    print("Chi tiet ket qua:")
    for desc, status in results:
        if status is True:
            status_str = "[OK] THANH CONG"
        elif status is False:
            status_str = "[X] THAT BAI"
        else:
            status_str = "[INFO] BO QUA"
        print(f"  {status_str:20s} - {desc}")
    
    print("\n" + "="*80)
    
    if fail_count > 0:
        print("CANH BAO: Co mot so buoc that bai!")
        print("Vui long kiem tra log de biet chi tiet.")
        return 1
    else:
        print("TAT CA CAC BUOC DA HOAN THANH THANH CONG!")
        return 0

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n[!] Nguoi dung huy thuc thi!")
        sys.exit(130)
    except Exception as e:
        print(f"\n\n[X] LOI NGHIEM TRONG: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
