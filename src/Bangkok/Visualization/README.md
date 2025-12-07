# Bangkok Visualization

## Giới thiệu

Notebook `Bangkok_Visualization.ipynb` tạo 11 biểu đồ chuyên nghiệp dạng PDF để phân tích xu hướng KPI của thị trường Airbnb Bangkok qua 3 snapshot (Dec 2024, Mar 2025, Jun 2025).

## Input Data

### Dữ liệu nguồn
Load từ 7 file KPI đã tính toán:
```
processed/kpi/BangKok/
├── bangkok_median_price.csv
├── bangkok_price_by_room_type.csv
├── bangkok_active_listings.csv
├── bangkok_room_type_distribution.csv
├── bangkok_occupancy_rate.csv
├── bangkok_top5_neighbourhoods.csv
└── bangkok_reviews_per_month.csv
```

**Prerequisite:** Phải chạy `../KPI/Bangkok_Kpi.ipynb` trước để tạo file KPI.

## Output Files

Tất cả biểu đồ được xuất vào: `figures/BangKok/`

### Format specifications
- **File format:** PDF (Portable Document Format)
- **Resolution:** 300 DPI (publication quality)
- **Size:** Tự động điều chỉnh theo nội dung
- **Color scheme:** Professional palette (blue, orange, green, red, purple, brown, pink, gray, olive, cyan)

## List of Charts

### 1. median_price_trend.pdf

**Chart type:** Line chart with markers

**Description:** Xu hướng giá trung vị qua 3 snapshot.

**Data source:** `bangkok_median_price.csv`

**Axes:**
- X-axis: Snapshot date
- Y-axis: Median price (THB)

**Features:**
- Value labels trên mỗi điểm
- Grid background
- Legend

**Insight:** Quan sát xu hướng tăng/giảm giá theo thời gian.

---

### 2. price_by_room_type.pdf

**Chart type:** Multi-line chart (4 lines)

**Description:** Xu hướng giá theo từng loại phòng.

**Data source:** `bangkok_price_by_room_type.csv`

**Axes:**
- X-axis: Snapshot date
- Y-axis: Median price (THB)

**Lines:**
- Entire home/apt (blue)
- Private room (orange)
- Shared room (green)
- Hotel room (red)

**Features:**
- Value labels cho mỗi line
- Legend phân biệt room types
- Grid background

**Insight:** So sánh giá giữa các loại phòng, phát hiện phân khúc cao cấp/bình dân.

---

### 3. active_listings_trend.pdf

**Chart type:** Line chart with markers

**Description:** Xu hướng tỷ lệ listings đang hoạt động.

**Data source:** `bangkok_active_listings.csv`

**Axes:**
- X-axis: Snapshot date
- Y-axis: Percentage of active listings (%)

**Features:**
- Value labels với ký hiệu %
- Grid background
- Y-axis giới hạn 0-100%

**Insight:** Đo lường mức độ sôi động của thị trường, phát hiện listings bỏ không.

---

### 4. room_type_distribution.pdf

**Chart type:** Stacked bar chart (100%)

**Description:** Phân bố phần trăm loại phòng theo từng snapshot.

**Data source:** `bangkok_room_type_distribution.csv`

**Axes:**
- X-axis: Snapshot date
- Y-axis: Percentage (%)

**Colors:**
- Entire home/apt (blue)
- Private room (orange)
- Shared room (green)
- Hotel room (red)

**Features:**
- Percentage labels trong mỗi segment
- Legend
- Y-axis: 0-100%

**Insight:** Thay đổi cơ cấu thị trường, xu hướng ưa chuộng loại phòng nào.

---

### 5. occupancy_rate_trend.pdf

**Chart type:** Line chart with markers

**Description:** Xu hướng tỷ lệ đặt phòng trung vị.

**Data source:** `bangkok_occupancy_rate.csv`

**Axes:**
- X-axis: Snapshot date
- Y-axis: Median occupancy rate (%)

**Features:**
- Value labels
- Grid background
- Y-axis: 0-100%

**Insight:** Hiệu suất sử dụng của listings, mùa cao điểm/thấp điểm.

---

### 6. top5_neighbourhoods_dec.pdf

**Chart type:** Horizontal bar chart

**Description:** Top 5 quận có giá cao nhất vào Dec 2024.

**Data source:** `bangkok_top5_neighbourhoods.csv` (filtered snapshot = 2024-12-25)

**Axes:**
- X-axis: Median price (THB)
- Y-axis: Neighbourhood name

**Features:**
- Sorted by price (descending)
- Value labels ở cuối mỗi bar
- Professional color

**Insight:** Xác định khu vực cao cấp tại thời điểm Dec 2024.

---

### 7. top5_neighbourhoods_mar.pdf

**Chart type:** Horizontal bar chart

**Description:** Top 5 quận có giá cao nhất vào Mar 2025.

**Data source:** `bangkok_top5_neighbourhoods.csv` (filtered snapshot = 2025-03-19)

**Same features as chart 6.**

**Insight:** So sánh thay đổi top neighbourhoods giữa Dec và Mar.

---

### 8. top5_neighbourhoods_jun.pdf

**Chart type:** Horizontal bar chart

**Description:** Top 5 quận có giá cao nhất vào Jun 2025.

**Data source:** `bangkok_top5_neighbourhoods.csv` (filtered snapshot = 2025-06-24)

**Same features as chart 6.**

**Insight:** Xu hướng dài hạn của các khu vực cao cấp.

---

### 9. reviews_per_month_trend.pdf

**Chart type:** Line chart with markers

**Description:** Xu hướng trung vị số review mỗi tháng.

**Data source:** `bangkok_reviews_per_month.csv`

**Axes:**
- X-axis: Snapshot date
- Y-axis: Median reviews per month

**Features:**
- Value labels
- Grid background

**Insight:** Mức độ tương tác và phổ biến của listings, hoạt động thị trường.

---

### 10. price_occupancy_dual_axis.pdf

**Chart type:** Dual-axis line chart

**Description:** So sánh xu hướng giá và occupancy rate trên cùng biểu đồ.

**Data sources:**
- `bangkok_median_price.csv` (Left Y-axis)
- `bangkok_occupancy_rate.csv` (Right Y-axis)

**Axes:**
- X-axis: Snapshot date
- Left Y-axis: Median price (THB) - Blue line
- Right Y-axis: Occupancy rate (%) - Red line

**Features:**
- 2 Y-axes với màu tương ứng
- Value labels cho cả 2 lines
- Legend phân biệt 2 metrics
- Grid background

**Insight:** Mối quan hệ giữa giá và tỷ lệ đặt phòng (có tương quan không?).

---

### 11. room_distribution_heatmap.pdf

**Chart type:** Heatmap

**Description:** Ma trận nhiệt phân bố phần trăm loại phòng qua các snapshot.

**Data source:** `bangkok_room_type_distribution.csv`

**Structure:**
- Rows: Room types (4 rows)
- Columns: Snapshot dates (3 columns)
- Cell values: Percentage

**Features:**
- Color intensity: Đậm = % cao, nhạt = % thấp
- Annotated values trong mỗi cell
- Color bar legend

**Insight:** Overview nhanh sự thay đổi cơ cấu loại phòng theo thời gian.

## Visualization Code Structure

### Standard settings

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Set style
plt.style.use('default')
sns.set_palette("husl")

# Figure size
fig, ax = plt.subplots(figsize=(10, 6))

# Font sizes
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 13
```

### Value label function

```python
def add_value_labels(ax, spacing=5):
    """Add value labels on top of each bar/point"""
    for container in ax.containers:
        ax.bar_label(container, fmt='%.2f', padding=spacing)
```

### Save to PDF

```python
# Save with high quality
plt.tight_layout()
plt.savefig('figures/BangKok/chart_name.pdf', 
            format='pdf', 
            dpi=300, 
            bbox_inches='tight')
plt.close()
```

## Chart Customization Guide

### Changing colors

**For line charts:**
```python
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
for i, room_type in enumerate(room_types):
    ax.plot(x, y, marker='o', label=room_type, color=colors[i])
```

**For bar charts:**
```python
ax.barh(y, x, color='#1f77b4')
```

### Adjusting figure size

```python
# Default: (10, 6)
fig, ax = plt.subplots(figsize=(12, 8))  # Larger
fig, ax = plt.subplots(figsize=(8, 5))   # Smaller
```

### Font size adjustments

```python
ax.set_xlabel('X Label', fontsize=12)
ax.set_ylabel('Y Label', fontsize=12)
ax.set_title('Chart Title', fontsize=14, fontweight='bold')
ax.tick_params(axis='both', labelsize=10)
```

### Grid customization

```python
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
```

### Legend position

```python
ax.legend(loc='upper left')      # Top-left
ax.legend(loc='upper right')     # Top-right
ax.legend(loc='best')            # Auto optimal
ax.legend(loc='lower center', bbox_to_anchor=(0.5, -0.15), ncol=4)  # Below chart
```

## Quality Standards

### PDF Export Settings

**Resolution:** 300 DPI (suitable for publication and printing)

**Format:** Vector-based PDF (scalable without quality loss)

**Bounding box:** `bbox_inches='tight'` removes white margins

**File size:** Typical 50-200 KB per chart

### Design Principles

**Color consistency:**
- Same colors for same categories across all charts
- Entire home/apt: Always blue
- Private room: Always orange
- Shared room: Always green
- Hotel room: Always red

**Label clarity:**
- All value labels visible and not overlapping
- Font size large enough to read (min 9pt)
- Axis labels descriptive and with units

**Professional look:**
- Clean background (white or light gray)
- Grid lines subtle (alpha=0.3)
- No unnecessary decorations
- Consistent spacing and margins

## Troubleshooting

### Issue: FileNotFoundError

**Cause:** Chưa chạy KPI notebook.

**Solution:**
```bash
# Run KPI notebook first
../KPI/Bangkok_Kpi.ipynb
```

### Issue: Empty charts

**Cause:** KPI files rỗng hoặc không có dữ liệu.

**Solution:** Kiểm tra các file KPI có dữ liệu không:
```python
df = pd.read_csv('processed/kpi/BangKok/bangkok_median_price.csv')
print(df)  # Should have 3 rows
```

### Issue: Value labels overlap

**Cause:** Quá nhiều data points trong không gian nhỏ.

**Solution:**
```python
# Increase figure size
fig, ax = plt.subplots(figsize=(14, 8))

# Rotate labels
plt.xticks(rotation=45, ha='right')

# Adjust spacing
add_value_labels(ax, spacing=10)
```

### Issue: Colors look different

**Cause:** Different matplotlib/seaborn versions or color palettes.

**Solution:** Specify exact hex colors:
```python
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
```

### Issue: PDF too large

**Cause:** Too many data points or high DPI.

**Solution:**
```python
# Reduce DPI (trade-off with quality)
plt.savefig('chart.pdf', dpi=200)

# Or use rasterization for complex plots
ax.set_rasterized(True)
```

## Dependencies

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
```

**Version requirements:**
```
matplotlib >= 3.7.0
seaborn >= 0.12.0
pandas >= 2.0.0
```

## Execution Time

**Estimated runtime:** 20-40 seconds

**Breakdown:**
- Load KPI files: 2-5 seconds
- Generate 11 charts: 15-30 seconds
- Save to PDF: 3-5 seconds

## Advanced Usage

### Batch generation script

Create all charts in one go:
```python
import os

# Create output directory if not exists
os.makedirs('figures/BangKok', exist_ok=True)

# List of chart generation functions
chart_functions = [
    generate_median_price_trend,
    generate_price_by_room_type,
    generate_active_listings_trend,
    # ... all 11 functions
]

# Generate all
for func in chart_functions:
    try:
        func()
        print(f"✓ Generated {func.__name__}")
    except Exception as e:
        print(f"✗ Error in {func.__name__}: {e}")
```

### Custom filtering

Generate charts for specific date range:
```python
# Filter data
df_filtered = df[df['snapshot_date'].isin(['2024-12-25', '2025-03-19'])]

# Generate chart with filtered data
generate_chart(df_filtered)
```

### Export to multiple formats

```python
# Save as PDF and PNG
plt.savefig('chart.pdf', format='pdf', dpi=300, bbox_inches='tight')
plt.savefig('chart.png', format='png', dpi=300, bbox_inches='tight')
```

## Next Steps

After running this notebook:
1. Check all 11 PDF files in `figures/BangKok/`
2. Review charts for insights
3. Use charts in presentation or report
4. Optionally: Generate similar visualizations for Singapore and Taipei

## References

- **Main README:** `../README.md`
- **KPI README:** `../KPI/README.md`
- **Matplotlib documentation:** https://matplotlib.org/
<<<<<<< HEAD
- **Seaborn gallery:** https://seaborn.pydata.org/examples/index.html
=======
- **Seaborn gallery:** https://seaborn.pydata.org/examples/index.html
>>>>>>> a52360c (thêm readme)
