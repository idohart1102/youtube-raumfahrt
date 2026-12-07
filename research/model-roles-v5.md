# Phân vai model luồng v5 cho Raumzeugen (audit phương án nháp của MrBeast + phương án sửa)
Người viết: Opus 5.5 (worker audit, effort High), 2026-12-07. Trạng thái: **đề xuất chờ Sếp chốt**, chưa áp. Không sửa code, luồng, tập nào.
Căn cứ chỉ đọc: `AGENTS.md`, `docs/channel-dna.md` 5.5, `docs/decisions.md`, `docs/pipeline.md` (mục 0-11, gồm cổng frame-check sổ lỗi 83), `docs/error-log.md` (1-83), `core/config.yaml`, skill `.agents/skills/*`, `research/pipeline-v4-proposal.md`; **số liệu thật** từ 5 tập: `status.py metrics` (E001 repo chính, E002 pollock, E003 wahoo, E004 tuna, E005 leatherjacket), `qa/gates.jsonl`, `qa/gemini_runs.jsonl`, `qa/gpt_review.jsonl`, `qa/qc-chapter_*.md`, `log.md`.
**Sếp đổi giữa chừng (2026-12-07)**: không chạy kiểm thử khả thi; phân vai dựa trên kinh nghiệm thật E001-E005. Trước lệnh dừng em đã chạy 4 lượt thử nhỏ trong thư mục nháp (không đụng tập nào), ghi ở Phụ lục A chỉ để tham khảo; không có kết luận nào của phương án dựa riêng vào chúng.

---

## Tóm tắt 1 trang

**Chỗ tốn Claude thật sự không phải "Opus làm quá nhiều việc" mà là "mỗi lượt Opus đọc lại ngữ cảnh quá lớn".** E003: 917 lượt, đọc ngữ cảnh 431 triệu token, ngữ cảnh trung bình **470 nghìn/lượt**; E002 509 nghìn, E004 500 nghìn, E005 545 nghìn. Đầu ra chỉ 0,6 triệu. Quy ra giá API Opus 5.5 (đọc bộ nhớ đệm $0,20/triệu, ghi $5-8, ra $20): E003 ≈ **$112-120**, trong đó 73% là đọc lại ngữ cảnh. Bước tốn nhất là kế hoạch cảnh + ảnh ghép (E003: 497 lượt, 253 triệu, 59%).

**Lỗi chất lượng lớn nhất cũng nằm đúng chỗ đó**: lỗi nặng ở chấm chương chủ yếu là "hình không khớp lời", sai vật, sai thời đại (E005: 11/11 chương trượt lượt đầu, ch00-ch06 đều có lỗi nặng loại này; sổ lỗi 81: Opus chọn cảnh theo mô tả danh mục, không xem khung). Opus viết kịch bản tốt (Neon High chấm lượt đầu 81-87, qua trong 2-6 lượt ở E002-E005), còn chọn hình trong một phiên 500 nghìn token, 186-280 cảnh, thì hay trượt. **Giảm ngữ cảnh và tăng chất lượng hình đi cùng một hướng**: phiên ngắn theo chương, Opus xem khung thật của ứng viên.

**Phương án nháp của MrBeast** đi đúng hướng (Gemini làm việc không sáng tạo cốt lõi, Codex chạy vòng máy, Opus là đạo diễn) nhưng có **4 chỗ trái luật đã chốt** và **3 rủi ro chất lượng**:
1. Neon Medium nghe giọng: trái quyết định 2026-12-04 và `AGENTS.md` (Neon High giữ 4 cổng tiếng Đức, gồm giọng).
2. Neon High vừa chọn cảnh (bước 3) vừa chấm chương (bước 5): trái hiến pháp Điều 8 ("Gemini 4 Neon: người duyệt độc lập, không phải người dựng") và nguyên tắc "người làm không tự chấm".
3. Carbon làm thumbnail trong khi Carbon là người chấm thumbnail: tự chấm.
4. Gemini viết mô tả, Codex sửa cảnh khi chấm chương: chạm "Opus giữ 7 khâu cốt lõi" (thumbnail và metadata, kế hoạch cảnh). Khâu đổi người cần Sếp chốt.
5. Rủi ro: Codex tự chọn cảnh thay khi sửa chương → lặp đúng lỗi 81 và mất "bàn tay Opus" ở hình; Opus chỉ vào khi "trượt ≥ 2 lần" là quá muộn vì lỗi nặng chủ yếu là lỗi ý đồ hình.
6. Rủi ro: GPT chấm chéo kịch bản thêm danh sách góp ý thứ hai, dễ mâu thuẫn Neon High, tăng vòng; dữ liệu không cho thấy cổng kịch bản bỏ sót lỗi.
7. Rủi ro: Codex và Gemini **chưa từng chạy như worker nhiều bước** trong dự án này (mọi lượt Gemini là `agy -p` một lời nhắc: 307 lượt, 100% `ok`; mọi lượt GPT là `codex exec` chỉ đọc). Cần bước 0 trên E006.

**Phương án sửa (mục 4)**, 4 nguyên tắc:
- **Neon High chỉ chấm** (4 cổng tiếng Đức + so kênh mẫu). **Carbon làm** việc dựng không sáng tạo (danh mục cảnh từ xem phim, đề cử ứng viên hình, nháp facts, nháp mô tả). **GPT 6.2 sol soi hình** như cũ. **Codex chạy máy** (công cụ, sửa lỗi cơ học, vòng render). Sonnet điều phối tập và kéo vidIQ.
- **Opus là đạo diễn, không làm thợ**: viết toàn bộ kịch bản; viết ý đồ hình mỗi chương và **tự chọn từng cảnh từ tờ ứng viên có khung thật**; viết code minh họa (luật hiện hành); ra hướng và duyệt thumbnail; duyệt ảnh ghép mỗi chương 1 lần; chốt cuối. Mọi thay đổi nguồn hình hay nghĩa cảnh đều về Opus (theo lô, phiên ngắn).
- **Phiên Opus ngắn, gói đầu vào gọn**: mỗi phiên một việc (một chương, một vòng sửa), đầu vào là gói ≤ 40 nghìn token do Codex soạn; không đọc cả `edl.json`, `gates.jsonl`, `log.md`.
- **Leo thang rõ** (mục 4.4) và **chốt chặn chất lượng** (mục 6) đo theo từng bước, bước nào tụt thì bước đó quay về cách cũ.

**Ước tính Claude mỗi tập (mục 5)**: Opus khoảng **300 lượt, đọc ngữ cảnh 25-60 triệu** (giữa 35 triệu) so E003 431 triệu: **giảm 86-94% token đọc**. Quy ra tiền giảm ít hơn (khoảng **55-70%**, còn $35-50/tập kể cả Sonnet) vì nhiều phiên ngắn thì phần ghi bộ nhớ đệm tăng tỉ trọng. Nháp MrBeast ước 75-85%: đúng chiều, nhưng phần lớn mức giảm đến từ **ngữ cảnh nhỏ**, không phải từ chuyển việc sang model khác. Mục tiêu chốt cho E006: **≤ 80 triệu token đọc** (−80%) để có biên.

**Cần Sếp chốt** (mục 9): 7 điểm, gồm đổi "Opus giữ 7 khâu" thành "Opus đạo diễn 7 khâu", Carbon làm việc dựng, Codex làm worker có quyền ghi + mạng, script.vi.md do Gemini viết, Haiku 5.5 kéo vidIQ (tuỳ chọn), sổ tay đạo diễn đặt ở tầng sổ tay.

---

## 1. Số liệu thật E001-E005

### 1.1 Tổng quan theo tập
| | E001 | E002 | E003 | E004 (chưa giao) | E005 (chưa giao) |
|---|---|---|---|---|---|
| Lượt Claude (gần như toàn Opus) | lẫn phiên dựng hệ thống | 702 | 917 | 866 | 1.003 |
| Đọc ngữ cảnh | — | 357 triệu | 431 triệu | 433 triệu | 547 triệu |
| Ngữ cảnh trung bình/lượt | — | 509 nghìn | 470 nghìn | 500 nghìn | 545 nghìn |
| Đầu ra Claude | — | 628 nghìn | 617 nghìn | 603 nghìn | 763 nghìn |
| Làm thật (phút) | 551 | 534 | 668 | 532 | 519 |
| Lượt Gemini / Neon High | 82 / 67 | 74 / 48 | 63 / 53 | 35 / 29 | 53 / 36 |
| Bản ghi GPT | 122 | 177 | 334 | 449 | 358 |
| Chương: số / lượt / trượt lượt đầu | 10 / 46 / 10 | 8 / 32 / 8 | 9 / 32 / 5 | 8 / 17 / 2 | 11 / 22 / 11 |
| Bản cuối Neon High | 84,3 (ngoại lệ Sếp) | 86 → 89,7 → 89 | 91 → 89,7 | — | — |
| vs-reference | 67,3 | 73,3 / 72,7 | 73,7 / 75,3 | — | — |
| plan-lint lượt / trượt | 43 / 11 | 86 / 37 | 104 / 54 | 68 / 31 | 107 / 83 |
| Ảnh ghép GPT lượt / trượt | 24 / 12 | 24 / 22 | 32 / 18 | 15 / 11 | 12 / 9 |
| Gỡ cờ dừng | 28 | 18 | 11 | 6 | 8 |

Nguồn: `status.py metrics <mã>` chạy ở worktree của từng tập (chỉ đọc), `qa/gates.jsonl`; bản chép ở `research/model-roles-v5-data/` (metrics từng tập, bảng cổng theo model). Số E003 em đo ra 917 lượt / 431 triệu; số MrBeast đưa (~950 / 446 triệu) lấy khoảng thời gian rộng hơn một chút, chênh 3%.

### 1.2 Claude E003 theo bước (số MrBeast đưa, gán lượt vào cổng kế tiếp)
| Bước | Lượt | Đọc | Ra | Ngữ cảnh TB |
|---|---|---|---|---|
| Kịch bản | 138 | 38 triệu | 93 nghìn | 275 nghìn |
| Giọng | 34 | 18 triệu | 15 nghìn | 530 nghìn |
| Kế hoạch cảnh + ảnh ghép | 497 | 253 triệu | 375 nghìn | 509 nghìn |
| Thumbnail + metadata | 85 | 52 triệu | 48 nghìn | 612 nghìn |
| Chấm chương (sửa) | 153 | 60 triệu | 83 nghìn | 392 nghìn |
| Bản cuối + chốt | 43 | 26 triệu | 14 nghìn | 605 nghìn |
| **Tổng** | **950** | **447 triệu** | **628 nghìn** | **470 nghìn** |

Đọc bảng: giọng và thumbnail gần như không cần phán đoán của Opus nhưng mỗi lượt đọc 530-612 nghìn token vì chạy trong phiên đã phình từ các bước trước. Phiên Opus mới mở đã ở 81-87 nghìn token (đo ở luồng v4).

### 1.3 Model nào làm tốt, model nào hỏng việc gì
| Model | Làm tốt (bằng chứng) | Hỏng / tốn (bằng chứng) |
|---|---|---|
| **Opus 5.5** | Kịch bản: Neon High lượt đầu 82, 87, 81, 84, 81 (E001-E005), qua trong 2-6 lượt; `facts` 88-96. Phán đoán ngoại lệ, sửa máy (sổ lỗi 72-83 đều do Opus tìm và sửa) | **Chọn hình**: lỗi nặng chấm chương phần lớn là hình không khớp lời, sai người, sai vật (E005 ch03 khoang CM thay LM; ch06 ảnh LRO hiện đại cho lúc trước hạ cánh; ch00-ch02 cửa sổ 16 mm lặp ~60% chương). Sổ lỗi 81: chọn theo mô tả danh mục, không xem khung → điểm ch02 E003 87 → 79 → 79 → 78. plan-lint 54-83 lượt trượt mỗi tập, mỗi lượt là một lượt Opus trong ngữ cảnh 500 nghìn. Thử tên: E003 9 lượt (6 trượt), E004 5 (4), E005 5 (3) |
| **Gemini 4 Neon High** (`agy -p`) | 307 lượt Gemini ở 5 tập, 100% `ok`. Chấm chương bắt đúng lỗi hình-lời, sai thời đại, rác đầu clip; chấm kịch bản ổn định; nghe giọng bắt tên đọc sai | Lỗi do khung chạy, không do model: thiếu tờ luật (sổ lỗi 65), media bị xoá khi đang chấm → chấm 0 (77). Mỗi lượt chương 3,3-3,6 phút |
| **Gemini 4 Neon Medium** | fact-check 85-96 điểm, qc-promise, qc-package; không ghi nhận lỗi do model | — |
| **Gemini 4 Carbon Medium** | research (5/5 tập), chấm thumbnail: bắt đúng chữ lặp tiêu đề, số không có trong 60 giây đầu, ảnh nền sai thời điểm | Chấm thumbnail khắt khe (E005 70-76 ở 4 lượt đầu); lý do đều kiểm được bằng máy trước (v4 V6) |
| **Gemini 4 Neon Low** | footage-scout 5/5 tập | Chỉ dùng 1 lượt/tập |
| **GPT 6.2 sol** (`codex exec`, chỉ đọc) | Soi ảnh ghép bắt nhiễu băng, sai ngày, watermark; xếp hạng hình mở; mô tả danh mục cảnh | Báo nhầm do khung chạy: thiếu logo vì ảnh ghép không vẽ logo (sổ lỗi 70: E003 35 cảnh, E004 122/143), đọc "không chữ" thành cấm chữ tiêu đề (69), chấm khung đỏ khi build hỏng (79). Bảng phủ: E003 10/10 lượt trượt, E004 9/14, E005 6/12 (khắt khe nhưng đúng luật câu khẳng định cụ thể) |
| **Sonnet 5.5** | Kéo vidIQ (bảng cổng ghi "vidIQ (Sonnet)") | Gần như không dùng việc khác: E003 có 1 lượt Sonnet; vai "Sonnet chạy vòng máy" của v4 chưa có tập nào chạy |
| **Codex như worker nhiều bước** | — | **Chưa dùng lần nào** trong dự án (không có trong `log.md` tập nào) |

Kết luận cho phân vai:
- Giữ Opus ở chỗ nó giỏi (chữ, phán đoán), **đổi cách Opus chọn hình** (xem khung thật, phiên theo chương) thay vì rút Opus khỏi chọn hình.
- Gemini đáng tin làm người chấm một lượt; chưa có dữ liệu về Gemini làm worker nhiều bước.
- Phần lớn "lỗi GPT" là lỗi khung chạy; GPT soi hình tiếp tục là lớp chặn tốt.
- Lượt Opus bị đốt nhiều nhất ở vòng máy (plan-lint, thử tên, soi lại) chứ không ở khâu sáng tạo.

---

## 2. Ràng buộc và luật liên quan (giữ nguyên)
- Sếp (task 2026-12-07): Gemini ưu tiên 1 cho việc không phải sáng tạo cốt lõi; GPT ưu tiên 2; Claude cân nhắc chi phí; **Opus viết toàn bộ kịch bản**; Opus là đạo diễn (ý tưởng, yêu cầu, duyệt hình và phong cách dựng); chất lượng ≥ E002/E003; tối thiểu 2 tập/ngày.
- `decisions.md` 2026-12-04: Opus giữ 7 khâu cốt lõi; Neon High giữ 4 cổng tiếng Đức (kịch bản, giọng, chương, bản cuối); GPT 6.2 sol soi toàn bộ hình; Sonnet kéo vidIQ; Neon High lỗi thì dừng, không đổi model.
- Hiến pháp Điều 8: Gemini 4 Neon là **người duyệt độc lập, không phải người dựng**.
- `pipeline.md` mục 1 dòng 2, 9: người làm không tự chấm; người dựng không tự ghi ĐẠT; chỉ Opus ghi ngoại lệ.
- `AGENTS.md` Minh họa: **Opus viết code minh họa** mỗi tập trong khâu kế hoạch cảnh.
- Luật cứng 16: một tập một bản `core/`; phân vai v5 chỉ đổi skill + cấu hình model, áp từ tập mở sau khi chốt.
- Sổ lỗi 81 (MrBeast chốt): bắt buộc xem khung mọi cảnh trước khi đưa vào `edl.json`.

---

## 3. Audit phương án nháp của MrBeast

| # | Mục nháp | Nhận xét | Loại | Sửa |
|---|---|---|---|---|
| A1 | Sổ tay đạo diễn viết một lần, dùng lại | Đúng hướng: đây là "bàn tay Opus" dùng lại được, cắt lượt Opus mỗi tập. Rủi ro: thành tầng luật thứ hai trùng/ngược sổ tay B, card-rules (sổ lỗi 66: chữ luật cũ còn sót) | Luật | Đặt ở tầng sổ tay (phụ lục `craft-playbook.md`, không tạo luật mới), ≤ 4 nghìn token, trỏ mục sổ tay thay vì chép; có mẫu "đúng/sai" lấy từ phiếu chấm chương E002-E005; MrBeast duyệt; `doctor.py` lint như tài liệu khác; cập nhật mỗi 5 tập |
| A2 | Bước 0: Neon High đọc nguồn, xem phim, ghi cảnh | Xem phim để lập danh mục là việc Gemini làm tốt (đọc video trực tiếp, có chuyển động, chữ trên hình). Nhưng Neon High là người chấm độc lập (Điều 8); nếu Neon High viết danh mục rồi chấm chương dựa trên đúng các cảnh đó thì không còn độc lập | Luật | **Carbon** lập danh mục cảnh (xem phim) và nháp nghiên cứu; Neon High giữ vai chấm. Muốn dùng Neon Medium làm danh mục thì Sếp phải chốt cách hiểu Điều 8 (chỉ áp Neon High hay cả họ Neon) |
| A3 | GPT kiểm dữ kiện chéo | Tốt, rẻ, khác họ với người làm (Carbon nháp facts) | — | Giữ, chỉ cho số, ngày, lời trích so với nguồn; một lượt, gộp vào danh sách nghi của Neon Medium |
| A4 | Bước 1: GPT chấm chéo kịch bản | Không có dữ liệu cho thấy cổng kịch bản bỏ sót lỗi (lỗi nặng sau này đều ở hình). Hai danh sách góp ý (Neon High tiếng Đức, GPT) dễ ngược nhau và thêm vòng Opus | Chi phí | Bỏ GPT chấm văn; GPT chỉ ở dữ kiện (A3). "Gom góp ý một danh sách/vòng" giữ cho cổng Neon High |
| A5 | Bước 2: Neon Medium nghe giọng | **Trái** `decisions.md` 2026-12-04 và `AGENTS.md` (Neon High giữ cổng giọng). Giọng E003 3/4 lượt trượt dù Neon High nghe | Luật + chất lượng | Neon High nghe như cũ. Codex chạy TTS, thử tên, sửa từ điển phát âm |
| A6 | Bước 3: Neon High chọn cảnh từng câu | Trái Điều 8 (người dựng) và "người làm không tự chấm" vì bước 5 Neon High chấm chương. Thêm: chọn cảnh **là** kế hoạch cảnh (khâu Opus); giao hẳn cho Gemini là mất "bàn tay Opus" ở hình | Luật + bàn tay Opus | **Carbon đề cử** 2-3 ứng viên mỗi câu/mốc kèm khung thật (tờ ứng viên); **Opus chọn** và viết `edl.json` theo chương |
| A7 | Bước 3: Opus viết ý tưởng 10-15 dòng/chương | Đúng: ý đồ hình là việc của đạo diễn | — | Giữ; đây là đầu vào cho Carbon đề cử |
| A8 | Bước 3: Codex chạy vòng máy (dựng, sửa lỗi máy, soi GPT) | Hợp lý: plan-lint 54-83 lượt trượt/tập, đa số lỗi cơ học (cảnh < 1 s, chuỗi cảnh ngắn, nhịp mở, khoảng cách chú thích). Nhưng có lỗi lint mang nghĩa (sàn tư liệu, đứng thay, sa bàn trước 2:00) cần đạo diễn. Codex là GPT, GPT lại soi ảnh ghép: nếu Codex đổi cảnh thì GPT chấm việc của GPT | Bàn tay Opus + luật | Codex chỉ sửa **cơ học** (danh sách đóng ở mục 4.4); đổi nguồn/đoạn tư liệu, đổi nghĩa cảnh, thêm/bớt minh họa về Opus |
| A9 | Opus duyệt ảnh ghép từng chương 1 lần, lần sau chỉ cảnh đổi | Đúng, rẻ: một trang ảnh ghép ~1.800 token ảnh; một chương 6-8 trang ~13 nghìn | — | Giữ; gộp vào phiên kế hoạch cảnh của chương |
| A10 | Bước 4: Carbon làm thumbnail | Carbon là người chấm thumbnail (`qc-thumbnail`): tự chấm. Thumbnail và metadata là khâu Opus | Luật | Opus ra 2 hướng cụ thể (khung nguồn, cắt, chữ ≤ 6 từ, bố cục); Codex dựng bằng `render_thumb.py` và chạy vòng máy; Carbon vẫn chấm |
| A11 | Bước 4: Gemini High viết mô tả | Metadata là khâu Opus; Neon Medium chấm gói đăng nên nếu Neon viết thì tự chấm | Luật | Carbon nháp mô tả theo khung `meta_check.py` (từ khoá, 150 ký tự đầu, nguồn bằng chữ); Opus sửa và duyệt; Neon Medium chấm gói |
| A12 | Bước 5: Codex sửa, Opus chỉ khi trượt ≥ 2 lần hoặc lệch phong cách | Rủi ro lớn nhất của nháp: lỗi nặng chương phần lớn là ý đồ hình (hình-lời). Codex chọn cảnh thay = sổ lỗi 81 lặp lại, và chờ 2 lượt trượt tốn 2 vòng render + chấm (mỗi vòng ~3,5 phút Neon + render) | Chất lượng + bàn tay Opus | Phân loại lỗi theo phiếu: cơ học → Codex sửa ngay; nội dung (hình-lời, sai vật, sai thời đại, nhịp cảm xúc) → Carbon đề cử thay thế kèm khung, **Opus chọn ngay vòng đầu**, theo lô một phiên/chương |
| A13 | Bước 6: Opus duyệt qua ảnh ghép + báo cáo | Đúng, giữ chốt mắt 6-8 khung + Điều 9 | — | Gói đầu vào ≤ 40 nghìn token |
| A14 | Điều phối mỗi tập: Sonnet 5.5 | Hợp lý về giá (bằng nửa Opus mỗi token). Nhưng phiên điều phối cũng phình nếu chạy cả tập | Chi phí | Điều phối theo sự kiện, mở phiên mới mỗi bước, đọc `HANDOFF.md` + `status.py show`; không đọc phiếu chấm |
| A15 | Token giảm 75-85% | Đúng chiều; nhưng nháp không tách được bao nhiêu nhờ ngữ cảnh nhỏ, bao nhiêu nhờ đổi model. Theo mục 5, giữ nguyên số việc của Opus mà chỉ hạ ngữ cảnh TB từ 470 xuống ~120 nghìn đã giảm ~75% | Ước tính | Tính theo lượt × ngữ cảnh (mục 5), mục tiêu đo ≤ 80 triệu |
| A16 | Chốt chặn E006: bản cuối ≥ 89, 0 lỗi nặng, vs-reference ≥ 75, tỷ lệ chương đạt lượt đầu không thấp hơn E003, Fable chấm mù | Tốt. Thiếu: chốt chặn theo bước (để biết bước nào tụt), sàn kịch bản lượt đầu, sàn soi ảnh ghép lượt đầu; E006 cũng là tập đầu chạy đầy đủ v4 nên lẫn tác động | Đo lường | Bảng chốt chặn theo bước (mục 6); ghi số đo theo bước trong `status.yaml` |
| A17 | Thiếu: worker Codex/Gemini làm được việc nhiều bước không | Chưa có tập nào dùng; Gemini quyền lệnh theo danh sách cho phép; Codex chế độ ghi chặn ghi `.git` và tắt mạng (Phụ lục A) | Khả thi | Bước 0 trên E006: MrBeast cho chạy thử 1 việc máy mỗi loại trước khi giao cả bước; không được thì Sonnet đúng vai (luật dự phòng `pipeline.md` 6.4) |
| A18 | Thiếu: hạn mức Gemini/GPT khi 2 tập/ngày | v5 chuyển thêm khoảng 40-60 lượt Gemini và vài trăm lượt Codex mỗi tập | Vận hành | `doctor.py` hoặc điều phối ghi hạn mức còn lại (`agy usage`, Codex) mỗi ngày; chạm 20% thì báo MrBeast |

---

## 4. Phương án v5

### 4.1 Nguyên tắc
1. **Ba họ, ba vai không trộn**: Neon High chỉ chấm. Carbon (và Neon Low/Medium ở vai cũ) làm nghiên cứu, danh mục, đề cử, nháp. GPT 6.2 sol soi hình (lượt chỉ đọc) và Codex chạy máy (worker). Không model nào chấm việc chính nó làm ra.
2. **Opus đạo diễn ở mọi chỗ nội dung và hình được quyết**: kịch bản (toàn bộ), ý đồ hình, chọn cảnh, code minh họa, hướng thumbnail, chốt. Gemini/Codex chỉ chuẩn bị lựa chọn và thực thi.
3. **Một phiên Opus = một việc, đầu vào là gói**: Codex soạn gói (`qa/pack/<bước>[_chNN].md`, ≤ 40 nghìn token gồm ảnh); Opus không tự đi đọc file lớn. Kết quả Opus ghi file một lần (chương `edl` viết trọn, không sửa vặt nhiều lượt).
4. **Sửa theo loại lỗi, không theo số lần trượt**: lỗi cơ học → Codex; lỗi nội dung → Opus ngay vòng đầu.

### 4.2 Bảng phân vai
| # | Bước | Làm | Chấm | Opus dùng ở đâu | Sonnet |
|---|---|---|---|---|---|
| 0 | **Sổ tay đạo diễn** (một lần, cập nhật mỗi 5 tập) | Opus High | Neon Medium đối chiếu luật (không mâu thuẫn); MrBeast duyệt | Viết ≤ 4 nghìn token: phong cách hình, nhịp cắt theo loại đoạn, cách dùng sa bàn, cảm xúc, điều cấm, 10-15 cặp đúng/sai từ phiếu chương E002-E005 | — |
| 1 | Quét sóng, lọc đề (theo lô) | Neon Medium quét | Sếp duyệt qua MrBeast | Lọc, xếp hạng 3-5 đề (phiên ngắn mỗi lô) | Kéo vidIQ |
| 2a | Tư liệu | Neon Low tìm; Codex tải, khai `footage.py`, giấy phép | Opus xem kèm 2b | — | — |
| 2a+ | **Danh mục cảnh từ xem phim** (mới vai) | **Carbon** xem nguồn (cắt đoạn ≤ 10 phút), ghi mốc, vật, người, nơi, chuyển động, chữ trên hình; máy trích 3 khung mỗi cảnh | GPT 6.2 sol soi cờ sai thời đại/chữ đài như nay | — | — |
| 2b | Đóng gói gđ1 | Opus (góc, chọn tiêu đề trình) | Neon Medium (promise) | Phiên ngắn | vidIQ (`dat-tieu-de`) |
| 3a | Số liệu thô | Carbon Medium | — | — | — |
| 3b | Brief + `facts.md` | Opus viết brief; **Carbon nháp `facts.md`** có mã nguồn | Neon Medium fact-check; GPT kiểm chéo số/ngày/trích | Brief; xử lý dòng nghi (danh sách gộp) | — |
| 3c | **Kịch bản** | **Opus High viết toàn bộ** `script.de.md`, tự sửa | Máy A.9; **Neon High** (một danh sách/vòng, ≤ 3 vòng) | Toàn bộ | — |
| 3c+ | Bản lược `script.vi.md` | Neon Medium tóm theo khung cố định | Opus liếc trong phiên sửa cuối (không chặn) | — | — |
| 3d | Hình mở + bảng phủ theo câu | Carbon đề cử 8-12 ứng viên hình mở và ứng viên phủ từng câu từ danh mục; máy `coverage.py` | GPT (`hook`, `coverage --review`) | **Duyệt/sửa bảng phủ** (ý đồ hình theo câu), ghi ngoại lệ | — |
| 4a | Giọng | **Codex** chạy `voice.py --audition`, TTS, Whisper, sửa `lexicon.yaml` (chỉ cách viết phát âm) | **Neon High** (giữ) | Chỉ khi phải đổi chữ kịch bản | — |
| 4b | **Kế hoạch cảnh theo chương** | Carbon dựng **tờ ứng viên** mỗi chương (2-3 đoạn mỗi mốc lời, 3 khung mỗi đoạn, theo ý đồ hình); Codex ghép `edl.json`, chạy `timeline.py`, `plan_lint.py` | Máy (lớp chặn 1) | **Một phiên mỗi chương**: viết ý đồ hình 10-15 dòng → Carbon đề cử → Opus xem khung, chọn, viết phần `edl` của chương một lần | — |
| 4b+ | Minh họa / sa bàn | **Opus viết code minh họa** (luật); Codex cắt nền, kiểm mép `check_cutout.py`, chụp khung | GPT (asset, ảnh ghép) | Code + duyệt khung chụp | — |
| 4c | Cắt clip, ảnh ghép | Máy; Codex chạy | **GPT 6.2 sol** (lớp chặn 2) | — | — |
| 4d | Sửa sau ảnh ghép | Codex sửa cơ học; lỗi nội dung: Carbon đề cử thay thế kèm khung | GPT soi lại | **Duyệt ảnh ghép mỗi chương 1 lần** (sau lượt GPT đầu); chọn thay thế theo lô; ngoại lệ `asset_override.md` (chỉ Opus) | — |
| 4e | Render chương, frame-check, chấm chương | Codex chạy `render.py`, `frame_check.py` (sổ lỗi 83), gửi chấm song song (V7) | **Neon High** (lớp chặn 3) | Lỗi nội dung từ phiếu: chọn thay thế theo lô (một phiên/chương) | — |
| 5 | Thumbnail + metadata | Opus ra **2 hướng cụ thể**; Codex dựng `render_thumb.py`, tờ kiểm, vòng máy; **Carbon nháp mô tả** theo `meta_check.py` | Máy; vidIQ; GPT; **Carbon** chấm thumbnail; Neon Medium chấm gói | Hướng + duyệt 2 phương án; sửa, duyệt mô tả | vidIQ chấm |
| 6a-b | Bản cuối, so kênh mẫu | Codex ghép từ cache, `render_check` | **Neon High** qc-final, vs-reference | — | — |
| 6c | Chốt | — | — | Chốt mắt 6-8 khung + `preview.png`, Điều 9, signoff (gói tóm tắt) | — |
| 6d | Giao kho | **Codex** `deliver.py` (cần mạng, rclone) | — | — | Dự phòng |
| 7 | Số liệu sau đăng | Neon Medium phân tích | Sếp | — | vidIQ |
| — | Điều phối tập | — | — | — | **Sonnet 5.5**, phiên theo bước |
| — | MrBeast | — | — | Opus (ngoài tập, không tính vào ước tính) | — |

Model id dùng (trùng `core/config.yaml`): `gemini-4-neon-high`, `gemini-4-neon-medium`, `gemini-4-neon-low`, `gemini-4-carbon-medium`, `gpt-6.2-sol`. Danh mục cảnh và tờ ứng viên đề xuất thử `gemini-4-carbon-high` so với `-medium` ở E006 (cùng 2 nguồn, Opus chấm mù độ đúng), chọn bản đúng hơn; chưa có dữ liệu Carbon xem phim trong dự án.

### 4.3 Đầu vào / đầu ra mỗi phiên Opus (một tập chuẩn 22-26 phút, ~10 chương)
| Phiên | Đầu vào (gói, ≤ 40 nghìn token) | Đầu ra | Lượt dự kiến |
|---|---|---|---|
| Lọc đề (phần chia cho 1 tập của lô) | phiếu sóng Neon, bảng vidIQ, `kho.md` (dòng đã làm) | 3-5 đề xếp hạng | 8 |
| Đóng gói gđ1 | đề đã duyệt, top tiêu đề `dat-tieu-de`, `footage.yaml` tóm tắt | phiếu lời hứa, góc | 10 |
| Brief + dòng nghi | `raw.md` tóm tắt, `facts.md` nháp, danh sách nghi gộp (Neon + GPT) | `brief.md`, `facts.md` sửa | 12 |
| Viết kịch bản | brief, facts, sổ tay đạo diễn, A.1-A.9 sổ tay (đúng mục), danh mục tư liệu tóm tắt | `script.de.md` toàn bộ | 25 |
| Sửa kịch bản (≤ 2 vòng) | danh sách gộp một vòng của Neon High + máy A.9 | bản sửa | 2 × 10 |
| Duyệt bảng phủ + hình mở | `coverage.md` do Carbon điền + phiếu GPT, ảnh ứng viên hình mở | bảng phủ đã duyệt, ngoại lệ | 12 |
| Kế hoạch cảnh chương N (×10) | đoạn kịch bản chương + mốc giọng, sổ tay đạo diễn, tờ ứng viên (6-8 trang ảnh ~13 nghìn token), lỗi lint mang nghĩa nếu có | ý đồ hình, phần `edl` chương (viết một lần), duyệt ảnh ghép sau lượt GPT đầu | 12 mỗi chương |
| Minh họa (×2-4) | ý đồ, asset đã cắt, khung chụp | code minh họa | 10 mỗi khối |
| Sửa nội dung theo lô (×~6) | dòng lỗi nội dung từ phiếu GPT/Neon (trích nguyên văn), ứng viên thay thế kèm khung | cảnh thay | 6 |
| Thumbnail + metadata | 2 hướng thumbnail mẫu (tờ `tao-thumbnail`), khung nguồn ứng viên, nháp mô tả Carbon, kết quả `meta_check` | 2 hướng, duyệt 2 phương án, mô tả duyệt | 12 |
| Chốt | báo cáo qc-final, vs-reference, 6-8 khung then chốt, `preview.png`, bảng Điều 9 điền sẵn chỗ máy kiểm được | Điều 9, signoff | 12 |

Gói do Codex soạn bằng lệnh có sẵn (`status.py show`, `plan_lint.py` đầu ra, trích dòng phiếu) cộng một script đóng gói nhỏ (việc làm của đợt áp, mục 7). Phiên Opus nạp `AGENTS.md` tự động; không mở `edl.json` cả tập, `gates.jsonl`, `log.md`, phiếu chấm nguyên file.

### 4.4 Luật leo thang về Opus
Về Opus (theo lô, phiên ngắn) khi:
1. Đổi **bất kỳ chữ nào** trong `script.de.md` (kể cả để sửa phát âm). Codex chỉ sửa cách viết trong `lexicon.yaml`.
2. Đổi **nguồn hoặc đoạn tư liệu** của một cảnh, đổi nghĩa cảnh, thêm/bớt/đổi minh họa, sa bàn, chú thích, nhãn người nói.
3. Phiếu GPT hoặc Neon High có lỗi loại: hình không khớp lời, sai người/vật/nơi, sai thời đại, đứng thay dưới câu khẳng định cụ thể, nhịp cảm xúc, lặp hình gây chán, tôn trọng người chết, Quốc xã → Opus ngay **vòng đầu**, không chờ trượt lần 2.
4. `plan_lint` lỗi mang nghĩa: sàn tư liệu (cả tập, 6 phút đầu, đoạn 6 phút), sa bàn trước 2:00, khối minh họa > 30 s, đứng thay, hình mở, dùng lại hình.
5. Chương chấm < 80 hoặc cùng một cảnh trượt 2 lượt vì bất kỳ lý do gì.
6. Mọi ngoại lệ (`asset_override.md`, `status.py override`), mọi `status.py resume` đề nghị lên MrBeast.

Codex tự sửa (không leo thang), chỉ khi không đổi nguồn và nghĩa cảnh: cảnh < 1 s, chuỗi cảnh < 2 s, chuyển cảnh đầu giây 5-8 bằng dời mốc ≤ 1 s, khoảng cách/số chú thích, độ dài chữ, vị trí nhãn, cắt viền, dời điểm vào ≤ 1 s (`--fix-edges`), âm lượng, `crop`, khung trống frame-check do mốc chuyển động. Mỗi lần sửa Codex ghi `log.md` một dòng.

Leo thang về Sonnet (dự phòng `pipeline.md` 6.4): worker Codex hoặc Gemini lỗi hai lần cùng việc máy. Leo thang về MrBeast: như hiện hành (`can_sep`, cổng Neon High lỗi, hết credit).

### 4.5 Giảm ngữ cảnh (áp cho mọi phiên Claude, kể cả Sonnet)
1. Phiên mới mỗi việc ở bảng 4.3; kết thúc ghi `HANDOFF.md` ≤ 1 trang.
2. Đo và hạ **ngữ cảnh mở phiên** (81-87 nghìn token ở v4): tắt máy chủ MCP không dùng cho worker tập (Canva, Drive, Higgsfield, Chrome…; vidIQ chỉ bật cho Sonnet), skill liệt kê chỉ của dự án. Cách tắt cụ thể kiểm ở bước 0 E006; mục tiêu ≤ 50 nghìn.
3. Không đọc file lớn trọn vẹn: `edl.json` theo chương (lệnh xem gọn), phiếu chấm chỉ dòng lỗi, `gates.jsonl` qua `status.py`.
4. Gộp lệnh: một lượt nhiều lệnh song song; ghi file trọn thay vì nhiều lần sửa vặt.
5. Effort: Opus Medium mặc định; High cho kịch bản, ý đồ hình, sổ tay đạo diễn.
6. Ảnh: tờ ứng viên/ảnh ghép thu về cạnh dài ≤ 1.568 px (~1.800 token mỗi trang); không gửi khung 1080p rời.

---

## 5. Ước tính token Claude mỗi tập

**Cách tính**: token đọc ngữ cảnh ≈ Σ (lượt × ngữ cảnh trung bình của phiên). Ngữ cảnh trung bình phiên ngắn = mở phiên (50-90 nghìn) + gói (≤ 40 nghìn) + phần tăng trong phiên (~nửa đầu ra và kết quả lệnh) ≈ **90-150 nghìn**. Lượt lấy theo bảng 4.3; biên ±40%.

| Phiên Opus | Lượt | Ngữ cảnh TB | Đọc |
|---|---|---|---|
| Lọc đề + đóng gói gđ1 | 18 | 90 nghìn | 1,6 triệu |
| Brief + dòng nghi | 12 | 100 nghìn | 1,2 triệu |
| Kịch bản viết + 2 vòng sửa | 45 | 130 nghìn | 5,9 triệu |
| Bảng phủ + hình mở | 12 | 120 nghìn | 1,4 triệu |
| Kế hoạch cảnh 10 chương | 120 | 110 nghìn | 13,2 triệu |
| Minh họa 3 khối | 30 | 110 nghìn | 3,3 triệu |
| Sửa nội dung theo lô (~6) | 36 | 100 nghìn | 3,6 triệu |
| Thumbnail + metadata | 12 | 100 nghìn | 1,2 triệu |
| Chốt | 12 | 110 nghìn | 1,3 triệu |
| **Tổng Opus** | **~300** | **~110 nghìn** | **~33 triệu (biên 25-60)** |

| | E003 thật | v5 ước (giữa / biên) | Thay đổi |
|---|---|---|---|
| Lượt Opus | 917 | 300 / 200-450 | −50-78% |
| Đọc ngữ cảnh Opus | 431 triệu | 33 / 25-60 triệu | **−86-94%** |
| Ghi bộ nhớ đệm Opus | 2,6 triệu | ~3,5 triệu (≈ 25 phiên × 140 nghìn) | +35% |
| Đầu ra Opus | 617 nghìn | 350-450 nghìn (kịch bản, `edl`, code minh họa, suy nghĩ) | −27-43% |
| Sonnet (điều phối + vidIQ) | ~0 | ~120 lượt × 60 nghìn ≈ 7-9 triệu đọc | mới |
| **Quy ra giá API** (Opus đọc $0,20, ghi $5-8, ra $20 mỗi triệu; Sonnet đọc $0,10, ghi $2,5-4, ra $10) | **$112-120** | **$35-50** (Opus $31-44, Sonnet $4-6) | **−55-70%** |

Đọc bảng:
- Token đọc giảm mạnh hơn tiền vì phần ghi bộ nhớ đệm (mỗi phiên mới ghi lại phần đầu) chiếm tỉ trọng lớn hơn khi phiên ngắn. Nếu hạn mức gói Claude tính theo token thì mức giảm gần với −85-94%; nếu tính theo giá thì gần −55-70%.
- **Tách nguồn giảm**: chỉ hạ ngữ cảnh TB 470 → 120 nghìn mà giữ nguyên 917 lượt đã ra 110 triệu (−74%). Chuyển vòng máy sang Codex/Carbon cắt thêm ~600 lượt → 33 triệu. Tức ~3/4 mức giảm đến từ phiên gọn, ~1/4 từ đổi người làm.
- Mục tiêu chốt cho E006: **Opus ≤ 80 triệu đọc, ≤ 450 lượt**; vượt thì xem bước nào phình (đo theo bước).
- Tải dời sang model khác mỗi tập (ước): Gemini +40-60 lượt (danh mục ~20-30 đoạn ≤ 10 phút, tờ ứng viên 10 chương, đề cử thay thế, nháp facts/mô tả/bản lược), tổng ~100-120 lượt Gemini/tập; Codex: các phiên worker máy + 300-450 bản ghi GPT như nay. Với 2 tập/ngày: ~200-240 lượt Gemini/ngày, cần theo dõi hạn mức (A18).

---

## 6. Chốt chặn chất lượng
Mốc so: E002 (bản cuối 89), E003 (89,7; vs-reference 75,3; chương đạt lượt đầu 4/9 = 44%; kịch bản lượt đầu 81; ảnh ghép lượt đầu trượt 72%).

| Bước | Chỉ số | Sàn E006 | Không đạt thì |
|---|---|---|---|
| Kịch bản | Neon High lượt đầu; số lượt | ≥ 81; ≤ 3 lượt | Quay về Opus tự làm facts/bảng phủ (bỏ nháp Carbon) |
| Kịch bản (mù) | Fable 5.2 chấm mù kịch bản E006 so E003 | không thấp hơn | Như trên |
| Danh mục / tờ ứng viên | Opus chấm mù 30 cảnh: đúng vật/người/nơi/năm | ≥ 90% | Đổi Carbon High ↔ Medium; vẫn dưới thì GPT mô tả khung như cũ |
| Giọng | Neon High lượt đầu; khớp Whisper | ≥ E003 (71) và ≥ 0,98 | Thử tên về Opus |
| Kế hoạch cảnh | Ảnh ghép GPT lượt đầu trượt; lượt plan-lint | ≤ 50% (E003 72%); ≤ 60 lượt | Xem lại tờ ứng viên; Opus phiên theo chương giữ nguyên |
| Chương | Đạt lượt đầu; lỗi nặng "hình-lời" lượt đầu | ≥ 44%; giảm so E005 | Leo thang Opus sớm hơn (mọi lỗi chương về Opus) |
| Fable mù | 1 chương E006 so 1 chương E003 cùng loại | không thấp hơn | Như trên |
| Thumbnail | Carbon lượt đầu; vidIQ | ≥ 85; ≥ 80 | Opus làm lại hướng |
| Bản cuối | Neon High; lỗi nặng; vs-reference | ≥ 89; 0; ≥ 75 | Không giao kho tới khi đạt; tập sau quay về v4 ở bước tụt |
| Claude | Opus đọc / lượt | ≤ 80 triệu / ≤ 450 | Xem bước phình, sửa gói |

Bước nào không đạt thì **chỉ bước đó** quay về phân vai v4, các bước khác giữ v5. Ghi số đo theo bước vào `status.yaml` (`v5_metrics`).

---

## 7. Kế hoạch thử E006
1. **Đợt áp (trước khi mở E006, MrBeast quyết)**: sửa skill `san-xuat-tap`, `tu-lieu`, `viet-kich-ban`, `giong`, `dung-tap`, `qc-tap`, `dong-goi`, `tao-thumbnail`, `giao-kho` theo bảng 4.2; thêm vai Gemini `shot-catalog`, `candidates`, `facts-draft`, `meta-draft`, `script-vi` vào `gemini_run.py`; script đóng gói `pack.py` cho mục 4.3; Opus viết sổ tay đạo diễn (bước 0). Phần chạm `core/` lên main theo nhịp V14; E006 mở trên `core_ver` mới.
2. **Bước 0 E006 (khả thi, ≤ 30 phút, MrBeast cho)**: Orca worker `--agent codex --model gpt-6.2-sol` chạy một việc máy có ghi file + git + mạng (vd `footage.py add` một nguồn); worker `--agent antigravity --model gemini-4-carbon-medium` lập danh mục một đoạn 10 phút; đo ngữ cảnh mở phiên Opus sau khi tắt MCP. Hỏng thì việc đó chạy bằng Sonnet (v4) và ghi lý do.
3. **Chạy E006 trọn v5**, Sonnet điều phối; mọi phiên Opus ghi vào `log.md` một dòng (phiên, lượt, đầu vào).
4. **Đo**: `status.py metrics E006` + bảng mục 6; Fable 5.2 chấm mù kịch bản và 1 chương so E003 (một lượt, chỉ đọc).
5. **Quyết**: đạt hết → giữ v5 cho E007+; tụt bước nào → bước đó về v4 (mục 6). E006 cũng là tập đầu chạy đầy đủ v4 (một phiên một bước) nên so theo bước, không so tổng.
6. Song song: E004, E005 đang dở giữ nguyên luồng hiện tại (luật cứng 16), không áp v5 giữa tập.

---

## 8. Rủi ro
| Rủi ro | Khả năng | Ứng phó |
|---|---|---|
| Worker Codex/Gemini không chạy được nhiều bước trong Orca (quyền lệnh, sandbox, hỏi xác nhận) | Vừa (chưa có tập nào dùng; Phụ lục A) | Bước 0 E006; dự phòng Sonnet đúng vai |
| Carbon mô tả sai cảnh → tờ ứng viên kém | Vừa (chưa có dữ liệu Carbon xem phim) | Opus luôn xem khung (sổ lỗi 81), chốt chặn ≥ 90% đúng |
| Mất "bàn tay Opus" ở hình vì Opus chỉ chọn trong ứng viên | Thấp-vừa | Opus viết ý đồ trước, được yêu cầu thêm ứng viên hoặc tự tìm trong danh mục; sổ tay đạo diễn; Fable chấm mù 1 chương |
| Hai lớp GPT (Codex sửa + GPT soi) | Thấp | Codex chỉ sửa cơ học, không đổi nguồn/nghĩa cảnh |
| Phiên ngắn mất mạch giữa các chương (giọng hình lệch nhau) | Vừa | Sổ tay đạo diễn + ý đồ hình cả tập viết một lần ở phiên bảng phủ, mỗi phiên chương nhận lại |
| Hạn mức Gemini/Codex khi 2 tập/ngày | Vừa | Theo dõi hằng ngày (A18) |
| E006 lẫn tác động v4 và v5 | Cao | Đo theo bước; chấp nhận |
| Ghi bộ nhớ đệm tăng khi nhiều phiên | Chắc chắn | Đã tính trong mục 5; không gộp phiên lại để tiết kiệm ghi |

---

## 9. Điểm cần Sếp chốt
1. **"Opus giữ 7 khâu cốt lõi" (decisions 2026-12-04) đổi thành "Opus đạo diễn 7 khâu"**: Opus vẫn quyết và viết phần sáng tạo của 7 khâu; Carbon nháp facts và mô tả, đề cử ứng viên hình; Codex dựng thumbnail theo hướng Opus và chạy vòng máy. Kịch bản và code minh họa vẫn do Opus viết toàn bộ.
2. **Điều 8 hiến pháp**: xác nhận Neon (ít nhất Neon High) chỉ duyệt, không dựng; việc dựng không sáng tạo giao **Carbon**. (Nếu Sếp muốn dùng Neon Medium làm danh mục cảnh thì cần ghi rõ Điều 8 chỉ áp Neon High.)
3. **Giữ Neon High nghe giọng** (bác mục Neon Medium của nháp).
4. **Codex làm worker có quyền ghi, git và mạng** trong worktree tập (TTS, tải tư liệu, rclone giao kho). Quyền rộng hơn chế độ chỉ đọc đang dùng cho GPT.
5. **`script.vi.md` do Neon Medium tóm** thay vì Opus.
6. (Tuỳ chọn) **Haiku 5.5 kéo vidIQ** thay Sonnet (decisions 2026-12-04 ghi Sonnet): giá đọc rẻ hơn ~20 lần; khoản tiết kiệm nhỏ (vài lượt mỗi tập), chỉ nên làm nếu thử đạt.
7. **Sổ tay đạo diễn** đặt ở tầng sổ tay (phụ lục `craft-playbook.md`), MrBeast duyệt, không thêm luật mới.

Không có xung đột nào với luật cứng 1-16, hiến pháp Điều 3, card-rules, title-thumbnail-rules v5.4 nếu Sếp chốt 7 điểm trên như đề xuất.

---

## Phụ lục A. 4 lượt thử nhỏ trước lệnh dừng (2026-12-07, thư mục nháp, không đụng tập)
Chỉ để tham khảo; Sếp đã bỏ bước kiểm thử, không chạy thêm.
| Thử | Kết quả |
|---|---|
| `agy` Neon Low chạy `python3` + `git commit` trong repo nháp, quyền theo danh sách `command(python3 *)`, `command(git *)` | Chạy được, 30 giây |
| `agy` Neon Medium xem 60 giây phim NASA (F26 của E003, bản 640 px) và lập danh sách cú máy | 10 cú máy, mốc giây, chuyển động máy, chữ trên hình; 64 giây |
| `agy` Neon High đọc `AGENTS.md` + `card-rules.md` + `craft-playbook.md` (127 KB), trả 6 câu hỏi luật có trích dòng | 6/6 đúng, 50 giây |
| `codex exec -s workspace-write` chạy script + git commit | Script chạy; **git bị sandbox chặn** (không ghi được `.git`); chế độ này mặc định không có mạng |
Thêm: `orca agent installed` liệt kê `codex`, `antigravity`; `agy models` có `gemini-4-neon-high/medium/low`, `gemini-4-carbon-medium/high`, cả `neon-xhigh`; `~/.codex/config.toml` mặc định `gpt-6.1-sol`, nên mọi lệnh Codex phải ghi rõ `-m gpt-6.2-sol` như `gpt_review.py` đang làm.
