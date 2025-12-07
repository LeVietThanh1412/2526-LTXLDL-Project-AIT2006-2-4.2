# Bangkok Airbnb Analysis Project

## Tổng quan dự án

Dự án phân tích dữ liệu Airbnb tại Bangkok với 3 mốc thời gian để theo dõi xu hướng thị trường:
- **25 December, 2024**: Mùa cao điểm cuối năm
- **19 March, 2025**: Mùa xuân
- **24 June, 2025**: Mùa hè

Mục tiêu: Phân tích xu hướng giá, loại phòng, tỷ lệ đặt phòng và các chỉ số KPI quan trọng để đánh giá thị trường Airbnb Bangkok.

## Cấu trúc thư mục

```
Bangkok/
├── README.md                           # File này
├── 25 December, 2024/                  # Snapshot 1: Mùa cao điểm cuối năm
│   ├── README.md                       # Hướng dẫn xử lý dữ liệu snapshot 1
│   └── data_processing_bangkok_listings.ipynb
├── 19 March, 2025/                     # Snapshot 2: Mùa xuân
│   ├── README.md                       # Hướng dẫn xử lý dữ liệu snapshot 2
│   └── data_processing_bangkok_listings.ipynb
├── 24 June, 2025/                      # Snapshot 3: Mùa hè
│   ├── README.md                       # Hướng dẫn xử lý dữ liệu snapshot 3
│   └── data_processing_bangkok_listings.ipynb
├── KPI/                                # Tính toán các chỉ số KPI
│   ├── README.md                       # Hướng dẫn KPI
│   └── Bangkok_Kpi.ipynb
└── Visualization/                      # Trực quan hóa dữ liệu
    ├── README.md                       # Hướng dẫn visualization
    └── Bangkok_Visualization.ipynb
```

## Quy trình xử lý dữ liệu (Pipeline)

### Bước 1: Xử lý dữ liệu thô (Data Processing)

Chạy tuần tự 3 notebook xử lý dữ liệu theo thứ tự thời gian:

1. `25 December, 2024/data_processing_bangkok_listings.ipynb`
2. `19 March, 2025/data_processing_bangkok_listings.ipynb`
3. `24 June, 2025/data_processing_bangkok_listings.ipynb`

**Chức năng của mỗi notebook:**
- Đọc 7 loại file dữ liệu thô từ thư mục `raw/Bangkok/{date}/`
- Làm sạch dữ liệu (xóa HTML, chuẩn hóa khoảng trắng, xử lý dấu ngoặc kép)
- Kiểm tra tính hợp lệ của neighbourhood (50 quận Bangkok)
- Gán QA flag (PASS/WARNING/FAIL) cho mỗi bản ghi
- Xuất dữ liệu đã xử lý vào `processed/clean-data/BangkokProcessed/{date}/`

**Output:** Dữ liệu sạch với QA flags và báo cáo `qa_summary.csv`

### Bước 2: Tính toán KPI

Chạy notebook: `KPI/Bangkok_Kpi.ipynb`

**Chức năng:**
- Load dữ liệu đã xử lý từ cả 3 snapshot
- Lọc dữ liệu hợp lệ (QA flag = PASS hoặc WARNING)
- Tính toán 7 chỉ số KPI quan trọng
- Xuất kết quả vào `processed/kpi/BangKok/`

**Output:** 7 file CSV chứa các chỉ số KPI

### Bước 3: Trực quan hóa (Visualization)

Chạy notebook: `Visualization/Bangkok_Visualization.ipynb`

**Chức năng:**
- Đọc dữ liệu KPI từ bước 2
- Tạo 11 biểu đồ phân tích xu hướng
- Xuất tất cả biểu đồ dạng PDF (300 DPI)

**Output:** 11 file PDF trong `figures/BangKok/`

## Các loại file dữ liệu

Mỗi snapshot bao gồm 7 loại file:

### 1. listings.csv (16 columns)
File tóm tắt thông tin các listing.

**Columns chính:**
- `id`, `name`, `host_id`, `host_name`
- `neighbourhood`, `latitude`, `longitude`
- `room_type`, `price`
- `minimum_nights`, `number_of_reviews`
- `last_review`, `reviews_per_month`
- `calculated_host_listings_count`, `availability_365`

### 2. listings.csv.gz (79 columns)
File chi tiết với đầy đủ thông tin về listing.

**Thông tin bổ sung:**
- Mô tả chi tiết (`description`, `neighborhood_overview`)
- Thông tin host (`host_since`, `host_location`, `host_about`)
- Amenities và tiện nghi
- Review scores chi tiết
- Chính sách hủy và yêu cầu đặt phòng

### 3. calendar.csv.gz
Lịch trống và giá theo ngày cho mỗi listing.

**Columns:**
- `listing_id`: ID của listing
- `date`: Ngày cụ thể
- `available`: Trạng thái (t = available, f = booked)
- `price`: Giá trong ngày đó
- `adjusted_price`: Giá đã điều chỉnh
- `minimum_nights`, `maximum_nights`: Yêu cầu số đêm

### 4. reviews.csv
Danh sách các review.

**Columns:**
- `listing_id`: ID của listing
- `id`: ID của review
- `date`: Ngày review
- `reviewer_id`, `reviewer_name`: Thông tin người review
- `comments`: Nội dung review

### 5. reviews.csv.gz
File chi tiết reviews (giống reviews.csv nhưng có nén).

### 6. neighbourhoods.csv
Danh sách 50 quận/khu vực ở Bangkok.

**Columns:**
- `neighbourhood_group`: Nhóm khu vực (null cho Bangkok)
- `neighbourhood`: Tên quận/khu vực

### 7. neighbourhoods.geojson
Dữ liệu địa lý (GeoJSON) của các khu vực Bangkok.

**Chứa:**
- Tọa độ ranh giới các quận
- Geometry data cho bản đồ
- Thuộc tính neighbourhood

## Hệ thống QA Flags

### PASS
Dữ liệu hợp lệ và hoàn chỉnh.

### WARNING
Dữ liệu thiếu một số trường không quan trọng (ví dụ: last_review, reviews_per_month cho listing mới).

### FAIL
Dữ liệu có vấn đề nghiêm trọng:
- `room_type` không hợp lệ (phải là: Entire home/apt, Private room, Shared room, Hotel room)
- `neighbourhood` không nằm trong danh sách 50 quận Bangkok
- Giá trị NULL ở các trường quan trọng

**Lưu ý:** Chỉ dữ liệu PASS và WARNING được sử dụng để tính KPI.

## Các chỉ số KPI (Key Performance Indicators)

### 1. bangkok_median_price.csv
Giá trung vị (median) theo từng snapshot.

**Columns:**
- `snapshot_date`: Ngày snapshot
- `median_price`: Giá trung vị (THB)

### 2. bangkok_price_by_room_type.csv
Giá trung vị theo loại phòng.

**Columns:**
- `snapshot_date`: Ngày snapshot
- `room_type`: Loại phòng (4 loại)
- `median_price`: Giá trung vị (THB)

### 3. bangkok_active_listings.csv
Tỷ lệ phần trăm listing đang hoạt động.

**Columns:**
- `snapshot_date`: Ngày snapshot
- `pct_active_listings`: % listing có availability > 0

### 4. bangkok_room_type_distribution.csv
Phân bố loại phòng theo phần trăm.

**Columns:**
- `snapshot_date`: Ngày snapshot
- `room_type`: Loại phòng
- `percentage`: % mỗi loại phòng

### 5. bangkok_occupancy_rate.csv
Tỷ lệ đặt phòng trung vị.

**Columns:**
- `snapshot_date`: Ngày snapshot
- `median_occupancy_rate`: % occupancy rate trung vị

### 6. bangkok_top5_neighbourhoods.csv
Top 5 quận có giá cao nhất.

**Columns:**
- `snapshot_date`: Ngày snapshot
- `neighbourhood`: Tên quận
- `median_price`: Giá trung vị (THB)

### 7. bangkok_reviews_per_month.csv
Trung vị số review mỗi tháng.

**Columns:**
- `snapshot_date`: Ngày snapshot
- `median_reviews_per_month`: Trung vị reviews/month

## Dependencies (Thư viện cần thiết)

```
pandas >= 2.0.0
numpy >= 1.24.0
matplotlib >= 3.7.0
seaborn >= 0.12.0
jupyter >= 1.0.0
```

**Cài đặt:**
```bash
pip install -r requirements.txt
```

## Hướng dẫn chạy project

### 1. Chuẩn bị môi trường

```bash
# Tạo môi trường ảo (khuyến nghị)
conda create -n airbnb-analysis python=3.12
conda activate airbnb-analysis

# Cài đặt dependencies
pip install -r requirements.txt
```

### 2. Chạy theo thứ tự

**Bước 1:** Xử lý dữ liệu thô (chạy tuần tự 3 notebook)
```
25 December, 2024/data_processing_bangkok_listings.ipynb
19 March, 2025/data_processing_bangkok_listings.ipynb
24 June, 2025/data_processing_bangkok_listings.ipynb
```

**Bước 2:** Tính KPI
```
KPI/Bangkok_Kpi.ipynb
```

**Bước 3:** Tạo visualization
```
Visualization/Bangkok_Visualization.ipynb
```

### 3. Kiểm tra kết quả

**Dữ liệu đã xử lý:**
```
processed/clean-data/BangkokProcessed/
├── 25 December, 2024/
├── 19 March, 2025/
└── 24 June, 2025/
```

**KPI files:**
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

**Biểu đồ:**
```
figures/BangKok/
├── median_price_trend.pdf
├── price_by_room_type.pdf
├── active_listings_trend.pdf
├── room_type_distribution.pdf
├── occupancy_rate_trend.pdf
├── top5_neighbourhoods_dec.pdf
├── top5_neighbourhoods_mar.pdf
├── top5_neighbourhoods_jun.pdf
├── reviews_per_month_trend.pdf
├── price_occupancy_dual_axis.pdf
└── room_distribution_heatmap.pdf
```

## Lưu ý quan trọng

### Data Quality
- Luôn kiểm tra file `reports/qa_summary.csv` sau khi xử lý dữ liệu
- Snapshot 19 March, 2025 có 113 listings với room_type không hợp lệ (đã được lọc trong KPI)
- Chỉ dữ liệu có QA flag = PASS hoặc WARNING được sử dụng để tính KPI

### Neighbourhood Validation
Tất cả neighbourhood phải nằm trong danh sách 50 quận Bangkok:
- Listings với neighbourhood không hợp lệ được gán QA flag = FAIL
- Tham khảo file `neighbourhoods.csv` trong mỗi snapshot để biết danh sách đầy đủ

### Room Types
Chỉ chấp nhận 4 loại phòng:
1. Entire home/apt
2. Private room
3. Shared room
4. Hotel room

### Precision
Tất cả số liệu trong KPI được làm tròn đến 2 chữ số thập phân.

## Kết quả chính (Key Findings)

### Xu hướng giá
- Giá trung vị tăng từ Dec 2024 đến Jun 2025
- Entire home/apt có giá cao nhất (~1500-2000 THB)
- Shared room có giá thấp nhất (~300-500 THB)

### Phân bố loại phòng
- Entire home/apt chiếm ~60-70%
- Private room chiếm ~25-35%
- Shared room và Hotel room chiếm <5%

### Tỷ lệ đặt phòng
- Occupancy rate dao động 50-70%
- Tăng cao nhất vào mùa cao điểm (Jun 2025)

### Top Neighbourhoods
- Watthana và Khlong Toei thường có giá cao nhất
- Các quận trung tâm có giá cao hơn ngoại ô

## Tài liệu tham khảo

- **Data Processing:** Xem README.md trong mỗi thư mục snapshot
- **KPI Calculation:** Xem KPI/README.md
- **Visualization:** Xem Visualization/README.md

## Liên hệ và đóng góp

Nếu có câu hỏi hoặc phát hiện lỗi, vui lòng tạo issue hoặc liên hệ với team.
