Phiên Opus 5.5 High: `ke-hoach-chuong` + `minh-hoa` cho chương **ch04** của tập E006 (Gemini 6A & 7).

## 1. Đầu vào (CHỈ đọc các file dưới đây, không mở toàn bộ edl.json/gates.jsonl/log.md)
- `episodes/E006_gemini6-7/qa/packs/ke-hoach-chuong_ch04.md`
- `episodes/E006_gemini6-7/qa/packs/minh-hoa_ch04.md`
- Xem trực tiếp mọi trang ảnh ứng viên trong `episodes/E006_gemini6-7/qa/candidates/ch04/page_*.jpg`

## 2. Luật cứng riêng cho ch04
- **Mở chương**: cảnh đầu tiên (`at: "ch04_1"`) là cảnh tư liệu thật đủ dài cho tên chương (≥ 3.5 s).
- **Thanh dòng thời gian chương (`chapter_bar`)**: BẮT BUỘC khai `chapter_bar: {"left": "...", "right": "..."}` (vd `"12.–13. Dezember 1965"` → `"Ursache geklärt"`).
- **Thẻ thông tin A+B (`infocard`)**: mốc thời gian/địa điểm, thiết bị (phích cắm đuôi / nắp chắn bụi / bộ sinh khí nếu đúng `facts.md`); ≤ 10 chữ, ngăn bằng `" · "`, `dur: 3.5` gọn trong cảnh; không đặt lên 0–3.2 s đầu chương; cảnh có `infocard` không có `caption`. Trần 4 lớp chữ/phút.
- **Minh họa**: `ch04` có 7 đoạn minh họa (`kind: "illus"`) — **CỰC KỲ CHÚ Ý**: luật cứng quy định **khối minh họa liền tối đa 30 giây**! Hãy xen kẽ tư liệu thật hoặc chia khối minh họa hợp lý sao cho KHÔNG có khối minh họa liên tiếp nào vượt quá 30 giây! Mỗi cảnh minh họa dùng asset PNG nền trong (`role: "bg"` 9router + `role: "subject"` ảnh thật cắt nền/9router có ref), `illus.layers` tọa độ 0..1, `illus.items` pixel 1920×1080, mọi số trong `facts.md` hoặc khai `num_ok`.
- **Nhịp cảnh & tư liệu**: cấm < 1 s; ≤ 3 cảnh < 2 s liền nhau; clip ≤ 12 s, ảnh tĩnh ≤ 10 s; tránh cắt A-B-A cùng cảnh danh mục trong 120 s; lưu ý `ch04_11` chia mốc F02 `35:27-35:32` không trùng `ch02_5` (`35:20-35:27`).
- **Âm thanh**: `music` đổi bài hợp màu điều tra kỹ thuật (vd `mystery/space-ambient-event-horizon.mp3`, `mystery/space-ambient-aether.mp3`) và đặt ≥ 3–4 `sfx` (`subhit`, `whoosh`, `clunk`) để đảm bảo mật độ SFX ≥ 1/phút.

## 3. Đầu ra (KHÔNG sửa edl.json hay images.yaml chung!)
Ghi kết quả vào đúng 1 file JSON: `episodes/E006_gemini6-7/qa/edl_ch04.json` theo cấu trúc:
```json
{
  "chapter": "ch04",
  "chapter_bar": {"left": "...", "right": "..."},
  "scenes": [ ... ],
  "music": [ ... ],
  "sfx": [ ... ],
  "images_needed": [
    {
      "id": "M41",
      "origin": "ai | real_cutout",
      "file": "media/images/M41_....png",
      "role": "bg | subject",
      "prompt": "...",
      "refs": ["media/raw/..."],
      "cutout_cmd": "...",
      "facts": ["F..."],
      "scene_id": "s_ch04_..."
    }
  ]
}
```
Dùng prefix ID ảnh `M41, M42...` cho ch04 (tránh trùng chương khác). Không chạy `gen_images.py`. Không commit. Trả `worker_done`.
