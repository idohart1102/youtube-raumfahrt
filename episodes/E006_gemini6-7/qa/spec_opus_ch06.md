Phiên Opus 5.5 High: `ke-hoach-chuong` + `minh-hoa` cho chương **ch06** của tập E006 (Gemini 6A & 7).

## 1. Đầu vào (CHỈ đọc các file dưới đây, không mở toàn bộ edl.json/gates.jsonl/log.md)
- `episodes/E006_gemini6-7/qa/packs/ke-hoach-chuong_ch06.md`
- `episodes/E006_gemini6-7/qa/packs/minh-hoa_ch06.md`
- Xem trực tiếp mọi trang ảnh ứng viên trong `episodes/E006_gemini6-7/qa/candidates/ch06/page_*.jpg`

## 2. Luật cứng riêng cho ch06
- **Mở chương**: cảnh đầu tiên (`at: "ch06_1"`) là cảnh tư liệu thật đủ dài cho tên chương (≥ 3.5 s).
- **Thanh dòng thời gian chương (`chapter_bar`)**: BẮT BUỘC khai `chapter_bar: {"left": "...", "right": "..."}` (vd `"16. Dez. · Jingle Bells"` → `"18. Dez. · 14 Tage"`).
- **Thẻ thông tin A+B (`infocard`)**: mốc hạ cánh 16/12 & 18/12, tàu USS Wasp / harmonica Little Lady nếu mới; ≤ 10 chữ, ngăn bằng `" · "`, `dur: 3.5` gọn trong cảnh; không đặt lên 0–3.2 s đầu chương; không đè phụ đề tiếng gốc (`o03` Jingle Bells trong ch06 — không thẻ nhân vật khi phụ đề đang hiện tên người nói!); cảnh có `infocard` không có `caption`. Trần 4 lớp chữ/phút.
- **Minh họa**: 2 đoạn minh họa trong `ch06` (`kind: "illus"`), dùng asset PNG nền trong (`role: "bg"` 9router + `role: "subject"` ảnh thật cắt nền/9router có ref), `illus.layers` tọa độ 0..1, `illus.items` pixel 1920×1080, mọi số trong `facts.md` hoặc khai `num_ok`. Khối minh họa liền ≤ 30 s.
- **Nhịp cảnh & tư liệu**: cấm < 1 s; ≤ 3 cảnh < 2 s liền nhau; clip ≤ 12 s, ảnh tĩnh ≤ 10 s; tránh cắt A-B-A cùng cảnh danh mục trong 120 s; mỗi đoạn clip dùng 1 lần. Kiểm góc cắt mặt người (`anchor`).
- **Âm thanh**: `music` đổi bài hợp cảm xúc nhẹ nhàng/ấm áp/hạ cánh (vd `calm/reflective-natural-light.mp3`, `calm/reflective-red-shift.mp3`) và đặt ≥ 3 `sfx` (`whoosh`, `clunk`, `quindar_in`/`quindar_out` cho `o03`) để đảm bảo mật độ SFX ≥ 1/phút.

## 3. Đầu ra (KHÔNG sửa edl.json hay images.yaml chung!)
Ghi kết quả vào đúng 1 file JSON: `episodes/E006_gemini6-7/qa/edl_ch06.json` theo cấu trúc:
```json
{
  "chapter": "ch06",
  "chapter_bar": {"left": "...", "right": "..."},
  "scenes": [ ... ],
  "music": [ ... ],
  "sfx": [ ... ],
  "images_needed": [
    {
      "id": "M61",
      "origin": "ai | real_cutout",
      "file": "media/images/M61_....png",
      "role": "bg | subject",
      "prompt": "...",
      "refs": ["media/raw/..."],
      "cutout_cmd": "...",
      "facts": ["F..."],
      "scene_id": "s_ch06_..."
    }
  ]
}
```
Dùng prefix ID ảnh `M61, M62...` cho ch06. Không chạy `gen_images.py`. Không commit. Trả `worker_done`.
