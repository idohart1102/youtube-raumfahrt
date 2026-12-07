# QC vòng 3 phân vai model v5 (Fable 5.2, `claude -p --model claude-fable-5-2`, chỉ đọc, 2026-12-07)
Bản được chấm: research/model-roles-v5.md tại commit a6883cf (bản 3). Nguyên văn đầu ra:

# Phản biện vòng 3: `research/model-roles-v5.md` (commit a6883cf, bản 3)

Bản 3 đạt: 84/100, không có lỗi nặng, còn 4 lỗi vừa và 5 lỗi nhẹ, đều sửa chữ và số được trước khi trình Sếp.

Giới hạn khi kiểm: lệnh Python và `jq` bị chặn trong phiên này, nên em đếm bằng tìm kiếm trên file gốc và đọc phiếu. Ba thứ em không tự đếm lại được:
- **Tổng token ghi trong nhật ký phiên E003** (số 4,4 triệu ở `gia-claude.md`).
- **Số lượt chấm chương** (149 lượt).
- **Điểm kịch bản lượt đầu, bản cuối, vs-reference và số lượt Claude của E002, E004, E005**: vòng này em không mở lại `gates.jsonl` cho các số đó.

## Bảng kiểm lỗi vòng 2

| Lỗi | Trạng thái | Ghi chú |
|---|---|---|
| V1 số lỗi nặng E005 | Sửa chưa đủ | Bảng 1.4 đúng: 21 lỗi ở 8/11 chương, chia 13 / 6 / 2 khớp từng phiếu `qc-chapter_chNN_v1.md`. Dòng A17 (dòng 128) vẫn ghi "một nửa lỗi nặng E005 do nguồn nghèo". |
| V2 nguồn giá | Đã sửa | `gia-claude.md` khớp nguyên văn `prompt-caching.md:144` (đọc 0,05 lần = $0,20; ghi 1 giờ 2 lần = $8). Có dòng độ nhạy $0,40. |
| V3 số phiên, cỡ tờ ứng viên, mở phiên | Sửa chưa đủ | Số phiên đã nhất quán (một phiên mỗi chương, giữ mở). Có thêm mức "chưa cắt được mở phiên". Cỡ khung và token ảnh còn mâu thuẫn (V2 dưới). |
| V4 người làm không tự chấm | Đã sửa | Bảng chuỗi theo bước ở 4.2 và điểm 8 mục 10. Còn một câu lệch ở 6.3 (N3 dưới). |
| V5 trích sai kinh nghiệm E004 | Đã sửa | Bước 4b ghi "cách làm mới, chưa tập nào chạy"; tóm tắt hạ kỳ vọng. |
| V6 chốt chặn hở | Đã sửa | Sàn chọn sai ≤ 0,44 (mức E003), có dòng Sonnet điều phối kèm đường lui, đã định nghĩa "việc". |
| N1 số tập dở trôi | Đã sửa | Ghi "lúc chụp". Nay Gemini E004 39 lượt, plan-lint E004 72, E005 115. |
| N2 khoảng giảm tiền so chéo | Đã sửa | So cùng thời hạn bộ nhớ đệm 1 giờ. |
| N3 Phụ lục A | Đã sửa | 6.4 ghi "chỉ để cảnh báo". |
| N4 tiền lệ `builder-p2` | Đã sửa | Có ở 1.3 và mục 9; khớp `pipeline.md:55`. |
| N5 sàn giọng | Đã sửa | Ghi là dây báo. |
| N6 chấm mù khác đề | Đã sửa | Ghi "chỉ tham khảo". |

## Số liệu đã kiểm

**Khớp:**
- **E003**: 917 lượt, 430,85 triệu đọc, 470 nghìn/lượt, ghi 2,62 triệu, ra 0,617 triệu (`metrics_E003.yaml`).
- **$119,5**: 86,2 + 21,0 + 12,3; phần đọc chiếm 72%.
- **Bốn mức tiền**: $34-54 / $51-72 / $76-105 / $65-90 đúng theo công thức; phần ghi chiếm 57-76% tiền Opus; Sonnet $8,5.
- **Token**: −94 / −90 / −86%; 917 × 130 nghìn = 119 triệu; tỉ lệ 4/5 và 1/5; bớt khoảng 580 lượt.
- **Độ nhạy**: giá đọc $0,40 thì E003 ≈ $206, mức giữa giảm 61-71%.
- **Gemini**: 82 + 74 + 63 + 38 + 54 = 311 lúc chụp (nay 312), không có lượt `ok: false`.
- **Chương trượt lượt đầu**: E003 5/9, E004 2/8 và E005 11/11 khớp phiếu v1; E003 đạt lượt đầu 4/9 = 44%.
- **Lỗi nặng lượt đầu**: E003 5 (4 chọn sai + 1 minh họa), E004 3, E005 21.
- **Luật**: `channel-dna.md:92` trích đúng; `cho_phut` 252 đúng.

**Lệch nhỏ:** xem N1, N2 dưới.

## Điểm theo tiêu chí

| Tiêu chí | Điểm | Lý do ngắn |
|---|---|---|
| (a) Chất lượng, bàn tay Opus | 18/20 | Opus giữ kịch bản, bảng phủ, chọn từng cảnh, code minh họa, thumbnail, metadata, chốt. Trừ vì tờ ứng viên chưa có bằng chứng (đã ghi thật). |
| (b) Tuân luật, nêu xung đột | 18/20 | 8 điểm trình Sếp đủ; không vai chấm nào đổi model. Trừ vì A17 và 6.3 còn lệch với chính bảng của mình. |
| (c) Chi phí Claude | 16/20 | Giá kiểm được, số học đúng, có bốn mức. Trừ vì token ảnh và mức mở phiên giả định chưa rõ, mục tiêu đo quá lỏng. |
| (d) Khả thi 2 tập/ngày | 15/20 | Nói thật là vẫn cần K1 và không rút giờ. Trừ vì hạn mức Gemini mỗi tập và RAM worker `agy` chưa có số. |
| (e) E006-E007, đường lui | 17/20 | Chốt chặn theo bước, lui từng bước trên 2 tập. Trừ vì dòng Claude không có điều kiện lui. |

## Lỗi NẶNG

Không có.

## Lỗi VỪA

**V1. A17 còn câu sai đã bị bảng 1.4 bác** (mục 3, dòng 128)
- Mô tả: ghi "một nửa lỗi nặng E005 do nguồn nghèo, không do chọn".
- Bằng chứng: bảng 1.4 của chính bản này đếm thiếu nguồn 2/21, chọn sai 13/21.
- Sửa: đổi thành "2/21 lỗi nặng là thiếu nguồn; nguồn nghèo còn làm chọn sai dễ hơn ở ch00, ch02, ch06".

**V2. Cỡ khung và token ảnh của tờ ứng viên không cùng đúng được** (4.2 bước 4b, 4.3, 4.5 mục 5)
- Mô tả: một trang 2 mốc × 3 ứng viên × 3 khung là 18 khung. Với khung ≥ 460 px ngang, trang cần khoảng 2,1 megapixel, không phải 1,15.
- Hệ quả, tùy giới hạn ảnh thật:
  - Nếu ảnh bị thu về 1,15 megapixel: khung chỉ còn khoảng 337 px, khó đọc chữ kiểu `CM RCS`.
  - Nếu Opus 5.5 nhận ảnh độ phân giải cao: mỗi trang khoảng 2.900 token, 13 trang ≈ 37 nghìn chứ không phải 19-23 nghìn. Tài liệu `claude-api` (`model-migration.md:718, 1486`) ghi các model từ Opus 4.7 nhận tới 2576 px và 4784 token mỗi ảnh; em chưa kiểm được Claude Code có thu nhỏ trước khi gửi không.
- Sửa: chọn một trong hai (9 khung mỗi trang, hoặc nhận 37 nghìn token ảnh mỗi chương), tính lại dòng "Kế hoạch cảnh" và đo token ảnh thật ở phiên chương đầu của E006.

**V3. Ước tính không ghi mức mở phiên giả định** (mục 5 "Cách tính", bảng bốn mức)
- Mô tả: mức giữa trừ 70-85 nghìn "phần mở dùng lại" khi tính ghi, trong khi 4.5 mục 2 nói sẽ cắt phần mở 81-87 nghìn mà không nêu cắt còn bao nhiêu.
- Bằng chứng: mức "chưa cắt" có ngữ cảnh trung bình cao hơn mức giữa 48 nghìn (170 so 122), dù phần mở chỉ chênh tối đa 17 nghìn.
- Hệ quả: nếu phần mở cắt còn khoảng 45 nghìn thì đầu thấp mức giữa là khoảng $58, tức giảm 40-51% chứ không phải 40-57%.
- Sửa: ghi rõ phần mở giả định từng mức và ngữ cảnh cuối phiên dùng để tính ghi.

**V4. Mục tiêu đo Claude lỏng hơn cả mức cao, không có điều kiện lui** (mục 5 dòng 264, mục 7 dòng 315)
- Mô tả: sàn "≤ 80 triệu đọc, ≤ 9 triệu ghi" vẫn đạt khi tiền chỉ giảm khoảng 8% (16 + 72 + 11 + 11 ≈ $110 so $119,5). Cột "không đạt thì" chỉ ghi "xem phiên nào phình".
- Sửa: đặt sàn theo mức cao (≤ 61 triệu đọc, ≤ 8,8 triệu ghi, tiền quy đổi ≤ $105). Thêm điều kiện: hai tập liền vượt thì gộp phiên hoặc lui cách chia phiên.

## Lỗi NHẸ

- **N1. Bảng mục 5 cộng lệch**: các dòng cộng ra 42,3 triệu và 124 nghìn/lượt, bảng ghi 41,5 triệu và 122 nghìn.
- **N2. Số cũ ở 6.3**: "mức giữa ~37 triệu, ≈ 0,5 tỉ/tuần" là số bản 2; nay 41,5 triệu, tức khoảng 0,58 tỉ.
- **N3. Câu lệch ở 6.3**: "Gemini hết thì người chạy máy lui Codex" trái bảng 4.2 (bước 4b-4e và 5 bỏ Codex). Nên ghi "lui theo chuỗi của bước".
- **N4. Hai số ghi E003 chưa giải thích**: `gia-claude.md` ghi nhật ký có 4,4 triệu token ghi 1 giờ, metrics ghi 2,6 triệu. Chênh có thể do `status.py:642-674` chỉ đếm trong khoảng mở tập đến giao kho, và có cộng cả `input_tokens`; em không kiểm được tổng trong nhật ký. Nên thêm một dòng giải thích.
- **N5. "Khung trống" xếp vào việc máy**: các phiếu E005 ch03 và ch10 đều đề cách sửa là chèn tư liệu thật. Đó là kế hoạch cảnh để trống hình, thuộc Opus hoặc thiếu nguồn, không chỉ là lỗi dựng. Nên ghi chú ở 1.4.

ĐIỂM: 84/100
KẾT LUẬN: ĐẠT. Không có lỗi nặng, phân vai tuân đủ ràng buộc của Sếp và số liệu kiểm được; 4 lỗi vừa (A17, token ảnh tờ ứng viên, mức mở phiên, sàn đo Claude) nên sửa chữ và số trước khi trình.

---
## Sửa sau phiếu (không chấm lại, vì tối đa 3 vòng)
- V1 A17: đổi thành 2/21 thiếu nguồn.
- V2 tờ ứng viên: 1 mốc/trang (9 khung ~470 px), 21-25 trang ≈ 34-40 nghìn token ảnh; tính lại dòng kế hoạch cảnh (155 nghìn/lượt, 24,8 triệu); đo token ảnh thật ở E006.
- V3 ghi rõ phần mở phiên giả định từng mức (45/50/50/85 nghìn) và ngữ cảnh cuối phiên; tính lại bốn mức: $46-59 / $62-77 / $91-112 / $65-89, mức giữa −36 đến −48%.
- V4 sàn Claude theo mức cao (≤ 65 triệu đọc, ≤ 9,6 triệu ghi, ≤ $105) và điều kiện lui khi hai tập liền vượt.
- N1 cộng lại bảng mục 5 (44,7 triệu, 131 nghìn); N2 6.3 dùng 44,7 triệu; N3 lui theo chuỗi của bước; N4 giải thích 2,6 so 4,4 triệu ghi; N5 màn hình trống do kế hoạch là lỗi nội dung về Opus.

## Lời nhắc đã gửi
```
Bạn là người phản biện độc lập. Trả lời bằng tiếng Việt, ngắn gọn, dễ đọc lướt. CHỈ ĐỌC, không sửa file nào, không chạy agy/codex/gemini/TTS hay lệnh tốn tiền.

Đọc bản đề xuất: research/model-roles-v5.md (commit a6883cf, bản 3). Đây là audit phương án phân vai model (luồng v5) cho kênh YouTube tiếng Đức Raumzeugen (video tư liệu vũ trụ 15-30 phút) và phương án sửa, trình Sếp.

Ràng buộc cứng của Sếp (không phản biện, chỉ kiểm đề xuất có tuân đúng không):
- Gemini (qua agy) ưu tiên 1 cho việc không phải sáng tạo cốt lõi; GPT (qua codex) ưu tiên 2; Claude cân nhắc chi phí.
- Kịch bản do Opus 5.5 viết toàn bộ. Opus là đạo diễn: ý tưởng, yêu cầu, duyệt hình và phong cách dựng; nội dung và hình có "bàn tay" Opus.
- Chất lượng bằng hoặc cao hơn E002 (bản cuối 89) và E003 (89,7); chương ≥ 85, 0 lỗi nặng.
- Mọi luật Sếp đã chốt giữ nguyên (docs/decisions.md, docs/channel-dna.md 5.5, docs/craft-playbook.md, AGENTS.md); xung đột phải ghi rõ để trình Sếp.
- Mục tiêu tối thiểu 2 video/ngày.
- Sếp đã bỏ bước kiểm thử khả thi: phân vai phải dựa trên kinh nghiệm thật E001-E005.

Tự kiểm số liệu và lập luận bằng nguồn: AGENTS.md, docs/channel-dna.md, docs/decisions.md, docs/pipeline.md, docs/error-log.md, core/config.yaml, .agents/skills/*/SKILL.md, research/pipeline-v4-proposal.md, research/model-roles-v5-data/ (metrics từng tập và bảng cổng theo model do người viết trích), và dữ liệu tập (chỉ đọc) ở các worktree: /Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel, .../tuna/episodes/E004_skylab4-weihnachten, .../leatherjacket/episodes/E005_apollo11-landung, .../pollock/episodes/E002_starfish-prime-1962, và repo chính /Users/admin/IDOHART UNIVERSE/projects/youtube/8. niche Raumfahrt/episodes/E001_apollo8-weihnachten (qa/gates.jsonl, qa/gemini_runs.jsonl, qa/qc-chapter_*.md, log.md, status.yaml).

Chấm theo 5 tiêu chí, mỗi tiêu chí /20, tổng /100:
(a) giữ hoặc tăng chất lượng video, giữ "bàn tay Opus";
(b) tuân luật đã chốt và nêu đủ xung đột;
(c) giảm chi phí Claude, ước tính token có cách tính đúng và kiểm được;
(d) khả thi vận hành ở 2 tập/ngày (worker Gemini/Codex, hạn mức, leo thang);
(e) kế hoạch thử E006 và chốt chặn đo được, có đường lui.

Sau đó liệt kê lỗi theo mức NẶNG (sai số liệu, lập luận sai, vi phạm luật đã chốt, làm phương án hỏng), VỪA, NHẸ. Mỗi lỗi: vị trí (mục/dòng trong file), mô tả, bằng chứng (file:dòng hoặc số đo), cách sửa cụ thể. Kiểm kỹ các con số (917 lượt, 431 triệu, 470 nghìn/lượt, $112-120, ~300 lượt, 25-60 triệu, −86-94%, $35-50, 307 lượt Gemini 100% ok, tỉ lệ chương đạt lượt đầu từng tập).

Kết thúc bằng 2 dòng:
ĐIỂM: <số>/100
KẾT LUẬN: ĐẠT hoặc PHẢI SỬA (ĐẠT khi ≥ 80 và 0 lỗi nặng), kèm 1 câu lý do.

Đây là vòng 3 (vòng cuối). Phiếu vòng 1 (67/100) ở research/model-roles-v5-fable-v1.md, vòng 2 (78/100, 0 lỗi nặng, 6 lỗi vừa) ở research/model-roles-v5-fable-v2.md. Bảng giá và bằng chứng thời hạn bộ nhớ đệm đã chép ở research/model-roles-v5-data/gia-claude.md (bản gốc: /private/tmp/claude-501/bundled-skills/2.1.333/63d7a3742e2a04e4bca47326baf8b2ee/claude-api/shared/prompt-caching.md dòng 144, đọc được nếu quyền cho). Trước phần chấm, lập bảng kiểm từng lỗi vòng 2 (V1-V6, nhẹ N1-N6): đã sửa / sửa chưa đủ / chưa sửa / sinh lỗi mới. Sau đó chấm lại toàn bộ, chỉ nêu lỗi còn lại hoặc mới.
```
