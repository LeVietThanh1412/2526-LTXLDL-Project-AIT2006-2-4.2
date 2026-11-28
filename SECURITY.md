# Chính sách bảo mật

## Phạm vi

Đây là pipeline phân tích snapshot Inside Airbnb cho Bangkok, Singapore và Taipei. [src](src) chứa script Python và notebook. [raw](raw) lưu dữ liệu nguồn, [processed](processed) lưu các bảng đã xử lý và KPI, còn [figures](figures) và [reports](reports) chứa biểu đồ và tệp báo cáo. Tệp tải từ bên ngoài bao gồm bảng CSV/CSV nén và GeoJSON. Notebook có thể thực thi mã với quyền của người chạy.

- Chỉ chạy notebook và dữ liệu từ nguồn bạn tin cậy. Dùng thư mục và môi trường thử nghiệm riêng khi xem tệp mới. Báo trường hợp một đầu vào có thể khiến pipeline ghi ra ngoài cây đầu ra dự kiến hoặc thực hiện hành động không được người chạy yêu cầu.
- Tệp listing, bình luận và dữ liệu vị trí có thể chứa thông tin liên quan đến người hoặc địa điểm. Chỉ chia sẻ trường cần thiết cho bài phân tích và tuân thủ [điều khoản nguồn Inside Airbnb](https://insideairbnb.com/get-the-data/). Dùng mẫu tổng hợp hoặc đã giảm định danh trong ví dụ và báo cáo.
- Các báo cáo CSV và bản đồ HTML có thể được người khác mở bằng bảng tính hay trình duyệt. Xem xét trường văn bản, URL và dữ liệu vị trí khi xuất nội dung từ nguồn. Báo nguy cơ thực thi hoặc truy xuất ngoài ý muốn khi mở một artifact.
- Giữ provenance của dữ liệu nguồn và ghi sai lệch có thể dẫn tới công bố dữ liệu ngoài phạm vi cho phép. Lỗi công thức KPI hoặc biểu đồ thông thường có thể mở issue theo [hướng dẫn đóng góp](CONTRIBUTING.md).

## Báo cáo riêng

Dùng [Security Advisories](https://github.com/LeVietThanh1412/2526-LTXLDL-Project-AIT2006-2-4.2/security/advisories) nếu nút **Report a vulnerability** có sẵn, hoặc gửi [thanhdevuetvnu2024@gmail.com](mailto:thanhdevuetvnu2024@gmail.com). Nêu commit, thành phố/snapshot, thành phần (notebook, script, dữ liệu hay artifact), phần mềm mở kết quả và tác động quan sát được. Chỉ gửi mẫu tối thiểu có quyền chia sẻ. Giữ dữ liệu riêng, thông tin xác thực và chi tiết vấn đề ngoài issue/PR công khai.
