# HƯỚNG DẪN SỬ DỤNG — Tool tìm acc Liên Quân (file .exe Windows)

Tool này giúp bạn tìm acc Liên Quân trong dữ liệu đã mã hoá trên GitHub, **không cần mở web shop, không cần cài Python, không cần gõ lệnh**.

> ⚠️ **Bảo mật:** Đừng chia sẻ file `.exe` cho người lạ — mật khẩu giải mã nằm trong tool. File dữ liệu trên GitHub đã mã hoá, không có tool thì không đọc được.

---

## 1. Tải file .exe về máy (chỉ làm 1 lần)

Có 2 cách lấy file `.exe`:

- **Cách 1 — tải từ tab Actions của repo (khuyên dùng):** mở repo GitHub `bottelegram-devbuinhat/stock-encrypted` → vào tab **Actions** → chọn lần chạy (run) mới nhất đã thành công (dấu tick xanh) → kéo xuống mục **Artifacts** → tải file `stock-tool-windows` về, giải nén là có file `stock_tool.exe`.
- **Cách 2 — nhận file trực tiếp:** file `stock_tool.exe` được gửi riêng cho bạn — chỉ cần lưu về máy là dùng.

Đặt file `stock_tool.exe` vào một thư mục riêng, ví dụ `D:\stock-tool\` (đặt đâu cũng được, miễn là nhớ đường dẫn).

## 2. Chạy tool — bấm đúp là xài

**Nhấp đúp vào `stock_tool.exe` là chạy.** Không cần cài Python, không cần mở terminal, không cần gõ lệnh gì cả.

- **Lần chạy đầu tiên:** tool cần **mạng internet** để tải file dữ liệu đã mã hoá (`sizvgfki5f1bys.dat`) mới nhất từ GitHub về máy. File dữ liệu được lưu ngay cạnh file `.exe` để lần sau mở là dùng ngay, không cần tải lại. Bạn không cần quan tâm tới file này — tool tự lo.
- Nếu máy không có mạng ở lần đầu, tool sẽ báo lỗi — hãy kết nối mạng rồi chạy lại.
- Lần đầu Windows có thể hiện cảnh báo SmartScreen ("Windows protected your PC") vì file `.exe` chưa có chữ ký — bấm **More info** → **Run anyway** là chạy bình thường.

## 3. Tìm kiếm acc

Sau khi mở tool, bạn sẽ thấy menu. Các cách tìm:

| Cách tìm | Mô tả |
|---|---|
| **Theo mã acc** | Gõ đúng mã, ví dụ `LQ1234` — ra đúng 1 acc (nếu còn trong dữ liệu). |
| **Theo rank** | Ví dụ `Cao Thủ`, `Tinh Anh`, `Kim Cương`... |
| **Theo skin** | Gõ tên skin / tướng, ví dụ `Nakroth`, `Tel'Annas`... |
| **Theo giá** | Nhập khoảng giá tối thiểu – tối đa (VNĐ). |
| **Theo loại acc** | Acc sẵn thông tin / acc random / acc trắng thông tin. |
| **Kết hợp** | Gộp nhiều điều kiện cùng lúc, ví dụ: rank Cao Thủ + giá dưới 100.000đ + có skin Nakroth. |

Kết quả hiện ra gồm: mã acc, loại, rank, level, giá, mô tả ngắn. **Dữ liệu không chứa username / password** — thông tin đăng nhập chỉ được cấp sau khi bạn mua acc trên web shop.

## 4. Cập nhật dữ liệu mới nhất

Dữ liệu trên GitHub được cập nhật thường xuyên (có acc mới về, acc đã bán sẽ bị gỡ). Để lấy bản mới nhất:

- Trong menu của tool, chọn mục **7. Cập nhật dữ liệu từ GitHub**.
- Tool sẽ tải lại file dữ liệu mới nhất và ghi đè file cũ trong máy bạn.
- Cần có mạng internet khi cập nhật.

## 5. Lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| Windows SmartScreen chặn file `.exe` | Bấm **More info** → **Run anyway**. |
| Không tải được dữ liệu / lỗi mạng | Kiểm tra mạng, rồi chạy lại tool (hoặc chọn mục 7 để tải lại). |
| File `sizvgfki5f1bys.dat` bị lỗi / không mở được | Xoá file `sizvgfki5f1bys.dat` trong thư mục tool rồi chạy lại để tool tải bản mới. |
| Tìm không ra acc | Kiểm tra lại chính tả (mã acc, tên skin), hoặc cập nhật dữ liệu mới nhất (mục 7) vì acc đó có thể đã bán hết. |
| Phần mềm diệt virus báo file `.exe` lạ | Đây là cảnh báo chung cho file `.exe` tự đóng gói (PyInstaller) chưa có chữ ký — chọn "cho phép / giữ lại file" (Keep) là dùng bình thường. |

## 6. Dành cho ai muốn tự build lại từ source (không bắt buộc)

Phần này chỉ dành cho người muốn tự đóng gói lại file `.exe` từ mã nguồn — người dùng bình thường **không cần làm gì ở đây**, cứ dùng file `.exe` ở mục 1 là đủ.

- Mã nguồn: file `stock_tool.py` trong repo GitHub (cùng repo chứa file dữ liệu mã hoá).
- **Cách 1 — build trên PC Windows của bạn:** cần cài Python 3.10+ (python.org, nhớ tích "Add Python to PATH"), đặt file `build_exe.bat` (đi kèm source) cùng thư mục với `stock_tool.py`, nhấp đúp vào `build_exe.bat`, chờ chạy xong — file `.exe` nằm trong thư mục `dist\`.
- **Cách 2 — GitHub Actions tự build:** mỗi khi có thay đổi được đẩy lên repo, GitHub Actions tự động build file `.exe` trên máy Windows của GitHub rồi đăng lên mục Artifacts của lần chạy đó (xem cách tải ở mục 1, cách 1).

## 7. Liên hệ

Có vấn đề gì với tool, liên hệ admin shop để được hỗ trợ.
