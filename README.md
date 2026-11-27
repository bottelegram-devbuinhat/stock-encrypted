# Dữ liệu đã mã hoá

> 🇻🇳 Repo này chỉ chứa một file dữ liệu đã mã hoá bằng AES-256-GCM, cùng với tool đọc dữ liệu đó.
>
> 🇬🇧 This repo holds one AES-256-GCM encrypted data file, plus the tool that reads it.

## File trong repo

| File | Mô tả |
|---|---|
| `sizvgfki5f1bys.dat` | File dữ liệu đã mã hoá. Không có tool thì không đọc được nội dung bên trong. |
| File `.py` trong repo | Tool đọc dữ liệu: tải file mã hoá về, giải mã trong bộ nhớ (không ghi bản giải mã ra đĩa) rồi cho tìm kiếm. |
| `.github/workflows/build-exe.yml` | Tự động đóng gói tool thành file `.exe` Windows mỗi khi repo có thay đổi — tải file `.exe` ở tab Actions của repo. |

## Lưu ý quan trọng

- **Không có mật khẩu nào trong repo này.** Mật khẩu giải mã chỉ nằm trong tool của bạn — đừng chia sẻ tool cho người lạ.
- Dữ liệu trong file này **không phải dữ liệu bí mật tuyệt đối**: cùng một dữ liệu cũng đang được công khai ở nơi khác dưới dạng đọc được, nên việc mã hoá ở đây nhằm bảo vệ bản sao này và quy trình làm việc với tool.
- File dữ liệu **không chứa tên đăng nhập hay mật khẩu** của bất kỳ dịch vụ nào. Thông tin đăng nhập chỉ được cấp cho người mua sau khi thanh toán, qua hệ thống của shop.

## Cách dùng (tóm tắt)

1. Lấy file tool `.py` trong repo này (hoặc tải file `.exe` từ tab Actions).
2. Chạy tool — lần đầu cần mạng để tool tự tải file dữ liệu mới nhất từ repo này về máy.
3. Tìm kiếm trong dữ liệu theo mã / hạng / tên / mức giá / loại, hoặc kết hợp nhiều điều kiện.
4. Muốn lấy bản dữ liệu mới nhất: chọn mục cập nhật trong menu của tool.

Xem hướng dẫn đầy đủ trong file `HUONG_DAN.md` (đi kèm tool, không có trong repo này).
