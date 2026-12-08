Phiên Opus 5.5 High: `ke-hoach-chuong` + `minh-hoa` cho chương **ch01** của tập E006 (Gemini 6A & 7).

## 1. Đầu vào (CHỈ đọc các file dưới đây, không mở toàn bộ edl.json/gates.jsonl/log.md)
- `episodes/E006_gemini6-7/qa/packs/ke-hoach-chuong_ch01.md`
- `episodes/E006_gemini6-7/qa/packs/minh-hoa_ch01.md`
- Xem trực tiếp mọi trang ảnh ứng viên trong `episodes/E006_gemini6-7/qa/candidates/ch01/page_*.jpg`

## 2. Luật cứng riêng cho ch01
- **Mở chương**: cảnh đầu tiên của `ch01` (`at: "ch01_1"`) là cảnh tư liệu thật đủ dài cho tên chương (≥ 3.5 s).
- **Thanh dòng thời gian chương (`chapter_bar`)**: BẮT BUỘC khai `chapter_bar: {"left": "...", "right": "..."}` ngắn gọn khớp mốc thời gian của `ch01` (vd `"25. Oktober 1965"` → `"28. Oktober 1965"`).
- **Thẻ thông tin A+B (`infocard`)**: nhân vật lần đầu lên hình (vd Guenter Wendt nếu xuất hiện), mốc thời gian/địa điểm, tàu/thiết bị; ≤ 10 chữ, ngăn bằng `" · "`, `dur: 3.5` gọn trong cảnh; cảnh có `infocard` không có `caption`; không đè tên chương (không đặt `infocard` ở đầu cảnh mở chương 0–3.2 s, có thể đặt `at: 3.5` hoặc ở cảnh thứ 2); không đè phụ đề tiếng gốc (`o01` có trong ch01 — không thẻ nhân vật khi phụ đề đang hiện tên người nói!). Trần 4 lớp chữ/phút.
- **Minh họa**: 2 đoạn minh họa trong `ch01` (`kind: "illus"`), dùng asset PNG nền trong (nền 9router `role: "bg"` + chủ thể ảnh thật cắt nền/9router có ref), `illus.layers` tọa độ 0..1, `illus.items` pixel 1920×1080, mọi số trong `facts.md` hoặc khai `num_ok`. Khối minh họa liền ≤ 30 s.
- **Nhịp cảnh**: cấm < 1 s; ≤ 3 cảnh < 2 s liền nhau; clip ≤ 12 s, ảnh tĩnh ≤ 10 s; tránh cắt A-B-A cùng cảnh danh mục trong 120 s; không dùng lại đoạn clip đã dùng. Kiểm góc cắt mặt người (`anchor`).
- **Âm thanh**: đề xuất `music` nếu đổi bài theo cú rẽ (từ thư viện `tension/ambient-drifting-memories.mp3`, `mystery/space-ambient-singularity.mp3`, `neutral/bed-laniakea.mp3`, v.v.) và đặt ≥ 2–3 `sfx` (`subhit`, `whoosh`, `clunk`, `quindar_in`/`quindar_out` cho `o01` nếu hợp) để đảm bảo mật độ SFX ≥ 1/phút.

## 3. Đầu ra (KHÔNG sửa edl.json hay images.yaml chung!)
Ghi kết quả vào đúng 1 file JSON: `episodes/E006_gemini6-7/qa/edl_ch01.json` theo cấu trúc:
```json
{
  "chapter": "ch01",
  "chapter_bar": {"left": "...", "right": "..."},
  "scenes": [ ... ],
  "music": [ ... ],
  "sfx": [ ... ],
  "images_needed": [
    {
      "id": "M02",
      "origin": "ai | real_cutout",
      "file": "media/images/M02_....png",
      "role": "bg | subject",
      "prompt": "...",
      "refs": ["media/raw/..."],
      "cutout_cmd": "...",
      "facts": ["F..."],
      "scene_id": "s_ch01_..."
    }
  ]
}
```
Dùng prefix ID ảnh `M11, M12...` cho ch01 (tránh trùng ch00 dùng `M01, M02...`). Không chạy `gen_images.py`. Không commit. Trả `worker_done`.
