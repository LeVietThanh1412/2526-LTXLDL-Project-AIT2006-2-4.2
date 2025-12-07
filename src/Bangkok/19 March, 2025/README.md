# Data Processing - Bangkok (19 March, 2025)

## Snapshot Information

**Date:** 19 March, 2025 (Mùa xuân)

**Context:** Thời điểm giao mùa với:
- Thời tiết dễ chịu (không quá nóng)
- Du khách Châu Âu và Mỹ đông
- Giá phòng trung bình

## Input Data

### Raw data location
```
raw/Bangkok/19 March, 2025/
├── listings.csv (16 columns)
├── listings.csv.gz (79 columns)
├── calendar.csv.gz
├── reviews.csv
├── reviews.csv.gz
├── neighbourhoods.csv (50 Bangkok districts)
└── neighbourhoods.geojson
```

## Notebook

**File:** `data_processing_bangkok_listings.ipynb`

**Purpose:** Làm sạch và xử lý dữ liệu thô, gán QA flags, xuất dữ liệu đã xử lý.

## Processing Pipeline

Pipeline tương tự như snapshot Dec 2024 với các bước:

1. Load raw data (7 files)
2. Data type conversion
3. Text cleaning (HTML removal, whitespace normalization)
4. Neighbourhood validation (50 Bangkok districts)
5. Room type validation (4 accepted types)
6. QA flag assignment (PASS/WARNING/FAIL)
7. Export processed data
8. Generate QA summary

**Xem chi tiết:** `../25 December, 2024/README.md`

## Output Files

### Processed data location
```
processed/clean-data/BangkokProcessed/19 March, 2025/
├── listings_processed.csv
├── listings_detailed_processed.csv.gz
├── calendar_processed.csv.gz
├── reviews_processed.csv
├── reviews_detailed_processed.csv.gz
├── neighbourhoods_processed.csv
└── neighbourhoods_processed.geojson
```

### New columns added

Same as Dec 2024 snapshot:
- `qa_flag`: PASS, WARNING, or FAIL
- `qa_reason`: Detailed reason if WARNING or FAIL
- `neighbourhood_valid`: Boolean
- `room_type_valid`: Boolean

## Known Issues (Mar 2025 Snapshot)

### Issue 1: Room Type Contamination (CRITICAL)

**Problem:** 113 listings có `room_type` không hợp lệ - chứa giá trị price thay vì room type.

**Examples of invalid values:**
```
1000
1100
1200
24137
1800
2000
```

**Root cause:** Leading/trailing spaces trong room_type column khiến validation fail, và dữ liệu bị corrupt với giá trị từ column khác.

**Impact:**
- 113 listings được gán QA flag = FAIL
- Không ảnh hưởng KPI vì đã được filter trong KPI notebook
- Room type distribution vẫn chính xác (12 rows = 3 snapshots × 4 types)

**Solution implemented:**
```python
# Strip whitespace BEFORE validation (critical step!)
listings['room_type'] = listings['room_type'].str.strip()

# Then validate
valid_room_types = ['Entire home/apt', 'Private room', 'Shared room', 'Hotel room']
listings['room_type_valid'] = listings['room_type'].isin(valid_room_types)

# Mark invalid as FAIL
invalid_mask = ~listings['room_type_valid']
listings.loc[invalid_mask, 'qa_flag'] = 'FAIL'
listings.loc[invalid_mask, 'qa_reason'] = 'Invalid room_type'
```

**Validation:**
```python
# Check how many invalid room_types
invalid_count = (~listings['room_type'].isin(valid_room_types)).sum()
print(f"Invalid room_types: {invalid_count}")  # Should be 113 for this snapshot

# Check they are marked as FAIL
assert (listings[~listings['room_type_valid']]['qa_flag'] == 'FAIL').all()
```

## Data Quality Report

### QA Flag Distribution (Expected)

**PASS:** ~80-85% (lower than usual due to room_type issue)

**WARNING:** ~5-10%
- New listings without reviews
- Missing reviews_per_month

**FAIL:** ~5-10% (higher than usual)
- 113 listings: Invalid room_type (contaminated data)
- ~1-2%: Invalid neighbourhood
- <1%: Invalid price

### Specific Counts

```python
# Example output from QA summary
qa_counts = listings['qa_flag'].value_counts()
# PASS: ~16,000-18,000
# WARNING: ~1,000-2,000
# FAIL: ~1,200-1,500 (includes 113 room_type issues)
```

## Validation Checks

### Check 1: Room type issue detection

```python
# Count invalid room_types
invalid_room_types = listings[~listings['room_type'].isin(valid_room_types)]
print(f"Invalid count: {len(invalid_room_types)}")  # Should be 113

# See examples
print(invalid_room_types['room_type'].value_counts().head(10))
```

### Check 2: All invalid marked as FAIL

```python
# Verify all invalid room_types are FAIL
assert (listings[~listings['room_type_valid']]['qa_flag'] == 'FAIL').all()
```

### Check 3: Valid data for KPI

```python
# After filtering FAIL, should have clean data
valid_data = listings[listings['qa_flag'].isin(['PASS', 'WARNING'])]

# All room_types should be valid
assert valid_data['room_type'].isin(valid_room_types).all()

# Count should be 4 types only
assert valid_data['room_type'].nunique() == 4
```

## Impact on Downstream Analysis

### KPI Calculation

**Before fix:** KPI files would have incorrect counts
- Room type distribution: 120 rows instead of 12 (30 room types × 3 snapshots × 4 valid types)
- Price by room type: Meaningless values for invalid types

**After fix:** KPI files correct
- Room type distribution: 12 rows (3 snapshots × 4 types)
- All room_types in ['Entire home/apt', 'Private room', 'Shared room', 'Hotel room']

**Verification in KPI notebook:**
```python
# Load Bangkok Mar 2025 processed data
df = pd.read_csv('processed/clean-data/BangkokProcessed/19 March, 2025/listings_processed.csv')

# Filter valid only
df_valid = df[df['qa_flag'].isin(['PASS', 'WARNING'])]

# Check room types
print(df_valid['room_type'].unique())
# Output: ['Entire home/apt', 'Private room', 'Shared room', 'Hotel room']

# Count distribution
print(df_valid['room_type'].value_counts())
```

### Visualization

No impact - visualizations use KPI files which already filtered invalid data.

## Troubleshooting

### Issue: Still seeing invalid room_types in KPI

**Cause:** Forgot to filter by qa_flag in KPI notebook.

**Solution:**
```python
# Always filter before calculating KPI
df = pd.read_csv('processed/clean-data/BangkokProcessed/19 March, 2025/listings_processed.csv')
df_valid = df[df['qa_flag'].isin(['PASS', 'WARNING'])]  # Critical!

# Then calculate KPI
kpi = df_valid.groupby('room_type')['price'].median()
```

### Issue: Room type count is 120 instead of 12

**Cause:** Using raw data or not filtering FAIL records.

**Solution:** Check you are using `listings_processed.csv` and filtering by qa_flag.

## Comparison with Other Snapshots

### Dec 2024 Snapshot
- No room_type issues
- Higher PASS rate (~90%)
- Cleaner data overall

### Jun 2025 Snapshot
- To be determined (not processed yet at time of this writing)

### Recommendation
Always check `qa_summary.csv` after processing each snapshot to catch issues early.

## Usage Notes

### For KPI calculation

```python
# Load processed data
bangkok_mar = pd.read_csv('processed/clean-data/BangkokProcessed/19 March, 2025/listings_processed.csv')

# CRITICAL: Filter valid data only
bangkok_mar_valid = bangkok_mar[bangkok_mar['qa_flag'].isin(['PASS', 'WARNING'])]

# Add snapshot date
bangkok_mar_valid['snapshot_date'] = '2025-03-19'

# Now safe to calculate KPI
median_price = bangkok_mar_valid['price'].median()
```

### For investigating issues

```python
# Load processed data
df = pd.read_csv('processed/clean-data/BangkokProcessed/19 March, 2025/listings_processed.csv')

# Get all FAIL records
fail_records = df[df['qa_flag'] == 'FAIL']

# Breakdown by reason
print(fail_records['qa_reason'].value_counts())
# Output:
#   Invalid room_type         113
#   Invalid neighbourhood     50
#   Invalid price             10
```

## Dependencies

Same as Dec 2024 snapshot:
```python
import pandas as pd
import numpy as np
import geopandas as gpd
import html
import re
import os
```

## Execution Time

**Estimated runtime:** 60-120 seconds

Same as Dec 2024 snapshot.

## Next Steps

After running this notebook:
1. **CRITICAL:** Check `reports/qa_summary.csv` for FAIL count
2. Verify 113 listings marked as FAIL due to invalid room_type
3. Proceed to final snapshot: `../24 June, 2025/data_processing_bangkok_listings.ipynb`
4. After all 3 snapshots done, run KPI calculation: `../KPI/Bangkok_Kpi.ipynb`

## References

- **Main README:** `../README.md`
- **Dec 2024 processing (template):** `../25 December, 2024/README.md`
- **KPI calculation:** `../KPI/README.md`
- **QA Summary report:** `reports/qa_summary.csv`

## Lessons Learned

### Always strip whitespace before validation
```python
# Bad - may miss contaminated data
df['room_type_valid'] = df['room_type'].isin(valid_room_types)

# Good - catches contamination
df['room_type'] = df['room_type'].str.strip()
df['room_type_valid'] = df['room_type'].isin(valid_room_types)
```

### Check raw data quality early
Run quick validation right after loading:
```python
# After loading
print("Unique room_types:", df['room_type'].unique())
print("Suspicious:", df['room_type'][~df['room_type'].isin(valid_room_types)].unique())
```

### Document all known issues
Critical for reproducibility and explaining results to stakeholders.
