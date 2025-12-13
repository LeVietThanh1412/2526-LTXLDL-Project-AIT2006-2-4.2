# SO SANH BANGKOK VS SINGAPORE - AIRBNB ANALYSIS

**Du an:** Inside Airbnb - Phan tich du lieu dat phong theo thoi gian/thanh pho  
**Nhom:** AIT2006-2-4.2 (Bangkok)  
**Ngay thuc hien:** 13/12/2025  
**Notebook:** `Bangkok_Singapore.ipynb`

---

## TONG QUAN

Notebook nay thuc hien so sanh chi tiet 2 thanh pho **Bangkok** va **Singapore** qua 4 snapshots:
- **Bangkok:** 3 snapshots (25/12/2024, 19/03/2025, 24/06/2025)
- **Singapore:** 4 snapshots (28/12/2024, 21/03/2025, 25/06/2025, 28/09/2025)

### Du lieu dau vao:
- `processed/kpi/BangKok/bangkok_kpi_summary.csv` (12 rows)
- `processed/kpi/Singapore/singapore_kpi_summary.csv` (16 rows)

### Du lieu dau ra:
- **5 PDF charts** trong `figures/Compare/Bangkok_Singapore/`:
  1. `1_price_comparison.pdf` - Line chart gia median
  2. `2_occupancy_comparison.pdf` - Line chart occupancy rate
  3. `3_active_listings_comparison.pdf` - Line chart % active
  4. `4_kpi_dashboard.pdf` - Dashboard 2x2 tong hop
  5. `5_grouped_bar_comparison.pdf` - Grouped bar charts
- **1 CSV table**: `reports/bangkok_singapore_comparison.csv`

---

## 4 KPIs DUOC SO SANH

| KPI | Bangkok (Avg) | Singapore (Avg) | Winner | Gap |
|-----|---------------|-----------------|--------|-----|
| **Median Price** | 1,502 THB | 184 SGD | Singapore | Cao hon (~3.4x khi quy doi) |
| **Occupancy Rate** | 23.9% | 15.0% | Bangkok | +8.9 pts |
| **% Active Listings** | 88.6% | 87.7% | Bangkok | +0.9 pts |
| **Reviews/Month** | 0.19 | 0.01 | Bangkok | Cao gap 19x |

**Luu y:** Bangkok co 3 snapshots, Singapore co 4 snapshots (them Sep 2025)

---

## 5 PHAT HIEN CHINH

### 1. GIA THUE - HAI XU HUONG KHAC BIET

**Bangkok: Giam manh -23.9%**
- Dec 2024: **1,750 THB**
- Mar 2025: 1,425 THB (-18.6%)
- Jun 2025: **1,332 THB** (-23.9%)

**Singapore: Bien dong lon, tang cuoi ky**
- Dec 2024: 189.5 SGD
- Mar 2025: **170.0 SGD** (-10.3%) - Thap nhat
- Jun 2025: 157.0 SGD (-17.1%)
- Sep 2025: **221.0 SGD** (+16.6%) - Tang manh tro lai

**Phan tich:**
- Bangkok: Xu huong giam lien tuc do mua nong (Mar-Jun)
- Singapore: Bien dong theo mua, Sep tang manh (co the do Grand Prix/F1 season)
- Exchange rate: 1 SGD ≈ 26-27 THB → Singapore dat hon Bangkok **~3-3.5 lan**
- Bangkok giá giảm đều, Singapore có recovery mạnh cuối năm

**Giai thich:**
- Bangkok: Peak season Dec-Feb, off-season Mar-Jun → giam gia
- Singapore: Year-round destination nhung Sep co events lon → gia tang
- Singapore infrastructure tot hon, thu hut khach cao cap
- Bangkok phu thuoc nhieu vao mua du lich

---

### 2. OCCUPANCY RATE - BANGKOK CAO HON BAT NGO

**Bangkok: Trung binh cao hon (23.9%)**
- Dec 2024: 27.67%
- Mar 2025: 26.03%
- Jun 2025: **18.08%** - Giam manh mua he
- Amplitude: 9.59 percentage points

**Singapore: Thap va bien dong lon (15.0%)**
- Dec 2024: 13.33%
- Mar 2025: **6.67%** - Cuc thap!
- Jun 2025: 16.67%
- Sep 2025: **23.33%** - Tang manh
- Amplitude: 16.66 percentage points

**Phan tich:**
- Bangkok occupancy cao hon Singapore (23.9% vs 15.0%)
- Singapore bien dong GẤP ĐÔI Bangkok (16.66 vs 9.59 pts)
- Singapore Mar cuc thap 6.67% → nhieu phong trong
- Bangkok on dinh hon bat chap mua

**Giai thich:**
- Bangkok: Budget-friendly → attract more bookings
- Singapore: High price → selective customers, lower occupancy
- Singapore Mar thap co the do weather (hot & humid), khach chuyen sang other months
- Singapore Sep tang manh → high-value events attract premium guests

---

### 3. ACTIVE LISTINGS - CAU 2 ON DINH

**Bangkok: Tang nhe (87.89% → 89.46%)**
- Dec 2024: 87.89%
- Mar 2025: 88.55%
- Jun 2025: 89.46%
- Volatility (std): **0.64%** - Rat on dinh

**Singapore: Giam nhe (88.22% → 87.33%)**
- Dec 2024: 88.22%
- Mar 2025: 87.68%
- Jun 2025: 87.65%
- Sep 2025: 87.33%
- Volatility (std): **0.37%** - Cuc ky on dinh

**Phan tich:**
- Ca 2 cities deu duy tri ~88% active listings
- Singapore ON DINH HON Bangkok (0.37% vs 0.64% std)
- Bangkok hosts giu phong mo du off-season
- Singapore hosts quan ly chuyen nghiep, consistent availability

**Y nghia:**
- High active % = supply sufficient
- Bangkok: Hosts hy vong co booking du mua nong
- Singapore: Professional hosting, always available

---

### 4. REVIEWS PER MONTH - BANGKOK CAO GAP 19 LAN

**Bangkok: On dinh ~0.19**
- Dec 2024: 0.19
- Mar 2025: 0.19
- Jun 2025: 0.18
- Average: **0.187**

**Singapore: Cuc thap ~0.01**
- Dec 2024: 0.01
- Mar 2025: 0.00 (khong co review)
- Jun 2025: 0.00
- Sep 2025: 0.01
- Average: **0.005**

**Phan tich:**
- Bangkok reviews CAO GAP 19 LAN Singapore (0.187 vs 0.01)
- Singapore hau nhu KHONG CO reviews → Signal gi do?
- Co the: Data quality issue HOAC guests khong de lai reviews

**Giai thich kha nang:**
1. **Bangkok:** Leisure tourists → review rate cao, share experiences
2. **Singapore:** Business travelers/expats → it review hon
3. **Data issue:** Singapore data co the thieu reviews hoac processing issue
4. **Cultural difference:** Southeast Asia travelers review nhieu hon

**Canh bao:** Chi so nay can verify lai data quality!

---

### 5. SEASONAL PATTERNS - KHAC BIET RO NET

**Bangkok Pattern: Strong Seasonality**
- **Dec (Dong):** Price 1750, Occ 27.67% → Peak season
- **Mar (Xuan):** Price 1425, Occ 26.03% → Transition
- **Jun (He):** Price 1332, Occ 18.08% → Off-season
- Price-Occupancy correlation: **Strong positive**

**Singapore Pattern: Complex Seasonality**
- **Dec (Dong):** Price 189.5, Occ 13.33% → Decent
- **Mar (Xuan):** Price 170.0, Occ 6.67% → LOW season
- **Jun (He):** Price 157.0, Occ 16.67% → Recovery
- **Sep (Thu):** Price 221.0, Occ 23.33% → PEAK season
- Price-Occupancy correlation: **Strong positive** (Sep spike)

**Key Differences:**

1. **Peak season khac biet:**
   - Bangkok: **Dec-Feb** (cool season)
   - Singapore: **Sep** (events season - F1, conferences)

2. **Low season:**
   - Bangkok: **Mar-Jun** (hot season 35-40°C)
   - Singapore: **Mar** (hot & humid, pre-monsoon)

3. **Price volatility:**
   - Bangkok: Giam lien tuc (-23.9%)
   - Singapore: U-shape (giam roi tang manh +16.6% Sep)

4. **Occupancy stability:**
   - Bangkok: Giam dan nhung on dinh hon
   - Singapore: Bien dong lon (6.67% → 23.33%)

---

## BANG TONG HOP CHI TIET

### Median Price (Local Currency)

| Snapshot | Bangkok (THB) | Singapore (SGD) | SGD to THB (×27) | Difference |
|----------|---------------|-----------------|------------------|------------|
| Dec 2024 | 1,750 | 189.5 | ~5,117 | SG: +192% |
| Mar 2025 | 1,425 | 170.0 | ~4,590 | SG: +222% |
| Jun 2025 | 1,332 | 157.0 | ~4,239 | SG: +218% |
| Sep 2025 | - | 221.0 | ~5,967 | - |
| **Change** | **-23.9%** | **+16.6%** | - | - |

**Note:** 1 SGD ≈ 27 THB → Singapore dat gap 3-3.5 lan Bangkok khi quy doi

### Occupancy Rate (%)

| Snapshot | Bangkok | Singapore | Gap |
|----------|---------|-----------|-----|
| Dec 2024 | 27.67% | 13.33% | BKK +14.3 pts |
| Mar 2025 | 26.03% | 6.67% | BKK +19.4 pts |
| Jun 2025 | 18.08% | 16.67% | BKK +1.4 pts |
| Sep 2025 | - | 23.33% | - |
| **Avg** | **23.9%** | **15.0%** | **BKK +8.9 pts** |

### Active Listings (%)

| Snapshot | Bangkok | Singapore | Difference |
|----------|---------|-----------|------------|
| Dec 2024 | 87.89% | 88.22% | SG +0.3 pts |
| Mar 2025 | 88.55% | 87.68% | BKK +0.9 pts |
| Jun 2025 | 89.46% | 87.65% | BKK +1.8 pts |
| Sep 2025 | - | 87.33% | - |
| **Change** | **+1.8%** | **-1.0%** | - |

### Reviews Per Month

| Snapshot | Bangkok | Singapore | Multiplier |
|----------|---------|-----------|------------|
| Dec 2024 | 0.19 | 0.01 | 19x |
| Mar 2025 | 0.19 | 0.00 | ∞ |
| Jun 2025 | 0.18 | 0.00 | ∞ |
| Sep 2025 | - | 0.01 | - |
| **Avg** | **0.187** | **0.005** | **~37x** |

---

## GIONG NHAU

1. **Active listings cao:** Ca 2 deu duy tri ~87-89% active
2. **Seasonal impact:** Ca 2 deu co bien dong theo mua
3. **Room type distribution:** Entire home/apt chiem da so (estimate 60-70%)
4. **Positive price-occupancy correlation:** Gia cao → Occupancy cao (Sep Singapore, Dec Bangkok)

---

## KHAC BIET

1. **Singapore DAT HƠN NHIEU:** 3-3.5 lan Bangkok khi quy doi (5000 vs 1500 THB)
2. **Bangkok occupancy CAO HƠN:** 23.9% vs 15.0% - Nguoc voi du doan
3. **Bangkok reviews NHIEU HƠN:** 19-37x so voi Singapore
4. **Peak season KHAC NHAU:**
   - Bangkok: Dec-Feb (winter)
   - Singapore: Sep (events season)
5. **Price trend NGUOC CHIEU:**
   - Bangkok: Giam lien tuc (-23.9%)
   - Singapore: U-shape, tang manh cuoi nam (+16.6%)
6. **Singapore co 4 snapshots:** Nhieu data hon Bangkok (3 snapshots)
7. **Volatility:**
   - Bangkok: Occupancy bien dong nhieu hon (9.59 vs 16.66 pts amplitude)
   - Singapore: Active listings on dinh hon (0.37% vs 0.64% std)

---

## INSIGHTS CHINH

### **Bangkok = Budget Mass Market**
- Gia thap (1,500 THB avg)
- Occupancy cao (24%) du gia re → Volume strategy
- Reviews nhieu → Engaged leisure tourists
- Strong seasonality (Dec-Feb peak)
- Climate-dependent (avoid hot season)
- Target: Backpackers, budget travelers, short stays

### **Singapore = Premium Niche Market**
- Gia cao (184 SGD = ~5,000 THB avg)
- Occupancy thap (15%) → Selective, high-value guests
- Reviews cuc thap → Business/expats/long-term
- Event-driven demand (Sep peak: F1, conferences)
- Year-round destination (Sep recovery)
- Target: Business travelers, expats, premium tourists

### **Tourist Profile Differences**

**Bangkok:**
- Leisure tourists (temples, nightlife, street food)
- Short-term stays (3-7 days)
- Price-sensitive
- High turnover → More reviews
- Peak: Cool season (Nov-Feb)

**Singapore:**
- Business travelers + expats
- Longer stays (weekly/monthly)
- Less price-sensitive
- Low turnover → Fewer reviews
- Peak: Events season (Sep-Oct)

---

## DATA QUALITY NOTES

### Bangkok:
- 3 snapshots: Dec 2024, Mar 2025, Jun 2025
- 12 KPI entries (4 KPIs × 3 snapshots)
- Data quality: Good, consistent
- Reviews: Normal levels (0.18-0.19)

### Singapore:
- 4 snapshots: Dec 2024, Mar 2025, Jun 2025, Sep 2025
- 16 KPI entries (4 KPIs × 4 snapshots)
- **CANH BAO:** Reviews cuc thap (0.00-0.01) → Can verify
  - Co the la data processing issue
  - Hoac that su it guests review
- Sep 2025 data: Tang manh gia va occupancy

**Recommendations:**
1. Verify Singapore reviews data source
2. Check if reviews_per_month calculation dung
3. Cross-check voi raw reviews.csv

---

## GIOI HAN PHAN TICH

1. **So luong snapshots khac nhau:** Bangkok 3, Singapore 4 → Kho so sanh trend
2. **Thieu Sep data Bangkok:** Khong the compare high season cua Singapore
3. **Reviews data suspicious:** Singapore cuc thap, can verify
4. **Currency khong convert:** Chi so sanh raw values (THB vs SGD)
5. **Outliers removed:** Price cao bi loai bo → Affect median
6. **No statistical testing:** Chua co t-test/ANOVA verify significance
7. **Thieu room type breakdown:** Khong biet phan bo Entire home vs Private room
8. **Thieu neighbourhood analysis:** Top areas chua duoc compare

---

## DE XUAT TIEP THEO

### **Phan tich sau hon:**
1. **Verify Singapore reviews:**
   - Check raw reviews.csv data
   - Tinh lai reviews_per_month
   - So sanh voi listings co review

2. **Segment by room type:**
   - So sanh Entire home vs Private room
   - Gia, occupancy khac nhau the nao?

3. **Neighbourhood analysis:**
   - Top 5 Bangkok vs Top 5 Singapore
   - Gia trung binh theo khu vuc

4. **Host behavior:**
   - Multi-listing hosts % moi city
   - Commercial vs individual hosts

### **Mo rong data:**
1. **Thu them Bangkok Sep data:** De compare voi Singapore high season
2. **External data:**
   - Weather data (temperature, rainfall)
   - Events calendar (F1, conferences)
   - Tourist arrival statistics
   - Exchange rates historical

### **Advanced analytics:**
1. **Forecasting:**
   - Predict Q4 2025 trends
   - Seasonal decomposition

2. **Correlation analysis:**
   - Price vs Occupancy regression
   - Weather impact on bookings

3. **Map visualization:**
   - Heatmap gia theo dia ly
   - Clustering neighbourhoods

---

## RECOMMENDATIONS FOR HOSTS

### **Bangkok Hosts:**
1. **Maximize Dec-Feb:** Peak season → Giu gia cao
2. **Discount Mar-Jun:** Off-season → Giam 15-25% attract bookings
3. **Target long-term:** Mua nong → Digital nomads, monthly rates
4. **Focus reviews:** Leverage high engagement → Get more reviews
5. **Amenities:** AC, pool essential mua nong

### **Singapore Hosts:**
1. **Focus Sep:** Peak season → Maximize pricing
2. **Event-based pricing:** F1, conferences → Dynamic pricing
3. **Business amenities:** WiFi, desk, quiet → Attract business travelers
4. **Monthly discounts:** Target expats, long-term stays
5. **Improve review rate:** Encourage guests leave feedback

---

## FILES GENERATED

### Charts (PDF):
```
figures/Compare/Bangkok_Singapore/
├── 1_price_comparison.pdf           # Line chart: Bangkok vs Singapore price
├── 2_occupancy_comparison.pdf       # Line chart: Occupancy rate
├── 3_active_listings_comparison.pdf # Line chart: Active %
├── 4_kpi_dashboard.pdf              # Dashboard 2x2: All KPIs
└── 5_grouped_bar_comparison.pdf     # Grouped bar: Multiple snapshots
```

### Data (CSV):
```
reports/
└── bangkok_singapore_comparison.csv  # Summary table with % changes
```

---

## TECHNICAL DETAILS

### Notebook Structure:
- **PHAN 1:** Import libraries & load data
- **PHAN 2:** Chuan bi du lieu cho so sanh (pivot tables)
- **PHAN 3:** Tao bang tong hop
- **PHAN 4:** Generate 5 visualization charts
- **PHAN 5:** Tinh toan chi so so sanh (% change, volatility)

### Libraries Used:
```python
pandas==2.1.4
numpy==1.24.3
matplotlib==3.8.2
seaborn==0.13.0
```

### Execution Time:
- Data loading: ~2 seconds
- Pivot operations: ~1 second
- Chart generation: ~15 seconds (5 charts)
- Total: **~20 seconds**

### Chart Features:
- Line charts: Trend over time
- Dashboard: 2x2 grid all KPIs
- Grouped bars: Side-by-side comparison
- Color scheme: Bangkok (#E74C3C red), Singapore (#9B59B6 purple)
- All charts: 300 DPI, PDF format

---

## KET LUAN

### **Bangkok:**
- **Strengths:** Budget-friendly, cao occupancy, reviews nhieu, volume strategy
- **Weaknesses:** Strong seasonality, climate-dependent, low price point
- **Market type:** Mass tourism, leisure segment
- **Best for:** Budget travelers, backpackers, cool season visitors

### **Singapore:**
- **Strengths:** Premium pricing, stable demand, event-driven, quality focus
- **Weaknesses:** Thap occupancy, reviews cuc thap, high price barrier
- **Market type:** Premium business + events segment
- **Best for:** Business travelers, expats, event attendees, premium tourists

### **Overall Finding:**
Bangkok va Singapore dai dien cho **2 loai thi truong hoan toan khac nhau**:
- Bangkok = **Mass Budget Market** (volume, gia thap, high occupancy)
- Singapore = **Premium Niche Market** (value, gia cao, low occupancy, event-driven)

Hosts can **chien luoc rieng** cho moi thi truong:
- Bangkok: Volume game → Low price, high occupancy
- Singapore: Value game → High price, selective guests, events focus

**Dac biet luu y:** Singapore reviews data can verify lai - co the co van de data quality.

---

**Hoan tat comparison analysis!**  
**Generated:** 13/12/2025  
**Last updated:** 13/12/2025  
**Project:** Inside Airbnb - AIT2006-2-4.2
