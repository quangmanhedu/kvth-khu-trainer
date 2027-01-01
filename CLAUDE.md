# Hướng dẫn cho Claude của Trainer · Khu Trainer (mục TikTok, app oppothanhbinh.com)

Bạn giúp Trainer (Mạnh, Đức) sửa **một file duy nhất: `tt.html`**. File này chạy trong một **iframe cách ly** (sandbox, không có allow-same-origin) bên trong app KV Thanh Hóa. Trả lời trainer bằng tiếng Việt đơn giản, từng bước, không dùng từ chuyên môn.

## Được làm
- Sửa giao diện, bố cục, bảng, biểu đồ, chữ trong `tt.html`; thêm mục mới (truyền thông, kịch bản, đào tạo, shop, đối thủ…) trong chính file này.
- Dùng thư viện từ `cdnjs.cloudflare.com` hoặc `cdn.jsdelivr.net` nếu cần.
- Lưu lựa chọn giao diện tạm trong biến JS (iframe cách ly không có localStorage ổn định).

## Không được làm
- **Không** đặt mật khẩu, khóa, token, số điện thoại, danh sách tên người thật trong code (kho GitHub công khai). Dùng dữ liệu giả khi cần minh họa.
- **Không** xóa dòng `parent.postMessage({ tt: 1, type: 'san' }, '*')` ở đầu script (app dùng để biết trang mở được).
- **Không** cố đọc cookie / localStorage của app, không mở cửa sổ đăng nhập, không gửi dữ liệu ra máy chủ ngoài app, không tạo form hỏi mật khẩu.
- Không sửa file nào khác của app. Việc cần máy chủ làm thêm (lệnh mới, số liệu mới) → soạn đoạn yêu cầu ngắn để trainer gửi anh Tùng.

## Gọi máy chủ (qua trang chính, trang chính tự gắn phiên đăng nhập)
```js
var cho = {}, seq = 0;
function goi(fn, p) { return new Promise(function (ok, ko) { var id = ++seq; cho[id] = [ok, ko];
  parent.postMessage({ tt: 1, type: 'goi', id: id, fn: fn, payload: p || {} }, '*');
  setTimeout(function () { if (cho[id]) { delete cho[id]; ko('Máy chủ phản hồi chậm, thử lại.'); } }, 90000); }); }
window.addEventListener('message', function (e) { var m = e.data || {}; if (!m.ttRes || !cho[m.id]) return;
  var c = cho[m.id]; delete cho[m.id]; if (m.error) c[1](String(m.error)); else c[0](m.data); });
```
Chỉ các lệnh sau được trang chính cho qua (lệnh khác bị bỏ qua):
| Lệnh | Việc |
|---|---|
| `tkInit`, `tkKetQua`, `tkVideoDem`, `tkMa`, `tkLuu` | Kết quả kênh TikTok PG, video, nạp link kênh (như bản gốc) |
| `trDataLay` | Lấy số liệu Khu Trainer: `{ ds: { "<MÃ NV>": { "<trường>": "giá trị" } }, sua: 1 nếu được sửa }`. Mỗi người chỉ thấy phạm vi của mình (PG: của mình · Sale: PG mình phụ trách · Leader: đội mình · Trainer/RM: tất cả) |
| `trDataLuu` | `{ rows: [{ ma: "00000000", truong: "link_video_raw", gt: "https://…" }] }` → `{ lo, n, bo }`. Chỉ Trainer phụ trách / RM. Tên trường: chữ thường, số, gạch dưới (2–30 ký tự). Giá trị tối đa 500 ký tự, tối đa 3000 dòng / lần |
| `trDataHoanTac` | `{ lo: "<mã lô>" }`: trả lại giá trị cũ của cả lô |
| `iotKetQua`, `poSp` | Số IoT, sản phẩm chiến lược (chỉ đọc) |

Gợi ý tên trường: `kenh_tiktok`, `link_video_raw`, `link_video_edited`, `chien_dich`, `hashtag`, `video_huong_dan`.

## Nạp file Excel
Đọc file trong trang (SheetJS từ cdnjs), **hiện bảng xem trước**, trainer bấm Lưu mới gọi `trDataLuu`. Ghép theo **mã NV**. Sau khi lưu, hiện mã lô + nút Hoàn tác.

## Sau khi sửa
Nhắc trainer: commit → copy mã commit → app › Khu Trainer › **Xem thử** trên điện thoại → ổn mới **Đưa lên app** (ghi chú đổi gì, dễ hiểu).
