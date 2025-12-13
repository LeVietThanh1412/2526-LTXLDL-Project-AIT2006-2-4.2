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
├── figures
│   ├── BangKok
│   │   ├── 10_top5_heatmap.pdf
│   │   ├── 11_price_vs_occupancy.pdf
│   │   ├── 12_kpi_dashboard.pdf
│   │   ├── 1_median_price_trend.pdf
│   │   ├── 2_price_by_room_type.pdf
│   │   ├── 3_active_listings_trend.pdf
│   │   ├── 4_room_type_distribution.pdf
│   │   ├── 5_multi_host_rate.pdf
│   │   ├── 6_occupancy_rate_trend.pdf
│   │   ├── 7_occupancy_rate_trend_by_month.pdf
│   │   ├── 8_reviews_per_month.pdf
│   │   ├── 9_top5_comparison.pdf
│   │   ├── bangkok_heatmap_by_price.html
│   │   └── heatmap_bangkok.pdf
│   ├── Compare
│   │   ├── Bangkok_Singapore
│   │   │   ├── 1_price_comparison.pdf
│   │   │   ├── 2_occupancy_comparison.pdf
│   │   │   ├── 3_active_listings_comparison.pdf
│   │   │   ├── 4_kpi_dashboard.pdf
│   │   │   └── 5_grouped_bar_comparison.pdf
│   │   └── Bangkok_Taipei
│   │       ├── 1_price_comparison.pdf
│   │       ├── 2_occupancy_comparison.pdf
│   │       ├── 3_active_listings_comparison.pdf
│   │       └── 4_kpi_dashboard.pdf
│   ├── README.md
│   ├── Singapore
│   │   ├── 10_top5_heatmap.pdf
│   │   ├── 11_price_vs_occupancy.pdf
│   │   ├── 12_kpi_dashboard.pdf
│   │   ├── 1_median_price_trend.pdf
│   │   ├── 2_price_by_room_type.pdf
│   │   ├── 3_active_listings_trend.pdf
│   │   ├── 4_room_type_distribution.pdf
│   │   ├── 5_multi_host_rate.pdf
│   │   ├── 6_occupancy_rate_trend.pdf
│   │   ├── 7_occupancy_rate_trend_by_month.pdf
│   │   ├── 8_reviews_per_month.pdf
│   │   ├── 9_top5_comparison.pdf
│   │   ├── heatmap_singapore.pdf
│   │   └── singapore_heatmap_by_price.html
│   └── Taipei
│       ├── 10_top5_heatmap.pdf
│       ├── 11_price_vs_occupancy.pdf
│       ├── 12_kpi_dashboard.pdf
│       ├── 1_median_price_trend.pdf
│       ├── 2_price_by_room_type.pdf
│       ├── 3_active_listings_trend.pdf
│       ├── 4_room_type_distribution.pdf
│       ├── 5_multi_host_rate.pdf
│       ├── 6_occupancy_rate_trend.pdf
│       ├── 7_occupancy_rate_trend_by_month.pdf
│       ├── 8_reviews_per_month.pdf
│       ├── 9_top5_comparison.pdf
│       ├── heatmap_taipei.pdf
│       └── taipei_heatmap_by_price.html
├── processed
│   ├── clean-data
│   │   ├── BangkokProcessed
│   │   │   ├── 19 March, 2025
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── neighbourhoods_attributes.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   ├── neighbourhoods.geojson
│   │   │   │   ├── reviews.csv
│   │   │   │   └── reviews_gz.csv
│   │   │   ├── 24 June, 2025
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── neighbourhoods_attributes.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   ├── neighbourhoods.geojson
│   │   │   │   ├── reviews.csv
│   │   │   │   └── reviews_gz.csv
│   │   │   └── 25 December, 2024
│   │   │       ├── calendar.csv
│   │   │       ├── listings.csv
│   │   │       ├── listings_gz.csv
│   │   │       ├── neighbourhoods_attributes.csv
│   │   │       ├── neighbourhoods.csv
│   │   │       ├── neighbourhoods.geojson
│   │   │       ├── reviews.csv
│   │   │       └── reviews_gz.csv
│   │   ├── SingaporeProcessed
│   │   │   ├── 21 March, 2025
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   ├── neighbourhoods.geojson
│   │   │   │   ├── neighbourhoods_json.csv
│   │   │   │   ├── reviews.csv
│   │   │   │   └── reviews_gz.csv
│   │   │   ├── 25 June, 2025
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   ├── neighbourhoods.geojson
│   │   │   │   ├── neighbourhoods_json.csv
│   │   │   │   ├── reviews.csv
│   │   │   │   └── reviews_gz.csv
│   │   │   ├── 28 December, 2024
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   ├── neighbourhoods.geojson
│   │   │   │   ├── neighbourhoods_json.csv
│   │   │   │   ├── reviews.csv
│   │   │   │   └── reviews_gz.csv
│   │   │   └── 28 September, 2025
│   │   │       ├── calendar.csv
│   │   │       ├── listings.csv
│   │   │       ├── listings_gz.csv
│   │   │       ├── neighbourhoods.csv
│   │   │       ├── neighbourhoods.geojson
│   │   │       ├── neighbourhoods_json.csv
│   │   │       ├── reviews.csv
│   │   │       └── reviews_gz.csv
│   │   └── TaipeiProcessed
│   │       ├── 28 March, 2025
│   │       │   ├── calendar.csv
│   │       │   ├── listings.csv
│   │       │   ├── listings_gz.csv
│   │       │   ├── neighbourhoods_attributes.csv
│   │       │   ├── neighbourhoods.csv
│   │       │   ├── neighbourhoods.geojson
│   │       │   ├── reviews.csv
│   │       │   └── reviews_gz.csv
│   │       ├── 29 June, 2025
│   │       │   ├── calendar.csv
│   │       │   ├── listings.csv
│   │       │   ├── listings_gz.csv
│   │       │   ├── neighbourhoods_attributes.csv
│   │       │   ├── neighbourhoods.csv
│   │       │   ├── neighbourhoods.geojson
│   │       │   ├── reviews.csv
│   │       │   └── reviews_gz.csv
│   │       └── 31 December, 2024
│   │           ├── calendar.csv
│   │           ├── listings.csv
│   │           ├── listings_gz.csv
│   │           ├── neighbourhoods_attributes.csv
│   │           ├── neighbourhoods.csv
│   │           ├── neighbourhoods.geojson
│   │           ├── reviews.csv
│   │           └── reviews_gz.csv
│   ├── CONTRIBUTING.md
│   ├── kpi
│   │   ├── BangKok
│   │   │   ├── bangkok_active_listings.csv
│   │   │   ├── bangkok_kpi_summary.csv
│   │   │   ├── bangkok_median_price.csv
│   │   │   ├── bangkok_multi_host_rate.csv
│   │   │   ├── bangkok_occupancy_by_month.csv
│   │   │   ├── bangkok_occupancy_rate.csv
│   │   │   ├── bangkok_price_by_room_type.csv
│   │   │   ├── bangkok_reviews_per_month.csv
│   │   │   ├── bangkok_room_type_distribution.csv
│   │   │   ├── bangkok_top5_neighbourhoods.csv
│   │   │   └── kepler_heatmap.csv
│   │   ├── Singapore
│   │   │   ├── kepler_heatmap.csv
│   │   │   ├── singapore_active_listings.csv
│   │   │   ├── singapore_kpi_summary.csv
│   │   │   ├── singapore_median_price.csv
│   │   │   ├── singapore_multi_host_rate.csv
│   │   │   ├── singapore_occupancy_by_month.csv
│   │   │   ├── singapore_occupancy_rate.csv
│   │   │   ├── singapore_price_by_room_type.csv
│   │   │   ├── singapore_reviews_per_month.csv
│   │   │   ├── singapore_room_type_distribution.csv
│   │   │   └── singapore_top5_neighbourhoods.csv
│   │   └── Taipei
│   │       ├── kepler_heatmap.csv
│   │       ├── taipei_active_listings.csv
│   │       ├── taipei_kpi_summary.csv
│   │       ├── taipei_median_price.csv
│   │       ├── taipei_multi_host_rate.csv
│   │       ├── taipei_occupancy_by_month.csv
│   │       ├── taipei_occupancy_rate.csv
│   │       ├── taipei_price_by_room_type.csv
│   │       ├── taipei_reviews_per_month.csv
│   │       ├── taipei_room_type_distribution.csv
│   │       └── taipei_top5_neighbourhoods.csv
│   └── README.md
├── raw
│   ├── Bangkok
│   │   ├── 19 March, 2025
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   ├── 24 June, 2025
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   └── 25 December, 2024
│   │       ├── calendar.csv.gz
│   │       ├── listings.csv
│   │       ├── listings.csv.gz
│   │       ├── neighbourhoods.csv
│   │       ├── neighbourhoods.geojson
│   │       ├── reviews.csv
│   │       └── reviews.csv.gz
│   ├── README.md
│   ├── Singapore
│   │   ├── 21 March, 2025
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   ├── 25 June, 2025
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   ├── 28 December, 2024
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   └── 28 September, 2025
│   │       ├── calendar.csv.gz
│   │       ├── listings.csv
│   │       ├── listings.csv.gz
│   │       ├── neighbourhoods.csv
│   │       ├── neighbourhoods.geojson
│   │       ├── reviews.csv
│   │       └── reviews.csv.gz
│   └── Taipei
│       ├── 28 March, 2025
│       │   ├── calendar.csv.gz
│       │   ├── listings.csv
│       │   ├── listings.csv.gz
│       │   ├── neighbourhoods.csv
│       │   ├── neighbourhoods.geojson
│       │   ├── reviews.csv
│       │   └── reviews.csv.gz
│       ├── 29 June, 2025
│       │   ├── calendar.csv.gz
│       │   ├── listings.csv
│       │   ├── listings.csv.gz
│       │   ├── neighbourhoods.csv
│       │   ├── neighbourhoods.geojson
│       │   ├── reviews.csv
│       │   └── reviews.csv.gz
│       └── 31 December, 2024
│           ├── calendar.csv.gz
│           ├── listings.csv
│           ├── listings.csv.gz
│           ├── neighbourhoods.csv
│           ├── neighbourhoods.geojson
│           ├── reviews.csv
│           └── reviews.csv.gz
├── README.md
├── reports
│   ├── bangkok_singapore_comparison.csv
│   ├── bangkok_taipei_comparison.csv
│   ├── LaTeX_reqort
│   │   ├── Reports.aux
│   │   ├── Reports.fdb_latexmk
│   │   ├── Reports.fls
│   │   ├── Reports.log
│   │   ├── Reports.out
│   │   ├── Reports.pdf
│   │   ├── Reports.synctex.gz
│   │   ├── Reports.tex
│   │   └── Reports.toc
│   ├── qa_summary.csv
│   ├── sg_qa_summary.csv
│   └── tp_qa_summary.csv
├── requirements.txt
└── src
    ├── Bangkok
    │   ├── 19 March, 2025
    │   │   ├── data_processing_bangkok_calendar.ipynb
    │   │   ├── data_processing_bangkok_listings_gz.ipynb
    │   │   ├── data_processing_bangkok_listings.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods_geojson.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods.ipynb
    │   │   ├── data_processing_bangkok_reviews_gz.ipynb
    │   │   ├── data_processing_bangkok_reviews.ipynb
    │   │   ├── explore_raw_databangkok_19 March 2025.ipynb
    │   │   └── README.md
    │   ├── 24 June, 2025
    │   │   ├── data_processing_bangkok_calendar.ipynb
    │   │   ├── data_processing_bangkok_listings_gz.ipynb
    │   │   ├── data_processing_bangkok_listings.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods_geojson.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods.ipynb
    │   │   ├── data_processing_bangkok_reviews_gz.ipynb
    │   │   ├── data_processing_bangkok_reviews.ipynb
    │   │   ├── explore_raw_databangkok_24 June 2025.ipynb
    │   │   └── README.md
    │   ├── 25 December, 2024
    │   │   ├── data_processing_bangkok_calendar.ipynb
    │   │   ├── data_processing_bangkok_listings_gz.ipynb
    │   │   ├── data_processing_bangkok_listings.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods_geojson.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods.ipynb
    │   │   ├── data_processing_bangkok_reviews_gz.ipynb
    │   │   ├── data_processing_bangkok_reviews.ipynb
    │   │   ├── explore_raw_databangkok_25 December 2025.ipynb
    │   │   └── README.md
    │   ├── KPI
    │   │   └── bk_kpi_calculation.ipynb
    │   ├── run_19_03_2025.py
    │   ├── run_24_06_2025.py
    │   ├── run_25_12_2024.py
    │   ├── run_kpi.py
    │   ├── run_visualization.py
    │   └── Visualization
    │       ├── heatmap.ipynb
    │       └── visualization.ipynb
    ├── CompareBangkokSingapore
    │   ├── Bangkok_Singapore.ipynb
    │   └── README.md
    ├── CompareBangKokTaipei
    │   ├── Bangkok_Taipei.ipynb
    │   └── README.md
    ├── Kepler.py
    ├── README.md
    ├── Singapore
    │   ├── 21 March, 2025
    │   │   ├── data_processing_singapore_calendar.ipynb
    │   │   ├── data_processing_singapore_listings_gz.ipynb
    │   │   ├── data_processing_singapore_listings.ipynb
    │   │   ├── data_processing_singapore_neighbourhoods.ipynb
    │   │   ├── data_processing_singapore_neighbourhoods_json.ipynb
    │   │   ├── data_processing_singapore_reviews_gz.ipynb
    │   │   └── data_processing_singapore_reviews.ipynb
    │   ├── 25 June, 2025
    │   │   ├── data_processing_singapore_calendar.ipynb
    │   │   ├── data_processing_singapore_listings_gz.ipynb
    │   │   ├── data_processing_singapore_listings.ipynb
    │   │   ├── data_processing_singapore_neighbourhoods.ipynb
    │   │   ├── data_processing_singapore_neighbourhoods_json.ipynb
    │   │   ├── data_processing_singapore_reviews_gz.ipynb
    │   │   └── data_processing_singapore_reviews.ipynb
    │   ├── 28 December, 2024
    │   │   ├── data_processing_singapore_calendar.ipynb
    │   │   ├── data_processing_singapore_listings_gz.ipynb
    │   │   ├── data_processing_singapore_listings.ipynb
    │   │   ├── data_processing_singapore_neighbourhoods.ipynb
    │   │   ├── data_processing_singapore_neighbourhoods_json.ipynb
    │   │   ├── data_processing_singapore_reviews_gz.ipynb
    │   │   └── data_processing_singapore_reviews.ipynb
    │   ├── 28 September, 2025
    │   │   ├── data_processing_singapore_calendar.ipynb
    │   │   ├── data_processing_singapore_listings_gz.ipynb
    │   │   ├── data_processing_singapore_listings.ipynb
    │   │   ├── data_processing_singapore_neighbourhoods.ipynb
    │   │   ├── data_processing_singapore_neighbourhoods_json.ipynb
    │   │   ├── data_processing_singapore_reviews_gz.ipynb
    │   │   └── data_processing_singapore_reviews.ipynb
    │   ├── KPI
    │   │   └── sg_kpi_calculation.ipynb
    │   ├── run_21_03_2025.py
    │   ├── run_25_06_2025.py
    │   ├── run_28_09_2025.py
    │   ├── run_28_12_2024.py
    │   ├── run_kpi.py
    │   ├── run_visualization.py
    │   └── Visualization
    │       ├── heatmap.ipynb
    │       └── visualization.ipynb
    └── Taipei
        ├── 28 March, 2025
        │   ├── data_processing_taipei_calendar.ipynb
        │   ├── data_processing_taipei_listings_gz.ipynb
        │   ├── data_processing_taipei_listings.ipynb
        │   ├── data_processing_taipei_neighbourhoods_geojson.ipynb
        │   ├── data_processing_taipei_neighbourhoods.ipynb
        │   ├── data_processing_taipei_reviews_gz.ipynb
        │   ├── data_processing_taipei_reviews.ipynb
        │   └── explore_raw_datataipei_28 March 2025.ipynb
        ├── 29 June, 2025
        │   ├── data_processing_taipei_calendar.ipynb
        │   ├── data_processing_taipei_listings_gz.ipynb
        │   ├── data_processing_taipei_listings.ipynb
        │   ├── data_processing_taipei_neighbourhoods_geojson.ipynb
        │   ├── data_processing_taipei_neighbourhoods.ipynb
        │   ├── data_processing_taipei_reviews_gz.ipynb
        │   ├── data_processing_taipei_reviews.ipynb
        │   └── explore_raw_datataipei_29 June 2025.ipynb
        ├── 31 December, 2024
        │   ├── data_processing_taipei_calendar.ipynb
        │   ├── data_processing_taipei_listings_gz.ipynb
        │   ├── data_processing_taipei_listings.ipynb
        │   ├── data_processing_taipei_neighbourhoods_geojson.ipynb
        │   ├── data_processing_taipei_neighbourhoods.ipynb
        │   ├── data_processing_taipei_reviews_gz.ipynb
        │   ├── data_processing_taipei_reviews.ipynb
        │   └── explore_raw_datataipei_31 December 2024.ipynb
        ├── KPI
        │   └── tp_kpi_calculation.ipynb
        ├── run_28_03_2025.py
        ├── run_29_06_2025.py
        ├── run_31_12_2024.py
        ├── run_kpi.py
        ├── run_visualization.py
        └── Visualization
            ├── heatmap.ipynb
            └── visualization.ipynb

65 directories, 364 files
---
```

## 📋 HƯỚNG DẪN CÀI ĐẶT

### Bước 1: Clone Repository

```bash
git clone https://github.com/LeVietThanh1412/2526-LTXLDL-Project-AIT2006-2-4.2.git
cd 2526-LTXLDL-Project-AIT2006-2-4.2
```

### Bước 2: Tạo môi trường ảo Python

**Khuyến nghị:** Python 3.9 hoặc 3.10

```bash
# Tạo virtual environment
python3 -m venv venv

# Kích hoạt virtual environment
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### Bước 3: Cài đặt thư viện

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Danh sách thư viện chính:**
- `pandas` - Xử lý và phân tích dữ liệu
- `numpy` - Tính toán số học
- `geopandas` - Xử lý dữ liệu địa lý (GeoJSON)
- `matplotlib` - Vẽ biểu đồ
- `seaborn` - Visualization nâng cao
- `scikit-learn` - Machine learning (tùy chọn)
- `keplergl`

### Bước 4: Cài đặt Jupyter Notebook (nếu chưa có)

```bash
pip install jupyter notebook
```

---

## 🚀 HƯỚNG DẪN CHẠY CODE (REPRODUCIBILITY)

Dự án được thiết kế để **TÁI LẬP HOÀN TOÀN** theo đúng yêu cầu đề bài. Có 2 cách chạy:

---

### 🔷 CÁCH 1: CHẠY TỰ ĐỘNG BẰNG PYTHON SCRIPTS (KHUYẾN NGHỊ)

Chạy toàn bộ pipeline cho Bangkok tự động bằng Python scripts:

#### 1.1. Xử lý dữ liệu cho từng snapshot

```bash
# Di chuyển vào thư mục Bangkok
cd src/Bangkok

# Xử lý snapshot 25 December, 2024
python run_25_12_2024.py

# Xử lý snapshot 19 March, 2025
python run_19_03_2025.py

# Xử lý snapshot 24 June, 2025
python run_24_06_2025.py
```

**Output:**
- `processed/clean-data/BangkokProcessed/<snapshot_date>/` - Dữ liệu đã làm sạch
- `reports/qa_summary.csv` - Báo cáo QA chi tiết

#### 1.2. Tính toán KPI

```bash
# Vẫn trong thư mục src/Bangkok
python run_kpi.py
```

**Output:**
- `processed/kpi/BangKok/bangkok_kpi_summary.csv` - Tổng hợp tất cả KPI
- `processed/kpi/BangKok/bangkok_median_price.csv`
- `processed/kpi/BangKok/bangkok_occupancy_rate.csv`
- ... và 5 file KPI khác

#### 1.3. Tạo visualizations

```bash
python run_visualization.py
```

### 1.4. Heatmap
```bash
cd src
python Kepler.py
```

**Output:**
- `figures/BangKok/1_median_price_trend.pdf`
- `figures/BangKok/2_occupancy_rate_trend.pdf`
- ... tổng cộng 11 PDF charts (300 DPI)

---

### 🔷 CÁCH 2: CHẠY THỦ CÔNG TỪNG BƯỚC BẰNG JUPYTER NOTEBOOK

Nếu muốn hiểu chi tiết từng bước hoặc debug:

#### 2.1. Khởi động Jupyter Notebook

```bash
cd src/Bangkok
jupyter notebook
```

#### 2.2. Chạy notebooks theo thứ tự (QUAN TRỌNG!)

**Cho mỗi snapshot (ví dụ: 19 March, 2025):**

1. **Khám phá dữ liệu thô (optional):**
   ```
   19 March, 2025/explore_raw_databangkok_19 March 2025.ipynb
   ```

2. **Làm sạch dữ liệu (chạy theo thứ tự):**
   ```
   19 March, 2025/data_processing_bangkok_neighbourhoods.ipynb
   19 March, 2025/data_processing_bangkok_neighbourhoods_geojson.ipynb
   19 March, 2025/data_processing_bangkok_listings.ipynb
   19 March, 2025/data_processing_bangkok_listings_gz.ipynb
   19 March, 2025/data_processing_bangkok_reviews.ipynb
   19 March, 2025/data_processing_bangkok_reviews_gz.ipynb
   19 March, 2025/data_processing_bangkok_calendar.ipynb
   ```

3. **Lặp lại bước 2 cho các snapshot còn lại:**
   - `24 June, 2025/`
   - `25 December, 2024/`

4. **Tính toán KPI:**
   ```
   KPI/Bangkok_Kpi.ipynb
   ```

5. **Tạo visualizations:**
   ```
   Visualization/Bangkok_Visualization.ipynb
   ```

6. **So sánh giữa các thành phố:**
   ```
   ../CompareBangKokTaipei/Bangkok_Taipei.ipynb
   ../CompareBangkokSingapore/Bangkok_Singapore.ipynb
   ```

---

## 🔄 CHẠY LẠI CHO SINGAPORE & TAIPEI

Tương tự Bangkok, nhưng sử dụng các scripts tương ứng:

### Singapore:
```bash
cd src/Singapore

# Xử lý 4 snapshots
python run_28_12_2024.py
python run_21_03_2025.py
python run_25_06_2025.py
python run_28_09_2025.py

# KPI & Visualization
python run_kpi.py
python run_visualization.py
```

### Taipei:
```bash
cd src/Taipei

# Xử lý 3 snapshots
python run_31_12_2024.py
python run_28_03_2025.py
python run_29_06_2025.py

# KPI & Visualization
python run_kpi.py
python run_visualization.py
```

---

## ⚙️ QUY TRÌNH XỬ LÝ DỮ LIỆU CHI TIẾT

### Bước 1: Thu thập dữ liệu thô (Raw Data)

**Nguồn:** https://insideairbnb.com/get-the-data/

Dữ liệu đã được download và lưu vào `raw/<city>/<snapshot_date>/`

**Files cho mỗi snapshot:**
- `listings.csv` (16 columns) - Thông tin tóm tắt
- `listings.csv.gz` (79 columns) - Thông tin chi tiết
- `calendar.csv.gz` - Lịch trống & giá theo ngày (365 days × ~10k listings)
- `reviews.csv` / `reviews.csv.gz` - Đánh giá từ khách
- `neighbourhoods.csv` - Danh sách 50 quận Bangkok
- `neighbourhoods.geojson` - Ranh giới địa lý

⚠️ **QUAN TRỌNG:** KHÔNG thay đổi dữ liệu trong `raw/`

---

### Bước 2: Làm sạch & chuẩn hóa (Data Cleaning & QA)

**Mục tiêu:** Phát hiện và gắn cờ dữ liệu bất thường, không xóa dữ liệu.

**QA Rules được áp dụng:**

#### 2.1. Price Validation
- `price_null`: Giá bị thiếu → Fill bằng median của room_type
- `price_zero_or_negative`: Giá ≤ 0 → FLAG
- `price_too_high`: Giá > 50,000 THB (outlier) → WARNING
- `price_outlier`: Dựa trên IQR method → WARNING

#### 2.2. Coordinates Validation
- `latitude_null` / `longitude_null`: Toạ độ thiếu → FAIL
- Validate bounds hợp lý cho Bangkok (13.5-14.0°N, 100.3-100.9°E)

#### 2.3. Neighbourhood Validation
- `invalid_neighbourhood`: Không thuộc 50 quận hợp lệ → FAIL
- Cross-validate với `neighbourhoods.csv` reference

#### 2.4. Geometry Validation (GeoJSON)
- `geometry_null`: Geometry thiếu → FAIL
- `geometry_invalid`: Polygon không hợp lệ → FAIL
- Chuẩn hóa CRS về WGS84 (EPSG:4326)

#### 2.5. Calendar Logic Validation
- `logical_error`: available='t' nhưng price=null → FAIL

**QA Flagging System:**
- `PASS` - Dữ liệu hợp lệ, dùng cho phân tích
- `WARNING` - Có vấn đề nhỏ, cần xem xét nhưng vẫn dùng được
- `FAIL` - Dữ liệu nghiêm trọng, loại khỏi phân tích chính

**Output:**
- `processed/clean-data/<city>/<snapshot>/` - Dữ liệu đã xử lý có cột `qa_flag` và `qa_reason`
- `reports/qa_summary.csv` - Báo cáo QA chi tiết (count, percentage)

---

### Bước 3: Tính toán KPI (Key Performance Indicators)

**7 KPIs chính được tính toán:**

| KPI | Công thức | Đơn vị | Mục đích |
|-----|-----------|--------|----------|
| **Median Price** | `median(price)` | THB/SGD/TWD | Giá đại diện thị trường |
| **Occupancy Rate** | `(365 - median(availability_365)) / 365 × 100` | % | Tỷ lệ phòng đã đặt |
| **% Active Listings** | `count(availability_365 > 0) / total × 100` | % | Tỷ lệ phòng hoạt động |
| **Reviews per Month** | `median(reviews_per_month)` | reviews/month | Mức độ tương tác khách |
| **Price by Room Type** | `median(price)` group by `room_type` | THB | Giá theo loại phòng |
| **Room Type Distribution** | `count(room_type) / total × 100` | % | Phân bố loại phòng |
| **Top 5 Neighbourhoods** | `median(price)` sorted desc, limit 5 | THB | Khu vực đắt nhất |

**KPI được tính cho:**
- ✅ Từng snapshot (time-series analysis)
- ✅ Từng neighbourhood (geographical analysis)
- ✅ Từng room_type (Entire home, Private room, Shared room, Hotel room)

**Output:** `processed/kpi/<City>/`

---

### Bước 4: Trực quan hóa (Visualizations)

**Yêu cầu:** Tối thiểu 5 hình, thực tế có 11 hình cho Bangkok

**Bangkok Visualizations (11 charts):**

1. `1_median_price_trend.pdf` - Line chart giá theo thời gian
2. `2_occupancy_rate_trend.pdf` - Line chart tỷ lệ đặt phòng
3. `3_active_listings_trend.pdf` - Line chart phòng hoạt động
4. `4_price_by_room_type.pdf` - Grouped bar chart giá theo loại
5. `5_room_type_distribution.pdf` - Stacked bar chart phân bố
6. `6_top2_neighbourhoods.pdf` - Bar chart top 2 khu vực
7. `7_top5_comparison.pdf` - Grouped bar so sánh top 5
8. `8_top5_heatmap.pdf` - Heatmap neighbourhoods × time
9. `9_price_vs_occupancy.pdf` - Scatter plot tương quan
10. `10_kpi_dashboard.pdf` - Dashboard 2×2 tổng hợp
11. `11_reviews_per_month.pdf` - Line chart reviews

**Comparison Visualizations (10 charts):**
- `Bangkok_Taipei/` - 4 charts so sánh
- `Bangkok_Singapore/` - 5 charts so sánh

**Đặc điểm kỹ thuật:**
- Format: PDF, 300 DPI (publication quality)
- Style: Seaborn whitegrid
- Font size: 11-16pt
- Color palette: Consistent (Set2)
- Labeling: Đầy đủ title, axis labels, units, legends

**Output:** `figures/<City>/` và `figures/Compare/`

---

### Bước 5: So sánh giữa các thành phố

**2 phân tích so sánh chính:**

#### 5.1. Bangkok vs Taipei
- Notebook: `src/CompareBangKokTaipei/Bangkok_Taipei.ipynb`
- Output: 4 charts + `bangkok_taipei_comparison.csv`
- README: 3,500+ words phân tích chi tiết

**5 phát hiện chính:**
1. Bangkok giá giảm mạnh hơn (-23.9% vs -19.3%)
2. Taipei occupancy gấp đôi Bangkok (56% vs 24%)
3. Taipei biến động gấp 11× Bangkok
4. Taipei reviews gấp 4× Bangkok
5. Seasonality patterns khác biệt rõ rệt

#### 5.2. Bangkok vs Singapore
- Notebook: `src/CompareBangkokSingapore/Bangkok_Singapore.ipynb`
- Output: 5 charts + `bangkok_singapore_comparison.csv`

---

## 📊 KẾT QUẢ PHÂN TÍCH

### Bangkok - Summary (3 snapshots)

| Metric | Dec 2024 | Mar 2025 | Jun 2025 | Trend |
|--------|----------|----------|----------|-------|
| **Median Price** | 1,750 THB | 1,425 THB | 1,332 THB | ↓ -23.9% |
| **Occupancy Rate** | 27.67% | 26.03% | 18.08% | ↓ -34.7% |
| **% Active** | 87.89% | 88.55% | 89.46% | ↑ +1.8% |
| **Reviews/Month** | 0.19 | 0.19 | 0.18 | → Stable |

**Insight chính:**
- Mùa hè (Jun) là off-season → giá và occupancy giảm mạnh
- Peak season: Dec-Feb (cool & dry season)
- Entire home/apt chiếm 65% listings

---

## 🐛 TROUBLESHOOTING

### Lỗi thường gặp:

#### 1. Memory Error khi xử lý calendar.csv.gz
```python
# Giải pháp: Giảm chunksize
df = pd.read_csv('calendar.csv.gz', chunksize=100000)
```

#### 2. Jupyter kernel die
```bash
# Tăng memory limit
export JUPYTER_MEMORY_LIMIT=16GB
```

#### 3. ModuleNotFoundError
```bash
# Đảm bảo đã activate venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 4. GeoJSON CRS warning
```python
# Đã được xử lý tự động trong notebooks
gdf = gdf.to_crs("EPSG:4326")
```

---

## 📝 GHI CHÚ QUAN TRỌNG

### 1. **Không thay đổi dữ liệu trong `raw/`**
   - Dữ liệu gốc phải giữ nguyên để reproducibility
   - Mọi thay đổi chỉ lưu vào `processed/`

### 2. **Chạy notebooks theo thứ tự**
   - Neighbourhoods → Listings → Reviews → Calendar
   - Không nhảy bước để tránh missing dependencies

### 3. **Memory management**
   - Calendar file rất lớn (~10M rows)
   - Khuyến nghị 16GB RAM
   - Sử dụng `chunksize` nếu bị OOM

### 4. **QA Flags**
   - Dữ liệu PASS dùng cho phân tích chính
   - WARNING vẫn giữ nhưng cần lưu ý
   - FAIL loại khỏi KPI calculation

### 5. **Snapshot Dates**
   - Bangkok: Dec 2024, Mar 2025, Jun 2025
   - Singapore: Dec 2024, Mar 2025, Jun 2025, Sep 2025
   - Taipei: Dec 2024, Mar 2025, Jun 2025

---

## 📚 TÀI LIỆU THAM KHẢO

- **Inside Airbnb:** http://insideairbnb.com/
- **Data Dictionary:** http://insideairbnb.com/data-dictionary/
- **Bangkok Visualization README:** `src/Bangkok/Visualization/README.md`
- **Comparison Analysis:** `src/CompareBangKokTaipei/README.md`
- **Contributing Guide:** `processed/CONTRIBUTING.md`

---

## 👥 THÀNH VIÊN NHÓM

**Nhóm:** AIT2006-2-4.2 (Bangkok Team)  
**Môn học:** Lập Trình Xử Lý Dữ Liệu (AIT2006)  
**Học kỳ:** 1, năm học 2025-2026  
**Trường:** Đại học Công nghệ - ĐHQGHN

---

## 📌 COMMIT HASH & GIT TAG

**Branch:** `BangKok`  
**Repository:** https://github.com/LeVietThanh1412/2526-LTXLDL-Project-AIT2006-2-4.2

**Để tạo Git tag cho submission:**
```bash
git tag -a v1.0-final-submission -m "Final submission for Bangkok Airbnb Analysis"
git push origin v1.0-final-submission
```

**Lấy commit hash hiện tại:**
```bash
git rev-parse HEAD
```

---

**© 2025 AIT2006-2-4.2 Team | Đại học Công nghệ - ĐHQGHN**

---



