# Khu Trainer · mục TikTok · app oppothanhbinh.com

Kho này chứa **giao diện mục TikTok** của app KV Thanh Hóa. Trainer (Mạnh, Đức) sửa file `tt.html` ở đây, rồi đưa lên app trong **Khu Trainer**.

## Mỗi lần sửa (4 bước)
1. **Sửa `tt.html`** (tự sửa, hoặc nhờ Claude của bạn, đưa Claude đọc file `CLAUDE.md`).
2. **Commit lên GitHub** (nhánh `main`). Ghi lời commit dễ hiểu: *"Thêm bảng video tuần 2"*.
3. **Lấy mã commit**: trên GitHub bấm vào commit vừa tạo, copy 7 ký tự đầu (vd `3f9a2c1`).
4. **Vào app › Khu Trainer** (ô 🛠 ở trang chính):
   - Dán mã → **👀 Xem thử**: mở mục TikTok bằng bản mới, **chỉ máy bạn thấy**. Xem trên điện thoại.
   - Ổn → ghi chú đổi gì → **Đưa lên app** (bấm 2 lần để xác nhận). Mọi người thấy bản mới ở lần mở TikTok kế tiếp.
   - Lỡ sai → ở **Lịch sử**, bấm **Khôi phục** bản trước (bấm 2 lần).

## Quy định
- Kho phải để **Công khai (Public)**: app đọc file trực tiếp từ GitHub. Vì vậy **không bao giờ** để mật khẩu, khóa, số điện thoại hay danh sách tên người thật trong code. Số liệu thật app tự đưa vào lúc chạy.
- Giữ nguyên dòng `parent.postMessage({ tt: 1, type: 'san' }, '*')` ở đầu script. Thiếu dòng này, app coi là bản lỗi và tự quay về bản tốt trước đó sau 15 giây.
- Anh Tùng xem lịch sử hằng ngày, có thể **Khôi phục** hoặc **Tạm khóa**. Khi bị tạm khóa, bạn không đưa bản mới lên được cho tới khi anh mở.
- Trang chạy trong khung cách ly: **không đọc được** phiên đăng nhập, doanh số, lương, tài chính; chỉ gọi được các lệnh TikTok (xem `CLAUDE.md`).

## Sửa số liệu (không cần anh duyệt)
Kênh TikTok, link Video Raw / Edited, chiến dịch, hashtag, video hướng dẫn… lưu theo **mã NV**, có **Hoàn tác theo lô**. Cách gọi xem `CLAUDE.md` mục "Số liệu".
