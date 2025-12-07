# Data Processing - Bangkok (25 December, 2024)

## Snapshot Information

**Date:** 25 December, 2024 (Mùa cao điểm cuối năm)

**Context:** Thời điểm đặc biệt với:
- Lễ Giáng sinh và năm mới
- Du khách quốc tế đông
- Giá phòng thường ở mức cao

## Input Data

### Raw data location
```
raw/Bangkok/25 December, 2024/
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

### Step 1: Load Raw Data

Load 7 file types từ thư mục `raw/Bangkok/25 December, 2024/`:

```python
# Main listings file (16 columns)
listings = pd.read_csv('raw/Bangkok/25 December, 2024/listings.csv')

# Detailed listings (79 columns)
listings_detailed = pd.read_csv('raw/Bangkok/25 December, 2024/listings.csv.gz')

# Calendar data
calendar = pd.read_csv('raw/Bangkok/25 December, 2024/calendar.csv.gz')

# Reviews
reviews = pd.read_csv('raw/Bangkok/25 December, 2024/reviews.csv')
reviews_detailed = pd.read_csv('raw/Bangkok/25 December, 2024/reviews.csv.gz')

# Neighbourhoods
neighbourhoods = pd.read_csv('raw/Bangkok/25 December, 2024/neighbourhoods.csv')
neighbourhoods_geo = gpd.read_file('raw/Bangkok/25 December, 2024/neighbourhoods.geojson')
```

### Step 2: Data Type Conversion

Convert columns sang đúng data type:

```python
# Price: Remove '$' and ',' then convert to float
listings['price'] = listings['price'].str.replace('$', '').str.replace(',', '').astype(float)

# Date columns
listings['last_review'] = pd.to_datetime(listings['last_review'], errors='coerce')

# Numeric columns
listings['minimum_nights'] = pd.to_numeric(listings['minimum_nights'], errors='coerce')
listings['number_of_reviews'] = pd.to_numeric(listings['number_of_reviews'], errors='coerce')
listings['reviews_per_month'] = pd.to_numeric(listings['reviews_per_month'], errors='coerce')
listings['availability_365'] = pd.to_numeric(listings['availability_365'], errors='coerce')
```

### Step 3: Text Cleaning

Clean text fields để loại bỏ HTML, khoảng trắng thừa, và escape quotes:

```python
import html
import re

def clean_text(text):
    """Clean text fields"""
    if pd.isna(text):
        return text
    
    # Remove HTML tags
    text = html.unescape(text)
    text = re.sub(r'<[^>]+>', '', text)
    
    # Normalize whitespace
    text = ' '.join(text.split())
    
    # Escape quotes
    text = text.replace('"', '""')
    
    return text

# Apply to text columns
text_columns = ['name', 'host_name']
for col in text_columns:
    if col in listings.columns:
        listings[col] = listings[col].apply(clean_text)
```

### Step 4: Neighbourhood Validation

Validate neighbourhood names against reference list (50 Bangkok districts):

```python
# Load reference neighbourhoods
valid_neighbourhoods = neighbourhoods['neighbourhood'].unique().tolist()

# Check validity
listings['neighbourhood_valid'] = listings['neighbourhood'].isin(valid_neighbourhoods)
```

### Step 5: Room Type Validation

Validate room_type against 4 accepted values:

```python
# Strip whitespace first (critical!)
listings['room_type'] = listings['room_type'].str.strip()

# Valid room types
valid_room_types = ['Entire home/apt', 'Private room', 'Shared room', 'Hotel room']

# Check validity
listings['room_type_valid'] = listings['room_type'].isin(valid_room_types)
```

### Step 6: QA Flag Assignment

Assign QA flags based on data quality:

```python
def assign_qa_flag(row):
    """Assign QA flag: PASS, WARNING, or FAIL"""
    
    # FAIL conditions
    if not row['neighbourhood_valid']:
        return 'FAIL', 'Invalid neighbourhood'
    
    if not row['room_type_valid']:
        return 'FAIL', 'Invalid room_type'
    
    if pd.isna(row['price']) or row['price'] <= 0:
        return 'FAIL', 'Invalid price'
    
    # WARNING conditions
    if pd.isna(row['last_review']) and row['number_of_reviews'] > 0:
        return 'WARNING', 'Missing last_review but has reviews'
    
    if pd.isna(row['reviews_per_month']) and row['number_of_reviews'] > 0:
        return 'WARNING', 'Missing reviews_per_month but has reviews'
    
    # PASS
    return 'PASS', ''

# Apply QA flag
listings[['qa_flag', 'qa_reason']] = listings.apply(
    assign_qa_flag, axis=1, result_type='expand'
)
```

### Step 7: Export Processed Data

Save processed data với QA flags:

```python
# Create output directory
import os
os.makedirs('processed/clean-data/BangkokProcessed/25 December, 2024', exist_ok=True)

# Export processed listings
listings.to_csv(
    'processed/clean-data/BangkokProcessed/25 December, 2024/listings_processed.csv',
    index=False
)

# Similarly for other files
calendar.to_csv(
    'processed/clean-data/BangkokProcessed/25 December, 2024/calendar_processed.csv.gz',
    index=False,
    compression='gzip'
)
# ... other files
```

### Step 8: Generate QA Summary

Create summary report:

```python
# QA summary
qa_summary = listings['qa_flag'].value_counts().reset_index()
qa_summary.columns = ['qa_flag', 'count']
qa_summary['percentage'] = (qa_summary['count'] / len(listings) * 100).round(2)

# Add snapshot date
qa_summary['snapshot_date'] = '2024-12-25'

# Append to global QA report
qa_summary.to_csv('reports/qa_summary.csv', mode='a', header=False, index=False)
```

## Output Files

### Processed data location
```
processed/clean-data/BangkokProcessed/25 December, 2024/
├── listings_processed.csv
├── listings_detailed_processed.csv.gz
├── calendar_processed.csv.gz
├── reviews_processed.csv
├── reviews_detailed_processed.csv.gz
├── neighbourhoods_processed.csv
└── neighbourhoods_processed.geojson
```

### New columns added

All processed files include:

**listings_processed.csv:**
- `qa_flag`: PASS, WARNING, or FAIL
- `qa_reason`: Detailed reason if WARNING or FAIL
- `neighbourhood_valid`: Boolean
- `room_type_valid`: Boolean

## Data Quality Report

### QA Flag Distribution (Expected)

**PASS:** ~85-90%
- Listings với dữ liệu hoàn chỉnh và hợp lệ

**WARNING:** ~5-10%
- Listings mới chưa có review
- Missing reviews_per_month nhưng không ảnh hưởng KPI

**FAIL:** ~1-5%
- Invalid neighbourhood
- Invalid room_type
- Invalid price

### Common Issues

**Issue 1: Missing reviews data**
- New listings chưa có guest nào đặt
- Gán WARNING, vẫn sử dụng được cho KPI giá

**Issue 2: Invalid neighbourhood**
- Typo trong tên quận
- Neighbourhood không nằm trong 50 quận Bangkok
- Gán FAIL, loại bỏ khỏi KPI

**Issue 3: Invalid room_type**
- Rare issue (thường do leading/trailing spaces)
- Đã xử lý bằng `.str.strip()`

## Validation Checks

### Check 1: Row count

```python
# Verify row count matches raw data
assert len(listings) == len(pd.read_csv('raw/Bangkok/25 December, 2024/listings.csv'))
```

### Check 2: No NULL in critical columns

```python
# After processing, qa_flag should have no NULLs
assert listings['qa_flag'].isna().sum() == 0
```

### Check 3: Valid QA flags only

```python
# Only 3 valid values
assert listings['qa_flag'].isin(['PASS', 'WARNING', 'FAIL']).all()
```

### Check 4: Price conversion

```python
# Price should be numeric
assert listings['price'].dtype in ['float64', 'int64']

# No negative prices for PASS/WARNING
valid_listings = listings[listings['qa_flag'].isin(['PASS', 'WARNING'])]
assert (valid_listings['price'] > 0).all()
```

## Known Issues (Dec 2024 Snapshot)

### Issue: None specific to this snapshot

Snapshot này clean và không có issues đặc biệt.

**Note:** Snapshot 19 March, 2025 có issue với room_type contamination (113 listings), nhưng Dec 2024 không có vấn đề này.

## Usage Notes

### For KPI calculation

Load processed data:
```python
bangkok_dec = pd.read_csv('processed/clean-data/BangkokProcessed/25 December, 2024/listings_processed.csv')

# Filter valid data
bangkok_dec_valid = bangkok_dec[bangkok_dec['qa_flag'].isin(['PASS', 'WARNING'])]

# Add snapshot date
bangkok_dec_valid['snapshot_date'] = '2024-12-25'
```

### For visualization

Use only PASS and WARNING data:
```python
df = pd.read_csv('processed/clean-data/BangkokProcessed/25 December, 2024/listings_processed.csv')
df_clean = df[df['qa_flag'] != 'FAIL']
```

## Dependencies

```python
import pandas as pd
import numpy as np
import geopandas as gpd  # For geojson files
import html
import re
import os
```

## Execution Time

**Estimated runtime:** 60-120 seconds

**Breakdown:**
- Load 7 files: 20-40 seconds
- Data cleaning: 15-30 seconds
- Validation: 10-20 seconds
- Export: 15-30 seconds

## Troubleshooting

### Error: FileNotFoundError

**Cause:** Raw data không có trong thư mục expected.

**Solution:** Đảm bảo raw data đã được download và đặt đúng path:
```
raw/Bangkok/25 December, 2024/
```

### Error: KeyError on columns

**Cause:** Structure của raw data khác với expected.

**Solution:** Check columns trong raw file:
```python
df = pd.read_csv('raw/Bangkok/25 December, 2024/listings.csv')
print(df.columns.tolist())
```

### Warning: All data marked as FAIL

**Cause:** Validation logic quá strict hoặc reference data sai.

**Solution:** 
- Check `neighbourhoods.csv` có đầy đủ 50 quận Bangkok
- Check room_type strip whitespace
- Review QA logic trong `assign_qa_flag()`

## Next Steps

After running this notebook:
1. Check output files trong `processed/clean-data/BangkokProcessed/25 December, 2024/`
2. Review `reports/qa_summary.csv` để xem tỷ lệ PASS/WARNING/FAIL
3. Proceed to process other snapshots:
   - `../19 March, 2025/data_processing_bangkok_listings.ipynb`
   - `../24 June, 2025/data_processing_bangkok_listings.ipynb`
4. After all 3 snapshots done, run KPI calculation: `../KPI/Bangkok_Kpi.ipynb`

## References

- **Main README:** `../README.md`
- **KPI README:** `../KPI/README.md`
- **Neighbourhood reference:** `raw/Bangkok/25 December, 2024/neighbourhoods.csv`
