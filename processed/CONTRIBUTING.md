# [Phân tích dữ liệu AirBnb]

*Chào mừng bạn đến với dự án! Chúng tôi rất hoan nghênh và cảm ơn mọi đóng góp của bạn. Đây là không gian để chúng ta cùng nhau xây dựng [một bộ dữ liệu toàn diện về các thành phố]*

Để đảm bảo chất lượng code và quy trình làm việc thống nhất, vui lòng tuân thủ các quy tắc dưới đây.

---

# Quy Tắc Vàng

> **Không bao giờ PUSH trực tiếp lên nhánh `main`.**
>
> Tất cả các thay đổi, dù lớn hay nhỏ, đều phải được thực hiện thông qua **Pull Request (PR)**. Nhánh `main` đã được bảo vệ và sẽ từ chối mọi lệnh push trực tiếp để đảm bảo sự ổn định của dự án.

---

## Quy Trình Đóng Góp

Đây là quy trình làm việc chuẩn từ A-Z khi bạn bắt đầu một nhiệm vụ mới.

### 1. Đồng bộ hóa nhánh `main`

Trước khi bắt đầu code, hãy luôn đảm bảo bạn đang ở trên nhánh `main` và có phiên bản mới nhất từ remote (repository gốc).

```bash
# 1. Chuyển về nhánh main
git checkout main

# 2. Lấy về phiên bản mới nhất
git pull origin main
```

### 2. Tạo branch riêng
Tạo một nhánh mới từ main để bắt đầu công việc của bạn. Đặt tên nhánh theo quy tắc được khuyến nghị (ví dụ: tên thành phố của bạn hoặc feature/ten-tinh-nang).

Trước khi bắt đầu code, hãy đảm bảo bạn đã ở trên nhánh `main` và đã cập nhật phiên bản mới nhất:

```bash

git checkout main # quay về main (không được push code trên này)

# Tạo branch của riêng mình

git branch ten-branch-cua-ban # rcm nên tạo tên thành phố của bạn

git checkout ten-branch-ban-muon-switch # đổi qua branch khác (ngoài main)

```
### 3. Commit & push

Cứ code trong folder (tên thành phố mà bạn chọn) nếu có vấn đề gì cần sử dụng dữ liệu của thành phố khác hãy liên hệ với leader dự án

!!! KHÔNG CODE SANG FOLDER KHÁC TRÁNH CONFLICT CODE

Mỗi ngày mình sẽ xem qua pull request của bạn và merge code