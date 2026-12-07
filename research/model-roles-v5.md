# Phân vai model luồng v5 cho Raumzeugen (audit phương án nháp của MrBeast + phương án sửa)
Người viết: Opus 5.5 (worker audit, effort High), 2026-12-07. Trạng thái: **Fable 5.2 vòng 3 ĐẠT 84/100** (đã sửa theo 4 lỗi vừa, 5 lỗi nhẹ của phiếu vòng 3, không chấm lại); **Sếp CHỐT 2026-12-07** (8 điểm mục 10 + 3 điều chỉnh ở mục 11; mục 11 thắng chỗ nào lệch các mục trên). Áp thành luật: `docs/pipeline.md` mục 12, `docs/decisions.md` 2026-12-07, `core/config.yaml roles_v5`. **Áp từ E006**; E004, E005 giữ cách cũ tới khi xong.
Bản 3 (sửa theo phiếu Fable 5.2 vòng 2, 78/100, `research/model-roles-v5-fable-v2.md`: đếm lại lỗi E005 theo loại, giá có bản chép và thời hạn bộ nhớ đệm đo thật, một phiên mỗi chương, người chạy máy khác người chấm, chốt chặn Sonnet điều phối). Bản 2 (sửa theo phiếu vòng 1, 67/100, `research/model-roles-v5-fable-v1.md`): bỏ mọi bước thử; vai mới chỉ giao cho model đã làm đúng loại việc đó ở E001-E005, chỗ nào không có kinh nghiệm thì ghi rõ và có đường lui; tính lại tiền có nguồn giá; thêm giờ đồng hồ, RAM, hạn mức; sửa số.

Căn cứ chỉ đọc: `AGENTS.md`, `docs/channel-dna.md` 5.5, `docs/decisions.md`, `docs/pipeline.md` (mục 0-11, gồm cổng frame-check sổ lỗi 83), `docs/error-log.md` (1-83), `core/config.yaml`, skill `.agents/skills/*`, `research/pipeline-v4-proposal.md`. **Số liệu thật** của 5 tập (chụp 2026-12-07 khoảng 07:30; E004, E005 đang dở nên số còn trôi): `status.py metrics` (E001 repo chính, E002 pollock, E003 wahoo, E004 tuna, E005 leatherjacket), `status.yaml`, `qa/gates.jsonl`, `qa/gemini_runs.jsonl`, `qa/gpt_review.jsonl`, `qa/qc-chapter_*.md`, `log.md`. Bản chép số đo: `research/model-roles-v5-data/`.
**Sếp đổi giữa chừng (2026-12-07)**: không chạy kiểm thử khả thi. Trước lệnh dừng em đã chạy 4 lượt thử nhỏ ở thư mục nháp (Phụ lục A). **Không vai nào trong phương án dựa vào các lượt thử đó.**

---

## Tóm tắt 1 trang

**Chỗ tốn Claude là ngữ cảnh mỗi lượt, không phải số việc Opus làm.** E003: 917 lượt Opus, đọc ngữ cảnh 431 triệu token, trung bình **470 nghìn/lượt** (E002 509, E004 500, E005 545 nghìn). Quy ra giá API (nguồn giá mục 5, bộ nhớ đệm 1 giờ đo trong nhật ký): E003 ≈ **$119,5**, trong đó 72% là đọc lại ngữ cảnh. Bước tốn nhất là kế hoạch cảnh + ảnh ghép (253/447 triệu = 57% theo số gán bước của MrBeast).

**Lỗi chất lượng lớn nhất cũng nằm ở kế hoạch cảnh.** Lỗi nặng ở lượt chấm chương đầu, đếm theo loại (bảng 1.4): E005 có 21 lỗi nặng ở 8/11 chương: **13 chọn sai** (hình không khớp lời, sai người, sai vật, sai thời đại, sai trạng thái), **6 lỗi dựng/kỹ thuật** (màn hình hoặc đồ họa trống, tiếng gốc cắt hỏng), **2 thiếu nguồn** (thủng sàn tư liệu, thẻ chữ tĩnh 16 giây). E003: 5 lỗi nặng (4 chọn sai, 1 minh họa sai vật lý) trên 9 chương; E004: 3 (cả 3 chọn sai) trên 8 chương. Sổ lỗi 81: Opus chọn theo mô tả danh mục, không xem khung (ch02 E003 87 → 79 → 79 → 78). Nguồn nghèo (một góc cửa sổ 16 mm ~60% chương E005 ch02) làm chọn sai dễ hơn.

**Phương án nháp của MrBeast** đúng hướng nhưng có **4 chỗ trái luật đã chốt** (Neon Medium nghe giọng; Neon High vừa chọn cảnh vừa chấm chương, trái hiến pháp Điều 8; Carbon vừa làm vừa chấm thumbnail; Gemini viết mô tả và Codex sửa cảnh chạm "Opus giữ 7 khâu") và **giao việc cho model chưa từng làm việc đó** (Neon High chọn cảnh, Carbon làm thumbnail, Codex sửa cảnh): trái chỉ đạo "phân vai theo kinh nghiệm E001-E005".

**Phương án sửa** (mục 4), 4 nguyên tắc:
1. **Giữ vai đã chứng minh**: Neon High chỉ chấm 4 cổng tiếng Đức + so kênh mẫu; Neon Medium fact-check, chấm lời hứa, chấm gói; Carbon nghiên cứu, chấm thumbnail; GPT 6.2 sol soi hình, mô tả danh mục cảnh, xếp hạng hình mở, soi bảng phủ; Sonnet kéo vidIQ.
2. **Opus làm đạo diễn, bỏ việc thợ**: viết toàn bộ kịch bản, bảng phủ (ý đồ hình theo câu), **chọn từng cảnh bằng khung thật** trên tờ ứng viên máy dựng, code minh họa, thumbnail + metadata, chốt. Lỗi nội dung về Opus ngay vòng đầu.
3. **Việc máy chuyển khỏi Opus** sang người chạy theo thứ tự Sếp đặt: **Gemini** (`agy`, Neon Medium; Neon Low ở bước thumbnail) → **Codex** → **Sonnet** (đường lui `pipeline.md` 6.4); người chạy máy luôn khác model với người chấm của bước nên Codex bị bỏ ở các bước GPT soi. Phần này **chưa có kinh nghiệm** ở dự án (mọi lượt Gemini/GPT trước nay là một lời nhắc, không phải worker nhiều bước): chạy thẳng trên E006, hỏng 2 lần một việc thì lui ngay.
4. **Phiên Opus ngắn theo việc, gói đầu vào gọn** (≤ 60 nghìn token kể cả ảnh), không đọc file lớn trọn vẹn.

**Ước tính Claude mỗi tập** (mục 5, bốn mức): Opus đọc ngữ cảnh **27,5 / 44,7 / 65 triệu** (thấp / giữa / cao) so 431 triệu: **−85 đến −94%**. Tiền Claude **$46-59 / $62-77 / $91-112** so $119,5: **mức giữa −36 đến −48%** (cả dải −6 đến −61%), vì phần ghi bộ nhớ đệm chiếm phần lớn tiền khi phiên ngắn. Nếu chưa cắt được ngữ cảnh mở phiên thì tiền giảm 25-46%. Khoảng 4/5 mức giảm token đến từ phiên gọn, 1/5 từ chuyển việc máy khỏi Opus. Nháp MrBeast ghi 75-85%: đúng nếu đo bằng token, quá lạc quan nếu đo bằng tiền. **Kỳ vọng chất lượng thận trọng**: sổ lỗi 81 (xem khung trước khi chọn) đã chốt 2026-12-06 nhưng E005 lập kế hoạch cảnh cùng ngày vẫn trượt 87% cảnh ở lượt soi đầu (`log.md` không ghi có xem khung hay không); v5 buộc xem khung bằng cách tờ ứng viên là đầu vào duy nhất của phiên chương, nhưng chưa tập nào chạy cách này.

**2 tập/ngày** (mục 6): v5 không đổi kết luận phần cứng của v4 (máy 16 GB dùng chung ≈ 1 tập/ngày; 2 tập/ngày cần kiến nghị K1). v5 gỡ một nút khác: hạn mức Claude khi 3 làn chạy song song (token đọc mỗi tập giảm ~90%).

**Đánh giá trên E006 + E007** (mục 8), so theo từng bước, lui từng bước. **Cần Sếp chốt** 8 điểm (mục 10).

---

## 1. Số liệu thật E001-E005

### 1.1 Tổng quan theo tập
| | E001 | E002 | E003 | E004 (dở) | E005 (dở) |
|---|---|---|---|---|---|
| Lượt Claude (gần như toàn Opus) | lẫn phiên dựng hệ thống | 702 | 917 | 866 | 1.003 |
| Đọc ngữ cảnh | — | 357 triệu | 431 triệu | 433 triệu | 547 triệu |
| Ngữ cảnh trung bình/lượt | — | 509 nghìn | 470 nghìn | 500 nghìn | 545 nghìn |
| Đầu ra Claude | — | 628 nghìn | 617 nghìn | 603 nghìn | 763 nghìn |
| Làm thật (phút) | 551 | 534 | 668 | 532 | 519 |
| Lượt Gemini (`gemini_runs.jsonl`) | 82 | 74 | 63 | 38 | 54 |
| Lượt Neon High (metrics) | 67 | 48 | 53 | 29 | 36 |
| Bản ghi GPT | 122 | 177 | 334 | 449 | 358 |
| Chương: số / lượt / trượt lượt đầu | 10 / 46 / 10 | 8 / 32 / 8 | 9 / 32 / 5 | 8 / 17 / 2 | 11 / 22 / 11 |
| Kịch bản Neon High lượt đầu / số lượt | 82 / 8 | 87 / 6 | 81 / 4 | 84 / 4 | 81 / 6 |
| Bản cuối Neon High | 84,3 (ngoại lệ Sếp) | 86 → 89,7 → 89 | 91 → 89,7 | — | — |
| vs-reference | 67,3 | 73,3 / 72,7 | 73,7 / 75,3 | — | — |
| plan-lint lượt / trượt (E004, E005 lúc chụp, còn tăng) | 43 / 11 | 86 / 37 | 104 / 54 | 68 / 31 | 107 / 83 |
| Cảnh trượt lượt soi ảnh ghép đầu (`status.yaml first_pass_sheet_fail`, `gpt_review.py:282`: cảnh trượt / cảnh được soi) | — | 26% | 72% | 64% | 87% |
| Gỡ cờ dừng | 28 | 18 | 11 | 6 | 8 |

Số lượt Gemini E004, E005 tính từ file gốc lúc chụp (metrics ghi 35, 53 vì chụp sớm hơn vài phút). Số E003 em đo 917 lượt / 431 triệu; số MrBeast đưa (~950 / 447 triệu) lấy khoảng thời gian rộng hơn, chênh 3%.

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

Giọng và thumbnail gần như không cần phán đoán của Opus nhưng mỗi lượt đọc 530-612 nghìn token vì chạy trong phiên đã phình. Phiên Opus mới mở đã ở 81-87 nghìn token (đo ở luồng v4).

### 1.3 Model nào làm tốt, hỏng việc gì (chỉ việc đã thật sự làm)
| Model | Đã làm tốt (bằng chứng) | Hỏng / tốn (bằng chứng) |
|---|---|---|
| **Opus 5.5** | Kịch bản (bảng 1.1: Neon High lượt đầu 81-87; tổng 4-8 lượt chấm, gồm lượt thêm MrBeast cho); brief, facts (Neon Medium chấm 85-96); bảng phủ; ngoại lệ; tìm và sửa lỗi máy (sổ lỗi 72-83) | **Chọn hình** (bảng 1.4: lỗi nặng chọn sai lượt đầu E003 4, E004 3, E005 13; sổ lỗi 81). Vòng máy: plan-lint 31-83 lượt trượt mỗi tập (E002-E005), thử tên E003 9 lượt (6 trượt), E004 5 (4), E005 5 (3); mỗi lượt sửa là một lượt Opus ở ngữ cảnh ~500 nghìn |
| **Gemini 4 Neon High** (`agy -p`, một lời nhắc) | Chấm kịch bản, giọng, thử tên, 149 lượt chấm chương ở 5 tập (lúc chụp; E004 đang chạy tiếp), bản cuối, so kênh mẫu. 311 lượt Gemini ở 5 tập, không lượt nào lệnh lỗi (`ok` chỉ nghĩa là lệnh chạy xong, không phải phiếu đúng) | Lỗi do khung chạy: thiếu tờ luật (sổ lỗi 65); media bị xoá khi đang chấm → chấm 0 mà vẫn `ok` (77). Mỗi lượt chương 3,3-3,6 phút |
| **Gemini 4 Neon Medium** | fact-check (85-96), qc-promise, qc-package, phân tích số liệu | Chưa làm việc nhiều bước, chưa viết văn bản giao cho người đọc |
| **Gemini 4 Carbon Medium** | research `raw.md` (5/5 tập); chấm thumbnail (bắt chữ lặp tiêu đề, số không có trong 60 giây đầu, ảnh nền sai thời điểm) | Chưa xem phim, chưa làm thumbnail |
| **Gemini 4 Neon Low** | footage-scout (1 lượt/tập) | — |
| **GPT 6.2 sol** (`codex exec`, chỉ đọc) | Soi ảnh ghép, asset, thumbnail; xếp hạng hình mở; mô tả danh mục cảnh từ khung (`shots.py --describe`); soi bảng phủ (khắt khe nhưng đúng luật) | Báo nhầm do khung chạy: thiếu logo (sổ lỗi 70), cấm nhầm chữ tiêu đề (69), chấm khung đỏ khi build hỏng (79). Mô tả danh mục đủ để lọc, không đủ để chọn nếu không xem khung (81) |
| **Sonnet 5.5** | Kéo vidIQ (bảng cổng ghi "vidIQ (Sonnet)") | Vai "Sonnet chạy vòng máy" (v4 V3) chưa có tập nào chạy; E003 chỉ 1 lượt Sonnet |
| **Codex / Gemini làm worker nhiều bước** | — | **Chưa từng dùng** trong dự án (không có trong `log.md` tập nào). Tiền lệ duy nhất Gemini làm việc dựng: vai `builder-p2` (Neon Medium sửa gộp Pha 2) có sẵn trong máy nhưng 0 lượt ở E001-E002, bị bỏ ở v4 vì thực tế Opus sửa (`pipeline.md` mục 2) |

Kết luận cho phân vai:
- Opus giỏi chữ và phán đoán; **chọn hình hỏng vì cách làm** (chọn theo mô tả, trong phiên 500 nghìn token, 186-280 cảnh), không vì sai người. Sửa cách làm, không rút Opus khỏi chọn hình.
- Gemini và GPT đáng tin ở vai một lời nhắc đã làm. Mọi vai worker nhiều bước đều mới với mọi model trừ Opus.
- Lượt Opus bị đốt nhiều nhất ở vòng máy, không ở khâu sáng tạo.

### 1.4 Lỗi nặng ở lượt chấm chương đầu, theo loại (đếm từ `qa/qc-chapter_chNN_v1.md`, dòng mức "nặng")
| Tập | Chương có lỗi nặng | Chọn sai (hình-lời, người, vật, thời đại, trạng thái) | Dựng / kỹ thuật (khung hoặc đồ họa trống, tiếng gốc cắt hỏng, minh họa sai) | Thiếu nguồn (thủng sàn, thẻ chữ tĩnh thay hình) | Tổng | Chọn sai mỗi chương |
|---|---|---|---|---|---|---|
| E003 | 4/9 (ch01, 04, 05, 06) | 4 | 1 (ch01 sơ đồ quang học sai) | 0 | 5 | 0,44 |
| E004 | 2/8 (ch04, 07) | 3 | 0 | 0 | 3 | 0,38 |
| E005 | 8/11 (ch00, 01, 02, 03, 06, 07, 08, 10) | 13 (ch00 3, ch01 2, ch02 1, ch03 1, ch06 4, ch07 2) | 6 (ch03 1, ch07 2 tiếng gốc, ch08 1, ch10 2) | 2 (ch03 sàn ~38%, ch10 thẻ chữ 16 s) | 21 | 1,18 |

Phân loại do em đọc từng dòng; ranh giới "chọn sai" và "nguồn nghèo" có chỗ chồng (E005 ch00, ch02, ch06 vừa chọn sai vừa thiếu góc máy khác). Tiếng gốc cắt lệch là việc máy (thêm vào danh sách sửa cơ học 4.4). Khung/màn hình trống (E005 ch03, ch10) phiếu đề sửa bằng chèn tư liệu thật, tức là kế hoạch cảnh để trống hình: thuộc Opus (hoặc thiếu nguồn), không giao người chạy máy.

---

## 2. Ràng buộc và luật liên quan (giữ nguyên)
- Sếp (2026-12-07): Gemini ưu tiên 1 cho việc không phải sáng tạo cốt lõi; GPT ưu tiên 2; Claude cân nhắc chi phí; **Opus viết toàn bộ kịch bản**; Opus là đạo diễn; chất lượng ≥ E002/E003; tối thiểu 2 tập/ngày; không chạy kiểm thử, phân vai theo kinh nghiệm E001-E005.
- `decisions.md` 2026-12-04: Opus giữ 7 khâu cốt lõi (lọc đề, đóng gói gđ1, brief, kịch bản, kế hoạch cảnh, thumbnail và metadata, chốt cuối); Neon High giữ 4 cổng tiếng Đức (kịch bản, giọng, chương, bản cuối); GPT 6.2 sol soi toàn bộ hình; Sonnet kéo vidIQ; Neon High lỗi thì dừng, không đổi model.
- Hiến pháp Điều 8 (`channel-dna.md:92`): "**Gemini 4 Neon** (`gemini-4-neon-high`): người duyệt độc lập, không phải người dựng." Điều này gọi đích danh `gemini-4-neon-high`.
- `pipeline.md` mục 1: người làm không tự chấm; người dựng không tự ghi ĐẠT; chỉ Opus ghi ngoại lệ. Mục 6.4: bước làm lỗi model thì gọi Sonnet đúng vai.
- `pipeline.md` mục 11 V3 (luồng v4): Sonnet 5.5 chạy vòng máy tầng C. **v5 đề xuất thay** (mục 10 điểm 3).
- `AGENTS.md` Minh họa: **Opus viết code minh họa** trong khâu kế hoạch cảnh.
- Luật cứng 16: một tập một bản `core/`; v5 áp từ tập mở sau khi chốt.
- Sổ lỗi 81 (MrBeast chốt): bắt buộc xem khung mọi cảnh trước khi đưa vào `edl.json`.

---

## 3. Audit phương án nháp của MrBeast

| # | Mục nháp | Nhận xét | Loại | Sửa |
|---|---|---|---|---|
| A1 | Sổ tay đạo diễn viết một lần | Đúng hướng: "bàn tay Opus" dùng lại được. Rủi ro thành tầng luật thứ hai trùng/ngược sổ tay B, card-rules (sổ lỗi 66) | Luật | Phụ lục `craft-playbook.md` (tầng sổ tay, không thêm luật), ≤ 4 nghìn token, trỏ mục sổ tay thay vì chép, 10-15 cặp đúng/sai lấy từ phiếu chương E002-E005; MrBeast duyệt; cập nhật mỗi 5 tập |
| A2 | Bước 0: Neon High đọc nguồn, xem phim, ghi cảnh | Neon High là người duyệt độc lập (Điều 8 gọi đích danh) và chấm chương dựa trên đúng các cảnh đó. Model khác chưa xem phim trong dự án | Luật + kinh nghiệm | Danh mục cảnh giữ cách đang chạy: máy trích khung + GPT mô tả (`shots.py`). Xem phim bằng Gemini để lập danh mục: chỉ làm như thí nghiệm khai báo (hiến pháp Điều 6), không trong v5 |
| A3 | GPT kiểm dữ kiện chéo | Rẻ, khác họ người làm | — | Giữ cho số, ngày, lời trích so với nguồn; một lượt, gộp với danh sách nghi của Neon Medium |
| A4 | GPT chấm chéo kịch bản | Không có dữ liệu cho thấy cổng kịch bản bỏ sót lỗi; hai danh sách góp ý dễ ngược nhau, thêm vòng | Chi phí | Bỏ GPT chấm văn |
| A5 | Neon Medium nghe giọng | **Trái** `decisions.md` 2026-12-04, `AGENTS.md` | Luật | Neon High nghe như cũ |
| A6 | Neon High chọn cảnh từng câu | Trái Điều 8 và "người làm không tự chấm"; chọn cảnh là khâu Opus; Neon High chưa từng chọn cảnh | Luật + bàn tay Opus | Máy dựng **tờ ứng viên** (khung thật) từ bảng phủ Opus điền + danh mục GPT; **Opus chọn** |
| A7 | Opus viết ý tưởng hình 10-15 dòng/chương | Đúng | — | Giữ, viết trong phiên bảng phủ cho cả tập (giữ mạch) |
| A8 | Codex chạy vòng máy | Đúng chỗ (việc máy là chỗ đốt lượt Opus). Nhưng Sếp đặt Gemini trước GPT; Codex worker chưa có kinh nghiệm; một số lỗi lint mang nghĩa (sàn tư liệu, đứng thay, sa bàn trước 2:00) cần đạo diễn | Thứ tự ưu tiên + bàn tay Opus | Người chạy máy: Gemini → Codex → Sonnet; chỉ sửa **cơ học** (danh sách đóng 4.4) |
| A9 | Opus duyệt ảnh ghép từng chương 1 lần | Đúng, rẻ (một trang ~1.800 token ảnh) | — | Giữ, gộp vào phiên chương |
| A10 | Carbon làm thumbnail | Carbon là người chấm thumbnail (tự chấm); Carbon chưa làm thumbnail; thumbnail là khâu Opus | Luật + kinh nghiệm | Opus ra 2 hướng cụ thể và duyệt; người chạy máy dựng bằng `render_thumb.py`; Carbon vẫn chấm |
| A11 | Gemini High viết mô tả | Metadata là khâu Opus; Neon Medium chấm gói; Gemini chưa viết metadata | Luật + kinh nghiệm | Opus viết như nay, trong phiên ngắn (12 lượt) |
| A12 | Chấm chương: Codex sửa, Opus chỉ khi trượt ≥ 2 lần | Rủi ro lớn nhất: lỗi nặng chương chủ yếu là ý đồ hình; Codex chọn cảnh thay = sổ lỗi 81 lặp lại; chờ 2 lượt trượt tốn 2 vòng render + chấm | Chất lượng + bàn tay Opus | Phân loại lỗi theo phiếu: cơ học → người chạy máy; nội dung → **Opus vòng đầu**, chọn từ tờ thay thế do máy dựng |
| A13 | Opus duyệt bản cuối qua ảnh ghép + báo cáo | Đúng | — | Giữ chốt mắt 6-8 khung + Điều 9 |
| A14 | Điều phối mỗi tập: Sonnet 5.5 | Hợp lý về giá; phiên điều phối cũng phình nếu chạy cả tập | Chi phí | Phiên theo bước, đọc `HANDOFF.md` + `status.py show`, không đọc phiếu chấm |
| A15 | Token giảm 75-85% | Đúng nếu đo bằng token; đo bằng tiền thì khoảng −50% ở mức giữa (mục 5) | Ước tính | Ba mức, cả token và tiền |
| A16 | Chốt chặn E006 | Tốt; thiếu chốt theo bước, sàn kịch bản; một tập không đủ phân biệt (tỉ lệ chương đạt lượt đầu dao động 0-75% dưới cùng phân vai) | Đo lường | Bảng mục 7, đánh giá trên 2 tập |
| A17 | Thiếu: thiếu nguồn khác chọn sai | 2/21 lỗi nặng E005 là thiếu nguồn (bảng 1.4); nguồn nghèo còn làm chọn sai dễ hơn ở ch00, ch02, ch06 | Chất lượng | Bù nguồn ở bước 2a theo bảng phủ (4.2 bước 3d) |
| A18 | Thiếu: hạn mức, RAM, giờ đồng hồ | v5 dời việc sang Gemini/Codex | Vận hành | Mục 6 |

---

## 4. Phương án v5

### 4.1 Nguyên tắc
1. **Vai đã chứng minh giữ nguyên**, không giao model nào việc chính nó sẽ chấm.
2. **Opus quyết mọi chỗ nội dung và hình**: kịch bản, bảng phủ, chọn cảnh, code minh họa, thumbnail, metadata, chốt.
3. **Việc máy rời Opus**: người chạy máy theo thứ tự Gemini → Codex → Sonnet, chuỗi cụ thể theo bước ở 4.2 (người chạy máy khác model với người chấm của bước). Không ai trong ba người này quyết nội dung.
4. **Một phiên Opus = một việc**, gói đầu vào do người chạy máy soạn bằng lệnh có sẵn.
5. **Sửa theo loại lỗi**: cơ học → người chạy máy; nội dung → Opus ngay vòng đầu.

### 4.2 Bảng phân vai
"Người chạy máy" = Gemini `gemini-4-neon-medium` làm worker `agy` (quyền lệnh theo danh sách cho phép, như `gemini_run.py` đang dùng `--settings`), lui Codex `gpt-6.2-sol`, lui Sonnet 5.5. Điều 8 gọi đích danh `gemini-4-neon-high`, nên Neon Medium chạy máy không trái chữ của Điều 8; Neon High không làm việc nào ngoài chấm.

**Người chạy máy phải khác model với mọi người chấm của chính bước đó** (`pipeline.md` mục 1, "người làm không tự chấm"; cùng lý do bác Carbon ở A10). Vì vậy chuỗi lui khác nhau theo bước:
| Bước | Người chấm của bước | Chuỗi người chạy máy |
|---|---|---|
| 2a tư liệu, 4a giọng, 6a-b bản cuối, 6d giao kho | Opus / Neon High / không | Neon Medium → Codex → Sonnet |
| 4b-4e kế hoạch cảnh, ảnh ghép, render, chương | GPT 6.2 sol, Neon High | Neon Medium → **Sonnet** (bỏ Codex vì GPT 6.2 sol là người soi) |
| 5 thumbnail | vidIQ, GPT, Carbon, Neon Medium (gói) | **Neon Low** → **Sonnet** (bỏ Neon Medium, Codex, Carbon) |

| # | Bước | Làm | Chấm | Opus | Sonnet | Kinh nghiệm |
|---|---|---|---|---|---|---|
| 0 | Sổ tay đạo diễn (một lần, cập nhật mỗi 5 tập) | Opus High | Neon Medium đối chiếu luật; MrBeast duyệt | Viết | — | Opus viết tài liệu kênh: có |
| 1 | Quét sóng, lọc đề (theo lô) | Neon Medium quét | Sếp qua MrBeast | Lọc, xếp hạng | vidIQ | Có |
| 2a | Tư liệu | Neon Low tìm; người chạy máy tải, khai `footage.py` | Opus xem kèm 2b | — | — | Neon Low: có; người chạy máy: mới |
| 2a+ | Danh mục cảnh | Máy trích khung; GPT mô tả (`shots.py --describe`) | GPT cờ sai thời đại | — | — | Có (E003+) |
| 2b | Đóng gói gđ1 | Opus | Neon Medium | Góc, tiêu đề trình | vidIQ (`dat-tieu-de`) | Có |
| 3a | Số liệu thô | Carbon Medium | — | — | — | Có |
| 3b | Brief + `facts.md` | Opus | Neon Medium fact-check; **GPT kiểm chéo số/ngày/trích** (mới, một lượt) | Viết; xử lý danh sách nghi gộp | — | Có; GPT kiểm chữ: mới, rủi ro thấp |
| 3c | **Kịch bản** | **Opus High toàn bộ** | Máy A.9; Neon High (một danh sách/vòng, ≤ 3 vòng) | Toàn bộ | — | Có |
| 3c+ | `script.vi.md` | Neon Medium tóm theo khung cố định | không chặn | — | — | Mới, rủi ro thấp (tài liệu cho Sếp đọc, không vào video) |
| 3d | Hình mở + **bảng phủ** + ý đồ hình cả tập | Opus điền; máy `coverage.py`; **máy báo nguồn tập trung** (một nguồn > 40% thời lượng dự kiến của chương) → người chạy máy + Neon Low tìm thêm nguồn trước 4b | GPT (`hook`, `coverage --review`) | Bảng phủ, ý đồ hình 10-15 dòng/chương, ngoại lệ | — | Có (trừ cảnh báo nguồn tập trung: mới, chỉ là cảnh báo) |
| 4a | Giọng | Người chạy máy: `voice.py --audition`, TTS, Whisper, sửa `lexicon.yaml` (chỉ cách viết) | **Neon High** | Chỉ khi phải đổi chữ kịch bản | — | Neon High: có; người chạy máy: mới |
| 4b | **Kế hoạch cảnh theo chương** | Máy dựng **tờ ứng viên**: với mỗi mốc lời, các cảnh danh mục nằm trong đoạn nguồn bảng phủ đã gán (mỗi trang 1 mốc lời × tối đa 3 ứng viên × 3 khung, khung ~470 px ngang; Opus xin phóng một khung khi cần đọc chữ); người chạy máy ghép `edl.json`, chạy `timeline.py`, `plan_lint.py` | Máy (lớp chặn 1) | **Một phiên mỗi chương**: xem khung, chọn, viết phần `edl` của chương một lần | — | **Cách làm mới, chưa tập nào chạy**: tờ ứng viên là script mới; luật xem khung trước khi chọn (sổ lỗi 81) có từ 2026-12-06 nhưng không có bằng chứng E004, E005 đã làm theo |
| 4b+ | Minh họa / sa bàn | **Opus viết code** (luật); người chạy máy cắt nền, `check_cutout.py`, chụp khung | GPT | Code + duyệt khung | — | Có |
| 4c | Cắt clip, ảnh ghép | Máy | **GPT** (lớp chặn 2) | — | — | Có |
| 4d | Sửa sau ảnh ghép | Người chạy máy sửa cơ học; lỗi nội dung: máy dựng tờ thay thế | GPT soi lại | **Duyệt ảnh ghép mỗi chương 1 lần**; chọn thay thế theo lô; ngoại lệ (chỉ Opus) | — | Có |
| 4e | Render, frame-check, chấm chương | Người chạy máy: `render.py`, `frame_check.py` (sổ lỗi 83), gửi chấm song song | **Neon High** (lớp chặn 3) | Lỗi nội dung từ phiếu (theo lô, một phiên/chương) | — | Có |
| 5 | Thumbnail + metadata | Opus ra **2 hướng cụ thể** (khung nguồn, cắt, chữ ≤ 6 từ, bố cục); người chạy máy dựng `render_thumb.py`, tờ kiểm, vòng máy | Máy; vidIQ; GPT; Carbon; Neon Medium chấm gói | Hướng, duyệt 2 phương án; **viết metadata** | vidIQ | Có (trừ người chạy máy) |
| 6a-b | Bản cuối, so kênh mẫu | Người chạy máy ghép từ cache | **Neon High** | — | — | Có |
| 6c | Chốt | — | — | Chốt mắt, Điều 9, signoff | — | Có |
| 6d | Giao kho | Người chạy máy `deliver.py` | — | — | — | Mới (v4 giao Sonnet, chưa chạy) |
| 7 | Số liệu sau đăng | Neon Medium phân tích | Sếp | — | vidIQ | Có |
| — | Điều phối tập | — | — | — | **Neon Medium hoặc Sonnet 5.5 Medium** (đã sửa 2026-12-07, mục 11.1), phiên theo bước | Mới (v4 V2 chưa chạy) |

Model id (trùng `core/config.yaml models`): `gemini-4-neon-high`, `gemini-4-neon-medium`, `gemini-4-neon-low`, `gemini-4-carbon-medium`, `gpt-6.2-sol`. Không đổi model nào trong các vai chấm.

**Phần chưa có kinh nghiệm** (Sếp quyết có nhận rủi ro không, mục 10 điểm 3): người chạy máy nhiều bước (Gemini/Codex), Sonnet điều phối, tờ ứng viên, cảnh báo nguồn tập trung, `script.vi.md` do Neon Medium. Không có vai chấm hay vai sáng tạo nào mới.

### 4.3 Đầu vào / đầu ra mỗi phiên Opus (tập chuẩn 22-26 phút, ~10 chương)
| Phiên | Effort | Đầu vào (gói ≤ 60 nghìn token kể cả ảnh) | Đầu ra | Lượt |
|---|---|---|---|---|
| Lọc đề (phần một tập của lô) | Medium | phiếu sóng Neon, bảng vidIQ, dòng `kho.md` đã làm | 3-5 đề xếp hạng | 8 |
| Đóng gói gđ1 | Medium | đề đã duyệt, top tiêu đề, `footage.yaml` tóm tắt | phiếu lời hứa, góc | 10 |
| Brief + dòng nghi | High | `raw.md` tóm tắt, danh sách nghi gộp (Neon + GPT) | `brief.md`, `facts.md` | 12 |
| Viết kịch bản | High | brief, facts, sổ tay đạo diễn, đúng mục A sổ tay, danh mục tư liệu tóm tắt | `script.de.md` | 25 |
| Sửa kịch bản (≤ 2 vòng) | High | danh sách gộp Neon High + máy A.9 | bản sửa | 2 × 10 |
| Bảng phủ + hình mở + ý đồ hình | High | kịch bản, danh mục tóm tắt theo nguồn, ứng viên hình mở | `coverage.md`, `hook.yaml`, ý đồ 10 chương | 15 |
| Kế hoạch cảnh chương N (×10) | High | đoạn kịch bản + mốc giọng, ý đồ chương, sổ tay đạo diễn, tờ ứng viên (21-25 mốc mỗi chương → 21-25 trang ≈ 34-40 nghìn token ảnh), lỗi lint mang nghĩa; phiên **giữ mở** qua lượt GPT soi ảnh ghép (bộ nhớ đệm 1 giờ) | phần `edl` chương (viết một lần); duyệt ảnh ghép sau lượt GPT đầu | 16 |
| Minh họa (×3) | High | ý đồ, asset đã cắt, khung chụp | code minh họa | 10 |
| Sửa nội dung theo lô (×~6) | High | dòng lỗi nội dung trích nguyên văn, tờ thay thế | cảnh thay | 6 |
| Thumbnail + metadata | Medium | tờ mẫu `tao-thumbnail`, khung nguồn ứng viên, kết quả `meta_check` | 2 hướng, duyệt 2 phương án, metadata | 12 |
| Chốt | High | báo cáo qc-final, vs-reference, 6-8 khung, `preview.png`, Điều 9 điền sẵn phần máy kiểm | Điều 9, signoff | 12 |

Gói soạn bằng lệnh có sẵn (`status.py show`, đầu ra `plan_lint.py`, trích dòng phiếu) cộng `pack.py` (đợt áp). Phiên Opus nạp `AGENTS.md` tự động; không mở `edl.json` cả tập, `gates.jsonl`, `log.md`, phiếu chấm nguyên file. Effort giữ High ở mọi chỗ chọn hình, viết, chốt (sửa theo phiếu Fable V8); Medium chỉ ở lọc đề, đóng gói, thumbnail.

### 4.4 Luật leo thang về Opus
Về Opus (theo lô, phiên ngắn) khi:
1. Đổi **bất kỳ chữ nào** trong `script.de.md`. Người chạy máy chỉ sửa cách viết trong `lexicon.yaml`.
2. Đổi nguồn hoặc đoạn tư liệu của cảnh, đổi nghĩa cảnh, thêm/bớt/đổi minh họa, sa bàn, chú thích, nhãn người nói.
3. Phiếu GPT hoặc Neon High có lỗi: hình không khớp lời, sai người/vật/nơi, sai thời đại, màn hình/đồ họa trống, đứng thay dưới câu khẳng định cụ thể, nhịp cảm xúc, lặp hình, tôn trọng người chết, Quốc xã → Opus **vòng đầu**.
4. `plan_lint` lỗi mang nghĩa: sàn tư liệu (cả tập, 6 phút đầu, đoạn 6 phút), sa bàn trước 2:00, khối minh họa > 30 s, đứng thay, hình mở, dùng lại hình.
5. Chương < 80 điểm, hoặc một cảnh trượt 2 lượt vì bất kỳ lý do gì.
6. Mọi ngoại lệ (`asset_override.md`, `status.py override`), mọi đề nghị `status.py resume` lên MrBeast.

Người chạy máy tự sửa, chỉ khi không đổi nguồn và nghĩa cảnh: cảnh < 1 s, chuỗi cảnh < 2 s, chuyển cảnh đầu giây 5-8 bằng dời mốc ≤ 1 s, khoảng cách/số chú thích, độ dài chữ, vị trí nhãn, `crop`, dời điểm vào ≤ 1 s (`--fix-edges`), âm lượng, vùng đen frame-check do mốc chuyển động camera (màn hình trống vì kế hoạch để trống hình là lỗi nội dung, về Opus), **mốc vào/ra tiếng gốc ≤ 1 s giữ nguyên câu trích** (E005 ch07: tiếng gốc cắt lệch mốc). Mỗi lần sửa ghi `log.md` một dòng kèm loại lỗi (để đếm cơ học/mang nghĩa, hiện chưa có số đếm).

Đường lui người chạy máy: hỏng 2 lần cùng **việc** (một việc = một lệnh hoặc một lỗi cần sửa trong danh sách trên; hỏng = lệnh không chạy, quyền bị chặn, hoặc sửa làm lint/cổng trượt thêm) → người kế tiếp trong chuỗi của bước (bảng ở 4.2); ghi lý do `log.md` (`pipeline.md` 6.4). Leo thang về MrBeast như hiện hành.

### 4.5 Giảm ngữ cảnh (mọi phiên Claude, kể cả Sonnet)
1. Phiên mới mỗi việc ở bảng 4.3; kết thúc ghi `HANDOFF.md` ≤ 1 trang. Claude Code dùng bộ nhớ đệm 1 giờ (mục 5), nên phiên chương **giữ mở** khi chờ GPT soi (10-30 phút); chờ quá 50 phút (render, chấm chương) thì đóng, vòng sau mở phiên mới. Phần mở phiên giữ giống hệt giữa các phiên (cùng skill, cùng thứ tự đọc) để dùng lại bộ nhớ đệm.
2. Ngữ cảnh mở phiên (81-87 nghìn ở v4): MrBeast cấu hình worker tập chỉ nạp skill và máy chủ MCP cần (vidIQ chỉ cho Sonnet). Đo bằng nhật ký phiên E006 (đo, không phải thử).
3. Không đọc file lớn trọn vẹn: `edl.json` theo chương, phiếu chấm chỉ dòng lỗi, `gates.jsonl` qua `status.py`.
4. Gộp lệnh song song; ghi file trọn thay vì nhiều lần sửa vặt.
5. Ảnh: Claude thu ảnh về ~1,15 megapixel nên mỗi trang ~1.600-1.800 token bất kể lưới; mỗi trang 1 mốc × ≤ 3 ứng viên × 3 khung (khung ~470 px) để còn đọc được chữ trên khung (lỗi kiểu `CM RCS`, E005 ch03); cần chữ nhỏ hơn thì xin một khung phóng.

---

## 5. Ước tính token và tiền Claude mỗi tập

**Nguồn giá** (chép ở `research/model-roles-v5-data/gia-claude.md`): tài liệu skill `claude-api` kèm Claude Code (bảng "cached 2026-11-03"; `shared/prompt-caching.md:144`): Opus 5.5 vào $4, ra $20, đọc bộ nhớ đệm $0,20 (0,05 lần giá vào, không phải 0,1 như các model cũ); ghi 1,25 lần (5 phút) hoặc 2 lần (1 giờ) giá vào. Sonnet 5.5: vào $2, ra $10, đọc $0,10. **Claude Code dùng bộ nhớ đệm 1 giờ** (nhật ký phiên E003: ghi 1 giờ 4,4 triệu token, ghi 5 phút 0), nên giá ghi là **Opus $8, Sonnet $4 mỗi triệu**. Kênh dùng gói thuê bao: đây là giá quy đổi để so, không phải hoá đơn.

E003 quy đổi: đọc 431 triệu × $0,20 = $86,2; ghi 2,6 triệu × $8 = $21,0; ra 0,62 triệu × $20 = $12,3; **tổng $119,5** (đọc chiếm 72%).

**Cách tính**
- Đọc = Σ lượt × ngữ cảnh trung bình phiên.
- Ghi = số phiên × phần ngữ cảnh mới của phiên × 1,3 (ghi lại khi đổi effort, lệnh lớn). "Phần mới" là ngữ cảnh cuối phiên nếu phần mở phiên không dùng lại được bộ nhớ đệm của phiên trước; là ngữ cảnh cuối trừ phần mở phiên nếu phần mở giống hệt giữa các phiên và cách nhau dưới 1 giờ. Chưa đo được phần mở có dùng lại hay không, nên đưa cả hai.
- **Phần mở phiên giả định**: thấp 45 nghìn, giữa và cao 50 nghìn (sau khi cắt skill, MCP không dùng, 4.5 mục 2), "chưa cắt" 85 nghìn (mức đo ở v4).
- **Token ảnh tờ ứng viên**: mỗi trang 1 mốc lời × ≤ 3 ứng viên × 3 khung (9 khung, khung ~470 px khi ảnh bị thu về ~1,15 megapixel) ≈ 1.600 token; 21-25 mốc mỗi chương → 34-40 nghìn token ảnh. Nếu Opus 5.5 nhận ảnh độ phân giải cao hơn (tài liệu `claude-api` ghi tới 4.784 token mỗi ảnh từ Opus 4.7) thì token ảnh tăng; đo thật ở phiên chương đầu E006.
- **Một phiên mỗi chương, giữ mở qua lượt GPT**: bộ nhớ đệm 1 giờ nên phiên chương chờ GPT soi ảnh ghép (10-30 phút) không mất bộ nhớ đệm; Opus duyệt ảnh ghép trong cùng phiên. Mức giữa: 28 phiên/tập (bảng 4.3). Lượt chờ quá 50 phút thì đóng phiên, vòng sau tính là phiên mới (mức cao).
- Ra = kịch bản, `edl`, code minh họa, metadata, suy nghĩ; E003 673 token/lượt.

**Opus theo phiên (mức giữa)**
| Phiên | Số phiên | Lượt | Ngữ cảnh TB | Đọc |
|---|---|---|---|---|
| Lọc đề + đóng gói gđ1 | 2 | 18 | 90 nghìn | 1,6 triệu |
| Brief + dòng nghi | 1 | 12 | 100 nghìn | 1,2 triệu |
| Kịch bản viết + 2 vòng sửa | 3 | 45 | 130 nghìn | 5,9 triệu |
| Bảng phủ + hình mở + ý đồ | 1 | 15 | 120 nghìn | 1,8 triệu |
| Kế hoạch cảnh 10 chương (gồm duyệt ảnh ghép) | 10 | 160 | 155 nghìn | 24,8 triệu |
| Minh họa 3 khối | 3 | 30 | 110 nghìn | 3,3 triệu |
| Sửa nội dung theo lô | 6 | 36 | 100 nghìn | 3,6 triệu |
| Thumbnail + metadata | 1 | 12 | 100 nghìn | 1,2 triệu |
| Chốt | 1 | 12 | 110 nghìn | 1,3 triệu |
| **Tổng** | **28** | **340** | **~131 nghìn** | **~44,7 triệu** |

**Bốn mức** (Sonnet điều phối + vidIQ: ~120 lượt × 60 nghìn đọc, ~15 phiên × 80 nghìn × 1,3 ghi, 0,15 triệu ra ≈ $8,5; mức cao $11)
| | Thấp | Giữa | Cao | Chưa cắt được mở phiên | E003 thật |
|---|---|---|---|---|---|
| Phần mở phiên / ngữ cảnh cuối phiên | 45 / 135 nghìn | 50 / 175 nghìn | 50 / 185 nghìn | 85 / 210 nghìn | — |
| Lượt Opus / số phiên | 250 / 28 | 340 / 28 | 450 / 40 | 340 / 28 | 917 / ~1 |
| Ngữ cảnh TB | 110 nghìn | 131 nghìn | 145 nghìn | 166 nghìn | 470 nghìn |
| Đọc Opus | 27,5 triệu | 44,7 triệu | 65 triệu | 56 triệu | 431 triệu |
| Ghi Opus (mở phiên dùng lại – không) | 3,3-4,9 triệu | 4,5-6,4 triệu | 7,0-9,6 triệu | 4,5-7,6 triệu | 2,6 triệu |
| Ra Opus | 0,30 triệu | 0,42 triệu | 0,55 triệu | 0,42 triệu | 0,62 triệu |
| **Tiền Claude** (Opus + Sonnet) | **$46-59** | **$62-77** | **$91-112** | **$65-89** | **$119,5** |
| So E003, tiền | −50 đến −61% | **−36 đến −48%** | −6 đến −24% | −25 đến −46% | |
| So E003, token đọc Opus | −94% | **−90%** | −85% | −87% | |

Đọc bảng:
- **Token đọc giảm 85-94%; tiền giảm 6-61%, mức giữa 36-48%.** Ghi bộ nhớ đệm chiếm 65-77% tiền Opus v5, nên hai đòn bẩy tiền là: giữ phần mở phiên giống hệt giữa các phiên (dùng lại bộ nhớ đệm) và không chia phiên vụn hơn bảng 4.3.
- **Mức "chưa cắt được mở phiên"**: nếu MrBeast chưa giảm được ngữ cảnh mở phiên 81-87 nghìn (4.5 mục 2) thì tiền chỉ giảm 25-46%.
- **Tách nguồn giảm token**: giữ 917 lượt nhưng ngữ cảnh 130 nghìn thì đọc 119 triệu (−72%); bớt ~580 lượt máy còn 44,7 triệu. Phiên gọn đóng ~4/5 mức giảm token, chuyển việc máy ~1/5.
- **Độ nhạy giá đọc**: nếu giá đọc Opus thật là $0,40 (0,1 lần) thì E003 ≈ $206 và mức giữa giảm 58-65%. Hướng kết luận không đổi.
- **Tiền dời sang model khác** (quy đổi `config.yaml cost_unit`): Gemini thêm khoảng 30-50 lượt mỗi tập ≈ $9-15 ($0,30/lượt, thuê bao biên gần 0); GPT kiểm chéo facts thêm 1-3 bản ghi. Người chạy máy Gemini/Codex chưa có đơn giá (chưa từng dùng); E006 ghi phút chạy.
- **Mục tiêu đo E006-E007** (theo mức cao): Opus ≤ 65 triệu đọc, ≤ 450 lượt, ghi ≤ 9,6 triệu, tiền Claude quy đổi ≤ $105 (−12%). Điều kiện lui ở mục 7.
- **Hai số ghi của E003**: `metrics_E003.yaml` 2,6 triệu là khoảng mở tập → giao kho (`status.py` lọc theo thời gian); nhật ký phiên 4,4 triệu là cả phiên, gồm phần sau giao kho. Ước tính dùng 2,6 triệu.
---

## 6. Khả thi 2 tập/ngày

### 6.1 Giờ làm thật mỗi tập (ước, so E003 và v4)
| Bước | E003 thật (metrics, khoảng mở → đóng cổng, có chồng lấn) | v5 ước | Căn cứ |
|---|---|---|---|
| Tư liệu, kịch bản, bảng phủ | 796 phút khoảng, làm thật ~3 giờ | 2,5-3 giờ | Như v4; bớt lượt Opus sửa bảng phủ máy |
| Thử tên + giọng | 222 phút | 1-2 giờ | Việc máy + Neon High như cũ; người chạy máy không phải đợi Opus |
| Kế hoạch cảnh + ảnh ghép | 466 phút | 4-6 giờ | 10 phiên chương × 10-15 phút Opus + dựng tờ ứng viên ~5 phút/chương + vòng GPT như cũ; có thể chạy 2 chương song song khi RAM cho |
| Chấm chương | 258 phút | 2-3 giờ | Neon High song song ≤ 3 (V7) |
| Thumbnail + metadata | song song | song song | V5 (thumbnail sớm) |
| Bản cuối + chốt | 348 phút khoảng | 1-1,5 giờ | Như v4 |
| **Làm thật** | **668 phút (11,1 giờ)** | **9-12 giờ** | Bằng v4: thời gian nằm ở render, Neon, GPT, không ở Opus |

v5 **không rút ngắn đáng kể** giờ mỗi tập so v4. 2 tập/ngày vẫn cần 3 làn song song (v4 mục 3.2).

### 6.2 RAM
- v4 tính 3 làn + MrBeast + render ≈ 15,9/16 GB (`pipeline-v4-proposal.md` mục 3.2), dựa trên đo: 8-10 tiến trình `claude` ≈ 3,1 GB (~0,35 GB mỗi phiên), 28-29 tiến trình `codex` ≈ 2,2 GB.
- v5 mỗi làn tại một thời điểm: 1 Sonnet điều phối + 1 người làm (Opus **hoặc** người chạy máy, không cùng lúc vì phiên Opus đóng khi máy chạy). Số tiến trình bằng v4. RAM của tiến trình `agy` làm worker chưa đo; nếu ~0,2-0,4 GB như một phiên agent thì không đổi kết luận.
- **Kết luận**: Mac mini M2 16 GB dùng chung vẫn ≈ 1 tập/ngày; 2 tập/ngày cần kiến nghị K1 của v4 (máy dành riêng 32-48 GB + SSD 2 TB). v5 không cứu được RAM, nhưng gỡ nút hạn mức Claude: 3 làn × 470 nghìn/lượt của v3 là chỗ dễ chạm giới hạn gói nhất.

### 6.3 Hạn mức
- Gemini: đọc `agy usage` 2026-12-07 07:2x: còn 91% hạn mức tuần (đặt lại 12-12), 95% hạn mức 5 giờ. Chưa biết mỗi tập tốn bao nhiêu %. 2 tập/ngày × 7 = 14 tập/tuần nên mỗi tập phải ≤ ~7% hạn mức tuần.
- Codex/GPT: chỉ đọc là 122-449 bản ghi mỗi tập như nay; phần worker là mới.
- Claude: mức giữa ~44,7 triệu đọc Opus mỗi tập, 14 tập/tuần ≈ 0,63 tỉ/tuần (v3 thực tế ~6 tỉ/tuần nếu 14 tập).
- Việc: điều phối ghi `agy usage` và hạn mức Codex đầu và cuối mỗi tập vào `status.yaml`; một loại còn < 20% thì báo MrBeast; Gemini hết thì người chạy máy lui theo chuỗi của bước (4.2) (vai chấm Neon High không lui, theo luật).

### 6.4 Quyền
- Gemini worker: danh sách lệnh cho phép (`--settings permissions.allow`, cơ chế `gemini_run.py` đang dùng): `.venv/bin/python core/scripts/*`, `git add/commit` trong worktree tập, `ffmpeg/ffprobe`, `rclone` (giao kho), lệnh `tts` của `platform/tts`. Không cho xoá ngoài `prune.py`.
- Codex (lui ở 2a, 4a, 6a-b, 6d): cần chế độ có ghi `.git` và mạng. Cảnh báo quyền (chỉ để cảnh báo, không làm căn cứ vai): lượt thử ở Phụ lục A thấy chế độ `workspace-write` chặn ghi `.git` và tắt mạng. Sếp/MrBeast cho chế độ nào thì ghi vào skill.
- Sonnet: quyền như worker Claude hiện nay (K5 của v4).

---

## 7. Chốt chặn chất lượng
Mốc so: E002 (bản cuối 89), E003 (89,7; vs-reference 75,3; chương đạt lượt đầu 4/9; cảnh trượt lượt soi đầu 72%; lỗi nặng chọn sai lượt đầu 0,44 mỗi chương); dải 5 tập ở bảng 1.1, 1.4.

| Bước | Chỉ số | Sàn | Không đạt thì |
|---|---|---|---|
| Kịch bản | Neon High lượt đầu; số lượt chấm | ≥ 82 (trung vị 5 tập); ≤ 3 | Kiểm gói đầu vào phiên viết; bước này không đổi người |
| Kịch bản (mù) | Fable 5.2 chấm mù E006 so E003 | **chỉ tham khảo** (khác đề nên nhiễu) | — |
| Giọng | Cổng Neon High ĐẠT; khớp Whisper; số lượt | ĐẠT; ≥ 0,98; số lượt chỉ là **dây báo** (5 tập: 11, 4, 4, 3, 3 lượt) | Thử tên về Opus khi > 4 lượt |
| Kế hoạch cảnh | Cảnh trượt lượt soi đầu (`first_pass_sheet_fail`); lượt plan-lint | ≤ 50% (dải 26-87%); ≤ 60 lượt | Tờ ứng viên lớn hơn/nhỏ hơn; nếu vẫn tụt thì 4b về v4 |
| Chương | Đạt lượt đầu; mọi chương ĐẠT ≥ 85, 0 lỗi nặng; lỗi nặng "chọn sai" lượt đầu mỗi chương (bảng 1.4) | ≥ 44%; bắt buộc; ≤ 0,44 (mức E003) | Mọi lỗi chương về Opus; vẫn tụt thì 4b về v4 |
| Chương (mù) | Fable chấm mù 1 chương E006 so 1 chương E003 cùng loại | **chỉ tham khảo** (khác đề nên nhiễu) | — |
| Thumbnail | Carbon lượt đầu; vidIQ | ≥ 85; ≥ 80 | Opus làm lại hướng |
| Bản cuối | Neon High; lỗi nặng; vs-reference | ≥ 89; 0; ≥ 75 | Không giao kho tới khi đạt |
| Người chạy máy | Tỉ lệ việc phải lui (việc định nghĩa ở 4.4); lỗi do người chạy máy gây ra lọt tới chấm chương | ≤ 20%; 0 | Lui hẳn bước đó về Sonnet (v4) |
| Sonnet điều phối (vai mới) | Lần MrBeast phải gỡ rối vì điều phối sai bước, mở sai phiên, gửi sai gói; phút chờ giữa hai bước | ≤ 2 mỗi tập; ≤ E003 (`status.py metrics` `cho_phut` 252) | Điều phối về Opus như v4 (phiên theo bước) |
| Claude | Opus đọc / lượt / ghi / tiền quy đổi | ≤ 65 triệu / ≤ 450 / ≤ 9,6 triệu / ≤ $105 | Một tập vượt: xem phiên nào phình, sửa gói. Hai tập liền vượt: gộp phiên (ít phiên hơn bảng 4.3) hoặc lui cách chia phiên của bước phình |

**Đánh giá trên 2 tập (E006, E007)**: tỉ lệ chương đạt lượt đầu dao động 0-75% dưới cùng phân vai nên một tập không đủ. Một bước **lui về v4** khi cả hai tập dưới sàn, hoặc một tập dưới sàn và tụt rõ (bản cuối < 85, có lỗi nặng lọt tới bản cuối, plan-lint > 100 lượt). Bước khác giữ v5. Ghi `status.yaml v5_metrics` theo bước.

---

## 8. Kế hoạch E006-E007
1. **Đợt áp** (MrBeast quyết, trước khi mở E006): sửa skill `san-xuat-tap`, `tu-lieu`, `viet-kich-ban`, `giong`, `dung-tap`, `qc-tap`, `dong-goi`, `tao-thumbnail`, `giao-kho` theo bảng 4.2; script `candidates.py` (tờ ứng viên/thay thế từ `coverage.md` + `shots.json`), `pack.py` (gói phiên Opus), cảnh báo nguồn tập trung trong `coverage.py`; vai `script-vi`, `facts-xcheck` (GPT); danh sách quyền người chạy máy; Opus viết sổ tay đạo diễn. Phần `core/` lên main theo V14; E006 mở trên `core_ver` mới.
2. **Chạy E006 trọn v5**, không có bước thử riêng. Mỗi việc của người chạy máy có đường lui định sẵn (4.4). Mỗi phiên Opus ghi `log.md` một dòng (phiên, lượt, gói).
3. **Đo** sau E006: `status.py metrics`, bảng mục 7, `agy usage`, giờ theo bước. MrBeast xem; bước nào tụt rõ thì E007 chạy bước đó theo v4.
4. **E007** chạy v5 (trừ bước đã lui). Sau E007: Fable 5.2 chấm mù kịch bản và 1 chương E006 so E003 (một lượt, chỉ đọc); quyết giữ/lui theo luật 2 tập ở mục 7.
5. E004, E005 giữ luồng hiện tại tới khi giao (luật cứng 16).
6. E006 là tập đầu chạy đầy đủ v4 (một phiên một bước) nên tác động v4/v5 lẫn nhau: so theo bước, không so tổng.

---

## 9. Rủi ro
| Rủi ro | Khả năng | Ứng phó |
|---|---|---|
| Gemini/Codex làm worker nhiều bước không ổn (quyền lệnh, sửa sai JSON, dừng giữa chừng); tiền lệ `builder-p2` 0 lượt | Vừa (chưa có kinh nghiệm) | Đường lui 2 lần theo chuỗi của bước (4.2); chốt chặn "người chạy máy" mục 7; người chạy máy không đụng nội dung |
| Tờ ứng viên không cải thiện chọn hình (luật xem khung đã có từ 12-06 mà E005 vẫn trượt 87% cảnh) | Vừa | Chốt chặn chọn sai ≤ 0,44/chương; tụt thì 4b về v4 |
| Sonnet điều phối sai bước, phiên Opus mở thừa | Vừa (vai mới) | Chốt chặn mục 7; lui Opus điều phối |
| Tờ ứng viên thiếu cảnh hay vì chỉ lấy trong đoạn bảng phủ gán | Vừa | Opus được yêu cầu thêm ứng viên ngoài đoạn (máy dựng thêm trang) hoặc sửa bảng phủ; cảnh báo nguồn tập trung ở 3d |
| Phiên chương ngắn làm lệch mạch hình giữa các chương | Vừa | Ý đồ hình cả tập viết một lần ở phiên bảng phủ; sổ tay đạo diễn; Opus chốt mắt cả tập |
| Thiếu nguồn (E005) không chữa bằng chọn khéo | Cao ở đề nghèo tư liệu | Cảnh báo nguồn tập trung trước 4b; đề thiếu thì hạ nhóm độ dài (luật hiện hành) |
| Tiền giảm ít hơn kỳ vọng do ghi bộ nhớ đệm | Vừa | Đo cả đọc và ghi; giữ phần mở phiên giống hệt; giữ phiên chương mở qua lượt GPT (4.5) |
| Hạn mức Gemini không đủ 14 tập/tuần | Chưa biết | Đo % mỗi tập ở E006 |
| Neon Medium chạy máy cùng họ Gemini với Neon High chấm | Thấp | Người chạy máy chỉ sửa cơ học; Neon High chấm bản render, không chấm việc chạy máy |
| E006 lẫn tác động v4 và v5 | Cao | Đo theo bước, quyết trên 2 tập |

---

## 10. Điểm cần Sếp chốt
1. **"Opus giữ 7 khâu cốt lõi" (decisions 2026-12-04)**: giữ nguyên chữ, làm rõ cách hiểu: Opus quyết và viết phần sáng tạo của 7 khâu; việc máy trong các khâu đó (chạy lint, dựng thumbnail theo hướng Opus, ghép `edl` từ lựa chọn của Opus) do người chạy máy làm.
2. **Điều 8 hiến pháp** gọi đích danh `gemini-4-neon-high`: xác nhận Neon Medium được làm người chạy máy và viết `script.vi.md`; Neon High chỉ duyệt.
3. **Nhận phần chưa có kinh nghiệm** (4.2): người chạy máy Gemini (Neon Medium; Neon Low ở thumbnail) → Codex → Sonnet theo chuỗi từng bước, Sonnet điều phối, tờ ứng viên, `script.vi.md` do Neon Medium. Không chạy thử riêng, đánh giá trên E006-E007 với đường lui.
4. **Thay V3 của luồng v4** (Sonnet chạy vòng máy tầng C) bằng người chạy máy Gemini trước, theo thứ tự ưu tiên Sếp đặt.
5. **Quyền**: danh sách lệnh cho Gemini worker (6.4); chế độ có ghi `.git` + mạng cho Codex nếu phải lui.
6. **Giữ Neon High nghe giọng** và giữ Opus viết metadata, Carbon chỉ chấm thumbnail (bác 3 mục của nháp).
7. **Sổ tay đạo diễn** ở tầng sổ tay (phụ lục `craft-playbook.md`), MrBeast duyệt, không thêm luật.
8. **Người chạy máy khác model với người chấm của cùng bước** (áp "người làm không tự chấm" cho việc máy): bỏ Codex ở bước GPT soi (4b-4e, 5), bỏ Neon Medium ở bước thumbnail (Neon Medium chấm gói). Nếu Sếp coi việc máy cơ học không phải "tác phẩm" thì chuỗi có thể đơn giản thành Neon Medium → Codex → Sonnet ở mọi bước.

Không có xung đột nào với luật cứng 1-16, hiến pháp Điều 3, card-rules, title-thumbnail-rules v5.4 nếu Sếp chốt 8 điểm trên. Haiku 5.5 kéo vidIQ (rẻ hơn Sonnet 20 lần theo bảng giá mục 5) **không đề xuất** lúc này vì chưa có kinh nghiệm và khoản tiết kiệm nhỏ.

---

## Phụ lục A. 4 lượt thử nhỏ trước lệnh dừng (2026-12-07, thư mục nháp, không đụng tập)
Chỉ để tham khảo; không vai nào trong phương án dựa vào đây.
| Thử | Kết quả |
|---|---|
| `agy` Neon Low chạy `python3` + `git commit` trong repo nháp, quyền theo danh sách | Chạy được, 30 giây |
| `agy` Neon Medium xem 60 giây phim NASA (F26 của E003, 640 px), lập danh sách cú máy | 10 cú máy có mốc, chuyển động, chữ trên hình; 64 giây |
| `agy` Neon High đọc `AGENTS.md` + `card-rules.md` + `craft-playbook.md` (127 KB), trả 6 câu hỏi luật | 6/6 đúng, có trích dòng; 50 giây |
| `codex exec -s workspace-write` chạy script + `git commit` | Script chạy; git bị sandbox chặn ghi `.git`; chế độ này mặc định không có mạng |
Thêm: `orca agent installed` có `codex`, `antigravity`; `agy models` có đủ model id trong `config.yaml`; `~/.codex/config.toml` mặc định `gpt-6.1-sol`, nên lệnh Codex phải ghi rõ `-m gpt-6.2-sol` như `gpt_review.py`.

---

## 11. Sếp chốt 2026-12-07 (thắng mọi chỗ lệch ở mục 1-10)
Sếp chốt phân vai v5 cùng 8 điểm mục 10, kèm 3 điều chỉnh. Áp từ **E006**; E004, E005 giữ cách cũ tới khi giao kho (luật cứng 16).

### 11.1 Điều phối tập: Neon Medium **hoặc** Sonnet 5.5 Medium
Bỏ ràng buộc cũ "không dùng Gemini cho điều phối". Chọn theo bảng:
| Dùng | Khi |
|---|---|
| **Gemini 4 Neon Medium** (`gemini-4-neon-medium`), mặc định | Mọi bước còn lại |
| **Sonnet 5.5 Medium** (`claude-sonnet-5-5`) | Gemini hết hạn mức hoặc hỏng 2 lần cùng một việc; bước cần vidIQ (vidIQ chỉ nối vào Claude); lúc phải dùng việc của Claude (đọc nhật ký phiên Claude) |
Nguyên tắc giữ nguyên: người điều phối **không quyết nội dung** (không chọn đề/tiêu đề/cảnh, không ghi ngoại lệ, không chốt), chỉ mở phiên đúng bước, chuyển gói, chạy lệnh, báo MrBeast. Người điều phối là người chạy máy của bước thì vẫn **khác model với người chấm của bước đó** (Neon Medium điều phối thì không chấm gói của bước mà chính nó chạy máy; bước đó đổi sang Sonnet điều phối).

### 11.2 Vai TẠO ẢNH AI (thêm)
- Model: 9router `cx/gpt-image-2.6-sunburst` (tên gọi "gpt-image-2.6 sunburst"; `core/config.yaml models.image`).
- Chỗ dùng = chỗ luật hiện hành đã cho phép ảnh 9router, không mở rộng: minh họa / sa bàn, theo thứ tự asset ảnh thật cắt nền → mô hình 3D NASA → 9router; 9router **không** cho tàu/thiết bị thật có tên; ảnh 9router **không tính** vào sàn tư liệu thật 75%.
- Chuỗi: **Opus** viết ý đồ + prompt (bám ảnh tham chiếu thật và `facts.md`) → **người chạy máy** gọi 9router (`gen_images.py`) → **GPT 6.2 sol** soi (`gpt_review.py asset`). Người chạy máy ở bước này không là Codex (GPT soi).

### 11.3 Bảng cuối: hạng mục → model → mức
| Hạng mục | Model | Mức |
|---|---|---|
| Lọc đề, xếp hạng | Opus 5.5 | Medium |
| Đóng gói gđ1 (góc, tiêu đề trình) | Opus 5.5 | Medium |
| Brief + `facts.md` | Opus 5.5 | High |
| **Kịch bản tiếng Đức (toàn bộ)** | Opus 5.5 | High |
| Bảng phủ, hình mở, ý đồ hình | Opus 5.5 | High |
| **Chọn hình / kế hoạch cảnh**, code minh họa | Opus 5.5 | High |
| Sửa nội dung theo phiếu | Opus 5.5 | High |
| Thumbnail (2 hướng) + metadata | Opus 5.5 | Medium |
| Chốt cuối, Điều 9, signoff, ngoại lệ | Opus 5.5 | High |
| Ý đồ + prompt ảnh AI | Opus 5.5 | High (trong phiên kế hoạch cảnh/minh họa) |
| Điều phối tập (mặc định) | Gemini 4 Neon Medium | theo tên model |
| Điều phối tập (dự phòng; bước cần vidIQ) | Sonnet 5.5 | Medium |
| Kéo số vidIQ | Sonnet 5.5 | Medium |
| Người chạy máy (chuỗi chung) | Neon Medium → Codex `gpt-6.2-sol` → Sonnet 5.5 | Medium (Codex Medium) |
| Người chạy máy thumbnail | Neon Low → Sonnet 5.5 | Low / Medium |
| Gọi 9router tạo ảnh (người chạy máy) | theo chuỗi bước | — |
| Quét sóng đề | Gemini 4 Neon Medium | theo tên model |
| Tìm tư liệu | Gemini 4 Neon Low | theo tên model |
| Nghiên cứu số liệu thô | Gemini 4 Carbon Medium | theo tên model |
| Fact-check, chấm lời hứa, chấm gói đăng | Gemini 4 Neon Medium (GPT kiểm chéo số/ngày/trích) | theo tên model |
| Tóm `script.vi.md` | Gemini 4 Neon Medium | theo tên model |
| **Chấm** kịch bản, giọng, chương, bản cuối, so kênh mẫu | **Gemini 4 Neon High** (chỉ chấm, không làm việc nào khác) | theo tên model |
| Chấm thumbnail | Gemini 4 Carbon Medium (+ vidIQ, GPT) | theo tên model |
| Soi toàn bộ hình, mô tả danh mục cảnh, soi bảng phủ, soi ảnh AI | GPT 6.2 sol (`gpt-6.2-sol`) | Medium (như `gpt_review.py`) |
| Phân tích số liệu sau đăng | Gemini 4 Neon Medium | theo tên model |
| Tạo ảnh AI | 9router `cx/gpt-image-2.6-sunburst` | — |

Giữ nguyên: **người làm không tự chấm**; Neon High chỉ chấm; Opus viết toàn bộ kịch bản; sàn tư liệu thật 75%; luật sa bàn/9router.

### 11.4 Việc chưa làm trong lượt áp luật này
Sổ tay đạo diễn, `candidates.py`, `pack.py`, cảnh báo nguồn tập trung, vai `script-vi`/`facts-xcheck`, mở E006: để lượt sau (MrBeast giao).
Cập nhật 2026-12-07 (lượt máy, MrBeast giao): đã làm `roles.py` (script đọc `roles_v5`), `candidates.py`, `pack.py`, `facts_xcheck.py`, vai `script-vi`, cảnh báo nguồn tập trung, sổ tay đạo diễn (`craft-playbook.md` H, chờ MrBeast duyệt); chạy khô trên bản sao E003. Còn: sửa các skill theo bảng 4.2, danh sách quyền người chạy máy, mở E006.
