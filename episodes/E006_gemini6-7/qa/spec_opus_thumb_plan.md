Phiên Opus 5.5 Medium: `thumbnail` (lượt 1) — lập plan + 2 spec thumbnail ghép layer AI v5.7 và metadata nháp cho tập E006 (Gemini 6A & 7).

## 1. Đọc đầu vào (không mở toàn bộ edl.json/gates.jsonl/log.md)
- Gói phiên: `episodes/E006_gemini6-7/qa/packs/thumbnail.md`
- Số liệu vidIQ 5 video mẫu: `episodes/E006_gemini6-7/research/thumb-vidiq-samples.md`
- Xem trực tiếp 5 ảnh thumbnail mẫu: `episodes/E006_gemini6-7/research/thumb-mau/*.jpg`
- Docstring đầu file `core/scripts/thumb_layers.py` (dòng 1-60) để viết đúng schema `thumb-plan.yaml` và spec JSON.
- Tra nhanh `episodes/E006_gemini6-7/footage.yaml` và `episodes/E006_gemini6-7/coverage.md` để CHẮC CHẮN mọi ảnh tư liệu thật dùng làm `subject` / `ghost` trong thumbnail ĐỀU ĐANG NẰM TRONG `coverage.md` (để sau này nằm trong `edl.json`, không bị `signoff` chặn). **CẤM dùng I17** (đã bị loại khỏi `coverage.md` vì ảnh 1962).

## 2. Yêu cầu bắt buộc
1. **Tiêu đề đã Sếp duyệt (PA3, vidIQ 81):** `Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet`
   - Ngoại lệ Sếp duyệt: BẮT BUỘC có **`GEMINI 6`** trên CẢ 2 phương án thumbnail, câu đầu mô tả (`metadata.md`), và thẻ (tags).
2. **Xoay vòng (luật 3.4):** E005 dùng bố cục A → E006 **CẢ 2 phương án tránh A** (dùng **B** và **C**, khác hướng rõ về chủ thể, bố cục và cảm xúc).
3. **Plan `episodes/E006_gemini6-7/goi-dang/thumb-plan.yaml`:**
   - `nguon: vidiq`, ≥ 3 mẫu từ `thumb-vidiq-samples.md` (tất cả đều `lang: de`, video dài, `views >= 100000`, mỗi mẫu có `id`, `bo_cuc`, `mau_sac`, `views`, `duration_seconds`, `lang`), `nguyen_ly`, `khong_muon`, `tu_mau` (PA1 và PA2 mượn gì từ mẫu nào).
   - Chạy `.venv/bin/python core/scripts/thumb_layers.py plan E006` kiểm ĐẠT 0 lỗi.
4. **2 spec layer AI v5.7 trong `episodes/E006_gemini6-7/goi-dang/thumb-nhap/`** (`PA1-<mo-ta>.json` và `PA2-<mo-ta>.json`):
   - Đúng schema `thumb_layers.py`: đúng 1 `bg` (AI 9router `cx/gpt-image-2.6-sunburst`, viết `prompt` tiếng Anh sắc nét bám ảnh ref thật `refs: [...]`, `depicts`, `facts`, `people: "none"`), ≥ 1 `subject` (ưu tiên ảnh thật NASA tách nền `origin: "real_cutout"`, chỉ rõ ảnh gốc + hộp cắt/mode đề xuất để người chạy máy chạy `thumb_layers.py cutout`), đúng 1 `ghost` (ảnh thật NASA `origin: "real"`, `blur >= 16`, `opacity` 0.12-0.22), `atmo` tùy ý (`glow`/`grain`), `scrim` (`fade >= 0.28`), `lines` (≤ 6 từ, màu bộ áo `white`/`ice`/`red`, không cam/vàng, không nhãn AI/thời điểm/logo).
   - Có `scene_note` rõ ràng giải thích vì sao cảnh ghép không vẽ điều chưa từng xảy ra.
   - Chữ mỗi PA qua kiểm `.venv/bin/python .agents/skills/dong-goi/scripts/check_title.py "Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet" --anchor NASA --thumb "<chữ>" --topic "Gemini 6,Rakete"`.
   - **Opus KHÔNG tự gọi `thumb_layers.py gen`** (người chạy máy sẽ chạy `gen`, `cutout`, `render`).
5. **Tạo `episodes/E006_gemini6-7/goi-dang/metadata.md` bản đầy đủ (hoặc nháp chuẩn SEO để Carbon chấm):**
   - Titel = đúng tiêu đề đã duyệt.
   - Beschreibung tiếng Đức chuẩn SEO: câu đầu trong 150 ký tự có `Gemini 6` và `Gemini 7`, ≥ 3 từ khóa chính mỗi từ xuất hiện ≥ 3 lần, **không có link web**, có dòng minh bạch AI (giọng + ảnh minh họa/thumbnail) và ghi công nguồn nếu cần.
   - Kapitel (dự kiến mốc từ kịch bản, sẽ cập nhật mốc chính xác sau khi trộn âm) và Tags (có `Gemini 6`, `Gemini 6A`, `Gemini 7`, `Projekt Gemini`, `Wally Schirra`, `NASA`, `Raumfahrt`...).
6. **Ghi 1 dòng vào `episodes/E006_gemini6-7/log.md`** (phiên `thumbnail`, lượt 1) và cập nhật `research/thu-vien-mau-thumbnail.md` nếu thêm mẫu mới. Không commit.
7. Trả `worker_done` nêu rõ: 2 tên file spec JSON, lệnh `cutout` đề xuất (ảnh gốc, mode, box), và trạng thái `thumb_layers.py plan E006`.
