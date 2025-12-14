# Inside Airbnb - Phân tích dữ liệu đặt phòng khách sạn theo thời gian/thành phố

**Môn học**: Lập trình xử lý dữ liệu  
**Học kỳ**: 1, 2025–2026  
**Trường**: Đại học Công nghệ, ĐHQG Hà Nội

## Thông tin nhóm

**Tên nhóm**: Nhóm 4.2 - Phân tích Bangkok  
**Thành viên**:
- Nguyễn Minh Đức
- Nguyễn Bảo Duy
- Lê Việt Thành

**Tên dự án**: 2526-LTXLDL-Project-AIT2006-2-4.2  
**Thành phố chính**: Bangkok, Central Thailand, Thailand  
**Thành phố so sánh**: Singapore, Taipei

---

## Nguồn dữ liệu

Dữ liệu được thu thập từ **Inside Airbnb**: https://insideairbnb.com/get-the-data/

### Phạm vi dữ liệu

**Bangkok** (Thành phố chính):
- 24 June, 2025: https://insideairbnb.com/bangkok
- 19 March, 2025: https://insideairbnb.com/bangkok
- 25 December, 2024: https://insideairbnb.com/bangkok

**Singapore** (Thành phố so sánh):
- 28 September, 2025: https://insideairbnb.com/singapore
- 25 June, 2025: https://insideairbnb.com/singapore
- 21 March, 2025: https://insideairbnb.com/singapore
- 28 December, 2024: https://insideairbnb.com/singapore

**Taipei** (Thành phố so sánh):
- 29 June, 2025: https://insideairbnb.com/taipei
- 28 March, 2025: https://insideairbnb.com/taipei
- 31 December, 2024: https://insideairbnb.com/taipei

### Hướng dẫn tải dữ liệu

#### 1. Dữ liệu thô (raw data)

**Cách tải từ Inside Airbnb:**

1. Truy cập: https://insideairbnb.com/get-the-data/
2. Chọn thành phố (Bangkok, Singapore, hoặc Taipei)
3. Tìm snapshot theo ngày tương ứng
4. Tải các file sau cho mỗi snapshot:
   - `listings.csv.gz` - Thông tin chi tiết các phòng
   - `calendar.csv.gz` - Dữ liệu lịch đặt phòng
   - `reviews.csv.gz` - Đánh giá của khách
   - `listings.csv` - Phiên bản không nén (nếu có)
   - `neighbourhoods.csv` - Danh sách khu vực
   - `neighbourhoods.geojson` - Tọa độ ranh giới khu vực

5. Tổ chức file theo cấu trúc:
```
raw/
├── Bangkok/
│   ├── 25 December, 2024/
│   │   ├── calendar.csv.gz
│   │   ├── listings.csv.gz
│   │   ├── listings.csv
│   │   ├── reviews.csv.gz
│   │   ├── neighbourhoods.csv
│   │   └── neighbourhoods.geojson
│   ├── 19 March, 2025/
│   └── 24 June, 2025/
├── Singapore/
│   ├── 28 December, 2024/
│   ├── 21 March, 2025/
│   ├── 25 June, 2025/
│   └── 28 September, 2025/
└── Taipei/
    ├── 31 December, 2024/
    ├── 28 March, 2025/
    └── 29 June, 2025/
```

#### 2. Dữ liệu đã xử lý (processed data)

**Lưu ý**: Do kích thước lớn (>2GB), dữ liệu đã xử lý không được đưa lên GitHub.

**Link tải Google Drive**: https://drive.google.com/drive/folders/10gNXlQi7qDNfUhR-gb0frXeZo56DboNC?usp=drive_link

**Nội dung bao gồm**:
- `processed/clean-data/` - Dữ liệu đã làm sạch và chuẩn hóa (10 snapshots)
- `processed/kpi/` - Các chỉ số KPI tính toán (33 file CSV)
- `figures/` - Các biểu đồ PDF và bản đồ HTML (52 files)

**Hướng dẫn cài đặt**:
1. Tải folder từ Google Drive
2. Giải nén (nếu được nén)
3. Copy các thư mục `processed/` và `figures/` vào thư mục gốc của dự án
4. Đảm bảo cấu trúc thư mục đúng như mô tả ở phần "Cấu trúc thư mục"

---

## Cấu trúc thư mục

```
.
├── raw/                      # Dữ liệu gốc từ Airbnb (calendar, listings, reviews, neighbourhoods)
│   ├── Bangkok/             # Dữ liệu Bangkok theo 3 snapshot
│   ├── Singapore/           # Dữ liệu Singapore theo 4 snapshot
│   └── Taipei/              # Dữ liệu Taipei theo 3 snapshot
│
├── processed/               # Dữ liệu đã xử lý
│   ├── clean-data/         # Dữ liệu sau khi làm sạch và chuẩn hóa
│   │   ├── BangkokProcessed/
│   │   ├── SingaporeProcessed/
│   │   └── TaipeiProcessed/
│   └── kpi/                # Các chỉ số KPI tính toán
│       ├── BangKok/        # 11 file CSV KPI cho Bangkok
│       ├── Singapore/      # 11 file CSV KPI cho Singapore
│       ├── Taipei/         # 11 file CSV KPI cho Taipei
│       ├── forecast_results.csv       # Kết quả dự báo
│       └── forecast_model_summary.csv # Tổng kết mô hình dự báo
│
├── figures/                 # Các biểu đồ trực quan
│   ├── BangKok/            # 12 file PDF + 2 file HTML
│   ├── Singapore/          # 12 file PDF + 2 file HTML
│   ├── Taipei/             # 12 file PDF + 2 file HTML
│   ├── Compare/            # So sánh giữa các thành phố
│   │   ├── Bangkok_Singapore/  # 5 file PDF
│   │   └── Bangkok_Taipei/     # 5 file PDF
│   ├── price_forecast_comparison.pdf    # Dự báo giá
│   └── occupancy_forecast_comparison.pdf # Dự báo tỷ lệ sử dụng
│
├── reports/                 # Báo cáo và kết quả phân tích
│   ├── LaTeX_reqort/       # Báo cáo LaTeX (Reports.pdf)
│   ├── bangkok_singapore_comparison.csv
│   ├── bangkok_taipei_comparison.csv
│   ├── qa_summary.csv      # Tổng kết chất lượng dữ liệu Bangkok
│   ├── sg_qa_summary.csv   # Tổng kết chất lượng dữ liệu Singapore
│   └── tp_qa_summary.csv   # Tổng kết chất lượng dữ liệu Taipei
│
├── src/                     # Mã nguồn Python
│   ├── Bangkok/            # Xử lý dữ liệu Bangkok
│   ├── Singapore/          # Xử lý dữ liệu Singapore
│   ├── Taipei/             # Xử lý dữ liệu Taipei
│   ├── Advance/            # Phân tích nâng cao (Forecasting, Kepler, Folium)
│   ├── CompareBangkokSingapore/  # So sánh Bangkok và Singapore
│   ├── CompareBangKokTaipei/     # So sánh Bangkok và Taipei
│   └── run_all.py          # Script chạy toàn bộ pipeline
│
└── requirements.txt         # Các thư viện Python cần thiết
```

---

## Cài đặt môi trường

### 1. Cài đặt các thư viện Python

```bash
pip install -r requirements.txt
```

**Các thư viện chính**:
- `pandas` - Xử lý dữ liệu dạng bảng
- `numpy` - Tính toán số học
- `matplotlib` - Vẽ biểu đồ cơ bản
- `seaborn` - Vẽ biểu đồ nâng cao
- `folium` - Tạo bản đồ tương tác (choropleth maps)
- `keplergl` - Tạo bản đồ heatmap tương tác
- `scikit-learn` - Xây dựng mô hình dự báo
- `jupyter` - Chạy notebook tương tác

### 2. Kiểm tra dữ liệu

**Dữ liệu thô (raw/)**:
- Bangkok: 3 snapshot (25 Dec 2024, 19 Mar 2025, 24 Jun 2025)
- Singapore: 4 snapshot (28 Dec 2024, 21 Mar 2025, 25 Jun 2025, 28 Sep 2025)
- Taipei: 3 snapshot (31 Dec 2024, 28 Mar 2025, 29 Jun 2025)

**Dữ liệu đã xử lý (processed/)**:
- Tải từ Google Drive theo hướng dẫn ở trên
- Đảm bảo có đầy đủ các thư mục: `clean-data/`, `kpi/`

---

## Hướng dẫn chạy dự án

### Option 1: Chạy toàn bộ pipeline (Khuyến nghị)

Chạy tất cả các bước từ đầu đến cuối:

```bash
cd src
python run_all.py
```

**Script này sẽ tự động**:
1. Xử lý dữ liệu Bangkok (3 snapshot)
2. Xử lý dữ liệu Singapore (4 snapshot)
3. Xử lý dữ liệu Taipei (3 snapshot)
4. Tính toán KPI cho từng thành phố
5. Tạo các biểu đồ trực quan
6. Tạo bản đồ Kepler và Folium Choropleth

**Thời gian thực hiện**: Khoảng 15-30 phút tùy vào cấu hình máy tính.

### Option 2: Chạy từng thành phố

#### Bangkok

```bash
cd src/Bangkok

# Xử lý từng snapshot
python run_25_12_2024.py    # Xử lý dữ liệu 25 Dec 2024
python run_19_03_2025.py    # Xử lý dữ liệu 19 Mar 2025
python run_24_06_2025.py    # Xử lý dữ liệu 24 Jun 2025

# Tính toán KPI
python run_kpi.py

# Tạo biểu đồ trực quan
python run_visualization.py
```

#### Singapore

```bash
cd src/Singapore

# Xử lý từng snapshot
python run_28_12_2024.py    # Xử lý dữ liệu 28 Dec 2024
python run_21_03_2025.py    # Xử lý dữ liệu 21 Mar 2025
python run_25_06_2025.py    # Xử lý dữ liệu 25 Jun 2025
python run_28_09_2025.py    # Xử lý dữ liệu 28 Sep 2025

# Tính toán KPI
python run_kpi.py

# Tạo biểu đồ trực quan
python run_visualization.py
```

#### Taipei

```bash
cd src/Taipei

# Xử lý từng snapshot
python run_31_12_2024.py    # Xử lý dữ liệu 31 Dec 2024
python run_28_03_2025.py    # Xử lý dữ liệu 28 Mar 2025
python run_29_06_2025.py    # Xử lý dữ liệu 29 Jun 2025

# Tính toán KPI
python run_kpi.py

# Tạo biểu đồ trực quan
python run_visualization.py
```

### Option 3: Phân tích nâng cao

Sau khi đã xử lý dữ liệu cơ bản, chạy các phân tích nâng cao:

```bash
cd src/Advance

# Tạo bản đồ Kepler (heatmap tương tác)
python Kepler.py

# Tạo bản đồ Folium Choropleth (bản đồ nhiệt theo khu vực)
python Folium_Choropleth.py
```

**Chạy mô hình dự báo (Jupyter Notebook)**:
```bash
cd src/Advance
jupyter notebook forecasting_model.ipynb
```

### Option 4: So sánh giữa các thành phố

Chạy Jupyter Notebook để so sánh:

```bash
# So sánh Bangkok và Singapore
cd src/CompareBangkokSingapore
jupyter notebook Bangkok_Singapore.ipynb

# So sánh Bangkok và Taipei
cd src/CompareBangKokTaipei
jupyter notebook Bangkok_Taipei.ipynb
```

---

## Quy trình xử lý dữ liệu

### 1. Tiền xử lý (Data Processing)

**Các bước tiền xử lý cho mỗi snapshot**:

**a. Xử lý calendar.csv**:
- Lọc các ngày không hợp lệ
- Chuyển đổi định dạng ngày tháng
- Xử lý giá tiền (loại bỏ ký tự $, dấu phẩy)
- Tính toán tỷ lệ sử dụng phòng

**b. Xử lý listings.csv và listings_gz.csv**:
- Lọc các phòng không hợp lệ (giá = 0, thiếu thông tin)
- Chuẩn hóa cột `room_type` (Entire home/apt, Private room, Shared room, Hotel room)
- Tính toán các chỉ số phụ: giá trên người, giá trên phòng ngủ
- Xử lý giá trị không hợp lệ (NaN, NULL)

**c. Xử lý reviews.csv và reviews_gz.csv**:
- Chuyển đổi định dạng ngày đánh giá
- Xử lý đánh giá trống (empty reviews)
- Phân tích tần suất đánh giá theo tháng

**d. Xử lý neighbourhoods.csv và neighbourhoods.geojson**:
- Làm sạch tên khu vực (loại bỏ khoảng trắng thừa)
- Kiểm tra toàn vẹn tọa độ GeoJSON
- Đảm bảo khớp dữ liệu giữa CSV và GeoJSON

### 2. Tính toán KPI

**KPI tính toán cho mỗi thành phố**:

1. **median_price**: Giá trung vị theo thời gian (USD)
2. **price_by_room_type**: Giá theo loại phòng (Entire home, Private room, etc.)
3. **active_listings**: Số lượng phòng đang hoạt động
4. **room_type_distribution**: Phân phối loại phòng (%)
5. **multi_host_rate**: Tỷ lệ chủ nhà có nhiều phòng (%)
6. **occupancy_rate**: Tỷ lệ sử dụng phòng (%)
7. **occupancy_by_month**: Tỷ lệ sử dụng theo tháng
8. **reviews_per_month**: Số lượng đánh giá trung bình mỗi tháng
9. **top5_neighbourhoods**: Top 5 khu vực có giá cao nhất
10. **kpi_summary**: Tổng kết tất cả chỉ số
11. **kepler_heatmap**: Dữ liệu cho bản đồ nhiệt Kepler

### 3. Trực quan hóa (Visualization)

**Các biểu đồ được tạo cho mỗi thành phố**:

1. **1_median_price_trend.pdf**: Xu hướng giá trung vị theo thời gian
2. **2_price_by_room_type.pdf**: Giá theo loại phòng
3. **3_active_listings_trend.pdf**: Xu hướng số phòng hoạt động
4. **4_room_type_distribution.pdf**: Phân phối loại phòng (Pie chart)
5. **5_multi_host_rate.pdf**: Tỷ lệ chủ nhà nhiều phòng
6. **6_occupancy_rate_trend.pdf**: Xu hướng tỷ lệ sử dụng
7. **7_occupancy_rate_trend_by_month.pdf**: Tỷ lệ sử dụng theo tháng
8. **8_reviews_per_month.pdf**: Đánh giá trung bình mỗi tháng
9. **9_top5_comparison.pdf**: So sánh top 5 khu vực
10. **10_top5_heatmap.pdf**: Heatmap top 5 khu vực
11. **11_price_vs_occupancy.pdf**: Tương quan giá và tỷ lệ sử dụng
12. **12_kpi_dashboard.pdf**: Bảng điều khiển tổng quan

**Bản đồ HTML tương tác**:

- **{city}_choropleth_price_map.html**: Bản đồ nhiệt theo khu vực (Folium)
  - Hiển thị giá trung vị theo từng neighbourhood
  - Màu sắc từ vàng đến đỏ (YlOrRd)
  - Tooltip hiển thị khi hover chuột
  - Popup chi tiết khi click

- **{city}_heatmap_by_price.html**: Bản đồ heatmap tương tác (Kepler.gl)
  - Hiển thị điểm phòng trên bản đồ
  - Màu sắc theo giá tiền
  - Có thể zoom và pan

### 4. Phân tích nâng cao

**a. Dự báo (Forecasting)**:
- Mô hình: Linear Regression, Random Forest, Gradient Boosting
- Dự báo 2 chỉ số: Giá trung vị và Tỷ lệ sử dụng
- Đánh giá mô hình: MAE, RMSE, R²
- Kết quả lưu trong: `processed/kpi/forecast_results.csv`

**b. Bản đồ Kepler**:
- Heatmap tương tác cho 3 thành phố
- Hiển thị phân phối phòng theo giá và vị trí
- File output: `figures/{City}/{city}_heatmap_by_price.html`

**c. Bản đồ Folium Choropleth**:
- Bản đồ nhiệt theo ranh giới khu vực
- Màu sắc thể hiện giá trung vị
- Tooltip và popup cung cấp thông tin chi tiết
- File output: `figures/{City}/{city}_choropleth_price_map.html`

### 5. So sánh giữa các thành phố

**Bangkok vs Singapore**:
- So sánh giá, tỷ lệ sử dụng, số phòng hoạt động
- 5 biểu đồ so sánh chi tiết
- File output: `figures/Compare/Bangkok_Singapore/`

**Bangkok vs Taipei**:
- So sánh giá, tỷ lệ sử dụng, số phòng hoạt động
- 5 biểu đồ so sánh chi tiết
- File output: `figures/Compare/Bangkok_Taipei/`

---

## Kết quả dự kiến

Sau khi chạy thành công, dự án sẽ tạo ra:

### 1. Dữ liệu đã xử lý
- **processed/clean-data/**: 10 snapshot đã làm sạch (3 Bangkok + 4 Singapore + 3 Taipei)
- **processed/kpi/**: 33 file CSV KPI (11 files × 3 cities)

### 2. Biểu đồ và bản đồ
- **figures/**: 36 file PDF biểu đồ (12 files × 3 cities)
- **figures/**: 6 file HTML bản đồ tương tác (2 files × 3 cities)
- **figures/Compare/**: 10 file PDF so sánh (5 files × 2 comparisons)
- **figures/**: 2 file PDF dự báo (price, occupancy)

### 3. Báo cáo
- **reports/LaTeX_reqort/Reports.pdf**: Báo cáo tổng hợp chi tiết
- **reports/**: 5 file CSV tổng kết (3 QA summaries + 2 comparisons)

---

## Giải thích chi tiết

### Các loại dữ liệu

**1. raw/**: Dữ liệu gốc từ Airbnb
- Chứa file CSV và GeoJSON chưa xử lý
- Bao gồm các file nén (.csv.gz) để tiết kiệm dung lượng
- Không thay đổi dữ liệu trong thư mục này

**2. processed/clean-data/**: Dữ liệu đã làm sạch
- Loại bỏ các giá trị không hợp lệ (NULL, NaN, 0)
- Chuẩn hóa định dạng (ngày tháng, giá tiền, loại phòng)
- Sẵn sàng để tính toán KPI

**3. processed/kpi/**: Các chỉ số tính toán
- Tổng hợp dữ liệu từ nhiều snapshot
- Tính toán xu hướng theo thời gian
- Làm đầu vào cho trực quan hóa

**4. figures/**: Biểu đồ và bản đồ
- PDF: Biểu đồ tĩnh (không tương tác)
- HTML: Bản đồ động (tương tác, zoom, pan)
- So sánh giữa các thành phố

**5. reports/**: Báo cáo cuối cùng
- PDF: Báo cáo LaTeX định dạng chuyên nghiệp
- CSV: Tổng kết số liệu chi tiết

### Các file quan trọng

**1. run_all.py**: Script chính chạy toàn bộ pipeline
- Chạy lần lượt: Bangkok -> Singapore -> Taipei -> Advance
- Tự động xử lý lỗi và báo cáo kết quả
- Hiển thị tiến trình và thông báo

**2. run_{date}.py**: Script xử lý snapshot cụ thể
- Đọc dữ liệu gốc từ `raw/`
- Tiền xử lý và làm sạch
- Lưu kết quả vào `processed/clean-data/`

**3. run_kpi.py**: Script tính KPI
- Đọc dữ liệu đã làm sạch
- Tính toán 11 chỉ số KPI
- Lưu kết quả vào `processed/kpi/`

**4. run_visualization.py**: Script vẽ biểu đồ
- Đọc dữ liệu KPI
- Tạo 12 biểu đồ PDF
- Lưu kết quả vào `figures/`

**5. Kepler.py**: Tạo bản đồ Kepler heatmap
- Sử dụng thư viện keplergl
- Hiển thị phân phối giá theo vị trí
- Output: HTML file tương tác

**6. Folium_Choropleth.py**: Tạo bản đồ Folium choropleth
- Sử dụng thư viện folium
- Bản đồ nhiệt theo ranh giới khu vực
- Màu sắc thể hiện giá trung vị

---

## Lưu ý quan trọng

### Về dữ liệu

1. **Dữ liệu thô**: Tải trực tiếp từ Inside Airbnb, đảm bảo đúng snapshot date
2. **Dữ liệu xử lý**: Tải từ Google Drive do kích thước lớn (>2GB)
3. **Không commit dữ liệu lớn**: GitHub có giới hạn kích thước file
4. **Backup dữ liệu**: Nên backup dữ liệu thường xuyên trong quá trình xử lý

### Về môi trường

1. **Python version**: Nên sử dụng Python 3.8 trở lên
2. **Bộ nhớ**: Cần ít nhất 4GB RAM để xử lý dữ liệu lớn
3. **Thời gian**: Chạy toàn bộ pipeline mất khoảng 15-30 phút
4. **Jupyter Notebook**: Một số phân tích chỉ có trong notebook, cần chạy thủ công

### Về báo cáo

1. **LaTeX**: Để biên dịch Reports.tex, cần cài đặt XeLaTeX và font tiếng Việt
2. **Commit hash**: Ghi rõ commit hash cuối cùng trong báo cáo
3. **Deadline**: 23:59:59, ngày 19/12/2025 (theo thời gian GitHub)

---

## Liên hệ

Nếu gặp lỗi hay cần hỗ trợ, vui lòng liên hệ thành viên nhóm:
- Nguyễn Minh Đức
- Nguyễn Bảo Duy
- Lê Việt Thành

---

## Tham khảo

- Inside Airbnb: https://insideairbnb.com/
- Inside Airbnb Data Dictionary: https://docs.google.com/spreadsheets/d/1iWCNJcSutYqpULSQHlNyGInUvHg2BoUGoNRIGa6Szc4/
- Pandas Documentation: https://pandas.pydata.org/docs/
- Folium Documentation: https://python-visualization.github.io/folium/
- Kepler.gl Documentation: https://docs.kepler.gl/
- Scikit-learn Documentation: https://scikit-learn.org/

---

## Ghi chú

- Dự án này phân tích dữ liệu Airbnb thực tế từ Inside Airbnb
- Các snapshot được thu thập vào các thời điểm khác nhau để phân tích xu hướng theo thời gian
- Tất cả code được viết bằng Python và Jupyter Notebook
- Báo cáo cuối cùng được viết bằng LaTeX để đảm bảo định dạng chuyên nghiệp
- Dữ liệu lớn được lưu trữ trên Google Drive do giới hạn của GitHub
