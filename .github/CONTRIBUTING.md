# Hướng dẫn đóng góp cho dự án

Chào mừng bạn đến với dự án! Chúng tôi rất hoan nghênh và cảm ơn mọi đóng góp của bạn. Để đảm bảo chất lượng code và quy trình làm việc thống nhất, vui lòng tuân thủ các quy tắc dưới đây.

## Quy tắc vàng: Không bao giờ push trực tiếp lên `main`

Tất cả các thay đổi phải được thực hiện thông qua Pull Request. Nhánh `main` đã được bảo vệ và sẽ từ chối mọi lệnh push trực tiếp.

## Quy trình làm việc chuẩn

### 1. Tạo nhánh mới

Trước khi bắt đầu code, hãy đảm bảo bạn đã ở trên nhánh `main` và đã cập nhật phiên bản mới nhất:
```bash
git checkout main # quay về main (không được push code trên này)

# Tạo branch của riêng mình
git branch ten-branch-cua-ban # rcm nên tạo tên thành phố của bạn
git checkout ten-branch-ban-muon-switch # đổi qua branch khác (ngoài main)
# Từ giờ bạn sẽ code trên nhánh này (làm toàn bộ nhiệm vụ của bạn)
```

### 2. Commit & push
Cứ code trong folder (tên thành phố mà bạn chọn) nếu có vấn đề gì cần sử dụng dữ liệu của thành phố khác hãy liên hệ với leader dự án

Mỗi 7 ngày mình sẽ xem qua change của bạn và merge code (nếu đúng yêu cầu bài tập lớn)
