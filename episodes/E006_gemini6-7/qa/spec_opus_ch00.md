Phiên Opus 5.5 High: `ke-hoach-chuong` + `minh-hoa` cho chương **ch00** (Hook mở đầu) của tập E006 (Gemini 6A & 7).

## 1. Đầu vào (CHỈ đọc các file dưới đây, không mở toàn bộ edl.json/gates.jsonl/log.md)
- `episodes/E006_gemini6-7/qa/packs/ke-hoach-chuong_ch00.md`
- `episodes/E006_gemini6-7/qa/packs/minh-hoa_ch00.md`
- Xem trực tiếp mọi trang ảnh ứng viên trong `episodes/E006_gemini6-7/qa/candidates/ch00/page_*.jpg`
- Đọc nhanh `core/remotion/src/types.ts` (nếu cần xác nhận tên trường `illus`, `infocard`, `scene`).

## 2. Luật cứng riêng cho ch00 (phải tuân thủ 100%)
- **Cảnh mở (scene đầu tiên)**: BẮT BUỘC là ứng viên hạng 1 `H01` (`I01`, ảnh NASA S65-59967 tắt máy trên bệ 19, `year: 1965`, `motion: "in"` hoặc `"auto"`). **Cảnh mở sạch tuyệt đối**: KHÔNG có `caption`, KHÔNG có `infocard` trên cảnh mở!
- **Lần chuyển cảnh đầu tiên**: nằm trong **giây 5–8** (tính từ đầu tập, đặt mốc `at` của cảnh thứ 2 sao cho cảnh 1 dài khoảng 5.5–7.5 giây). Cảnh 1 và cảnh 2 phải khác cú máy.
- **Sa bàn chiều sâu trước 2:00**: `ch00_2` là cảnh `kind: "illus"`, khai `"depth": true`, dài **6–15 giây**, dùng asset PNG nền trong (nền 9router `role: "bg"`, chủ thể cắt nền từ ảnh thật `I14`/`I15` hoặc 9router có ref), Remotion lo chuyển động/mũi tên/nhãn SVG (`illus.layers` tọa độ phân số `0..1`, `illus.items` pixel `1920x1080`, mọi số có trong `facts.md` hoặc khai `num_ok`).
- **Thẻ thông tin A+B (`infocard`)**:
  - `ch00` KHÔNG có `chapter_bar` (thanh dòng thời gian chỉ từ `ch01`).
  - Được có `infocard` trong 8 giây đầu nhưng CHỈ ở cảnh sau lần chuyển cảnh đầu (giây 5–8), không trên cảnh mở! Ví dụ `time` hoặc `person` (`"12. Dezember 1965 · 9:54 Uhr · Cape Kennedy"`, ≤ 10 chữ, `dur: 3.5`, ngăn bằng `" · "`).
  - Cảnh có `infocard` thì không `caption`. Tổng `infocard + caption` ≤ 4/phút.
- **Nhịp cảnh**: cấm cảnh < 1 s; không quá 3 cảnh < 2 s liền nhau; clip ≤ 12 s, ảnh tĩnh ≤ 10 s; tránh cắt mặt người (khai `anchor` nếu cần).
- **Âm thanh**: chọn nhạc khởi đầu (`music`) từ thư viện (`tension/slow-pulse-rapid-unscheduled-disassembly.mp3`, `tension/slow-pulse-false-vacuum-decay.mp3`, `tension/cinematic-standoff.mp3`, v.v.) và đặt ≥ 1–2 `sfx` (`subhit`, `whoosh`, `clunk`).

## 3. Đầu ra (KHÔNG sửa edl.json hay images.yaml chung!)
Ghi kết quả vào đúng 1 file JSON: `episodes/E006_gemini6-7/qa/edl_ch00.json` theo cấu trúc:
```json
{
  "chapter": "ch00",
  "scenes": [ ... ],
  "music": [ {"at": "ch00_1", "file": "...", "gain_db": -18} ],
  "sfx": [ {"at": "...", "name": "subhit|whoosh|clunk", "gain_db": -10} ],
  "images_needed": [
    {
      "id": "M01",
      "origin": "ai | real_cutout",
      "file": "media/images/M01_....png",
      "role": "bg | subject",
      "prompt": "... (tiếng Anh chi tiết, nếu origin=ai)",
      "refs": ["media/raw/..."],
      "cutout_cmd": "... (nếu origin=real_cutout)",
      "facts": ["F..."],
      "scene_id": "s_ch00_..."
    }
  ]
}
```
Không chạy `gen_images.py` (người chạy máy sẽ chạy). Không commit. Trả `worker_done` nêu số cảnh, độ dài ước tính, danh sách `images_needed` và cảnh mở/sa bàn.
