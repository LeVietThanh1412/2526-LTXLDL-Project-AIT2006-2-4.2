# Hướng dẫn sơ lược làm sạch dữ liệu (processed/)

Tài liệu này chỉ là hướng dẫn ngắn để bạn tự làm sạch các file Airbnb trong thư mục `raw/` và lưu kết quả vào `processed/`.
(Không thay đổi dữ liệu trong raw nhé)
---


Mục tiêu nhanh:
- Chuẩn hoá tên cột và kiểu dữ liệu
- Loại bỏ dòng trùng và các giá trị rõ ràng không hợp lệ
- Chuẩn hoá giá (price), tọa độ (latitude/longitude) và ngày tháng
- Lưu file đã xử lý vào `processed/<City>/<date>/` và ghi ngắn gọn QA

Checklist nhanh (thực hiện theo thứ tự):
1. Khảo sát file
   - Liệt kê: `raw/<City>/*/listings.csv`, `calendar.csv`, `reviews.csv`, `neighbourhoods.csv`.
   - Kiểm tra kích thước, encoding, dòng đầu và tên cột (ví dụ dùng pandas `pd.read_csv(..., nrows=5)`).

2. Contract dữ liệu (ghi ra trước khi sửa)
   - Ghi các cột bắt buộc (ví dụ: `id, name, host_id, neighbourhood, latitude, longitude, price, room_type`).
   - Xác định kiểu dữ liệu mong muốn và chính sách với missing/outlier.

3. Tiền xử lý cơ bản
   - Chuẩn hoá tên cột: chuyển sang `snake_case`, xóa khoảng trắng, lowercase.
   - Parse ngày: `pd.to_datetime(...)` cho các cột date.
   - Chuyển `price` từ chuỗi `"$1,234.00"` sang float: xóa ký tự không số và convert.
   - Loại bỏ duplicate theo `id` và giữ bản có `last_modified` (nếu có) hoặc giữ đầu tiên.

4. Missing & Outliers
   - Với tọa độ: loại hoặc đánh dấu record nếu lat/lon ngoài phạm vi mong đợi (ví dụ lat không trong [-90,90]).
   - Với price: loại listing nếu price <= 0 hoặc price quá lớn (so với phân vị 99).
   - Với các cột quan trọng (ví dụ `room_type`): nếu missing > X% => xem xét loại bỏ hoặc gán `unknown`.

5. Văn bản & categorical
   - Chuẩn hoá text: `strip()`, `lower()` cho các trường như `neighbourhood`, `room_type`.
   - Nếu `amenities` là chuỗi JSON/CSV: parse và tạo các cột Boolean (has_wifi, has_kitchen...).

6. Ghi kết quả & QA
   - Lưu CSV nén: `processed/<City>/<date>/listings.csv` (csv hoặc gz).
   - Ghi file QA ngắn (ví dụ `processed/qa_summary.csv`) gồm: input_rows, output_rows, num_duplicates_removed, num_outliers_removed, notes.

Ví dụ mã ngắn (pandas) — chỉ tham khảo, copy vào notebook hoặc script riêng:

```python
import pandas as pd
def clean_listings(path_in, path_out):
	df = pd.read_csv(path_in, low_memory=False)
	# chuẩn hoá cột
	df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
	# price: xóa ký tự không số
	if 'price' in df.columns:
		df['price'] = (
			df['price'].astype(str).str.replace(r'[^0-9\.]', '', regex=True)
			.replace('', '0')
			.astype(float)
		)
	# drop duplicates
	if 'id' in df.columns:
		before = len(df)
		df = df.drop_duplicates(subset=['id'])
		after = len(df)
		print(f"deduped: {before-after}")
	# filter lat/lon
	if {'latitude','longitude'}.issubset(df.columns):
		df = df[df['latitude'].between(-90,90) & df['longitude'].between(-180,180)]
	df.to_csv(path_out, index=False)

if __name__ == '__main__':
	# ví dụ
	clean_listings('raw/Bangkok/24 June, 2025/listings.csv', 'processed/Bangkok/24 June, 2025/listings.csv')
```

Một số mẹo ngắn:
- Luôn làm việc trên bản sao; giữ raw/ nguyên vẹn.
- Viết script/Notebook có tham số (input/output path) để dễ chạy cho nhiều ngày/city.
- Lưu log/QA để truy nguyên khi cần (ai, khi nào, thay đổi gì).

Nơi để tiếp tục khi cần: nếu bạn muốn, tôi có thể tạo sẵn một script `scripts/clean_listings.py` hoặc một notebook mẫu theo checklist trên để bạn chạy lại cho mọi folder `raw/` — nói rõ kiểu output bạn muốn (csv/gz/parquet).

---
Ngày cập nhật: 2025-11-12

