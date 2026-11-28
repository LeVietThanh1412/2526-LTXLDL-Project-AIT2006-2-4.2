# Đóng góp cho dự án phân tích Inside Airbnb

Dự án gồm ba pipeline thành phố và các phép so sánh giữa thành phố. Đọc [README](README.md) để biết các ngày snapshot, tên tệp và thứ tự chạy. Với dữ liệu đã xử lý, xem thêm [hướng dẫn của nhóm](processed/CONTRIBUTING.md).

## Chuẩn bị và chạy thử

Tạo môi trường Python riêng. Cài thư viện từ [requirements.txt](requirements.txt) và Jupyter để các script snapshot gọi được `jupyter nbconvert`. Nhấn mạnh ngày snapshot và nguồn khi dùng dữ liệu thay thế. Runner dùng đường dẫn tới các script tương đối trong `src`, nên chuyển vào thư mục này trước khi chạy.

```bash
python -m venv .venv
# Kích hoạt .venv theo shell đang dùng.
python -m pip install -r requirements.txt jupyter
cd src
python run_all.py
```

Khi sửa một thành phố hoặc một snapshot, chạy script theo ngày của thành phố đó trước, sau đó chạy phần KPI và trực quan hóa liên quan theo README. Chạy toàn pipeline khi có đủ dữ liệu cho các thành phố, hoặc ghi rõ các bước đã chạy và dữ liệu còn thiếu trong PR.

## Kiểm tra theo loại thay đổi

| Thay đổi | Bằng chứng nên kèm |
| --- | --- |
| Sửa raw / tiền xử lý | Thành phố, ngày snapshot, URL nguồn, loại tệp, số dòng vào/ra, khóa ghép và cách xử lý trùng/giá trị thiếu. Giữ nguyên bản trích nguồn để đối chiếu. |
| Sửa KPI hoặc dự báo | Đơn vị, khoảng thời gian, mẫu số, quy ước ngày/tiền tệ và đối chiếu một lát dữ liệu với kết quả cũ. |
| Sửa bản đồ hoặc so sánh | Ghi cặp thành phố, snapshot, cách chuẩn hóa và phạm vi dữ liệu dùng chung. Mở artifact để kiểm tra legend, khu vực rỗng, dữ liệu nhạy cảm và việc tải tài nguyên. |
| Sửa báo cáo | Đối chiếu bảng và hình với output sinh từ cùng commit. Giữ attribution và điều khoản Inside Airbnb tại nơi dùng dữ liệu. |

## Mở pull request

Tạo nhánh từ `main` và gửi PR vào `main` theo quy trình của nhóm. Với thay đổi riêng lẻ, giữ phạm vi trong thư mục thành phố liên quan. Với mã dùng chung, liệt kê các thành phố cần chạy lại. Ghi lệnh, nguồn dữ liệu, đầu ra thay đổi và kết quả QA. Chỉ đưa file dữ liệu/ảnh sinh ra vào PR khi cần và có quyền phân phối. Xem [LICENSE](LICENSE) và [SECURITY.md](SECURITY.md).
