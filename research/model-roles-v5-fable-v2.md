# QC vòng 2 phân vai model v5 (Fable 5.2, `claude -p --model claude-fable-5-2`, chỉ đọc, 2026-12-07)
Bản được chấm: research/model-roles-v5.md tại commit 7475acc (bản 2). Nguyên văn đầu ra:

# Phản biện vòng 2: `research/model-roles-v5.md` (commit 7475acc)

Bản 2 đã sửa hết 4 lỗi nặng vòng 1 về hướng, không còn lỗi nặng, nhưng còn 6 lỗi vừa nên em chấm 78/100, chưa đạt ngưỡng 80.

Hai giới hạn khi kiểm:
- **Bảng giá Opus 5.5**: em không kiểm được, vì tài liệu `claude-api` bị chặn quyền trong phiên này và repo không có bản lưu.
- **Cách đếm**: em đếm bằng tìm kiếm trên file gốc vì lệnh Python bị chặn. Riêng E001 em chỉ đếm được tổng số lượt, phần còn lại dựa vào bảng người viết trích.

## Bảng kiểm lỗi vòng 1

| Lỗi | Trạng thái | Ghi chú |
|---|---|---|
| N1 bước thử, vai không có kinh nghiệm | Đã sửa | Bỏ bước 0; phần chưa có kinh nghiệm ghi rõ ở 4.2 và mục 10 điểm 3, có đường lui. |
| N2 ước tính tiền | Sửa chưa đủ | Đã có ba mức và công thức phần ghi. Nguồn giá vẫn không kiểm được trong repo; số phiên mâu thuẫn (V2, V3 dưới). |
| N3 dữ kiện E005 | Sửa chưa đủ, sinh lỗi mới | Đã tách "chọn sai" và "thiếu nguồn", sửa ch04, ch05, thêm bù nguồn. Con số "5/11 chương" mới lại sai (V1 dưới). |
| N4 2 tập/ngày | Đã sửa | Có giờ theo bước, RAM, hạn mức, quyền. Kết luận trung thực: vẫn cần kiến nghị K1. |
| V1 thứ tự Gemini trước | Đã sửa | Gemini → Codex → Sonnet. |
| V2 Điều 8 | Đã sửa | Trích đúng `channel-dna.md:92`, đưa vào mục 10 điểm 2. |
| V3 xung đột V3 của v4 | Đã sửa | Mục 10 điểm 4. |
| V4 plan-lint | Đã sửa | 31-83 đúng; bỏ câu "đa số cơ học", ghi rõ chưa có số đếm. |
| V5 công thức 72% | Đã sửa | `gpt_review.py:282`; `status.yaml` khớp 0,261 / 0,719 / 0,641 / 0,87. |
| V6 một tập không đủ | Đã sửa | Đánh giá trên E006 + E007. |
| V7 sàn thấp | Sửa chưa đủ | Kịch bản 82, giọng, chương ≥ 85 đã ổn. Sàn "ít hơn E005" còn yếu (V6 dưới). |
| V8 effort | Đã sửa | Giữ High cho chọn hình, viết, chốt. |
| V9 tiền dời sang model khác | Đã sửa một phần | Gemini $9-15 có tính; Codex/Gemini worker chưa có đơn giá, đã ghi rõ. |
| V10 cỡ tờ ứng viên | Sửa chưa đủ | Đã quy định 4 ứng viên × 3 khung mỗi trang, nhưng số trang không đủ (V3 dưới). |
| Nhẹ (311 lượt, `ok`, facts 85-96, 57%, 72-77%, 4/5, giờ chụp, Haiku) | Đã sửa | Riêng số tập dở tiếp tục trôi (N1 dưới). |

## Số liệu đã kiểm

**Khớp:**
- **E003**: 917 lượt, 430,85 triệu, 469,9 nghìn/lượt; đầu ra 673 token/lượt.
- **Ngữ cảnh/lượt**: E002 509, E004 500, E005 545 nghìn.
- **$112-120**: 86,2 + 13,1-21,0 + 12,3, đúng theo giá bản đề xuất tự nêu.
- **Bảng mục 5**: cộng đúng 300 lượt, 36,7 triệu, 28 phiên; phần ghi ba mức 4,4 / 5,8 / 8,8 triệu đúng công thức.
- **Token đọc**: −94,9% / −91,5% / −85,8%; 917 × 130 nghìn = 119 triệu; tỉ lệ 4/5 và 1/5 đúng.
- **Gemini**: 82 + 74 + 63 + 38 + 54 = 311 lượt; E002-E005 không có lượt `ok: false`.
- **Chương trượt lượt đầu**: 10/10, 8/8, 5/9, 2/8, 11/11.
- **Kịch bản lượt đầu**: 82, 87, 81, 84, 81; trung vị 82.
- **Thử tên**: 9 (6), 5 (4), 5 (3).
- **Giờ E003**: 796 / 222 / 466 / 258 / 348 phút, làm thật 668 phút.

**Lệch:**
- **"149 lượt chấm chương"**: file gốc hiện có 152 (E004 nay 20 lượt, bảng 1.1 ghi 17).
- **plan-lint E005**: nay 114 lượt, bảng ghi 107.
- **"E005 5/11 chương có lỗi nặng"**: sai, xem V1.

## Điểm theo tiêu chí

| Tiêu chí | Điểm | Lý do ngắn |
|---|---|---|
| (a) Chất lượng, bàn tay Opus | 17/20 | Opus giữ kịch bản, bảng phủ, chọn từng cảnh, code minh họa, thumbnail, metadata, chốt. Trừ vì cơ chế chính (tờ ứng viên) chưa có bằng chứng và trích sai kinh nghiệm E004. |
| (b) Tuân luật, nêu xung đột | 16/20 | 7 điểm trình Sếp đúng và đủ phần lớn. Sót một xung đột "người làm không tự chấm". |
| (c) Chi phí Claude | 15/20 | Số học kiểm được, có ba mức. Trừ vì nguồn giá chưa kiểm được, số phiên mâu thuẫn, ngữ cảnh mở phiên giả định đã cắt. |
| (d) Khả thi 2 tập/ngày | 14/20 | Nói thật là v5 không rút giờ và vẫn cần K1. Trừ vì hạn mức Gemini mỗi tập chưa biết, Sonnet điều phối không có đường lui. |
| (e) E006-E007, đường lui | 16/20 | Chốt chặn theo bước, luật lui trên 2 tập rõ. Trừ vì một sàn không đo được và mốc so là tập tệ nhất. |

## Lỗi NẶNG

Không còn.

## Lỗi VỪA

**V1. "E005 5/11 chương có lỗi nặng hình-lời" sai** (dòng 15, 74, A17)
- Mô tả: danh sách 5 chương lấy từ phiếu vòng 1, lúc đó chỉ xét ch00-06, rồi ghép với mẫu số 11.
- Bằng chứng: phiếu v1 của E005 ghi lỗi nặng ở 8/11 chương, tổng 21 lỗi: ch00 3, ch01 2, ch02 1, ch03 3, ch06 4, ch07 4, ch08 1, ch10 3. Ch07 có 2 lỗi hình sai trạng thái sau hạ cánh (`qc-chapter_ch07_v1.md:14,16`).
- Thêm: có loại lỗi thứ ba ngoài "chọn sai" và "thiếu nguồn": màn hình trống (ch03, ch10), đồ họa trống (ch08), tiếng gốc cắt hỏng (ch07 ×2), khoảng 6/21. Câu "một nửa do nguồn nghèo" không có số đếm.
- Sửa: đếm lại đủ 11 chương theo ba loại. Thêm "mốc cắt tiếng gốc" vào danh sách 4.4, vì hiện không thuộc danh sách nào.

**V2. Nguồn giá vẫn không kiểm được** (mục 5, dòng 209)
- Mô tả: nguồn ghi "tài liệu `claude-api`, bản lưu 2026-11-03" nhưng không có đường dẫn hay bản chép trong repo.
- Bằng chứng: giá đọc $0,20 bằng 0,05 lần giá vào $4. Phần ghi lại tính theo "hệ số chuẩn"; theo em nhớ, hệ số chuẩn của giá đọc là 0,1 lần, chưa kiểm được trong phiên này.
- Hệ quả: nếu giá đọc là $0,40 thì E003 ≈ $198-206 và mức giữa giảm khoảng 62-72%, không phải 50%. Hướng kết luận không đổi, con số trình Sếp đổi.
- Sửa: chép bảng giá vào `research/model-roles-v5-data/` kèm ngày; thêm một dòng độ nhạy theo giá đọc.

**V3. Số phiên và cỡ gói tự mâu thuẫn** (4.3 dòng 177, 4.5 dòng 199, mục 5)
- **Số phiên**: phiên chương gồm cả "duyệt ảnh ghép sau lượt GPT đầu", trong khi 4.5 buộc đóng phiên khi chờ GPT. Mỗi chương vì thế là 2 phiên, mức giữa là khoảng 38 phiên chứ không phải 28. Phần ghi tăng khoảng 1,4 triệu, tức thêm $7-11; mức giữa còn giảm khoảng 35-50%.
- **Cỡ tờ ứng viên**: một trang 4 ứng viên × 3 khung chỉ chứa một mốc lời. E003 có 186 cảnh trên 9 chương, E005 có 280 cảnh trên 11 chương, tức 21-25 mốc mỗi chương. "16 trang ≈ 29 nghìn token" không đủ; đúng ra là 34-45 nghìn, sát trần gói 60 nghìn.
- **Ngữ cảnh trung bình**: cả ba mức (100-135 nghìn) đều thấp hơn mức mở phiên đang đo (81-87 nghìn) cộng gói. Nghĩa là đã giả định MrBeast cắt được ngữ cảnh mở phiên, việc chưa làm.
- Sửa: tính lại ba mức với 2 phiên mỗi chương, số trang theo số mốc thật, và một mức "chưa cắt được ngữ cảnh mở phiên".

**V4. Sót xung đột "người làm không tự chấm"** (4.1 nguyên tắc 1, 4.2 bước 5 và 4d, mục 10)
- Mô tả: Neon Medium vừa dựng thumbnail và chạy vòng máy ở bước 5, vừa chấm gói ở chính bước đó. Khi lui về Codex, GPT 6.2 sol vừa sửa `crop` và mốc cảnh, vừa soi ảnh ghép các cảnh ấy.
- Bằng chứng: `pipeline.md` mục 1; bản đề xuất đã dùng đúng lý do này để bác Carbon ở A10. Bảng rủi ro chỉ nêu Neon Medium với Neon High.
- Sửa: thêm vào mục 10 cho Sếp quyết, hoặc quy định ở bước 5 và 4d người chạy máy phải khác họ người chấm.

**V5. Trích sai kinh nghiệm cho cơ chế chính** (4.2 bước 4b)
- Mô tả: ghi "Opus chọn bằng khung: đã làm tay ở E004 (sổ lỗi 83)".
- Bằng chứng: sổ lỗi 83 (`error-log.md:89`) là soi khung sau render của cảnh có chuyển động, không phải chọn cảnh từ ứng viên. Luật xem khung trước khi chọn là sổ lỗi 81, chốt 2026-12-06.
- Thêm: E005 lập kế hoạch cảnh từ 15:46 ngày 12-06, cùng ngày chốt luật này, mà vẫn trượt 11/11 chương và 87% cảnh. `log.md` của E004 và E005 không ghi có xem khung hay không.
- Sửa: ghi đúng là "cách làm mới, chưa có tập nào chạy". Nêu rõ E004, E005 có theo sổ lỗi 81 không; nếu có thì hạ kỳ vọng cải thiện.

**V6. Chốt chặn và đường lui còn hở** (mục 7, 4.4)
- **Sàn "lỗi nặng chọn sai ít hơn E005"**: mốc là tập tệ nhất và không có số đếm, trong khi ràng buộc là bằng hoặc hơn E003. Sửa: đếm mốc ở E003 và E004, đặt sàn theo đó.
- **Sonnet điều phối**: vai mới, phải mở 28-40 phiên Opus cộng các phiên người chạy máy mỗi tập, nhưng không có dòng chốt chặn hay đường lui. Sửa: thêm dòng ở mục 7, lui về Opus điều phối kiểu v4.
- **"≤ 20% việc phải lui"**: chưa định nghĩa đơn vị "việc".

## Lỗi NHẸ

- **N1. Số tập dở đã trôi**: 149 → 152 lượt chương, plan-lint E005 107 → 114. Nên ghi "tại lúc chụp" cạnh từng số.
- **N2. Khoảng giảm tiền so chéo**: "−7 đến −69%" lấy giá thấp so giá cao. So cùng thời hạn bộ nhớ đệm thì mức cao là −13 đến −34%, mức giữa −42 đến −55%.
- **N3. Phụ lục A vẫn được dùng**: 6.4 lấy kết quả thử (Codex bị chặn `.git` và mạng) làm căn cứ, trong khi dòng 6 nói không vai nào dựa vào. Nên ghi "chỉ dùng làm cảnh báo quyền".
- **N4. Thiếu tiền lệ**: vai `builder-p2` của Neon Medium có 0 lượt ở E001-E002 rồi bị bỏ (`pipeline.md:55`). Đây là tiền lệ duy nhất về Gemini làm việc dựng, nên nêu ở 1.3.
- **N5. Sàn giọng dễ vấp**: "ĐẠT ≤ 2 lượt" chưa tập nào đạt ở luồng cũ (11, 4, 4, 3, 3 lượt). Nên ghi rõ đây là dây báo, không phải điều kiện lui.
- **N6. Chấm mù khác đề**: so E006 với E003 khác đề tài nên nhiễu cao. Nên ghi là tham khảo.

ĐIỂM: 78/100
KẾT LUẬN: PHẢI SỬA. Không còn lỗi nặng và hướng phương án đứng được, nhưng còn 6 lỗi vừa (số E005 sai, nguồn giá chưa kiểm được, số phiên mâu thuẫn, sót một xung đột luật, trích sai kinh nghiệm E004, chốt chặn hở) cần một vòng sửa chữ và số trước khi trình Sếp.

---
## Lời nhắc đã gửi
```
Bạn là người phản biện độc lập. Trả lời bằng tiếng Việt, ngắn gọn, dễ đọc lướt. CHỈ ĐỌC, không sửa file nào, không chạy agy/codex/gemini/TTS hay lệnh tốn tiền.

Đọc bản đề xuất: research/model-roles-v5.md (commit 7475acc, bản 2). Đây là audit phương án phân vai model (luồng v5) cho kênh YouTube tiếng Đức Raumzeugen (video tư liệu vũ trụ 15-30 phút) và phương án sửa, trình Sếp.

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

Đây là vòng 2. Phiếu vòng 1 (67/100, PHẢI SỬA) ở research/model-roles-v5-fable-v1.md. Trước phần chấm, lập bảng kiểm từng lỗi vòng 1 (N1-N4, V1-V10, nhẹ): đã sửa / sửa chưa đủ / chưa sửa / sinh lỗi mới. Sau đó chấm lại toàn bộ như trên, chỉ nêu lỗi còn lại hoặc mới.
```
