Phiên Opus 5.5 High: `ke-hoach-chuong` + `minh-hoa` cho chương **ch05** của tập E006 (Gemini 6A & 7).

## 1. Đầu vào (CHỈ đọc các file dưới đây, không mở toàn bộ edl.json/gates.jsonl/log.md)
- `episodes/E006_gemini6-7/qa/packs/ke-hoach-chuong_ch05.md`
- `episodes/E006_gemini6-7/qa/packs/minh-hoa_ch05.md`
- Xem trực tiếp mọi trang ảnh ứng viên trong `episodes/E006_gemini6-7/qa/candidates/ch05/page_*.jpg`

## 2. Luật cứng riêng cho ch05
- **Mở chương**: cảnh đầu tiên (`at: "ch05_1"`) là cảnh tư liệu thật đủ dài cho tên chương (≥ 3.5 s).
- **Thanh dòng thời gian chương (`chapter_bar`)**: BẮT BUỘC khai `chapter_bar: {"left": "...", "right": "..."}` (vd `"15. Dez. · 08:37 Uhr"` → `"14:33 Uhr · 30 cm"`).
- **Thẻ thông tin A+B (`infocard`)**: mốc phóng 15/12, khoảng cách 30 cm / hội ngộ, nhân vật Chris Kraft nếu lần đầu xuất hiện rõ; ≤ 10 chữ, ngăn bằng `" · "`, `dur: 3.5` gọn trong cảnh; không đặt lên 0–3.2 s đầu chương; không đè phụ đề tiếng gốc (`o02` trong ch05 — không thẻ nhân vật khi phụ đề đang hiện tên người nói!); cảnh có `infocard` không có `caption`. Trần 4 lớp chữ/phút.
- **Minh họa**: 2 đoạn minh họa trong `ch05` (`kind: "illus"`, quỹ đạo đuổi kịp / hội ngộ), dùng asset PNG nền trong (`role: "bg"` 9router + `role: "subject"` ảnh thật cắt nền/9router có ref), `illus.layers` tọa độ 0..1, `illus.items` pixel 1920×1080, mọi số trong `facts.md` hoặc khai `num_ok`. Khối minh họa liền ≤ 30 s.
- **Nhịp cảnh & tư liệu**: cấm < 1 s; ≤ 3 cảnh < 2 s liền nhau; clip ≤ 12 s, ảnh tĩnh ≤ 10 s; tránh cắt A-B-A cùng cảnh danh mục trong 120 s; mỗi đoạn clip dùng 1 lần. Kiểm góc cắt mặt người (`anchor`).
- **Âm thanh**: `music` đổi bài hợp cảm xúc phóng thành công → hội ngộ hùng tráng (vd `tension/cinematic-risen.mp3`, `hopeful/ambient-spaghettification.mp3` hoặc `hopeful/restrained-beyond.mp3`, đặt `mute` 1 s trước khoảnh khắc áp sát 30 cm!) và đặt ≥ 4 `sfx` (`subhit`, `whoosh`, `quindar_in`/`quindar_out` cho `o02`) để đảm bảo mật độ SFX ≥ 1/phút.

## 3. Đầu ra (KHÔNG sửa edl.json hay images.yaml chung!)
Ghi kết quả vào đúng 1 file JSON: `episodes/E006_gemini6-7/qa/edl_ch05.json` theo cấu trúc:
```json
{
  "chapter": "ch05",
  "chapter_bar": {"left": "...", "right": "..."},
  "scenes": [ ... ],
  "music": [ ... ],
  "sfx": [ ... ],
  "images_needed": [
    {
      "id": "M51",
      "origin": "ai | real_cutout",
      "file": "media/images/M51_....png",
      "role": "bg | subject",
      "prompt": "...",
      "refs": ["media/raw/..."],
      "cutout_cmd": "...",
      "facts": ["F..."],
      "scene_id": "s_ch05_..."
    }
  ]
}
```
Dùng prefix ID ảnh `M51, M52...` cho ch05. Không chạy `gen_images.py`. Không commit. Trả `worker_done`.
