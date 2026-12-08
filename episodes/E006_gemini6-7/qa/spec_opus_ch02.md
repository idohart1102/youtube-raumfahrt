Phiên Opus 5.5 High: `ke-hoach-chuong` cho chương **ch02** của tập E006 (Gemini 6A & 7). (ch02 có 0 đoạn minh họa.)

## 1. Đầu vào (CHỈ đọc các file dưới đây, không mở toàn bộ edl.json/gates.jsonl/log.md)
- `episodes/E006_gemini6-7/qa/packs/ke-hoach-chuong_ch02.md`
- Xem trực tiếp mọi trang ảnh ứng viên trong `episodes/E006_gemini6-7/qa/candidates/ch02/page_*.jpg`

## 2. Luật cứng riêng cho ch02
- **Mở chương**: cảnh đầu tiên (`at: "ch02_1"`) là cảnh tư liệu thật đủ dài cho tên chương (≥ 3.5 s).
- **Thanh dòng thời gian chương (`chapter_bar`)**: BẮT BUỘC khai `chapter_bar: {"left": "...", "right": "..."}` (vd `"4. Dezember 1965"` → `"12. Dezember 1965"`).
- **Thẻ thông tin A+B (`infocard`)**: Frank Borman & Jim Lovell (nhân vật lần đầu lên hình, tuổi/vai trò đúng `facts.md`), mốc phóng Gemini 7 (`4. Dezember 1965`), tàu/thiết bị nếu mới; ≤ 10 chữ, ngăn bằng `" · "`, `dur: 3.5` gọn trong cảnh; không đặt lên đầu cảnh mở chương 0–3.2 s; cảnh có `infocard` không có `caption`. Trần 4 lớp chữ/phút.
- **Nhịp cảnh & tư liệu**: cấm < 1 s; ≤ 3 cảnh < 2 s liền nhau; clip ≤ 12 s, ảnh tĩnh ≤ 10 s; tránh cắt A-B-A cùng cảnh danh mục trong 120 s; mỗi đoạn clip dùng 1 lần. Kiểm góc cắt mặt người (`anchor`). Ảnh tĩnh dùng `motion: "auto"` (hoặc hướng hợp nội dung).
- **Âm thanh**: `music` đổi bài hợp cảm xúc chương (vd `neutral/bed-icelandic-arpeggios.mp3`, `calm/reflective-pulsar.mp3`, `tension/ambient-obon-fog.mp3`) và đặt ≥ 2–3 `sfx` (`subhit`, `whoosh`, `clunk`) để đảm bảo mật độ SFX ≥ 1/phút.

## 3. Đầu ra (KHÔNG sửa edl.json hay images.yaml chung!)
Ghi kết quả vào đúng 1 file JSON: `episodes/E006_gemini6-7/qa/edl_ch02.json` theo cấu trúc:
```json
{
  "chapter": "ch02",
  "chapter_bar": {"left": "...", "right": "..."},
  "scenes": [ ... ],
  "music": [ ... ],
  "sfx": [ ... ],
  "images_needed": []
}
```
Không commit. Trả `worker_done`.
