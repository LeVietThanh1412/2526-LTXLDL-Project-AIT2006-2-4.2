# Taipei Airbnb - KPI Visualizations

**Purpose:** Generate 10 professional visualizations from Taipei KPI data.

**Notebook:** `Taipei_Visualization.ipynb`

**Execution time:** ~60-90 seconds

## Input Data

**Source folder:** `processed/kpi/Taipei/`

**Required files:**
1. `taipei_median_price.csv`
2. `taipei_price_by_room_type.csv`
3. `taipei_active_listings.csv`
4. `taipei_room_type_distribution.csv`
5. `taipei_occupancy_rate.csv`
6. `taipei_top5_neighbourhoods.csv`
7. `taipei_reviews_per_month.csv`

## Output Files

All figures saved to: `figures/Taipei/`

### Chart List

1. **1_median_price_trend.pdf** - Line chart showing median price evolution
2. **2_occupancy_rate_trend.pdf** - Occupancy rate trend over time
3. **3_active_listings_trend.pdf** - Percentage of active listings trend
4. **4_price_by_room_type.pdf** - Grouped line chart comparing prices across room types
5. **5_room_type_distribution.pdf** - 100% stacked bar chart showing room type composition
6. **6_top5_heatmap.pdf** - Heatmap of top 5 neighbourhoods prices
7. **7_top5_comparison.pdf** - Horizontal grouped bar chart comparing top 5 neighbourhoods
8. **8_price_vs_occupancy.pdf** - Dual-axis chart showing price and occupancy correlation
9. **9_kpi_dashboard.pdf** - 2×2 dashboard with 4 key metrics
10. **10_reviews_per_month.pdf** - Reviews per month trend

## Chart Details

### 1. Median Price Trend
- **Type:** Line chart
- **X-axis:** Snapshot Date (Dec 2024, Mar 2025, Jun 2025)
- **Y-axis:** Median Price (TWD)
- **Features:** Value labels on each point
- **Insight:** Shows overall price movement across seasons

### 2. Occupancy Rate Trend
- **Type:** Line chart
- **X-axis:** Snapshot Date
- **Y-axis:** Occupancy Rate (%)
- **Features:** Percentage labels on each point
- **Insight:** Tracks how full listings are over time

### 3. Active Listings Trend
- **Type:** Line chart
- **X-axis:** Snapshot Date
- **Y-axis:** Active Listings (%)
- **Features:** Triangle markers, percentage labels
- **Insight:** Shows what % of listings have availability

### 4. Price by Room Type
- **Type:** Multi-line chart
- **Legend:** 4 room types (Entire home/apt, Private room, Shared room, Hotel room)
- **Colors:** Blue, Purple, Orange, Red
- **Insight:** Compare price differences between accommodation types

### 5. Room Type Distribution
- **Type:** 100% stacked bar chart
- **X-axis:** Snapshot Date
- **Y-axis:** Percentage (0-100%)
- **Features:** Each bar shows composition of all 4 room types
- **Insight:** See market structure and how it changes

### 6. Top 5 Neighbourhoods Heatmap
- **Type:** Heatmap
- **Rows:** Top 5 neighbourhoods
- **Columns:** 3 snapshots
- **Color:** Yellow-Orange-Red gradient (higher = more expensive)
- **Features:** Annotated values
- **Insight:** Identify expensive areas and their stability

### 7. Top 5 Neighbourhoods Comparison
- **Type:** Horizontal grouped bar chart
- **Y-axis:** Neighbourhood names
- **X-axis:** Median Price (TWD)
- **Groups:** 3 snapshots side by side
- **Insight:** Easy visual comparison of top areas across time

### 8. Price vs Occupancy (Dual Axis)
- **Type:** Dual-axis line chart
- **Left Y-axis:** Median Price (TWD) - Blue
- **Right Y-axis:** Occupancy Rate (%) - Red
- **X-axis:** Snapshot Date
- **Insight:** Analyze correlation between pricing and demand

### 9. KPI Dashboard
- **Type:** 2×2 subplot grid
- **Top-left:** Median Price Trend
- **Top-right:** Occupancy Rate Trend
- **Bottom-left:** Active Listings %
- **Bottom-right:** Reviews Per Month
- **Insight:** All-in-one overview of key metrics

### 10. Reviews Per Month Trend
- **Type:** Line chart
- **X-axis:** Snapshot Date
- **Y-axis:** Median Reviews/Month
- **Features:** Diamond markers, value labels
- **Insight:** Gauge listing activity and popularity

## Visual Design

### Color Palette
```python
colors = {
    'Entire home/apt': '#2E86AB',  # Blue
    'Private room': '#A23B72',     # Purple
    'Hotel room': '#F18F01',       # Orange
    'Shared room': '#C73E1D'       # Red
}
```

### Style Configuration
- **Grid style:** `seaborn-v0_8-whitegrid`
- **Color palette:** `husl` (high contrast)
- **Font size:** 10pt (default), 13pt (labels), 16pt (titles)
- **DPI:** 100 (screen), 300 (export)
- **Export format:** PDF (vector graphics)

### Layout Standards
- Title: Bold, 16pt, 20px padding
- Axis labels: Bold, 13pt
- Legends: 11pt (items), 12pt (title)
- Grid: 30% alpha, dashed lines
- All charts: `tight_layout()` for optimal spacing

## Dependencies

```python
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np
import os
from matplotlib.ticker import FuncFormatter
```

**Required packages:**
- `matplotlib >= 3.5.0`
- `seaborn >= 0.12.0`
- `pandas >= 1.4.0`
- `numpy >= 1.21.0`

## Usage

### Run all visualizations
```python
# Execute notebook from top to bottom
# All charts will be generated sequentially
```

### Load a specific chart
```python
from matplotlib import pyplot as plt
from matplotlib import image as mpimg

img = mpimg.imread('figures/Taipei/1_median_price_trend.pdf')
plt.imshow(img)
plt.axis('off')
plt.show()
```

### Customize output directory
```python
# Modify in cell 2
OUTPUT_DIR = '../../../figures/Taipei_Custom/'
os.makedirs(OUTPUT_DIR, exist_ok=True)
```

### Change color scheme
```python
# Modify in cell 5 (Chart 4)
colors = {
    'Entire home/apt': '#your_color_1',
    'Private room': '#your_color_2',
    'Hotel room': '#your_color_3',
    'Shared room': '#your_color_4'
}
```

## Troubleshooting

### Error: FileNotFoundError

**Cause:** KPI files not found.

**Solution:** Run `../KPI/Taipei_Kpi.ipynb` first to generate all 7 KPI CSV files.

### Error: Module not found

**Cause:** Missing required packages.

**Solution:**
```bash
pip install matplotlib seaborn pandas numpy
```

### Warning: Tight layout warning

**Cause:** Figure size too small for content.

**Solution:** Increase figure size in `figsize=(width, height)` parameter.

### Error: Empty DataFrame

**Cause:** KPI files are empty or corrupted.

**Solution:** Re-run data processing and KPI calculation notebooks.

### Charts look compressed

**Cause:** Display DPI mismatch.

**Solution:** Adjust `plt.rcParams['figure.dpi']` in cell 2.

## Customization Guide

### Change figure size
```python
# Standard: (10, 6)
# Wide: (12, 7) or (14, 7)
# Tall: (10, 8)
# Dashboard: (16, 12)
plt.figure(figsize=(width, height))
```

### Modify line styles
```python
plt.plot(x, y, 
         linewidth=2.5,      # Line thickness
         markersize=10,       # Marker size
         marker='o',          # Marker shape: 'o', 's', '^', 'D'
         linestyle='-',       # Line style: '-', '--', '-.', ':'
         color='#2E86AB')     # Hex color code
```

### Adjust text annotations
```python
plt.text(x, y + offset, 
         f'{y:.2f}',         # Format: .0f (int), .2f (2 decimals)
         ha='center',         # Horizontal: 'left', 'center', 'right'
         va='bottom',         # Vertical: 'top', 'center', 'bottom'
         fontsize=11, 
         fontweight='bold')
```

### Change export format
```python
# PDF (vector, scalable)
plt.savefig('chart.pdf', dpi=300)

# PNG (raster, fixed size)
plt.savefig('chart.png', dpi=300)

# SVG (vector, web-friendly)
plt.savefig('chart.svg')
```

## Best Practices

### 1. Run KPI notebook first
Always ensure KPI files are up-to-date before generating visualizations.

### 2. Check data before plotting
```python
print(kpi1.head())
print(kpi1.info())
```

### 3. Use consistent colors
Keep the same color scheme across all charts for easy comparison.

### 4. Label everything
Every chart should have:
- Clear title
- X-axis label
- Y-axis label
- Legend (if multiple series)

### 5. Export high resolution
Always use `dpi=300` for publication-quality charts.

### 6. Verify output files
```bash
ls -lh figures/Taipei/
# Should see 10 PDF files
```

## Seasonal Insights

### Expected Patterns

**Dec 2024 (New Year):**
- High median price (holiday season)
- High occupancy rate (peak demand)
- Moderate active listings

**Mar 2025 (Spring):**
- Medium price (pleasant weather)
- Medium-high occupancy
- Growing active listings

**Jun 2025 (Summer):**
- High price (vacation season)
- High occupancy (family travel)
- Most active listings

### Analysis Questions

1. **Price Trend:** Is price increasing, stable, or decreasing?
2. **Occupancy:** Does higher price correlate with higher occupancy?
3. **Room Types:** Which type dominates the market?
4. **Neighbourhoods:** Which areas are consistently expensive?
5. **Reviews:** Is user engagement increasing over time?

## Comparison with Bangkok

After generating Taipei visualizations, compare with Bangkok:

```python
# Load both cities' KPI data
taipei_price = pd.read_csv('processed/kpi/Taipei/taipei_median_price.csv')
bangkok_price = pd.read_csv('processed/kpi/BangKok/bangkok_median_price.csv')

# Combine and plot
combined = pd.concat([taipei_price, bangkok_price])
for city in ['Taipei', 'Bangkok']:
    data = combined[combined['city'] == city]
    plt.plot(data['snapshot_date'], data['kpi_value'], marker='o', label=city)
plt.legend()
plt.title('Price Comparison: Taipei vs Bangkok')
plt.show()
```

## Next Steps

After completing visualizations:

1. **Review all charts** - Check for data quality issues
2. **Analyze trends** - Document key findings
3. **Compare cities** - Taipei vs Bangkok vs Singapore
4. **Create final report** - Combine insights and recommendations

## References

- **KPI Calculation:** `../KPI/README.md`
- **Data Processing:** `../31 December, 2024/README.md`, etc.
- **Bangkok Template:** `../../Bangkok/Visualization/README.md`
- **Matplotlib Docs:** https://matplotlib.org/stable/
- **Seaborn Docs:** https://seaborn.pydata.org/

## Project Status

- **Data Processing:** ✓ Complete (3 snapshots)
- **KPI Calculation:** ✓ Complete (7 KPIs)
- **Visualization:** ✓ Complete (10 charts)
- **Analysis:** Ready for insights

**Final milestone:** Comprehensive report with cross-city comparison and recommendations.
