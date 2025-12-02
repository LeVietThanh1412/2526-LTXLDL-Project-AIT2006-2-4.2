# Data Processing - Bangkok (24 June, 2025)

## Snapshot Information

**Date:** 24 June, 2025 (Mùa hè)

**Context:** Thời điểm cao điểm du lịch với:
- Mùa hè Bắc bán cầu (vacation season)
- Du khách gia đình đông
- Giá phòng có thể cao hơn mức trung bình

## Input Data

### Raw data location
```
raw/Bangkok/24 June, 2025/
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

Pipeline tương tự như 2 snapshot trước với các bước:

1. Load raw data (7 files)
2. Data type conversion
3. Text cleaning (HTML removal, whitespace normalization)
4. Neighbourhood validation (50 Bangkok districts)
5. Room type validation (4 accepted types)
6. QA flag assignment (PASS/WARNING/FAIL)
7. Export processed data
8. Generate QA summary

**Xem chi tiết:** `../25 December, 2024/README.md`

**Lưu ý:** Apply fix từ Mar 2025 snapshot - strip whitespace trước validation để tránh room_type contamination.

## Output Files

### Processed data location
```
processed/clean-data/BangkokProcessed/24 June, 2025/
├── listings_processed.csv
├── listings_detailed_processed.csv.gz
├── calendar_processed.csv.gz
├── reviews_processed.csv
├── reviews_detailed_processed.csv.gz
├── neighbourhoods_processed.csv
└── neighbourhoods_processed.geojson
```

### New columns added

Same as previous snapshots:
- `qa_flag`: PASS, WARNING, or FAIL
- `qa_reason`: Detailed reason if WARNING or FAIL
- `neighbourhood_valid`: Boolean
- `room_type_valid`: Boolean

## Data Quality Report

### QA Flag Distribution (Expected)

**PASS:** ~85-90%
- Listings với dữ liệu hoàn chỉnh và hợp lệ
- Higher than Mar 2025 if no room_type issues

**WARNING:** ~5-10%
- New listings without reviews
- Missing reviews_per_month

**FAIL:** ~1-5%
- Invalid neighbourhood
- Invalid room_type (if any)
- Invalid price

### Expected vs Previous Snapshots

**Dec 2024:**
- PASS: ~90% (clean snapshot)
- FAIL: ~2-3% (typical issues only)

**Mar 2025:**
- PASS: ~80-85% (room_type contamination)
- FAIL: ~8-10% (113 extra FAIL from room_type)

**Jun 2025:**
- PASS: ~85-90% (expected to be cleaner than Mar)
- FAIL: ~2-5% (no known major issues)

## Validation Checks

### Check 1: Room type validation

```python
# Verify all room_types are valid
valid_room_types = ['Entire home/apt', 'Private room', 'Shared room', 'Hotel room']

# After stripping whitespace
listings['room_type'] = listings['room_type'].str.strip()

# Check for invalid values
invalid = listings[~listings['room_type'].isin(valid_room_types)]
print(f"Invalid room_types: {len(invalid)}")  # Should be low (< 50 expected)

# See what invalid values exist
if len(invalid) > 0:
    print(invalid['room_type'].value_counts())
```

### Check 2: Neighbourhood validation

```python
# Load valid neighbourhoods
neighbourhoods = pd.read_csv('raw/Bangkok/24 June, 2025/neighbourhoods.csv')
valid_neighbourhoods = neighbourhoods['neighbourhood'].unique()

# Check invalid
invalid_nh = listings[~listings['neighbourhood'].isin(valid_neighbourhoods)]
print(f"Invalid neighbourhoods: {len(invalid_nh)}")
```

### Check 3: No NULL in qa_flag

```python
# After processing, all records should have qa_flag
assert listings['qa_flag'].isna().sum() == 0
assert listings['qa_flag'].isin(['PASS', 'WARNING', 'FAIL']).all()
```

### Check 4: Price validation

```python
# For valid records (PASS/WARNING), price should be positive
valid_records = listings[listings['qa_flag'].isin(['PASS', 'WARNING'])]
assert (valid_records['price'] > 0).all()
assert valid_records['price'].dtype in ['float64', 'int64']
```

## Known Issues (Jun 2025 Snapshot)

### No major issues expected

Based on previous snapshots:
- Dec 2024: Clean data
- Mar 2025: Room_type contamination (113 listings)
- Jun 2025: Expected to be clean (no known issues at time of documentation)

**If issues found:** Document here after processing.

## Seasonal Analysis Notes

### Comparison with other seasons

**Price trends:**
- Dec 2024: High (holiday season)
- Mar 2025: Medium (pleasant weather)
- Jun 2025: High (summer vacation)

**Expected:** Jun 2025 median price should be higher or similar to Dec 2024.

**Occupancy rates:**
- Dec 2024: High (peak season)
- Mar 2025: Medium-High
- Jun 2025: High (summer travel)

**Expected:** Jun 2025 occupancy rate should be highest among 3 snapshots.

**Active listings:**
- Should increase over time as market grows
- Jun 2025 expected to have most listings

## Usage Notes

### For KPI calculation

```python
# Load processed data
bangkok_jun = pd.read_csv('processed/clean-data/BangkokProcessed/24 June, 2025/listings_processed.csv')

# Filter valid data
bangkok_jun_valid = bangkok_jun[bangkok_jun['qa_flag'].isin(['PASS', 'WARNING'])]

# Add snapshot date
bangkok_jun_valid['snapshot_date'] = '2025-06-24'

# Calculate KPI
median_price = bangkok_jun_valid['price'].median()
print(f"Jun 2025 median price: {median_price:.2f} THB")
```

### For seasonal comparison

```python
# Load all 3 snapshots
dec = pd.read_csv('processed/clean-data/BangkokProcessed/25 December, 2024/listings_processed.csv')
mar = pd.read_csv('processed/clean-data/BangkokProcessed/19 March, 2025/listings_processed.csv')
jun = pd.read_csv('processed/clean-data/BangkokProcessed/24 June, 2025/listings_processed.csv')

# Filter valid only
dec_valid = dec[dec['qa_flag'].isin(['PASS', 'WARNING'])]
mar_valid = mar[mar['qa_flag'].isin(['PASS', 'WARNING'])]
jun_valid = jun[jun['qa_flag'].isin(['PASS', 'WARNING'])]

# Compare median prices
print(f"Dec 2024: {dec_valid['price'].median():.2f} THB")
print(f"Mar 2025: {mar_valid['price'].median():.2f} THB")
print(f"Jun 2025: {jun_valid['price'].median():.2f} THB")

# Compare occupancy rates
dec_valid['occupancy_rate'] = ((365 - dec_valid['availability_365']) / 365) * 100
mar_valid['occupancy_rate'] = ((365 - mar_valid['availability_365']) / 365) * 100
jun_valid['occupancy_rate'] = ((365 - jun_valid['availability_365']) / 365) * 100

print(f"\nDec 2024: {dec_valid['occupancy_rate'].median():.2f}%")
print(f"Mar 2025: {mar_valid['occupancy_rate'].median():.2f}%")
print(f"Jun 2025: {jun_valid['occupancy_rate'].median():.2f}%")
```

## Troubleshooting

### Issue: Prices seem unusually high/low

**Possible causes:**
- Exchange rate changes
- Data quality issues
- Market conditions

**Investigation:**
```python
# Check price distribution
print(listings['price'].describe())

# Check for outliers
Q1 = listings['price'].quantile(0.25)
Q3 = listings['price'].quantile(0.75)
IQR = Q3 - Q1
outliers = listings[(listings['price'] < Q1 - 1.5*IQR) | (listings['price'] > Q3 + 1.5*IQR)]
print(f"Outliers: {len(outliers)} ({len(outliers)/len(listings)*100:.2f}%)")
```

### Issue: Fewer listings than previous snapshots

**Possible causes:**
- Hosts removed listings
- Seasonal variation
- Data collection issues

**Investigation:**
```python
# Compare total counts
print(f"Dec 2024: {len(dec)} listings")
print(f"Mar 2025: {len(mar)} listings")
print(f"Jun 2025: {len(jun)} listings")

# Check for common listing IDs
common_ids = set(dec['id']) & set(mar['id']) & set(jun['id'])
print(f"Listings present in all 3 snapshots: {len(common_ids)}")
```

### Issue: Room type distribution very different

**Investigation:**
```python
# Compare distributions
dec_valid['room_type'].value_counts(normalize=True) * 100
mar_valid['room_type'].value_counts(normalize=True) * 100
jun_valid['room_type'].value_counts(normalize=True) * 100

# Check for data quality
print(f"Dec FAIL count: {(dec['qa_flag'] == 'FAIL').sum()}")
print(f"Mar FAIL count: {(mar['qa_flag'] == 'FAIL').sum()}")
print(f"Jun FAIL count: {(jun['qa_flag'] == 'FAIL').sum()}")
```

## Dependencies

Same as previous snapshots:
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

Same as previous snapshots.

## Completion Checklist

After processing Jun 2025 snapshot, verify:

- [ ] All 7 files processed and exported
- [ ] QA flags assigned to all records
- [ ] `qa_summary.csv` updated with Jun 2025 stats
- [ ] No major data quality issues (FAIL < 5%)
- [ ] Price and occupancy rate are reasonable
- [ ] Room type distribution is consistent with previous snapshots
- [ ] File paths are correct: `processed/clean-data/BangkokProcessed/24 June, 2025/`

## Next Steps

After completing all 3 snapshots:

1. **Review QA Summary:**
   ```bash
   cat reports/qa_summary.csv
   ```

2. **Run KPI Calculation:**
   ```
   ../KPI/Bangkok_Kpi.ipynb
   ```

3. **Generate Visualizations:**
   ```
   ../Visualization/Bangkok_Visualization.ipynb
   ```

4. **Analyze Results:**
   - Compare seasonal trends
   - Identify top neighbourhoods
   - Analyze price elasticity
   - Occupancy patterns

## References

- **Main README:** `../README.md`
- **Dec 2024 processing (template):** `../25 December, 2024/README.md`
- **Mar 2025 processing (room_type fix):** `../19 March, 2025/README.md`
- **KPI calculation:** `../KPI/README.md`
- **QA Summary report:** `reports/qa_summary.csv`

## Best Practices Applied

### From Dec 2024 snapshot:
- Comprehensive data cleaning
- Proper type conversion
- QA flag system

### From Mar 2025 snapshot:
- **Critical:** Strip whitespace before validation
- Document known issues thoroughly
- Add validation checks for common problems

### For Jun 2025 snapshot:
- Apply all previous fixes
- Double-check seasonal patterns make sense
- Prepare for final analysis across all 3 snapshots

## Project Completion Status

After processing this snapshot, Bangkok analysis is complete:

- **Data Processing:** ✓ Done (3 snapshots)
- **KPI Calculation:** Ready to run
- **Visualization:** Ready to run
- **Analysis:** Ready for insights

**Next major milestone:** Complete KPI and visualization, then create final report with seasonal analysis and recommendations.
