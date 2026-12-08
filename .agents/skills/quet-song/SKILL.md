---
name: quet-song
description: Bước 1 của Raumzeugen - quét sóng đề tài, kéo số vidIQ, lọc và xếp hạng 3-5 đề có giải thích sóng để Sếp duyệt chủ đề qua MrBeast (MrBeast chốt kênh đích). Dùng khi cần đề mới, khi kho sắp hết đề đang chờ làm, hoặc khi MrBeast hỏi nên làm đề gì. Không tự chốt đề.
---

# Quét sóng và xếp hạng đề

## Phân vai v5 (từ E006; E004, E005 giữ cách cũ bên dưới)
Căn cứ: `research/model-roles-v5.md` 4.2-4.5, mục 11; `docs/pipeline.md` mục 12; máy: `roles.py`, `runner.py`, `core/runner_perms.yaml`. Người chạy máy chỉ làm việc cơ học (danh sách 4.4), lệnh lấy từ `runner.py cmd <bước> --ep <mã>`; hỏng 2 lần cùng việc thì `--skip 1` (người kế), ghi `log.md`. Mọi việc đổi chữ kịch bản, nguồn, nghĩa cảnh, ngoại lệ về Opus. Phiên Opus nhận đúng một gói `pack.py <mã> --session <phiên>` (≤ 60k token), không tự mở `edl.json` cả tập, `gates.jsonl`, `log.md`, phiếu nguyên file.
- Quét: Neon Medium (`gemini_run.py --role topic-scout`). vidIQ: Sonnet 5.5 Medium kéo số (vidIQ chỉ nối vào Claude); điều phối bước này là Sonnet.
- Lọc, xếp hạng: phiên Opus Medium, gói `pack.py --session loc-de --add <phiếu sóng Neon> --add <bảng vidIQ>` (kèm dòng đã làm trong `docs/kho.md`). Sếp duyệt qua MrBeast.

Luật: `docs/topic-compass.md` (đọc trước, toàn bộ). Mỗi lượt ghi vào `research/sóng-<YYYY-MM-DD>.md`.

**Nhịp theo lô (bộ máy bản 5, Sếp duyệt 2026-12-05)**: chạy **2 lần mỗi tuần**, mỗi lần một **phiếu 5-6 đề** (`research/phieu-de-<YYYY-MM-DD>.md`); cần Sếp duyệt **ít nhất 14 đề mỗi tuần** (mục tiêu tối thiểu 2 tập/ngày, Sếp đặt 2026-12-06; khi máy chỉ chạy được khoảng 1 tập/ngày thì ít nhất 7). Mỗi lần trình MrBeast **3-5 đề** đầu bảng xếp hạng (AGENTS "Đề xuất đề"); các đề còn lại của phiếu giữ ở danh sách chờ. Mỗi đề trong phiếu kèm **3 tiêu đề tiếng Đức làm theo skill `dat-tieu-de`** (bảng video mẫu vidIQ ≥ 100.000 view, top 3 trong 6-8 nháp đã chấm `vidiq_score_title`, nghĩa tiếng Việt, lý do, ghi chú độ chính xác, phương án khuyên) để Sếp duyệt **đề và tiêu đề cùng lúc**. Có **làn nhanh** cho sóng tin tức nóng: 1 đề, gửi ngay, Sếp duyệt trong ngày. Đề bị bác giữ trong danh sách chờ tối đa 2 tuần. Trước khi trình, kiểm nhanh có video thật hợp lệ của nhân vật/sự kiện chính (không trình đề thiếu hình chính, sổ lỗi 39).

1. **Quét (Gemini 4 Neon Med)**: `gemini_run.py --role topic-scout --note "<khung thời gian, vùng đề ưu tiên, số đề cần>"`.
   - Ra 6-8 đề thô, mỗi đề kèm sóng đang bám, có link và ngày.
   - Máy tự đưa `docs/kho.md` vào lời nhắc để loại đề và góc kể đã có trong kho.
2. **Kéo số vidIQ (Sonnet)**: giao một agent Sonnet chạy các lệnh ở la bàn Bước 1 cho từng đề thô:
   - `vidiq_outliers` (de, theo khung thời gian), `vidiq_keyword_research`, `vidiq_youtube_search` vùng DE.
   - Ghi số vào file sóng. Khoảng 3-4 lệnh mỗi đề.
   - **Cột độ bão hòa** (R9, luật tiêu đề/thumbnail v5.8 mục 2.1 điểm 15, Sếp duyệt 2026-12-08): mỗi đề ghi **"số video < 10.000 view cùng đề trong 6 tháng"** (tiếng Đức, video dài; `vidiq_youtube_search` vùng DE hoặc `yt-dlp "ytsearch60:<đề>"` lọc ngày đăng và view). Đề chết chóc/thảm họa có nhiều video thua cùng đề thì phiếu phải nêu **góc mới hẳn** (nhân chứng, chi tiết kỹ thuật lạ, điều lạ có thật), không thì hạ hạng.
   - **Hết credit**: báo MrBeast nạp thêm (2026-12-05). Không tự bỏ qua, không thay bằng nguồn khác khi MrBeast chưa trả lời.
3. **Lọc và xếp hạng (Opus)**:
   - Lọc theo la bàn Bước 3-4: lời hứa của kênh, kho tư liệu đủ khoảng 75% tư liệu thật, 5-8 cảnh then chốt có nguồn hình, trùng kho, đề Sternenakte đã làm, góc mới.
   - **Bảng cảnh then chốt đo bằng khung (bắt buộc mọi đề trong lô; A1 tổng kết E001-E005, la bàn Bước 3 điểm 2)**: với mỗi đề, người chạy máy tìm nguồn và trích khung thật (`ffmpeg` 3 khung/mốc, hoặc ảnh gốc), lập bảng 5-8 câu then chốt của chuyện × hình đúng nghĩa: câu, nguồn (khóa/URL), giấy phép, đoạn giây dùng được, khung đã xem (đúng người/vật/năm?), và dòng **"sàn ước (thô)"** = phần câu then chốt có hình thật đúng nghĩa. Ghi vào `research/song/<ngày>-bang-canh-<slug>.md`. **Đề không có bảng không vào phiếu trình**; đề có hơn 2 câu then chốt không có hình ghi cách kể bằng minh họa; sàn ước thô dưới 75% thì ghi rõ trong rủi ro **và ghi dòng `- **Sàn đề nghị**: cả tập …%, 6 phút đầu …%, mỗi đoạn 6 phút sau …%`** để Sếp duyệt một lần cùng đề (Sếp duyệt 2026-12-08; tiền lệ E005 55%, mỗi đoạn ≥ 50%, không mức nào dưới 50%). Đây là ước thô, không thay bảng phủ theo câu ở bước kịch bản.
   - Viết 3-5 đề theo mẫu ở la bàn Bước 5. Mỗi đề gồm:
     - Điểm, sóng đang bám và tuổi sóng, số vidIQ.
     - Số video < 10.000 view cùng đề trong 6 tháng (R9) và góc mới nếu đề bão hòa.
     - Góc kể, nhóm độ dài, kho tư liệu dự kiến (link bảng cảnh then chốt, sàn ước thô), rủi ro.
     - **Kênh đích đề xuất** (bộ áo, `docs/bo-ao.md`).
   - Ghi nghĩa tiếng Việt cho mọi chữ tiếng Đức.
   - **Biến thể thumbnail dự kiến** (luồng v4, V5b): theo thứ tự đề trong phiếu (là thứ tự chốt tiêu đề), ghi biến thể A/B/C dự kiến cho từng đề, đề sau khác mọi biến thể đề trước sẽ trình (luật 3.4). Giữ nhịp lô hiện hành (2 lô/tuần, 5-6 đề); số đề mỗi lô để đủ 2 tập/ngày chờ Sếp quyết (kiến nghị K4 của `research/pipeline-v4-proposal.md`).
   - **Tiêu đề**: với mỗi đề lọt phiếu, chạy skill `dat-tieu-de` (kiểm credit trước: nhánh A vidIQ, thiếu credit thì nhánh B yt-dlp + thư viện mẫu `research/thu-vien-mau-tieu-de.md`); ghi nhánh đã đi, bảng tổng hợp, điểm từng nháp, top 3 vào phiếu đề.
4. **Gửi MrBeast**: chạy `.venv/bin/python core/scripts/phieu_de.py check research/phieu-de-<ngày>.md` trước (đề thiếu dòng ước độ phủ, hay ước < 75% mà thiếu sàn đề nghị thì máy chặn); rồi gửi phiếu đề (đề + 3 tiêu đề mỗi đề, mức sàn đề nghị nếu có), ngắn gọn. MrBeast trình **Sếp duyệt đề và tiêu đề** và tự chốt kênh đích, rồi mở tập bằng `new_episode.py --slug <slug> --topic "<đề>" --length-group <nhóm> --skin <bộ áo> --title-approved "<tiêu đề Sếp chọn>" --title-by "Sếp, <ngày>, <phiếu>" --phieu research/phieu-de-<ngày>.md --de <số đề>` (đề ước < 75%: máy ghi sàn Sếp đã duyệt cùng đề vào `floor_override`) và chuyển sang `san-xuat-tap`. Tiêu đề chỉ gửi lại Sếp khi phải đổi so với bản đã duyệt.
