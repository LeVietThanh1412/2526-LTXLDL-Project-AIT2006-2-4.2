# Taipei KPI Calculation

**Purpose:** Tính toán 7 KPI chính từ 3 snapshots đã xử lý sạch của Taipei.

**Notebook:** `Taipei_Kpi.ipynb`

**Execution time:** ~30-60 seconds

## Input Data

**Source folders:**
```
processed/clean-data/TaipeiProcessed/31 December, 2024/listings.csv
processed/clean-data/TaipeiProcessed/28 March, 2025/listings.csv
processed/clean-data/TaipeiProcessed/29 June, 2025/listings.csv
```

**Snapshot dates:**
- 31 December, 2024 (2024-12-31) - Cuối năm / Mùa đông
- 28 March, 2025 (2025-03-28) - Mùa xuân
- 29 June, 2025 (2025-06-29) - Đầu mùa hè

**Filter conditions:**
- `qa_flag` = PASS or WARNING (exclude FAIL)
- `room_type` in ['Entire home/apt', 'Private room', 'Shared room', 'Hotel room']

## Output Files

All files saved to: `processed/kpi/Taipei/`

### 1. taipei_median_price.csv

**Mô tả:** Giá trung vị tổng thể theo từng snapshot.

**Structure:**
```
city,snapshot_date,kpi_value,kpi_name,unit,definition
Taipei,2024-12-31,1500.00,median_price,TWD,Median price of all listings
Taipei,2025-03-28,1550.00,median_price,TWD,Median price of all listings
Taipei,2025-06-29,1600.00,median_price,TWD,Median price of all listings
```

**Columns:**
- `city` (string): 'Taipei'
- `snapshot_date` (date): Ngày snapshot (YYYY-MM-DD)
- `kpi_value` (float): Giá trung vị (TWD - Taiwan Dollar)
- `kpi_name` (string): 'median_price'
- `unit` (string): 'TWD'
- `definition` (string): Định nghĩa KPI

**Total rows:** 3 (one per snapshot)

**Use case:** Theo dõi xu hướng giá trung vị theo thời gian, so sánh giữa các mùa.

---

### 2. taipei_price_by_room_type.csv

**Mô tả:** Giá trung vị theo từng loại phòng và snapshot.

**Structure:**
```
city,snapshot_date,room_type,kpi_value,kpi_name,unit,definition
Taipei,2024-12-31,Entire home/apt,2000.00,median_price_by_room_type,TWD,Median price per room type
Taipei,2024-12-31,Private room,800.00,median_price_by_room_type,TWD,Median price per room type
Taipei,2024-12-31,Shared room,400.00,median_price_by_room_type,TWD,Median price per room type
Taipei,2024-12-31,Hotel room,1800.00,median_price_by_room_type,TWD,Median price per room type
Taipei,2025-03-28,Entire home/apt,2050.00,median_price_by_room_type,TWD,Median price per room type
...
```

**Columns:**
- `city` (string): 'Taipei'
- `snapshot_date` (date): Ngày snapshot
- `room_type` (string): Loại phòng (4 loại: Entire home/apt, Private room, Shared room, Hotel room)
- `kpi_value` (float): Giá trung vị theo loại phòng (TWD)
- `kpi_name` (string): 'median_price_by_room_type'
- `unit` (string): 'TWD'
- `definition` (string): Định nghĩa KPI

**Total rows:** 12 (3 snapshots × 4 room types)

**Use case:** So sánh giá giữa các loại phòng, phân tích phân khúc thị trường.

---

### 3. taipei_active_listings.csv

**Mô tả:** Phần trăm listings đang hoạt động (có availability > 0).

**Structure:**
```
city,snapshot_date,kpi_value,kpi_name,unit,definition
Taipei,2024-12-31,88.50,pct_active_listings,%,Percentage of listings with availability > 0 days
Taipei,2025-03-28,90.25,pct_active_listings,%,Percentage of listings with availability > 0 days
Taipei,2025-06-29,91.00,pct_active_listings,%,Percentage of listings with availability > 0 days
```

**Columns:**
- `city` (string): 'Taipei'
- `snapshot_date` (date): Ngày snapshot
- `kpi_value` (float): % listings có `availability_365` > 0
- `kpi_name` (string): 'pct_active_listings'
- `unit` (string): '%'
- `definition` (string): Định nghĩa KPI

**Calculation:**
```python
active_count = (df['availability_365'] > 0).sum()
total_count = len(df)
pct_active = (active_count / total_count) * 100
```

**Use case:** Đo lường mức độ hoạt động của thị trường, phát hiện listings bỏ không.

---

### 4. taipei_room_type_distribution.csv

**Mô tả:** Phân bố phần trăm của từng loại phòng.

**Structure:**
```
city,snapshot_date,room_type,count,total,kpi_value,kpi_name,unit,definition
Taipei,2024-12-31,Entire home/apt,4500,6000,75.00,room_type_distribution,%,Percentage of each room type in total listings
Taipei,2024-12-31,Private room,1200,6000,20.00,room_type_distribution,%,Percentage of each room type in total listings
Taipei,2024-12-31,Shared room,200,6000,3.33,room_type_distribution,%,Percentage of each room type in total listings
Taipei,2024-12-31,Hotel room,100,6000,1.67,room_type_distribution,%,Percentage of each room type in total listings
Taipei,2025-03-28,Entire home/apt,4600,6100,75.41,room_type_distribution,%,Percentage of each room type in total listings
...
```

**Columns:**
- `city` (string): 'Taipei'
- `snapshot_date` (date): Ngày snapshot
- `room_type` (string): Loại phòng
- `count` (int): Số lượng listings của loại phòng đó
- `total` (int): Tổng số listings trong snapshot
- `kpi_value` (float): % mỗi loại phòng trong tổng số listings
- `kpi_name` (string): 'room_type_distribution'
- `unit` (string): '%'
- `definition` (string): Định nghĩa KPI

**Total rows:** 12 (3 snapshots × 4 room types)

**Validation:** Tổng percentage mỗi snapshot = 100%

**Use case:** Phân tích cơ cấu thị trường, xu hướng loại phòng ưa chuộng.

---

### 5. taipei_occupancy_rate.csv

**Mô tả:** Tỷ lệ đặt phòng trung vị (median occupancy rate).

**Structure:**
```
city,snapshot_date,kpi_value,kpi_name,unit,definition
Taipei,2024-12-31,45.50,median_occupancy_rate,%,(365 - median(availability_365)) / 365 * 100
Taipei,2025-03-28,50.25,median_occupancy_rate,%,(365 - median(availability_365)) / 365 * 100
Taipei,2025-06-29,55.00,median_occupancy_rate,%,(365 - median(availability_365)) / 365 * 100
```

**Columns:**
- `city` (string): 'Taipei'
- `snapshot_date` (date): Ngày snapshot
- `kpi_value` (float): % occupancy rate trung vị
- `kpi_name` (string): 'median_occupancy_rate'
- `unit` (string): '%'
- `definition` (string): Công thức tính

**Calculation:**
```python
occupancy_rate = ((365 - availability_365) / 365) * 100
median_occupancy = occupancy_rate.median()
```

**Assumption:** `availability_365` = số ngày còn trống trong năm. Ngày đã đặt = 365 - availability_365.

**Use case:** Đo lường hiệu suất sử dụng của listings, mức độ cạnh tranh.

---

### 6. taipei_top5_neighbourhoods.csv

**Mô tả:** Top 5 quận/khu vực có giá trung vị cao nhất mỗi snapshot.

**Structure:**
```
city,snapshot_date,neighbourhood,kpi_value,kpi_name,unit,definition
Taipei,2024-12-31,Da'an District,2800.00,top5_neighbourhood_by_price,TWD,Top 5 neighbourhoods with highest median price
Taipei,2024-12-31,Xinyi District,2700.00,top5_neighbourhood_by_price,TWD,Top 5 neighbourhoods with highest median price
Taipei,2024-12-31,Zhongshan District,2500.00,top5_neighbourhood_by_price,TWD,Top 5 neighbourhoods with highest median price
Taipei,2024-12-31,Songshan District,2400.00,top5_neighbourhood_by_price,TWD,Top 5 neighbourhoods with highest median price
Taipei,2024-12-31,Neihu District,2300.00,top5_neighbourhood_by_price,TWD,Top 5 neighbourhoods with highest median price
Taipei,2025-03-28,Da'an District,2850.00,top5_neighbourhood_by_price,TWD,Top 5 neighbourhoods with highest median price
...
```

**Columns:**
- `city` (string): 'Taipei'
- `snapshot_date` (date): Ngày snapshot
- `neighbourhood` (string): Tên quận/khu vực
- `kpi_value` (float): Giá trung vị của quận đó (TWD)
- `kpi_name` (string): 'top5_neighbourhood_by_price'
- `unit` (string): 'TWD'
- `definition` (string): Định nghĩa KPI

**Total rows:** 15 (3 snapshots × 5 neighbourhoods)

**Sorting:** Sắp xếp theo `kpi_value` giảm dần, lấy top 5 mỗi snapshot.

**Use case:** Xác định khu vực cao cấp, phân tích địa lý thị trường.

---

### 7. taipei_reviews_per_month.csv

**Mô tả:** Trung vị số review mỗi tháng của các listings.

**Structure:**
```
city,snapshot_date,kpi_value,kpi_name,unit,definition
Taipei,2024-12-31,1.80,median_reviews_per_month,reviews/month,Median number of reviews per month across all listings
Taipei,2025-03-28,2.00,median_reviews_per_month,reviews/month,Median number of reviews per month across all listings
Taipei,2025-06-29,2.20,median_reviews_per_month,reviews/month,Median number of reviews per month across all listings
```

**Columns:**
- `city` (string): 'Taipei'
- `snapshot_date` (date): Ngày snapshot
- `kpi_value` (float): Trung vị số reviews/tháng
- `kpi_name` (string): 'median_reviews_per_month'
- `unit` (string): 'reviews/month'
- `definition` (string): Định nghĩa KPI

**Use case:** Đo lường mức độ hoạt động và phổ biến của listings, chỉ số tương tác.

---

### 8. taipei_kpi_summary.csv

**Mô tả:** Bảng tổng hợp KPI đơn giản (không bao gồm KPI có nhiều dòng như room_type, top5).

**Structure:**
```
city,snapshot_date,kpi_name,kpi_value,unit
Taipei,2024-12-31,median_price,1500.00,TWD
Taipei,2024-12-31,pct_active_listings,88.50,%
Taipei,2024-12-31,median_occupancy_rate,45.50,%
Taipei,2024-12-31,median_reviews_per_month,1.80,reviews/month
Taipei,2025-03-28,median_price,1550.00,TWD
Taipei,2025-03-28,pct_active_listings,90.25,%
...
```

**Columns:**
- `city` (string): 'Taipei'
- `snapshot_date` (date): Ngày snapshot
- `kpi_name` (string): Tên KPI
- `kpi_value` (float): Giá trị KPI
- `unit` (string): Đơn vị

**Total rows:** 12 (3 snapshots × 4 simple KPIs)

**Use case:** Overview nhanh tất cả KPI chính, phân tích xu hướng qua các snapshot.

## Methodology

### Data Loading

```python
import pandas as pd

# Load 3 snapshots
taipei_dec = pd.read_csv('processed/clean-data/TaipeiProcessed/31 December, 2024/listings.csv')
taipei_mar = pd.read_csv('processed/clean-data/TaipeiProcessed/28 March, 2025/listings.csv')
taipei_jun = pd.read_csv('processed/clean-data/TaipeiProcessed/29 June, 2025/listings.csv')

# Add snapshot_date column
taipei_dec['snapshot_date'] = '2024-12-31'
taipei_mar['snapshot_date'] = '2025-03-28'
taipei_jun['snapshot_date'] = '2025-06-29'

# Add city column
taipei_dec['city'] = 'Taipei'
taipei_mar['city'] = 'Taipei'
taipei_jun['city'] = 'Taipei'

# Combine
taipei_all = pd.concat([taipei_dec, taipei_mar, taipei_jun], ignore_index=True)
```

### Data Filtering

```python
# Filter valid data only (PASS or WARNING)
taipei_valid = taipei_all[
    taipei_all['qa_flag'].isin(['PASS', 'WARNING'])
].copy()

# Filter valid room types
valid_room_types = ['Entire home/apt', 'Private room', 'Shared room', 'Hotel room']
taipei_valid = taipei_valid[taipei_valid['room_type'].isin(valid_room_types)].copy()
```

### KPI Calculation Examples

**Median Price:**
```python
median_price = taipei_valid.groupby(['city', 'snapshot_date'])['price'].median().reset_index()
median_price.columns = ['city', 'snapshot_date', 'kpi_value']
median_price['kpi_value'] = median_price['kpi_value'].round(2)
median_price['kpi_name'] = 'median_price'
median_price['unit'] = 'TWD'
median_price['definition'] = 'Median price of all listings'
```

**Room Type Distribution:**
```python
room_distribution = taipei_valid.groupby(['city', 'snapshot_date', 'room_type']).size().reset_index(name='count')
room_distribution['total'] = room_distribution.groupby(['city', 'snapshot_date'])['count'].transform('sum')
room_distribution['kpi_value'] = (room_distribution['count'] / room_distribution['total'] * 100).round(2)
room_distribution['kpi_name'] = 'room_type_distribution'
room_distribution['unit'] = '%'
room_distribution['definition'] = 'Percentage of each room type in total listings'
```

**Top 5 Neighbourhoods:**
```python
top5 = taipei_valid.groupby(['city', 'snapshot_date', 'neighbourhood'])['price'].median().reset_index()
top5 = top5.sort_values(['snapshot_date', 'price'], ascending=[True, False])
top5 = top5.groupby('snapshot_date').head(5).reset_index(drop=True)
top5.columns = ['city', 'snapshot_date', 'neighbourhood', 'kpi_value']
top5['kpi_value'] = top5['kpi_value'].round(2)
top5['kpi_name'] = 'top5_neighbourhood_by_price'
top5['unit'] = 'TWD'
top5['definition'] = 'Top 5 neighbourhoods with highest median price'
```

### Precision Rules

Tất cả số liệu được làm tròn đến 2 chữ số thập phân:
```python
df['column'] = df['column'].round(2)
```

## Data Quality Notes

### Input Data Requirements

**Must exist before running KPI calculation:**
- `TaipeiProcessed/31 December, 2024/listings.csv`
- `TaipeiProcessed/28 March, 2025/listings.csv`
- `TaipeiProcessed/29 June, 2025/listings.csv`

**Required columns in each CSV:**
- `price` (float)
- `room_type` (string)
- `neighbourhood` (string)
- `availability_365` (int)
- `reviews_per_month` (float)
- `qa_flag` (string: PASS, WARNING, or FAIL)

### Validation Checks

**Room Type Distribution:**
```python
# Check: Sum of percentages per snapshot should be 100%
assert room_distribution.groupby('snapshot_date')['kpi_value'].sum().round(0).eq(100).all()
```

**Count Check:**
```python
# Check: Total rows in output files
assert len(taipei_median_price) == 3  # 3 snapshots
assert len(taipei_price_by_room_type) == 12  # 3 snapshots × 4 room types
assert len(taipei_room_type_distribution) == 12  # 3 snapshots × 4 room types
assert len(taipei_top5_neighbourhoods) == 15  # 3 snapshots × 5 neighbourhoods
assert len(taipei_active_listings) == 3  # 3 snapshots
assert len(taipei_occupancy_rate) == 3  # 3 snapshots
assert len(taipei_reviews_per_month) == 3  # 3 snapshots
assert len(taipei_kpi_summary) == 12  # 3 snapshots × 4 simple KPIs
```

**Price Validation:**
```python
# Check: Prices should be positive
assert (taipei_valid['price'] > 0).all()
assert taipei_valid['price'].dtype in ['float64', 'int64']
```

## Usage Examples

### Load KPI data

```python
import pandas as pd

# Load median price
median_price = pd.read_csv('processed/kpi/Taipei/taipei_median_price.csv')
print(median_price)
```

### Compare room types

```python
# Load price by room type
price_by_room = pd.read_csv('processed/kpi/Taipei/taipei_price_by_room_type.csv')

# Filter for June 2025
jun_prices = price_by_room[price_by_room['snapshot_date'] == '2025-06-29']
print(jun_prices.sort_values('kpi_value', ascending=False))
```

### Analyze neighbourhood trends

```python
# Load top 5 neighbourhoods
top5 = pd.read_csv('processed/kpi/Taipei/taipei_top5_neighbourhoods.csv')

# Check if Da'an District is always in top 5
daan_ranks = top5[top5['neighbourhood'] == "Da'an District"]
print(daan_ranks)
```

### Compare seasonal trends

```python
# Load occupancy rate
occupancy = pd.read_csv('processed/kpi/Taipei/taipei_occupancy_rate.csv')

# Plot trend
import matplotlib.pyplot as plt
plt.plot(occupancy['snapshot_date'], occupancy['kpi_value'], marker='o')
plt.xlabel('Snapshot Date')
plt.ylabel('Median Occupancy Rate (%)')
plt.title('Taipei Occupancy Rate Trend')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

## Dependencies

```python
import pandas as pd
import numpy as np
import os
from datetime import datetime
```

## Execution Time

**Estimated runtime:** 30-60 seconds (depends on machine)

**Bottlenecks:**
- Loading 3 large CSV files (listings.csv)
- GroupBy operations on combined dataset

## Troubleshooting

### Error: FileNotFoundError

**Cause:** Chưa chạy data processing notebooks.

**Solution:** Chạy tuần tự 3 notebook xử lý dữ liệu trước:
```
31 December, 2024/data_processing_taipei_listings.ipynb
28 March, 2025/data_processing_taipei_listings.ipynb
29 June, 2025/data_processing_taipei_listings.ipynb
```

### Error: KeyError on columns

**Cause:** Cấu trúc file processed khác với expected.

**Solution:** Kiểm tra file `listings.csv` có đầy đủ columns: `price`, `room_type`, `neighbourhood`, `availability_365`, `reviews_per_month`, `qa_flag`.

### Warning: All NaN values

**Cause:** Tất cả dữ liệu bị filter (qa_flag = FAIL).

**Solution:** Kiểm tra file `reports/tp_qa_summary.csv` để xem tỷ lệ PASS/WARNING/FAIL. Nếu tỷ lệ FAIL quá cao, cần review lại data processing logic.

### Error: Room type validation fails

**Cause:** File có room_type không hợp lệ (ví dụ: giá trị bị contamination).

**Solution:** 
```python
# Debug: Check unique room_types
print(taipei_all['room_type'].value_counts())

# Should only show 4 types
# If shows numeric values like '1000', '1100', check data processing notebook
```

### Warning: Top 5 neighbourhoods có < 5 khu vực

**Cause:** Một số snapshot có ít hơn 5 neighbourhoods với đủ listings.

**Expected:** Taipei có nhiều quận, nên không nên gặp vấn đề này. Nếu gặp, kiểm tra filter logic.

## Next Steps

Sau khi chạy notebook này, tiếp tục với:
- **Visualization:** `../Visualization/Taipei_Visualization.ipynb` để tạo biểu đồ từ KPI data.
- **Cross-city comparison:** So sánh KPI của Taipei với Bangkok và Singapore.

## References

- **Main README:** `../README.md`
- **Data Processing:** `../31 December, 2024/README.md`, `../28 March, 2025/README.md`, `../29 June, 2025/README.md`
- **Bangkok KPI (template):** `../../Bangkok/KPI/README.md`
- **QA Summary report:** `reports/tp_qa_summary.csv`

## Seasonal Context

### 31 December, 2024 (Mùa đông / New Year)
- Thời điểm cuối năm, du lịch tăng
- Giá có thể cao hơn mức trung bình
- Occupancy rate dự kiến cao

### 28 March, 2025 (Mùa xuân)
- Thời tiết dễ chịu, du lịch ổn định
- Giá và occupancy rate ở mức trung bình

### 29 June, 2025 (Đầu mùa hè)
- Mùa hè bắt đầu, du khách gia đình
- Giá có thể tăng nhẹ
- Occupancy rate dự kiến cao

## Project Completion Status

After completing this KPI calculation:

- **Data Processing:** ✓ Done (3 snapshots)
- **KPI Calculation:** ✓ Done (7 KPIs, 8 files)
- **Visualization:** Ready to run
- **Analysis:** Ready for insights

**Next major milestone:** Create visualizations and final report with seasonal analysis.
