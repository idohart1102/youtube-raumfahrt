Phiên Opus 5.5 High: `ke-hoach-chuong` + `minh-hoa` cho chương **ch03** của tập E006 (Gemini 6A & 7).

## 1. Đầu vào (CHỈ đọc các file dưới đây, không mở toàn bộ edl.json/gates.jsonl/log.md)
- `episodes/E006_gemini6-7/qa/packs/ke-hoach-chuong_ch03.md`
- `episodes/E006_gemini6-7/qa/packs/minh-hoa_ch03.md`
- Xem trực tiếp mọi trang ảnh ứng viên trong `episodes/E006_gemini6-7/qa/candidates/ch03/page_*.jpg`

## 2. Luật cứng riêng cho ch03
- **Mở chương**: cảnh đầu tiên (`at: "ch03_1"`) là cảnh tư liệu thật đủ dài cho tên chương (≥ 3.5 s).
- **Thanh dòng thời gian chương (`chapter_bar`)**: BẮT BUỘC khai `chapter_bar: {"left": "...", "right": "..."}` (vd `"09:54 Uhr · 12. Dez."` → `"11:33 Uhr · Ausstieg"`).
- **Thẻ thông tin A+B (`infocard`)**: mốc thời gian quan trọng, nhân vật mới lần đầu (nếu có), thiết bị (ghế phóng / áp lực 20 g nếu là thẻ craft đúng `facts.md`); ≤ 10 chữ, ngăn bằng `" · "`, `dur: 3.5` gọn trong cảnh; không đặt lên 0–3.2 s đầu chương; cảnh có `infocard` không có `caption`. Trần 4 lớp chữ/phút.
- **Minh họa**: 2 đoạn minh họa trong `ch03` (`kind: "illus"`), dùng asset PNG nền trong (nền 9router `role: "bg"` + chủ thể ảnh thật cắt nền/9router có ref), `illus.layers` tọa độ 0..1, `illus.items` pixel 1920×1080, mọi số có trong `facts.md` hoặc khai `num_ok`. Khối minh họa liền ≤ 30 s.
- **Nhịp cảnh & tư liệu**: cấm < 1 s; ≤ 3 cảnh < 2 s liền nhau; clip ≤ 12 s, ảnh tĩnh ≤ 10 s; tránh cắt A-B-A cùng cảnh danh mục trong 120 s; không dùng lại đoạn clip đã dùng. Kiểm góc cắt mặt người (`anchor`).
- **Âm thanh**: `music` đổi bài hợp cao trào bệ phóng (vd `tension/cinematic-in-battery.mp3`, `tension/dark-pulse-the-empty-moons-of-jupiter.mp3`, có thể đặt `mute` 1 s trước cú lật lớn) và đặt ≥ 4 `sfx` (`subhit`, `whoosh`, `clunk`) để đảm bảo mật độ SFX ≥ 1/phút.

## 3. Đầu ra (KHÔNG sửa edl.json hay images.yaml chung!)
Ghi kết quả vào đúng 1 file JSON: `episodes/E006_gemini6-7/qa/edl_ch03.json` theo cấu trúc:
```json
{
  "chapter": "ch03",
  "chapter_bar": {"left": "...", "right": "..."},
  "scenes": [ ... ],
  "music": [ ... ],
  "sfx": [ ... ],
  "images_needed": [
    {
      "id": "M31",
      "origin": "ai | real_cutout",
      "file": "media/images/M31_....png",
      "role": "bg | subject",
      "prompt": "...",
      "refs": ["media/raw/..."],
      "cutout_cmd": "...",
      "facts": ["F..."],
      "scene_id": "s_ch03_..."
    }
  ]
}
```
Dùng prefix ID ảnh `M31, M32...` cho ch03 (tránh trùng chương khác). Không chạy `gen_images.py`. Không commit. Trả `worker_done`.
