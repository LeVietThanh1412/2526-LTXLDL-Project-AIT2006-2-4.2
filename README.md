# PHÂN TÍCH DỮ LIỆU AIRBNB - INSIDE AIRBNB PROJECT

**Môn học:** Lập Trình Xử Lý Dữ Liệu (AIT2006)  
**Nhóm:** AIT2006-2-4.2 (Bangkok Team)  
**Thời gian:** Học kỳ 1 năm học 2025-2026  
**Trường:** Đại học Công nghệ - ĐHQGHN

---

## MỤC LỤC

1. [Giới thiệu dự án](#-giới-thiệu-dự-án)
2. [Mục tiêu phân tích](#-mục-tiêu-phân-tích)
3. [Nguồn dữ liệu](#-nguồn-dữ-liệu)
4. [Cấu trúc thư mục](#-cấu-trúc-thư-mục)
5. [Quy trình xử lý dữ liệu](#-quy-trình-xử-lý-dữ-liệu)
6. [Phân tích KPI](#-phân-tích-kpi)
7. [So sánh giữa các thành phố](#-so-sánh-giữa-các-thành-phố)
8. [Kết quả và báo cáo](#-kết-quả-và-báo-cáo)
9. [Hướng dẫn cài đặt](#-hướng-dẫn-cài-đặt)
10. [Hướng dẫn chạy code](#-hướng-dẫn-chạy-code)
11. [Thành viên nhóm](#-thành-viên-nhóm)

---

## GIỚI THIỆU DỰ ÁN

Dự án **Inside Airbnb** phân tích dữ liệu đặt phòng từ nền tảng Airbnb tại **3 thành phố châu Á**: Bangkok (Thái Lan), Singapore và Taipei (Đài Loan).

### Phạm vi nghiên cứu:
- **Bangkok (Thái Lan):** 3 snapshots từ tháng 12/2024 đến tháng 6/2025
- **Singapore:** 4 snapshots từ tháng 12/2024 đến tháng 9/2025
- **Taipei (Đài Loan):** 3 snapshots từ tháng 12/2024 đến tháng 6/2025

### Tổng quan dataset:
| Thành phố | Số snapshots | Thời gian | Số listings (trung bình) |
|-----------|--------------|-----------|--------------------------|
| **Bangkok** | 3 | Dec 2024 - Jun 2025 | ~10,000 listings |
| **Singapore** | 4 | Dec 2024 - Sep 2025 | ~8,000 listings |
| **Taipei** | 3 | Dec 2024 - Jun 2025 | ~7,000 listings |

---

## MỤC TIÊU PHÂN TÍCH

### 1. Phân tích xu hướng theo thời gian (Time Series Analysis)
- Theo dõi biến động giá trung vị theo mùa (Median Price Trend)
- Phân tích tỷ lệ phòng đã đặt (Occupancy Rate) qua các tháng
- Đánh giá tỷ lệ phòng hoạt động (% Active Listings)
- Xu hướng đánh giá của khách (Reviews per Month)

### 2. Phân tích theo loại phòng (Room Type Analysis)
- So sánh giá theo 4 loại phòng: Entire home/apt, Private room, Shared room, Hotel room
- Phân bổ số lượng phòng theo từng loại
- Xu hướng giá theo loại phòng qua thời gian

### 3. Phân tích theo khu vực (Geographical Analysis)
- Xác định Top 5 khu vực có giá cao nhất
- Phân tích tỷ lệ đặt phòng theo quận/khu vực
- So sánh mật độ listing giữa các neighbourhood

### 4. Tính toán các chỉ số KPI (Key Performance Indicators)
- **Median Price:** Giá trung vị để đại diện xu hướng thị trường
- **Occupancy Rate:** Tỷ lệ phòng đã được đặt (dựa trên availability)
- **Active Listings Rate:** % phòng đang hoạt động
- **Reviews per Month:** Mức độ tương tác của khách hàng

### 5. So sánh giữa các thành phố (Cross-City Comparison)
- So sánh Bangkok vs Taipei: Xu hướng giá, occupancy, reviews
- So sánh Bangkok vs Singapore: Phân tích chênh lệch thị trường
- Xác định thành phố có thị trường Airbnb phát triển nhất

---

## NGUỒN DỮ LIỆU

### Inside Airbnb (http://insideairbnb.com/)
Dữ liệu được thu thập từ trang web Inside Airbnb - một dự án phi lợi nhuận cung cấp dữ liệu công khai về các listing Airbnb trên toàn thế giới.

### Các loại file dữ liệu (mỗi snapshot):

#### 1. **listings.csv** (16 columns - File tóm tắt)
Thông tin cơ bản về các listing.

| Column | Mô tả | Kiểu dữ liệu |
|--------|-------|--------------|
| `id` | Mã định danh listing | integer |
| `name` | Tên listing | string |
| `host_id` | Mã host | integer |
| `host_name` | Tên chủ nhà | string |
| `neighbourhood` | Khu vực/quận | string |
| `latitude`, `longitude` | Tọa độ địa lý | float |
| `room_type` | Loại phòng | categorical |
| `price` | Giá thuê/đêm | float |
| `minimum_nights` | Số đêm tối thiểu | integer |
| `number_of_reviews` | Tổng số đánh giá | integer |
| `last_review` | Ngày review cuối | date |
| `reviews_per_month` | Số review/tháng | float |
| `availability_365` | Số ngày available/năm | integer |

#### 2. **listings.csv.gz** (79 columns - File chi tiết)
Dữ liệu đầy đủ bao gồm:
- Mô tả chi tiết listing (`description`, `neighborhood_overview`)
- Thông tin host (`host_since`, `host_location`, `host_response_time`)
- Amenities đầy đủ (wifi, kitchen, parking...)
- Review scores chi tiết (cleanliness, accuracy, communication...)
- Chính sách hủy và yêu cầu đặt phòng

#### 3. **calendar.csv.gz**
Lịch trống và giá theo từng ngày.

| Column | Mô tả |
|--------|-------|
| `listing_id` | ID listing |
| `date` | Ngày cụ thể |
| `available` | Trạng thái (t/f) |
| `price` | Giá trong ngày |
| `minimum_nights` | Yêu cầu số đêm |

→ Dùng để tính **Occupancy Rate**

#### 4. **reviews.csv / reviews.csv.gz**
Danh sách các review từ khách.

| Column | Mô tả |
|--------|-------|
| `listing_id` | ID listing |
| `id` | ID review |
| `date` | Ngày review |
| `reviewer_id`, `reviewer_name` | Thông tin reviewer |
| `comments` | Nội dung review |

#### 5. **neighbourhoods.csv**
Danh sách các khu vực hợp lệ:
- Bangkok: 50 quận
- Singapore: 55 planning areas
- Taipei: 12 districts

#### 6. **neighbourhoods.geojson**
Dữ liệu địa lý (tọa độ ranh giới) để vẽ bản đồ.

---

## CẤU TRÚC THỦ MỤC

```bash
.
├── README.md                          # File này - Hướng dẫn tổng quan
├── requirements.txt                   # Thư viện Python cần cài đặt
│
├── raw/                              # DỮ LIỆU GỐC (KHÔNG THAY ĐỔI)
│   ├── Bangkok/
│   │   ├── 25 December, 2024/        # Snapshot 1
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── calendar.csv.gz
│   │   │   ├── reviews.csv
│   │   │   ├── reviews.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   └── neighbourhoods.geojson
│   │   ├── 19 March, 2025/           # Snapshot 2
│   │   └── 24 June, 2025/            # Snapshot 3
│   ├── Singapore/
│   │   ├── 28 December, 2024/
│   │   ├── 21 March, 2025/
│   │   ├── 25 June, 2025/
│   │   └── 28 September, 2025/
│   └── Taipei/
│       ├── 31 December, 2024/
│       ├── 28 March, 2025/
│       └── 29 June, 2025/
│
├── processed/                        # DỮ LIỆU ĐÃ XỬ LÝ
│   ├── clean-data/                   # Dữ liệu sau khi làm sạch
│   │   ├── BangkokProcessed/
│   │   │   ├── 25 December, 2024/
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── reviews.csv
│   │   │   │   ├── reviews_gz.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   ├── neighbourhoods_attributes.csv
│   │   │   │   └── neighbourhoods.geojson
│   │   │   ├── 19 March, 2025/
│   │   │   └── 24 June, 2025/
│   │   ├── SingaporeProcessed/
│   │   └── TaipeiProcessed/
│   │
│   └── kpi/                          # KẾT QUẢ TÍNH TOÁN KPI
│       ├── BangKok/
│       │   ├── bangkok_kpi_summary.csv          # Tổng hợp tất cả KPI
│       │   ├── bangkok_median_price.csv         # Giá trung vị
│       │   ├── bangkok_occupancy_rate.csv       # Tỷ lệ đặt phòng
│       │   ├── bangkok_active_listings.csv      # % phòng hoạt động
│       │   ├── bangkok_reviews_per_month.csv    # Reviews/tháng
│       │   ├── bangkok_price_by_room_type.csv   # Giá theo loại phòng
│       │   ├── bangkok_room_type_distribution.csv
│       │   └── bangkok_top5_neighbourhoods.csv
│       ├── Singapore/
│       └── Taipei/
│
├── figures/                          # HÌNH ẢNH TRỰC QUAN (PDF)
│   ├── BangKok/
│   │   ├── 1_median_price_trend.pdf
│   │   ├── 2_occupancy_rate_trend.pdf
│   │   ├── 3_active_listings_trend.pdf
│   │   ├── 4_price_by_room_type.pdf
│   │   ├── 5_room_type_distribution.pdf
│   │   ├── 6_top2_neighbourhoods.pdf
│   │   ├── 7_top5_comparison.pdf
│   │   ├── 8_top5_heatmap.pdf
│   │   ├── 9_price_vs_occupancy.pdf
│   │   ├── 10_kpi_dashboard.pdf
│   │   └── 11_reviews_per_month.pdf
│   ├── Taipei/
│   │   └── (10 PDF charts tương tự Bangkok)
│   └── Compare/
│       ├── Bangkok_Taipei/
│       │   ├── 1_price_comparison.pdf
│       │   ├── 2_occupancy_comparison.pdf
│       │   ├── 3_active_listings_comparison.pdf
│       │   ├── 4_kpi_dashboard.pdf
│       │   └── 5_grouped_bar_comparison.pdf
│       └── Bangkok_Singapore/
│           └── (5 PDF comparison charts)
│
├── reports/                          # BÁO CÁO CSV
│   ├── qa_summary.csv                # Báo cáo QA cho Bangkok
│   ├── sg_qa_summary.csv             # Báo cáo QA cho Singapore
│   ├── tp_qa_summary.csv             # Báo cáo QA cho Taipei
│   └── bangkok_taipei_comparison.csv # Bảng so sánh Bangkok vs Taipei
│
└── src/                              # MÃ NGUỒN (JUPYTER NOTEBOOKS)
    ├── Bangkok/
    │   ├── 25 December, 2024/
    │   │   ├── data_processing_bangkok_listings.ipynb
    │   │   ├── data_processing_bangkok_listings_gz.ipynb
    │   │   ├── data_processing_bangkok_calendar.ipynb
    │   │   ├── data_processing_bangkok_reviews.ipynb
    │   │   ├── data_processing_bangkok_reviews_gz.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods_geojson.ipynb
    │   │   └── explore_raw_databangkok_25 December 2025.ipynb
    │   ├── 19 March, 2025/            # (7 notebooks tương tự)
    │   ├── 24 June, 2025/             # (7 notebooks tương tự)
    │   ├── KPI/
    │   │   ├── Bangkok_Kpi.ipynb      # Tính toán 7 KPIs
    │   │   └── README.md
    │   └── Visualization/
    │       ├── Bangkok_Visualization.ipynb    # Tạo 11 charts
    │       └── README.md
    │
    ├── Singapore/
    │   ├── Dec 28th, 2024/
    │   ├── March 21st, 2025/
    │   ├── June 25th, 2025/
    │   └── Sep 28th, 2025/
    │
    ├── Taipei/
    │   ├── 31 December, 2024/
    │   ├── 28 March, 2025/
    │   ├── 29 June, 2025/
    │   ├── KPI/
    │   └── Visualization/
    │
    ├── CompareBangKokTaipei/
    │   ├── Bangkok_Taipei.ipynb       # So sánh Bangkok vs Taipei
    │   └── README.md                  # Phân tích chi tiết 3,500+ từ
    │
    ├── CompareBangkokSingapore/
    │   ├── Bangkok_Singapore.ipynb
    │   └── README.md
    │
    ├── data_processing_backup.ipynb
    ├── explore_raw_data.ipynb
    ├── summary_kpi.ipynb
    └── visualization.ipynb
---

## QUY TRÌNH XỬ LÝ DỮ LIỆU (DATA PIPELINE)

### Bước 1: Thu thập dữ liệu thô (Raw Data Collection)
```bash
raw/
└── Bangkok/25 December, 2024/
    ├── listings.csv          # 16 columns, ~10,000 rows
    ├── listings.csv.gz       # 79 columns, ~10,000 rows
    ├── calendar.csv.gz       # ~3.6M rows (365 days × 10k listings)
    ├── reviews.csv           # ~200,000 reviews
    └── neighbourhoods.csv    # 50 districts
```

**Input:** Dữ liệu gốc từ Inside Airbnb  
**Lưu ý:** KHÔNG được thay đổi dữ liệu trong thư mục `raw/`

---

### Bước 2: Làm sạch dữ liệu (Data Cleaning)

**Notebooks thực hiện:**
```
src/Bangkok/25 December, 2024/
├── data_processing_bangkok_listings.ipynb        # Xử lý file listings.csv
├── data_processing_bangkok_listings_gz.ipynb     # Xử lý file listings.csv.gz
├── data_processing_bangkok_calendar.ipynb        # Xử lý calendar
├── data_processing_bangkok_reviews.ipynb         # Xử lý reviews
├── data_processing_bangkok_neighbourhoods.ipynb  # Xử lý neighbourhoods
└── explore_raw_databangkok_25 December 2025.ipynb # Khảo sát dữ liệu
```

**Các bước xử lý:**

#### 2.1. Chuẩn hóa dữ liệu
- Chuẩn hóa tên cột: chuyển sang `snake_case`, xóa khoảng trắng
- Xử lý giá trị null và missing values
- Loại bỏ HTML tags trong text fields
- Chuẩn hóa khoảng trắng và dấu ngoặc kép

#### 2.2. Chuyển đổi kiểu dữ liệu
- `price`: Từ string "$1,234.00" → float 1234.0
- `last_review`: String → datetime
- `latitude`, `longitude`: Kiểm tra phạm vi hợp lệ
- `availability_365`: Integer (0-365)

#### 2.3. Kiểm tra tính hợp lệ (Validation)
- **Room type:** Chỉ chấp nhận 4 giá trị:
  - Entire home/apt
  - Private room
  - Shared room
  - Hotel room
- **Neighbourhood:** Kiểm tra với danh sách 50 quận Bangkok
- **Price:** Loại bỏ giá trị ≤ 0 hoặc outliers cực đoan

#### 2.4. Gán QA Flags
Mỗi bản ghi được gán 1 trong 3 flags:

| Flag | Điều kiện | Hành động |
|------|-----------|-----------|
| **PASS** | Dữ liệu hợp lệ hoàn toàn | Sử dụng trong phân tích |
| **WARNING** | Thiếu 1 vài trường không quan trọng | Vẫn sử dụng được |
| **FAIL** | Sai `room_type` hoặc `neighbourhood` | Loại bỏ khỏi phân tích |

**Output:** Dữ liệu sạch lưu vào `processed/clean-data/`

---

### Bước 3: Tính toán KPI (Key Performance Indicators)

**Notebook thực hiện:**
```
src/Bangkok/KPI/Bangkok_Kpi.ipynb
```

**Input:** Dữ liệu sạch từ cả 3 snapshots  
**Output:** 8 file CSV trong `processed/kpi/BangKok/`

#### 7 KPIs được tính toán:

| # | KPI | Công thức | File output |
|---|-----|-----------|-------------|
| 1 | **Median Price** | `median(price)` | `bangkok_median_price.csv` |
| 2 | **Occupancy Rate** | `(365 - availability) / 365 × 100%` | `bangkok_occupancy_rate.csv` |
| 3 | **% Active Listings** | `count(availability > 0) / total × 100%` | `bangkok_active_listings.csv` |
| 4 | **Reviews per Month** | `median(reviews_per_month)` | `bangkok_reviews_per_month.csv` |
| 5 | **Price by Room Type** | `median(price) GROUP BY room_type` | `bangkok_price_by_room_type.csv` |
| 6 | **Room Type Distribution** | `count(*) GROUP BY room_type` | `bangkok_room_type_distribution.csv` |
| 7 | **Top 5 Neighbourhoods** | `ORDER BY median(price) DESC LIMIT 5` | `bangkok_top5_neighbourhoods.csv` |

**File tổng hợp:** `bangkok_kpi_summary.csv` (13 rows × 4 columns)

Cấu trúc file summary:
```csv
city,snapshot_date,kpi_name,kpi_value
Bangkok,2024-12-25,median_price,1750.00
Bangkok,2024-12-25,median_occupancy_rate,27.67
Bangkok,2024-12-25,pct_active_listings,87.89
...
```

---

### Bước 4: Trực quan hóa dữ liệu (Data Visualization)

**Notebook thực hiện:**
```
src/Bangkok/Visualization/Bangkok_Visualization.ipynb
```

**Input:** KPI data từ `processed/kpi/BangKok/`  
**Output:** 11 PDF charts trong `figures/BangKok/`

#### Danh sách 11 biểu đồ:

| # | File PDF | Loại chart | Mô tả |
|---|----------|------------|-------|
| 1 | `1_median_price_trend.pdf` | Line chart | Xu hướng giá trung vị 3 tháng |
| 2 | `2_occupancy_rate_trend.pdf` | Line chart | Xu hướng tỷ lệ đặt phòng |
| 3 | `3_active_listings_trend.pdf` | Line chart | % phòng hoạt động |
| 4 | `4_price_by_room_type.pdf` | Grouped bar | Giá theo 4 loại phòng |
| 5 | `5_room_type_distribution.pdf` | Stacked bar | Phân bố số lượng phòng |
| 6 | `6_top2_neighbourhoods.pdf` | Bar chart | Top 2 khu vực đắt nhất |
| 7 | `7_top5_comparison.pdf` | Grouped bar | So sánh Top 5 neighbourhoods |
| 8 | `8_top5_heatmap.pdf` | Heatmap | Top 5 theo thời gian |
| 9 | `9_price_vs_occupancy.pdf` | Scatter plot | Tương quan giá - tỷ lệ đặt |
| 10 | `10_kpi_dashboard.pdf` | Dashboard 2×2 | Tổng hợp 4 KPIs chính |
| 11 | `11_reviews_per_month.pdf` | Line chart | Xu hướng reviews |

**Cấu hình:** 300 DPI, PDF format, Seaborn style

---

### Bước 5: So sánh giữa các thành phố (Cross-City Comparison)

#### 5.1. Bangkok vs Taipei

**Notebook:**
```
src/CompareBangKokTaipei/Bangkok_Taipei.ipynb
```

**Input:**
- `processed/kpi/BangKok/bangkok_kpi_summary.csv`
- `processed/kpi/Taipei/taipei_kpi_summary.csv`

**Output:**
- 5 PDF charts: `figures/Compare/Bangkok_Taipei/*.pdf`
- 1 CSV table: `reports/bangkok_taipei_comparison.csv`

**5 biểu đồ so sánh:**
1. `1_price_comparison.pdf` - Line chart giá 2 cities
2. `2_occupancy_comparison.pdf` - So sánh occupancy rate
3. `3_active_listings_comparison.pdf` - % Active listings
4. `4_kpi_dashboard.pdf` - Dashboard 2×2 (4 KPIs)
5. `5_grouped_bar_comparison.pdf` - Grouped bars 3 snapshots

**Phân tích chi tiết:** Xem `src/CompareBangKokTaipei/README.md` (3,500+ từ)

#### 5.2. Bangkok vs Singapore

**Notebook:**
```
src/CompareBangkokSingapore/Bangkok_Singapore.ipynb
```

**Output:** 5 PDF charts tương tự Bangkok vs Taipei

---

## PHÂN TÍCH KPI - KẾT QUẢ CHỦ YẾU

### Bangkok - Phân tích 3 snapshots

#### KPI 1: Median Price (Giá trung vị)

| Snapshot | Median Price | Thay đổi so với trước |
|----------|--------------|----------------------|
| Dec 2024 | 1,750 THB | - |
| Mar 2025 | 1,425 THB | **-18.6%** ⬇️ |
| Jun 2025 | 1,332 THB | **-6.5%** ⬇️ |

**Phát hiện:**
- Giá giảm liên tục từ mùa đông → mùa hè
- Tổng giảm **-23.9%** trong 6 tháng
- Mùa nóng (Apr-Jun) không phải peak season tại Bangkok

#### KPI 2: Occupancy Rate (Tỷ lệ đặt phòng)

| Snapshot | Occupancy | Xu hướng |
|----------|-----------|----------|
| Dec 2024 | 27.67% | Baseline |
| Mar 2025 | 26.03% | -1.6pp ⬇️ |
| Jun 2025 | **18.08%** | **-7.95pp** ⚠️ **Cực thấp** |

**Phát hiện:**
- Occupancy giảm mạnh vào Jun (chỉ 18%)
- Dec-Mar: ~27% (high season)
- Jun: Nhiệt độ 40°C+ → du khách tránh

#### KPI 3: Active Listings (% Phòng hoạt động)

| Snapshot | % Active | Xu hướng |
|----------|----------|----------|
| Dec 2024 | 87.89% | Baseline |
| Mar 2025 | 88.55% | +0.7pp |
| Jun 2025 | 89.46% | +0.9pp |

**Phát hiện:**
- Tỷ lệ active tăng dần dù occupancy giảm
- Hosts giữ phòng mở để tìm khách

#### KPI 4: Reviews per Month

| Snapshot | Reviews/Month | Xu hướng |
|----------|---------------|----------|
| Dec 2024 | 0.19 | Baseline |
| Mar 2025 | 0.19 | Ổn định |
| Jun 2025 | 0.18 | -5.3% |

**Phát hiện:**
- Bangkok có review rate thấp (~0.19)
- Ít tương tác so với các cities khác

#### KPI 5-7: Phân tích theo Room Type & Neighbourhood

**Top 5 Neighbourhoods giá cao nhất (Dec 2024):**
1. Watthana: 2,100 THB
2. Khlong Toei: 1,980 THB
3. Pathum Wan: 1,850 THB
4. Bang Rak: 1,750 THB
5. Vadhana: 1,680 THB

**Phân bố Room Type:**
- Entire home/apt: **65%** (chiếm ưu thế)
- Private room: 28%
- Hotel room: 5%
- Shared room: 2%

---

## SO SÁNH GIỮA CÁC THÀNH PHỐ

### Bangkok vs Taipei - Kết quả chính

| KPI | Bangkok (Avg) | Taipei (Avg) | Chênh lệch |
|-----|---------------|--------------|------------|
| **Median Price** | 1,502 THB | 2,218 TWD | Taipei +48% |
| **Occupancy Rate** | 23.9% | 55.8% | **Taipei +133%** 🔥 |
| **% Active** | 88.6% | 90.8% | Taipei +2.5% |
| **Reviews/Month** | 0.19 | 0.75 | **Taipei +295%** 🔥 |

### 5 Phát hiện quan trọng:

#### 1. Giá thuê - Xu hướng giảm khác nhau
- **Bangkok:** Giảm mạnh **-23.9%** (1750 → 1332 THB)
- **Taipei:** Giảm nhẹ **-19.3%** (2500 → 2018 TWD)
- Taipei duy trì giá cao hơn xuyên suốt

#### 2. Occupancy - Taipei gấp đôi Bangkok
- Bangkok Jun: Chỉ **18%** (cực thấp)
- Taipei Mar: **60%** (peak season - cherry blossoms)
- Taipei ổn định ~55%, Bangkok chỉ ~24%

#### 3. Active Listings - Taipei biến động lớn
- Bangkok: Ổn định 87-89% (std = 0.64%)
- Taipei: Dao động 82-95% (**std = 7.20%**)
- Taipei volatility **gấp 11x** Bangkok

#### 4. Reviews - Taipei tích cực hơn
- Taipei có **4× reviews** so với Bangkok
- Culture: Taiwan có văn hóa review/feedback mạnh
- Bangkok: Du khách leisure → ít review

#### 5. Seasonal Patterns - Khác biệt rõ rệt
- **Bangkok:** Strong seasonality (giá & occupancy biến động mạnh)
- **Taipei:** Moderate seasonality (ổn định hơn)


## GHI CHÚ QUAN TRỌNG

### Lưu ý khi sử dụng:

1. **KHÔNG thay đổi dữ liệu trong thư mục `raw/`**
   - Dữ liệu gốc phải được giữ nguyên để reproducibility
   - Mọi thay đổi chỉ được lưu vào `processed/`

2. **Chạy notebooks theo thứ tự**
   - Data cleaning → KPI calculation → Visualization
   - Không nhảy bước để tránh lỗi missing data

3. **Memory management**
   - File `calendar.csv.gz` rất lớn (~3.6M rows)
   - Khuyến nghị 16GB RAM khi xử lý
   - Nếu bị OOM error: Giảm `chunksize` trong `pd.read_csv()`

4. **Version control**
   - Đã thiết lập Git branch protection cho `main`
   - KHÔNG push trực tiếp lên `main`
   - Tất cả thay đổi phải qua Pull Request
   - Xem chi tiết: `processed/CONTRIBUTING.md`

### Tài liệu tham khảo:

- **Inside Airbnb:** http://insideairbnb.com/
- **Bangkok README:** `src/Bangkok/README.md`
- **Taipei README:** `src/Taipei/README.md`
- **Comparison Analysis:** `src/CompareBangKokTaipei/README.md`

---

**© 2025 AIT2006-2-4.2 Team | Đại học Công nghệ - ĐHQGHN**
