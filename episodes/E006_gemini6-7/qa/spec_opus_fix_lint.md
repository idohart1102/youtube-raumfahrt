Phiên Opus 5.5 High: sửa gộp `episodes/E006_gemini6-7/edl.json` để vượt **Lớp chặn 1 (`plan_lint.py`)** về 0 lỗi (chỉ còn tối đa lỗi `reuse_ok` / `hook_reuse` chờ `gpt_review.py reuse` chạy sau).

## 1. Bối cảnh
- Đã ghép 8 chương `ch00`..`ch07` vào `episodes/E006_gemini6-7/edl.json` (173 cảnh, 18:46).
- `oton.yaml` đã được sửa sẵn `o01`, `o02`, `o03` (`who` ≤ 36 ký tự, đủ `speaker_absent`).
- Hiện `episodes/E006_gemini6-7/qa/plan_lint.md` báo **70 lỗi**, chủ yếu do 8 chương làm độc lập nên bị trùng ảnh tĩnh/đoạn clip và đoạn `6:00-12:00` mới đạt 58% tư liệu thật (< 70%).

## 2. Đầu vào
- `episodes/E006_gemini6-7/qa/plan_lint.md` (đọc đủ toàn bộ 70 lỗi)
- `episodes/E006_gemini6-7/edl.json`
- `episodes/E006_gemini6-7/qa/shots.md` (danh mục toàn bộ cảnh video F01, F02, F03, F04 — dùng các đoạn clip chưa dùng để thay thế ảnh tĩnh bị lặp và nâng sàn 6:00-12:00!)
- `episodes/E006_gemini6-7/footage.yaml` (lưu ý đã có thêm `D01` NASA SP-4002 và `D02` NASA SP-121 `kind: doc` được cộng vào sàn tư liệu thật!)
- `episodes/E006_gemini6-7/facts.md` (đối chiếu chính xác từ/giờ cho `infocard` và `chapter_bars`).

## 3. Yêu cầu sửa gộp (chạy `timeline.py E006 && plan_lint.py E006` kiểm lại tới khi ĐẠT)
1. **Nâng đoạn 6:00-12:00 từ 58% lên ≥ 72% tư liệu thật** (và giữ cả tập ≥ 76%, 0:00-6:00 ≥ 76%):
   - Trong `ch04` (8:34–11:27), thay bớt 2–3 cảnh minh họa ít cốt yếu nhất bằng clip video thật từ `F01`/`F02`/`F03`/`F04` (hoặc kéo dài `D01`, `D02` có chuyển động `doc focus`), giữ lại các cảnh minh họa đinh (phích cắm đuôi, nắp chắn bụi trong ống bộ sinh khí, bản đồ Baltimore-Cape).
   - Cũng giảm số cảnh `F02` khai `stand_in` xuống **≤ 8%** thời lượng tư liệu (hiện 14%) và **không có hơn 3 cảnh `stand_in` cùng nguồn liền nhau** (`s_ch04_08`): dùng đúng các đoạn phim thật đúng sự kiện Gemini 6/7 hoặc nguồn `F01`/`F03`/`F04` khác.
2. **Xử lý sạch trùng ảnh tĩnh toàn tập** (`I01`, `I22`, `I18`, `I31`, `I05`, `I20`, `I07`, `I15`, `I26`, `I04`, `I28`, `I23`, `I12`, `I19`, `I25`, `I09`, `I06`, `I03`, `I27`, `I30`):
   - Mỗi ảnh tĩnh chỉ dùng **1 lần cả tập** (trừ `I01` có 1 lần `hook_reuse` ở `ch00`, và tổng cả tập tối đa ≤ 3 `reuse_ok` thật sự cần thiết).
   - Thay các chỗ lặp bằng clip video thật chưa dùng trong `qa/shots.md` (ưu tiên video thật — vừa hết trùng vừa tăng tỷ lệ video thuần!).
3. **Sửa 8 cặp chồng đoạn video + 4 cặp cắt A-B-A + 3 đoạn vắt điểm cắt danh mục** (`s_ch00_04`, `s_ch04_02`, `s_ch04_22`): chỉnh `in` nằm trọn trong 1 cảnh danh mục của `qa/shots.md`, không chồng nhau, không cắt A-B-A trong 120 s.
4. **Sửa các lỗi thẻ/nhãn/năm/cắt mặt**:
   - `s_ch05_01`: dời `infocard.at` sang `3.5` (sau tên chương).
   - `s_ch03_13`, `s_ch05_09`, `ch05 chapter_bar`: chỉnh chữ/giờ khớp chính xác `facts.md`.
   - `s_ch05_27`: bỏ `caption` lặp `"gemini"`.
   - `s_ch03_08, 09, 11, 12, 14, 16`: khai `stand_in` hoặc thay bằng cảnh đúng năm 1965.
   - Các lỗi cắt mặt ảnh tĩnh: ưu tiên thêm `anchor` đúng gợi ý hoặc thay bằng clip video; **hạn chế tối đa `motion: "none"`** vì cảnh `motion: "none"` không được cộng vào sàn tư liệu thật!
   - Đổi bớt các bài nhạc bị cảnh báo dùng ≥ 3 lần sang các bài Bộ 2 (`tension/slow-pulse-rapid-unscheduled-disassembly.mp3`, `tension/ambient-drifting-memories.mp3`, `tension/ambient-obon-fog.mp3`, `tension/cinematic-risen.mp3`, `tension/cinematic-in-battery.mp3`, `calm/reflective-red-shift.mp3`, `mystery/space-ambient-singularity.mp3`, `hopeful/ambient-spaghettification.mp3`).
5. **Kiểm tra trước khi kết thúc**: chạy `.venv/bin/python core/scripts/timeline.py E006 && .venv/bin/python core/scripts/plan_lint.py E006`. Đảm bảo **0 lỗi** (chỉ được phép còn lỗi `hook_reuse`/`reuse_ok` chờ `gpt_review.py reuse` chạy sau).
6. Ghi 1 dòng tóm tắt vào `episodes/E006_gemini6-7/log.md`. Không commit. Trả `worker_done` nêu số cảnh, tỷ lệ tư liệu thật (tổng + 3 đoạn 6 phút), và số lỗi `plan_lint` còn lại.
