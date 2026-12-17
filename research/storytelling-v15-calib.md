# Đo thực nghiệm & hiệu chỉnh Storytelling v1.5 (Mục 6.5)

- **Ngày đo:** 2026-12-17
- **Phiên bản lõi:** `space-studio-core v1.5.0` (`storytelling_v15.py` + `script_check.py`)
- **Phạm vi đo:** 3 kịch bản thật (chạy chỉ đọc trên bản sao tạm trong `/tmp`, không chạm `episodes/`):
  - **E011 DE** (`E011_voyager1-lichttag/script.de.md`)
  - **E012 DE** (`E012_starliner-iss/script.de.md`)
  - **E001 EN** (`E001_apollo-12-lightning/script.en.md`)

## 1. Bảng số đo & đối chiếu v1.4.0 vs v1.5.0

| Tập | Số câu (ngoài RT) | TB chữ/câu | CV (tham chiếu) | ≤ 5 chữ | Mở liên từ | Mốc ngày lịch / mở ngày | Câu dài (>22 DE / >25 EN) | Cảnh báo v1.5 (đưa Neon) | `self_fix` | Thời gian `script_check.py` | Lỗi chặn v1.4.0 → v1.5.0 | Kết luận khớp v1.4.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **E011 DE** | 277 | 9,8 | 0,41 (≈ 0,35) | 15% (≤ 15%) | 16% (≤ 12%) | 24 / 5 | 1 | 32 (≤ 60, cắt 0) | 28 | 239 ms (< 1 s) | 0 → 0 (**+0 errs**) | ĐẠT = ĐẠT |
| **E012 DE** | 298 | 9,2 | 0,48 (≈ 0,35) | 21% (≤ 15%) | 12% (≤ 12%) | 33 / 6 | 2 | 51 (≤ 60, cắt 0) | 44 | 235 ms (< 1 s) | 1 → 1 (**+0 errs**) | KHÔNG ĐẠT = KHÔNG ĐẠT |
| **E001 EN** | 218 | 10,5 | 0,48 (≈ 0,33) | 18% (≤ 12%) | 11% (≤ 10%) | 4 / 1 | 2 | 20 (≤ 60, cắt 0) | 14 | 193 ms (< 1 s) | 0 → 0 (**+0 errs**) | ĐẠT = ĐẠT |

## 2. Phân bố cảnh báo theo mã (tổng hits thô)

| Tập | `L0` | `L1` | `L2` | `L3` | `L4` | `AI-03` | `AI-06` | `AI-06o` | `AI-06s` | `AI-07` | `AI-08` | `AI-09` | `AI-10` | `AI-11` | `AI-14` | `AI-15` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **E011 DE** | 25 | 0 | 5 | 0 | 0 | 0 | 3 | 1 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| **E012 DE** | 34 | 0 | 3 | 1 | 2 | 1 | 6 | 1 | 7 | 2 | 1 | 0 | 0 | 1 | 1 | 0 |
| **E001 EN** | 0 | 2 | 5 | 0 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 4 | 0 | 2 | 0 | 0 |

Ghi chú vùng thời gian thực (tự nhận):
- **E012 DE:** máy tự nhận đúng chương *Calypso fliegt allein* (9% số từ).
- **E011 DE / E001 EN:** không có chương thỏa đồng thời `≥ 2` mốc đồng hồ định dạng giờ/MET và `≥ 60%` câu `≤ 12` chữ.

## 3. Lỗi thực tế phát hiện & đã vá trước khi đóng tag `v1.5.0`

1. **Header ghi chú A.11 phía trên dòng `---` bị đọc thành lời thoại:**
   - Phát hiện ở lần chạy đầu trên E011 DE và E001 EN: khối đầu file `script.de.md` / `script.en.md` (ghi chú kiểu cấu trúc, thang câu hỏi, lời hứa phía trên dòng `---`, vốn bị `rz.parse_script()` bỏ qua) bị `storytelling_v15.parse()` đọc thành câu thoại, làm nhảy `CV` lên 1,06 (E011) và bắn cảnh báo giả `L1`/`L2`/`L4` ở dòng 2–3.
   - **Đã vá:** trong `storytelling_v15.parse()`, xóa trống các dòng tới hết dòng `---` đầu tiên (giữ nguyên đánh số dòng 1-based cho `~dòng N`), khớp 100% với `rz.parse_script()`.
   - **Test hồi quy mới:** `test_a11_header_before_hr_ignored_and_lines_preserved` trong `core/tests/test_storytelling_v15.py`.

2. **Ngoại lệ L0 > 5 mốc ngày lịch (Sếp duyệt 2026-12-17):**
   - Đã cập nhật thông điệp cảnh báo mềm `L0` từ mốc thứ 6 (tập ngắn: thứ 5) ghi rõ: *"vượt trần mặc định — chỉ giữ nếu là mốc bản lề đặc biệt quan trọng cần biết chính xác (ngoại lệ L0), ngược lại đổi sang khoảng cách tương đối + thẻ Cấp 2"*.
   - **Test hồi quy:** `test_year_chain_and_date_cap` kiểm cả tập chuẩn (`≤ 5`) và tập ngắn (`≤ 4`).

## 4. Kết luận nghiệm thu Mục 6.5 & 6.6

- **0 `errs` mới** so với `v1.4.0` trên cả 3 tập thật; kết luận ĐẠT/KHÔNG ĐẠT khớp 100%.
- Thời gian chạy toàn bộ `script_check.py`: **193–239 ms** (đạt mục tiêu `< 1 s`).
- Số cảnh báo gửi Neon High: **20–51** (đạt mục tiêu `≤ 60`, không cắt bỏ mục nào).
- Ngưỡng tham chiếu `cv_min` (0,35 DE / 0,33 EN) giữ làm số đo tham chiếu, không cảnh báo, không trừ điểm; sẽ tiếp tục rà tỷ lệ Neon `bỏ:` sau 3 tập áp dụng thật (`E013–E015` DE, `E002–E004` EN).
