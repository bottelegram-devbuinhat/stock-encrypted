# -*- coding: utf-8 -*-
"""
stock_tool.py — Công cụ tìm kiếm kho acc Liên Quân (mã hoá AES-256-GCM).
======================================================================
Cách dùng:
    python stock_tool.py

Tool tải file kho đã mã hoá (sizvgfki5f1bys.dat) từ GitHub, giải mã TRONG
BỘ NHỚ (không bao giờ ghi kho giải mã ra đĩa), rồi cho tìm kiếm theo
mã acc / rank / skin / khoảng giá / loại acc.

Kho dữ liệu CHỈ chứa: mã acc, giá, loại, rank, số skin, skin hiếm,
mô tả. KHÔNG có tài khoản/mật khẩu game trong kho.

Yêu cầu: Python 3.10+ và thư viện `cryptography`
(nếu chưa có, tool sẽ tự cài bằng pip).
"""

import base64
import json
import os
import subprocess
import sys
import unicodedata
import urllib.error
import urllib.request

# ---------------------------------------------------------------------------
# Cấu hình
# ---------------------------------------------------------------------------
URL_KHO = "https://raw.githubusercontent.com/bottelegram-devbuinhat/stock-encrypted/main/sizvgfki5f1bys.dat"
TEN_FILE_CACHE = "sizvgfki5f1bys.dat"
SO_DONG_TOI_DA = 30          # số dòng tối đa hiển thị mỗi lần tìm
ITERATIONS = 600000          # số vòng PBKDF2 (theo đúng chuẩn file mã hoá)

# ---------------------------------------------------------------------------
# Mật khẩu giải mã (ĐÃ MÃ HOÁ MỜ — OBFUSCATED, KHÔNG PHẢI BẢO MẬT TUYỆT ĐỐI)
# ---------------------------------------------------------------------------
# LƯU Ý TRUNG THỰC: Đây chỉ là mã hoá mờ (XOR với một mặt nạ cố định rồi
# base64) để mật khẩu không nằm lộ liễu dạng text trong file nguồn.
# Đây KHÔNG phải bảo mật không thể phá vỡ: ai quyết tâm đọc kỹ code của
# tool này đều có thể khôi phục lại mật khẩu. Đừng coi đây là biện pháp
# bảo vệ tuyệt đối — nó chỉ chống lộ mật khẩu khi liếc qua file.
# Mật khẩu KHÔNG BAO GIỜ được in ra màn hình hay ghi ra file.
_MAT_KHAU_MA_HOA = "NSEnKCcvJSs+Jis="   # base64(XOR(mật khẩu, mặt nạ))
_MAT_NA_XOR = b"anhdev"                  # mặt nạ XOR (lặp lại theo từng byte)


def _lay_mat_khau():
    """Khôi phục mật khẩu lúc chạy: base64-decode rồi XOR ngược với mặt nạ."""
    du_lieu = base64.b64decode(_MAT_KHAU_MA_HOA)
    return bytes(b ^ _MAT_NA_XOR[i % len(_MAT_NA_XOR)]
                 for i, b in enumerate(du_lieu))


# ---------------------------------------------------------------------------
# Thư viện mã hoá: tự cài nếu thiếu
# ---------------------------------------------------------------------------
def _nap_thu_vien_ma_hoa():
    """Import AESGCM; nếu thiếu thì tự cài `cryptography` bằng pip."""
    try:
        from cryptography.hazmat.primitives import hashes  # noqa: F401
        from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC  # noqa: F401
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM  # noqa: F401
        return True
    except ImportError:
        pass
    print("Chưa có thư viện 'cryptography'. Đang tự cài đặt...")
    try:
        ket_qua = subprocess.run(
            [sys.executable, "-m", "pip", "install", "cryptography"],
            check=False,
        )
    except Exception as e:  # noqa: BLE001 - báo lỗi rồi thoát
        print(f"Cài đặt thất bại: {e}")
        ket_qua = None
    if ket_qua is not None and ket_qua.returncode == 0:
        try:
            from cryptography.hazmat.primitives.ciphers.aead import AESGCM  # noqa: F401
            print("Cài đặt xong.")
            return True
        except ImportError:
            pass
    print("Không cài được thư viện 'cryptography'.")
    print("Hãy chạy tay lệnh sau rồi mở lại tool:")
    print("    python -m pip install cryptography")
    return False


# ---------------------------------------------------------------------------
# Tải kho + giải mã (chỉ trong bộ nhớ)
# ---------------------------------------------------------------------------
def _duong_dan_cache():
    thu_muc = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(thu_muc, TEN_FILE_CACHE)


def tai_kho(buoc_lam_moi=False):
    """Tải file mã hoá về cache. Trả về bytes của file, hoặc None nếu lỗi.

    Nếu tải thất bại mà đã có cache cũ thì dùng cache cũ và báo rõ.
    """
    duong_dan = _duong_dan_cache()
    can_tai = buoc_lam_moi or not os.path.exists(duong_dan)
    if not can_tai:
        try:
            with open(duong_dan, "rb") as f:
                return f.read()
        except OSError as e:
            print(f"Không đọc được file cache: {e}")
            return None
    print("Đang tải kho từ GitHub...")
    try:
        yeu_cau = urllib.request.Request(
            URL_KHO, headers={"User-Agent": "stock-tool/1.0"})
        with urllib.request.urlopen(yeu_cau, timeout=60) as tra_loi:
            du_lieu = tra_loi.read()
        with open(duong_dan, "wb") as f:
            f.write(du_lieu)
        print(f"Đã tải xong ({len(du_lieu):,} bytes).")
        return du_lieu
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError,
            OSError) as e:
        print(f"Tải kho thất bại: {e}")
        if os.path.exists(duong_dan):
            print("Đang dùng kho đã lưu trước đó (cache cũ).")
            try:
                with open(duong_dan, "rb") as f:
                    return f.read()
            except OSError as e2:
                print(f"Không đọc được file cache: {e2}")
                return None
        print("Không có kho lưu trước đó. Kiểm tra mạng rồi thử lại.")
        return None


def giai_ma_kho(du_lieu_ma_hoa):
    """Giải mã file kho (định dạng JSON v1) thành danh sách acc.

    Chỉ giải mã trong bộ nhớ, không ghi file giải mã ra đĩa.
    Trả về list các dict acc, hoặc None nếu lỗi.
    """
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    try:
        goi = json.loads(du_lieu_ma_hoa.decode("utf-8"))
        muoi = base64.b64decode(goi["salt"])
        nonce = base64.b64decode(goi["nonce"])
        ban_ma = base64.b64decode(goi["ct"])
        so_vong = int(goi.get("iter", ITERATIONS))
    except (ValueError, KeyError, TypeError, base64.binascii.Error) as e:
        print(f"File kho mã hoá không đúng định dạng: {e}")
        return None

    try:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=muoi,
            iterations=so_vong,
        )
        khoa = kdf.derive(_lay_mat_khau())
        ban_ro = AESGCM(khoa).decrypt(nonce, ban_ma, None)
        du_lieu = json.loads(ban_ro.decode("utf-8"))
    except Exception as e:  # noqa: BLE001 - sai mật khẩu / file hỏng
        print(f"Giải mã kho thất bại: {e}")
        return None

    # Kho có thể là dict {"accounts": [...]} hoặc list thẳng [...].
    if isinstance(du_lieu, dict):
        danh_sach = du_lieu.get("accounts") or du_lieu.get("data") or []
    elif isinstance(du_lieu, list):
        danh_sach = du_lieu
    else:
        print("Kho giải mã xong nhưng không đúng cấu trúc danh sách acc.")
        return None
    if not isinstance(danh_sach, list):
        print("Kho giải mã xong nhưng không đúng cấu trúc danh sách acc.")
        return None
    return danh_sach


# ---------------------------------------------------------------------------
# Chuẩn hoá chuỗi: không phân biệt hoa/thường, không dấu
# ---------------------------------------------------------------------------
def chuan_hoa(chuoi):
    """Hạ về chữ thường, bỏ dấu tiếng Việt (đ/Đ -> d) để tìm không dấu."""
    if chuoi is None:
        return ""
    chuoi = str(chuoi).lower().replace("đ", "d")
    chuoi = unicodedata.normalize("NFD", chuoi)
    return "".join(c for c in chuoi if unicodedata.category(c) != "Mn")


def dinh_dang_gia(gia):
    """18.000đ — giá hiển thị có dấu chấm phân cách hàng nghìn."""
    try:
        return f"{int(gia):,}".replace(",", ".") + "đ"
    except (TypeError, ValueError):
        return str(gia)


# ---------------------------------------------------------------------------
# Tìm kiếm
# ---------------------------------------------------------------------------
def tim_kiem(danh_sach, ma=None, rank=None, skin=None,
             gia_min=None, gia_max=None, loai=None):
    """Lọc acc theo các tiêu chí (tiêu chí nào None/rỗng thì bỏ qua).

    loai: 'random' | 'info' | 'white' | 'all' | None.
      - None (mặc định, không chọn): chỉ tìm acc random + sẵn thông tin
        (info), KHÔNG gồm acc trắng (white).
      - 'all': tìm tất cả các loại (random + info + white).
      - 'random' / 'info' / 'white': chỉ tìm đúng loại đó.
    Kết quả sắp xếp theo giá tăng dần.
    """
    ma_c = chuan_hoa(ma) if ma else ""
    rank_c = chuan_hoa(rank) if rank else ""
    skin_c = chuan_hoa(skin) if skin else ""
    loai_c = (loai or "").strip().lower()
    if loai_c in ("", "default"):
        loai_cho_phep = {"random", "info"}   # mặc định: random + info
    elif loai_c == "all":
        loai_cho_phep = None                 # tất cả các loại
    else:
        loai_cho_phep = {loai_c}             # chỉ đúng loại đã chọn

    ket_qua = []
    for acc in danh_sach:
        if not isinstance(acc, dict):
            continue
        if ma_c and ma_c not in chuan_hoa(acc.get("code", "")):
            continue
        if rank_c and rank_c not in chuan_hoa(acc.get("rank", "")):
            continue
        if skin_c:
            noi_dung = (str(acc.get("rare_skins", "")) + " "
                        + str(acc.get("description", "")))
            if skin_c not in chuan_hoa(noi_dung):
                continue
        try:
            gia = int(acc.get("price", 0))
        except (TypeError, ValueError):
            gia = 0
        if gia_min is not None and gia < gia_min:
            continue
        if gia_max is not None and gia > gia_max:
            continue
        if loai_cho_phep is not None:
            if str(acc.get("kind", "")).strip().lower() not in loai_cho_phep:
                continue
        ket_qua.append(acc)
    ket_qua.sort(key=lambda a: _gia_sap_xep(a))
    return ket_qua


def _gia_sap_xep(acc):
    try:
        return int(acc.get("price", 0))
    except (TypeError, ValueError):
        return 0


# ---------------------------------------------------------------------------
# Hiển thị kết quả
# ---------------------------------------------------------------------------
def _cat(chuoi, do_dai):
    chuoi = str(chuoi or "")
    return chuoi if len(chuoi) <= do_dai else chuoi[:do_dai - 3] + "..."


def _ho_tro_ansi():
    """Terminal có hỗ trợ mã màu ANSI không (để in đậm mã acc)."""
    if not sys.stdout.isatty():
        return False
    if os.environ.get("TERM") == "dumb":
        return False
    return True


def _in_dam(chuoi):
    """In đậm chuỗi bằng ANSI (chỉ khi terminal hỗ trợ, nếu không giữ nguyên).

    Chuỗi phải được căn lề TRƯỚC khi đưa vào đây để mã ANSI không làm
    lệch độ rộng cột.
    """
    if _ho_tro_ansi():
        return f"\x1b[1m{chuoi}\x1b[0m"
    return chuoi


def hien_thi_ket_qua(ket_qua):
    if not ket_qua:
        print("Không tìm thấy acc nào.")
        return
    tong = len(ket_qua)
    hien = ket_qua[:SO_DONG_TOI_DA]
    print(f"\nTìm thấy {tong:,} acc (sắp xếp theo giá tăng dần):".replace(",", "."))
    print("-" * 118)
    print(f"{'Mã':<10} | {'Loại':<7} | {'Rank':<12} | {'Giá':>10} | "
          f"{'Skins':>6} | {'Skin hiếm':<40}")
    print("-" * 118)
    for acc in hien:
        # Mã acc luôn ở cột đầu tiên, in đậm (nếu terminal hỗ trợ ANSI)
        # để dễ nhìn và dễ copy.
        ma = str(acc.get('code', ''))
        print(f"{_in_dam(f'{ma:<10}')} | "
              f"{str(acc.get('kind', '')):<7} | "
              f"{_cat(acc.get('rank', ''), 12):<12} | "
              f"{dinh_dang_gia(acc.get('price', 0)):>10} | "
              f"{str(acc.get('skins', '')):>6} | "
              f"{_cat(acc.get('rare_skins', ''), 40):<40}")
    print("-" * 118)
    if tong > SO_DONG_TOI_DA:
        print(f"Chỉ hiển thị {SO_DONG_TOI_DA} acc đầu tiên, "
              f"còn {tong - SO_DONG_TOI_DA:,} acc nữa. "
              "Hãy thu hẹp điều kiện tìm để xem hết.".replace(",", "."))


# ---------------------------------------------------------------------------
# Nhập liệu
# ---------------------------------------------------------------------------
def nhap_chuoi(nhan):
    return input(nhan).strip()


def nhap_gia(nhan):
    """Nhập giá: để trống = không giới hạn. Chấp nhận 18000 hoặc 18.000."""
    while True:
        gia_tri = input(nhan).strip().replace(".", "").replace(",", "")
        if gia_tri == "":
            return None
        try:
            gia = int(gia_tri)
        except ValueError:
            print("Giá không hợp lệ, hãy nhập số (ví dụ: 18000) hoặc để trống.")
            continue
        if gia < 0:
            print("Giá không được âm.")
            continue
        return gia


def chon_loai(mac_dinh="all"):
    """Hỏi user chọn loại acc.

    mac_dinh: giá trị trả về khi user để trống hoặc chọn 4 (Tất cả).
      - Menu "Lọc theo loại" (mục 5): mac_dinh="all" (mặc định là tất cả).
      - Menu "Tìm kết hợp" (mục 6): truyền mac_dinh=None để để trống
        nghĩa là mặc định random + info (không gồm acc trắng).
    """
    print("Loại acc: 1. Random   2. Sẵn thông tin (info)   "
          "3. Acc trắng (white)   4. Tất cả")
    if mac_dinh is None:
        nhan = "Chọn (1-4, để trống = mặc định random + info): "
    else:
        nhan = "Chọn (1-4, mặc định 4): "
    lua = input(nhan).strip()
    return {"1": "random", "2": "info", "3": "white",
            "4": "all"}.get(lua, mac_dinh)


# ---------------------------------------------------------------------------
# Menu chính
# ---------------------------------------------------------------------------
def in_menu():
    print("\n===== TÌM KIẾM KHO ACC LIÊN QUÂN =====")
    print("1. Tìm theo mã acc (ví dụ: LQ1052 hoặc LQ10)")
    print("2. Tìm theo rank (ví dụ: Kim Cương)")
    print("3. Tìm theo tên skin (ví dụ: Tulen)")
    print("4. Tìm theo khoảng giá")
    print("5. Lọc theo loại (random / info / white / tất cả)")
    print("6. Tìm kết hợp (mã + rank + skin + giá + loại)")
    print("7. Làm mới kho từ GitHub")
    print("8. Thoát")
    print("Mặc định: chỉ tìm acc random + sẵn thông tin (KHÔNG gồm acc trắng).")
    print("---------------------------------------")


def main():
    # Windows: ép stdout sang UTF-8 để hiển thị tiếng Việt có dấu.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    if not _nap_thu_vien_ma_hoa():
        sys.exit(1)

    du_lieu_ma_hoa = tai_kho()
    if du_lieu_ma_hoa is None:
        print("Không tải được kho và không có cache. Thoát.")
        sys.exit(1)

    danh_sach = giai_ma_kho(du_lieu_ma_hoa)
    if danh_sach is None:
        sys.exit(1)
    print(f"Đã nạp kho: {len(danh_sach):,} acc.".replace(",", "."))

    while True:
        in_menu()
        lua_chon = input("Chọn (1-8): ").strip()

        if lua_chon == "1":
            ma = nhap_chuoi("Nhập mã acc (đầy đủ hoặc một phần): ")
            if not ma:
                print("Chưa nhập mã acc.")
                continue
            hien_thi_ket_qua(tim_kiem(danh_sach, ma=ma))

        elif lua_chon == "2":
            rank = nhap_chuoi("Nhập rank (ví dụ: Kim Cương): ")
            if not rank:
                print("Chưa nhập rank.")
                continue
            hien_thi_ket_qua(tim_kiem(danh_sach, rank=rank))

        elif lua_chon == "3":
            skin = nhap_chuoi("Nhập tên skin (ví dụ: Tulen): ")
            if not skin:
                print("Chưa nhập tên skin.")
                continue
            hien_thi_ket_qua(tim_kiem(danh_sach, skin=skin))

        elif lua_chon == "4":
            print("Để trống một đầu nếu không muốn giới hạn đầu đó.")
            gia_min = nhap_gia("Giá thấp nhất (đ): ")
            gia_max = nhap_gia("Giá cao nhất (đ): ")
            if (gia_min is not None and gia_max is not None
                    and gia_min > gia_max):
                print("Giá thấp nhất lớn hơn giá cao nhất, "
                      "đã tự đổi chỗ hai giá trị.")
                gia_min, gia_max = gia_max, gia_min
            hien_thi_ket_qua(tim_kiem(danh_sach,
                                      gia_min=gia_min, gia_max=gia_max))

        elif lua_chon == "5":
            loai = chon_loai()
            hien_thi_ket_qua(tim_kiem(danh_sach, loai=loai))

        elif lua_chon == "6":
            print("Tìm kết hợp — để trống tiêu chí nào không cần dùng.")
            ma = nhap_chuoi("Mã acc: ")
            rank = nhap_chuoi("Rank: ")
            skin = nhap_chuoi("Tên skin: ")
            gia_min = nhap_gia("Giá thấp nhất (đ): ")
            gia_max = nhap_gia("Giá cao nhất (đ): ")
            loai = chon_loai(mac_dinh=None)   # để trống = random + info
            if (gia_min is not None and gia_max is not None
                    and gia_min > gia_max):
                gia_min, gia_max = gia_max, gia_min
            hien_thi_ket_qua(tim_kiem(
                danh_sach, ma=ma or None, rank=rank or None,
                skin=skin or None, gia_min=gia_min, gia_max=gia_max,
                loai=loai))

        elif lua_chon == "7":
            du_lieu_moi = tai_kho(buoc_lam_moi=True)
            if du_lieu_moi is None:
                print("Làm mới thất bại, vẫn dùng kho cũ.")
                continue
            danh_sach_moi = giai_ma_kho(du_lieu_moi)
            if danh_sach_moi is None:
                print("Kho mới giải mã lỗi, vẫn dùng kho cũ.")
                continue
            danh_sach = danh_sach_moi
            print(f"Đã làm mới kho: {len(danh_sach):,} acc.".replace(",", "."))

        elif lua_chon == "8":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, hãy chọn từ 1 đến 8.")


if __name__ == "__main__":
    main()
