<<<<<<< HEAD
# Bangkok KPI Calculation

## Giới thiệu

Notebook `Bangkok_Kpi.ipynb` tính toán 7 chỉ số KPI quan trọng từ dữ liệu đã xử lý của 3 snapshot Bangkok (Dec 2024, Mar 2025, Jun 2025).

## Input Data

### Dữ liệu nguồn
Load từ 3 thư mục đã xử lý:
```
processed/clean-data/BangkokProcessed/
├── 25 December, 2024/listings_processed.csv
├── 19 March, 2025/listings_processed.csv
└── 24 June, 2025/listings_processed.csv
```

### Điều kiện lọc dữ liệu
Chỉ sử dụng listings có:
- `qa_flag` = 'PASS' hoặc 'WARNING'
- Loại bỏ tất cả listings có `qa_flag` = 'FAIL'

**Lý do:** Đảm bảo chỉ tính KPI trên dữ liệu hợp lệ và tin cậy.

## Output Files

Tất cả file KPI được xuất vào: `processed/kpi/BangKok/`

### 1. bangkok_median_price.csv

**Mô tả:** Giá trung vị (median) của tất cả listings theo từng snapshot.

**Structure:**
```
snapshot_date,median_price
2024-12-25,1200.50
2025-03-19,1250.75
2025-06-24,1300.00
```

**Columns:**
- `snapshot_date` (date): Ngày snapshot
- `median_price` (float): Giá trung vị tính bằng THB, làm tròn 2 chữ số thập phân

**Use case:** Theo dõi xu hướng giá tổng thể theo thời gian.

---

### 2. bangkok_price_by_room_type.csv

**Mô tả:** Giá trung vị theo từng loại phòng và snapshot.

**Structure:**
```
snapshot_date,room_type,median_price
2024-12-25,Entire home/apt,1800.00
2024-12-25,Private room,600.00
2024-12-25,Shared room,350.00
2024-12-25,Hotel room,1500.00
2025-03-19,Entire home/apt,1850.00
...
```

**Columns:**
- `snapshot_date` (date): Ngày snapshot
- `room_type` (string): Loại phòng (4 loại: Entire home/apt, Private room, Shared room, Hotel room)
- `median_price` (float): Giá trung vị theo loại phòng (THB)

**Total rows:** 12 (3 snapshots × 4 room types)

**Use case:** So sánh giá giữa các loại phòng, phân tích phân khúc thị trường.

---

### 3. bangkok_active_listings.csv

**Mô tả:** Phần trăm listings đang hoạt động (có availability > 0).

**Structure:**
```
snapshot_date,pct_active_listings
2024-12-25,85.50
2025-03-19,87.25
2025-06-24,89.00
```

**Columns:**
- `snapshot_date` (date): Ngày snapshot
- `pct_active_listings` (float): % listings có `availability_365` > 0

**Calculation:**
```python
active_count = (df['availability_365'] > 0).sum()
total_count = len(df)
pct_active = (active_count / total_count) * 100
```

**Use case:** Đo lường mức độ hoạt động của thị trường, phát hiện listings bỏ không.

---

### 4. bangkok_room_type_distribution.csv

**Mô tả:** Phân bố phần trăm của từng loại phòng.

**Structure:**
```
snapshot_date,room_type,percentage
2024-12-25,Entire home/apt,65.50
2024-12-25,Private room,30.00
2024-12-25,Shared room,3.00
2024-12-25,Hotel room,1.50
2025-03-19,Entire home/apt,66.00
...
```

**Columns:**
- `snapshot_date` (date): Ngày snapshot
- `room_type` (string): Loại phòng
- `percentage` (float): % mỗi loại phòng trong tổng số listings

**Total rows:** 12 (3 snapshots × 4 room types)

**Validation:** Tổng percentage mỗi snapshot = 100%

**Use case:** Phân tích cơ cấu thị trường, xu hướng loại phòng ưa chuộng.

---

### 5. bangkok_occupancy_rate.csv

**Mô tả:** Tỷ lệ đặt phòng trung vị (median occupancy rate).

**Structure:**
```
snapshot_date,median_occupancy_rate
2024-12-25,55.25
2025-03-19,60.50
2025-06-24,65.75
```

**Columns:**
- `snapshot_date` (date): Ngày snapshot
- `median_occupancy_rate` (float): % occupancy rate trung vị

**Calculation:**
```python
occupancy_rate = ((365 - availability_365) / 365) * 100
median_occupancy = occupancy_rate.median()
```

**Assumption:** `availability_365` = số ngày còn trống trong năm. Ngày đã đặt = 365 - availability_365.

**Use case:** Đo lường hiệu suất sử dụng của listings, mức độ cạnh tranh.

---

### 6. bangkok_top5_neighbourhoods.csv

**Mô tả:** Top 5 quận/khu vực có giá trung vị cao nhất mỗi snapshot.

**Structure:**
```
snapshot_date,neighbourhood,median_price
2024-12-25,Watthana,2500.00
2024-12-25,Khlong Toei,2400.00
2024-12-25,Pathum Wan,2300.00
2024-12-25,Bang Rak,2200.00
2024-12-25,Sathon,2100.00
2025-03-19,Watthana,2550.00
...
```

**Columns:**
- `snapshot_date` (date): Ngày snapshot
- `neighbourhood` (string): Tên quận/khu vực
- `median_price` (float): Giá trung vị của quận đó (THB)

**Total rows:** 15 (3 snapshots × 5 neighbourhoods)

**Sorting:** Sắp xếp theo `median_price` giảm dần, lấy top 5.

**Use case:** Xác định khu vực cao cấp, phân tích địa lý thị trường.

---

### 7. bangkok_reviews_per_month.csv

**Mô tả:** Trung vị số review mỗi tháng của các listings.

**Structure:**
```
snapshot_date,median_reviews_per_month
2024-12-25,2.50
2025-03-19,2.75
2025-06-24,3.00
```

**Columns:**
- `snapshot_date` (date): Ngày snapshot
- `median_reviews_per_month` (float): Trung vị số reviews/tháng

**Use case:** Đo lường mức độ hoạt động và phổ biến của listings, chỉ số tương tác.

## Methodology

### Data Loading

```python
import pandas as pd

# Load 3 snapshots
bangkok_dec = pd.read_csv('processed/clean-data/BangkokProcessed/25 December, 2024/listings_processed.csv')
bangkok_mar = pd.read_csv('processed/clean-data/BangkokProcessed/19 March, 2025/listings_processed.csv')
bangkok_jun = pd.read_csv('processed/clean-data/BangkokProcessed/24 June, 2025/listings_processed.csv')

# Add snapshot_date column
bangkok_dec['snapshot_date'] = '2024-12-25'
bangkok_mar['snapshot_date'] = '2025-03-19'
bangkok_jun['snapshot_date'] = '2025-06-24'

# Combine
bangkok_all = pd.concat([bangkok_dec, bangkok_mar, bangkok_jun], ignore_index=True)
```

### Data Filtering

```python
# Filter valid data only
bangkok_valid = bangkok_all[
    bangkok_all['qa_flag'].isin(['PASS', 'WARNING'])
].copy()
```

### KPI Calculation Examples

**Median Price:**
```python
median_price = bangkok_valid.groupby('snapshot_date')['price'].median().reset_index()
median_price.columns = ['snapshot_date', 'median_price']
median_price['median_price'] = median_price['median_price'].round(2)
```

**Room Type Distribution:**
```python
room_distribution = bangkok_valid.groupby(['snapshot_date', 'room_type']).size().reset_index(name='count')
room_distribution['percentage'] = room_distribution.groupby('snapshot_date')['count'].transform(lambda x: (x / x.sum()) * 100)
room_distribution['percentage'] = room_distribution['percentage'].round(2)
```

**Top 5 Neighbourhoods:**
```python
top5 = bangkok_valid.groupby(['snapshot_date', 'neighbourhood'])['price'].median().reset_index()
top5 = top5.sort_values(['snapshot_date', 'price'], ascending=[True, False])
top5 = top5.groupby('snapshot_date').head(5)
```

### Precision Rules

Tất cả số liệu được làm tròn đến 2 chữ số thập phân:
```python
df['column'] = df['column'].round(2)
```

## Data Quality Notes

### Known Issues

**Snapshot 19 March, 2025:**
- 113 listings có `room_type` không hợp lệ (giá trị = price như "1000", "1100", "24137")
- Đã được lọc bỏ bằng QA flag = 'FAIL' trong data processing
- Không ảnh hưởng đến KPI vì đã được filter

### Validation Checks

**Room Type Distribution:**
```python
# Check: Sum of percentages per snapshot should be 100%
assert room_distribution.groupby('snapshot_date')['percentage'].sum().round(0).eq(100).all()
```

**Count Check:**
```python
# Check: Total rows in room_type files
assert len(bangkok_price_by_room_type) == 12  # 3 snapshots × 4 room types
assert len(bangkok_room_type_distribution) == 12
assert len(bangkok_top5_neighbourhoods) == 15  # 3 snapshots × 5 neighbourhoods
```

## Usage Examples

### Load KPI data

```python
import pandas as pd

# Load median price
median_price = pd.read_csv('processed/kpi/BangKok/bangkok_median_price.csv')
print(median_price)
```

### Compare room types

```python
# Load price by room type
price_by_room = pd.read_csv('processed/kpi/BangKok/bangkok_price_by_room_type.csv')

# Filter for June 2025
jun_prices = price_by_room[price_by_room['snapshot_date'] == '2025-06-24']
print(jun_prices.sort_values('median_price', ascending=False))
```

### Analyze neighbourhood trends

```python
# Load top 5 neighbourhoods
top5 = pd.read_csv('processed/kpi/BangKok/bangkok_top5_neighbourhoods.csv')

# Check if Watthana is always in top 5
watthana_ranks = top5[top5['neighbourhood'] == 'Watthana']
print(watthana_ranks)
=======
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
>>>>>>> a52360c (thêm readme)
```

## Dependencies

<<<<<<< HEAD
```python
import pandas as pd
import numpy as np
=======
Same as previous snapshots:
```python
import pandas as pd
import numpy as np
import geopandas as gpd
import html
import re
import os
>>>>>>> a52360c (thêm readme)
```

## Execution Time

<<<<<<< HEAD
**Estimated runtime:** 30-60 seconds (depends on machine)

**Bottlenecks:**
- Loading 3 large CSV files (listings_processed.csv)
- GroupBy operations on combined dataset

## Troubleshooting

### Error: FileNotFoundError

**Cause:** Chưa chạy data processing notebooks.

**Solution:** Chạy tuần tự 3 notebook xử lý dữ liệu trước:
```
25 December, 2024/data_processing_bangkok_listings.ipynb
19 March, 2025/data_processing_bangkok_listings.ipynb
24 June, 2025/data_processing_bangkok_listings.ipynb
```

### Error: KeyError on columns

**Cause:** Cấu trúc file processed khác với expected.

**Solution:** Kiểm tra file `listings_processed.csv` có đầy đủ columns: `price`, `room_type`, `neighbourhood`, `availability_365`, `reviews_per_month`, `qa_flag`.

### Warning: All NaN values

**Cause:** Tất cả dữ liệu bị filter (qa_flag = FAIL).

**Solution:** Kiểm tra file `reports/qa_summary.csv` để xem tỷ lệ PASS/WARNING/FAIL. Nếu tỷ lệ FAIL quá cao, cần review lại data processing logic.

## Next Steps

Sau khi chạy notebook này, tiếp tục với:
- **Visualization:** `../Visualization/Bangkok_Visualization.ipynb` để tạo biểu đồ từ KPI data.
=======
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
>>>>>>> a52360c (thêm readme)

## References

- **Main README:** `../README.md`
<<<<<<< HEAD
- **Data Processing:** `../25 December, 2024/README.md`, `../19 March, 2025/README.md`, `../24 June, 2025/README.md`
=======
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
>>>>>>> a52360c (thêm readme)
