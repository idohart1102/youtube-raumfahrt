Phiên Opus 5.5 High: `ke-hoach-chuong` cho chương **ch07** (Chương kết) của tập E006 (Gemini 6A & 7). (ch07 có 0 đoạn minh họa.)

## 1. Đầu vào (CHỈ đọc các file dưới đây, không mở toàn bộ edl.json/gates.jsonl/log.md)
- `episodes/E006_gemini6-7/qa/packs/ke-hoach-chuong_ch07.md`
- Xem trực tiếp mọi trang ảnh ứng viên trong `episodes/E006_gemini6-7/qa/candidates/ch07/page_*.jpg`

## 2. Luật cứng riêng cho ch07
- **Mở chương**: cảnh đầu tiên (`at: "ch07_1"`) là cảnh tư liệu thật đủ dài cho tên chương (≥ 3.5 s).
- **Thanh dòng thời gian chương (`chapter_bar`)**: BẮT BUỘC khai `chapter_bar: {"left": "...", "right": "..."}` (vd `"1968 · Apollo 7 & 8"` → `"Vermächtnis"`).
- **Thẻ thông tin A+B (`infocard`)**: mốc Apollo 7/8/10 (1968–1969) hoặc thẻ nhân vật/tàu nếu mới; ≤ 10 chữ, ngăn bằng `" · "`, `dur: 3.5` gọn trong cảnh; không đặt lên 0–3.2 s đầu chương; cảnh có `infocard` không có `caption`. Trần 4 lớp chữ/phút.
- **Nhịp cảnh & tư liệu**: cấm < 1 s; ≤ 3 cảnh < 2 s liền nhau; clip ≤ 12 s, ảnh tĩnh ≤ 10 s; tránh cắt A-B-A cùng cảnh danh mục trong 120 s; mỗi đoạn clip dùng 1 lần. Kiểm góc cắt mặt người (`anchor`). Ảnh tĩnh dùng `motion: "auto"` (hoặc hướng hợp nội dung).
- **Âm thanh**: `music` đổi bài hợp đoạn kết lắng đọng/hùng tráng (vd `hopeful/restrained-beyond.mp3` hoặc `calm/reflective-pulsar.mp3`) và đặt ≥ 2 `sfx` (`subhit`, `whoosh`) để đảm bảo mật độ SFX ≥ 1/phút.

## 3. Đầu ra (KHÔNG sửa edl.json hay images.yaml chung!)
Ghi kết quả vào đúng 1 file JSON: `episodes/E006_gemini6-7/qa/edl_ch07.json` theo cấu trúc:
```json
{
  "chapter": "ch07",
  "chapter_bar": {"left": "...", "right": "..."},
  "scenes": [ ... ],
  "music": [ ... ],
  "sfx": [ ... ],
  "images_needed": []
}
```
Không commit. Trả `worker_done`.
