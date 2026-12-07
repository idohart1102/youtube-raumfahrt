# QC vòng 1 phân vai model v5 (Fable 5.2, `claude -p --model claude-fable-5-2`, chỉ đọc, 2026-12-07)
Bản được chấm: research/model-roles-v5.md tại commit f7f726f. Nguyên văn đầu ra:

Em đã kiểm xong số liệu với dữ liệu gốc 5 tập; dưới đây là bản phản biện.

# Phản biện `research/model-roles-v5.md` (commit f7f726f)

Hướng chính đúng: phiên Opus ngắn theo chương, Opus xem khung thật rồi tự chọn cảnh, Neon High chỉ chấm. Tuy vậy còn 4 lỗi nặng nên chưa trình Sếp được.

## Điểm theo tiêu chí

| Tiêu chí | Điểm | Lý do ngắn |
|---|---|---|
| (a) Chất lượng, bàn tay Opus | 15/20 | Opus vẫn viết kịch bản, chọn từng cảnh, viết code minh họa. Trừ vì đầu vào hình giao cho Carbon chưa từng xem phim, và hạ effort Opus xuống Medium mà không có chốt chặn. |
| (b) Tuân luật, nêu xung đột | 14/20 | Bắt đúng 4 chỗ trái luật của nháp MrBeast. Trừ vì tự đưa lại bước thử Sếp đã bỏ, trích thiếu Điều 8, sót xung đột với V3 của v4. |
| (c) Chi phí Claude | 13/20 | Số học token đọc kiểm được. Trừ vì giá không có nguồn, phần ghi bộ nhớ đệm tính thiếu, không tính tiền Gemini/Codex tăng thêm. |
| (d) Khả thi 2 tập/ngày | 11/20 | Không có ước tính giờ đồng hồ, RAM, hạn mức. Bằng chứng duy nhất về Codex là bị chặn git và mạng. |
| (e) Thử E006, đường lui | 14/20 | Chốt chặn theo bước và lui từng bước là tốt. Trừ vì một tập không đủ phân biệt, vài sàn quá thấp. |

## Số liệu đã kiểm

**Khớp:**
- **Lượt và token E003**: 917 lượt, 430,85 triệu đọc, 469.851 token/lượt.
- **Ngữ cảnh các tập khác**: E002 509 nghìn, E004 500 nghìn, E005 545 nghìn mỗi lượt.
- **Giá E003 $112-120**: đúng phép tính theo bảng giá bản đề xuất tự đặt (86,2 + 13,1-21,0 + 12,3).
- **Ước tính v5**: bảng mục 5 cộng ra 297 lượt và 32,7 triệu; −86-94% đúng với biên 25-60 triệu; $35-50 đúng với giả định của chính nó.
- **Chương trượt lượt đầu**: 10/10, 8/8, 5/9, 2/8, 11/11 (E001-E005).
- **Điểm kịch bản lượt đầu**: 82, 87, 81, 84, 81.
- **Gemini**: không có lượt nào `ok: false`.

**Lệch:**
- **Lượt Gemini**: file gốc hiện có 311 dòng (E004 38, E005 54), không phải 307. `metrics_E004.yaml` ghi 35 trong khi bảng cổng cùng thư mục cộng ra 38.
- **"59%" ở dòng 10**: 253 triệu là số của MrBeast (tổng 447), chia cho 431 là số tự đo. Đúng ra là 57%.
- **"giữa 35 triệu" ở dòng 29**: bảng mục 5 ghi 33 triệu.

## Lỗi NẶNG

**N1. Đưa lại bước thử Sếp đã bỏ, và vai mới không dựa trên kinh nghiệm E001-E005** (mục 7 bước 2, 4.2, dòng 160, mục 9 điểm 6)
- Mô tả: "Bước 0 E006 (khả thi)", "thử carbon-high so với medium", "Haiku nếu thử đạt" đều là kiểm thử khả thi.
- Bằng chứng: bản đề xuất tự ghi "chưa có dữ liệu Carbon xem phim" (dòng 160) và Codex worker "chưa dùng lần nào" (dòng 79). Model duy nhất có kinh nghiệm xem video là Neon High (142 lượt `qc-chapter`).
- Sửa: bỏ bước 0. Vai chưa có kinh nghiệm thì chạy thẳng trong E006 với đường lui định sẵn (Sonnet theo `pipeline.md` mục 6.4, GPT mô tả khung như cũ). Ghi rõ đây là phần không có kinh nghiệm để Sếp quyết.

**N2. Ước tính tiền $35-50 và −55-70% không đứng được** (mục 5, dòng 223-229)
- **Phần ghi tính thiếu**: 3,5 triệu chỉ tính 25 lần mở phiên. Bảng 4.3 có khoảng 28 phiên, chưa kể phần ghi tăng dần trong phiên. Phiên chương phải chờ Carbon và GPT; nếu bộ nhớ đệm hết hạn trong lúc chờ (đề xuất không nêu thời hạn) thì phải ghi lại. Phần ghi chiếm khoảng 60% tiền v5 nên sai ở đây là sai kết luận.
- **Giá không có nguồn**: repo không có bảng giá Opus 5.5. Bộ số đọc $0,20, ghi $5-8, ra $20 cũng không khớp tỉ lệ thông thường giữa giá đọc và giá ghi; em không xác minh được giá thật.
- **Biên không được mang sang tiền**: khoảng $35-50 chỉ tính ở mức giữa 33 triệu, không tính ở 60 triệu và 450 lượt.
- Sửa: ghi nguồn giá; tính phần ghi = số lần mở hoặc thức dậy × ngữ cảnh + phần tăng trong phiên; đưa ba mức thấp, giữa, cao. Theo em mức giảm tiền thực tế gần 35-55%.

**N3. Sai dữ kiện làm căn cứ chính** (dòng 12)
- Mô tả: "E005 ch00-ch06 đều có lỗi nặng loại này" là sai.
- Bằng chứng: `qc-chapter_ch04_v1.md:48` và `qc-chapter_ch05_v1.md:34` (E005) đều ghi "LỖI NẶNG: 0". Hai chương này trượt vì sa bàn và nhịp cắt. Chỉ ch00, 01, 02, 03, 06 có lỗi nặng hình-lời.
- Thêm: nhiều lỗi nặng E005 là do thiếu tư liệu đa dạng (một góc cửa sổ 16 mm chiếm khoảng 60% chương, `ch02_v1.md:28`; ch03 thủng sàn tư liệu, `ch03_v1.md:9`). Tờ ứng viên lấy từ cùng danh mục không chữa được loại lỗi này.
- Sửa: sửa câu; tách lỗi "chọn sai" khỏi lỗi "thiếu nguồn"; thêm việc bù nguồn ở bước 2a.

**N4. Không chứng minh được 2 tập/ngày** (mục 4, 5, 8)
- **Không có giờ đồng hồ**: mỗi chương thêm chuỗi Opus → Carbon → Opus → Codex → GPT → Opus, nhân 10 chương, mà không có ước tính thời gian.
- **Không tính RAM**: v4 đã ghi RAM đỉnh 15,9/16 GB với 3 làn (`pipeline-v4-proposal.md:44-47`). v5 thêm tiến trình Codex, agy và Sonnet cho mỗi làn.
- **Hạn mức chưa đo**: 200-240 lượt Gemini mỗi ngày chỉ được "theo dõi".
- **Quyền Codex**: giao kho, TTS, tải tư liệu đều cần mạng và git, đúng hai thứ Phụ lục A ghi là bị chặn.
- Sửa: thêm bảng giờ đồng hồ theo bước kiểu v4 mục 3; bảng RAM theo làn; số hạn mức hiện có; nêu rõ chế độ quyền Codex cần Sếp cho.

## Lỗi VỪA

1. **Trái thứ tự ưu tiên của Sếp** (4.2): vòng máy giao Codex trong khi Gemini là ưu tiên 1, và thử nghiệm duy nhất cho thấy `agy` chạy được python và git còn Codex thì không. Sửa: nêu lý do, hoặc giao Gemini trước.
2. **Trích thiếu Điều 8** (dòng 92, 105, 282): `channel-dna.md:92` ghi rõ "Gemini 4 Neon (`gemini-4-neon-high`)". Câu hỏi "cả họ Neon hay chỉ Neon High" vì thế phần lớn đã có đáp án. Bản đề xuất cũng tự mâu thuẫn: bác Neon Medium làm danh mục nhưng giao Neon Medium viết `script.vi.md`.
3. **Sót xung đột với V3 của v4** (`pipeline.md:262`, Sonnet chạy vòng máy): v5 thay bằng Codex nhưng mục 9 không nêu.
4. **"plan-lint 54-83 lượt trượt mỗi tập"** (dòng 72, 111): thật ra là 37, 54, 31, 83 (E002-E005), tức khoảng 31-83. "Đa số lỗi cơ học" không có số đếm; ghi chú cổng chỉ ghi "N lỗi".
5. **Mốc "ảnh ghép lượt đầu trượt 72%"** (dòng 237) không lặp lại được: theo lượt là 18/32 = 56%, theo cảnh là 120 sửa trên 186 cảnh = 65%. Cần ghi công thức vì đây là mốc chốt chặn.
6. **Một tập không đủ kết luận**: tỉ lệ chương đạt lượt đầu dao động 0%, 0%, 44%, 75%, 0% dưới cùng một phân vai. Sửa: so trong cùng tập (nửa số chương v5, nửa v4) hoặc tính trên 2-3 tập.
7. **Sàn quá thấp**: giọng "≥ 71" là điểm trượt; kịch bản "≥ 81" là mức thấp nhất của 5 tập. Bảng cũng thiếu dòng "mọi chương ≥ 85, 0 lỗi nặng" theo ràng buộc của Sếp.
8. **Hạ effort Opus xuống Medium** (4.5 mục 5) cho chọn cảnh và chốt mà không có chốt chặn riêng. Sửa: giữ High cho chọn cảnh.
9. **Không tính tiền dời sang model khác**: thêm 40-60 lượt Gemini là khoảng $12-18 theo `config.yaml:219`; token Codex worker chưa ước.
10. **Tờ ứng viên có thể quá nhỏ**: khoảng 25 mốc × 2-3 ứng viên × 3 khung trên 6-8 trang. Lỗi kiểu chữ `CM RCS` (E005 ch03) khó thấy ở cỡ đó. Sửa: quy định số khung tối đa mỗi trang.

## Lỗi NHẸ

- "307 lượt, 100% ok": `ok` chỉ là lệnh chạy xong. Lượt chấm 0 điểm ở E003 ch05 vẫn `ok: true`.
- "`facts` 88-96" (dòng 72): E002 có lượt 85; dòng 74 lại ghi 85-96.
- "73% là đọc lại" đúng ra là 72-77%; "3/4 và 1/4" đúng ra khoảng 4/5 và 1/5.
- `metrics_E005.yaml` ghi plan-lint 107/83, bảng cổng ghi 109/84. Nên ghi giờ chụp số cho tập đang dở.
- Carbon và Neon cùng họ Gemini: "ba họ không trộn" chỉ đúng theo model, không theo hãng.
- "Haiku rẻ hơn khoảng 20 lần" không có nguồn.

ĐIỂM: 67/100
KẾT LUẬN: PHẢI SỬA. Hướng phiên ngắn và Opus chọn cảnh bằng khung thật là đúng, nhưng còn 4 lỗi nặng: đưa lại bước thử Sếp đã bỏ, ước tính tiền thiếu cơ sở, một dữ kiện E005 sai, và chưa chứng minh được 2 tập/ngày.

---
## Lời nhắc đã gửi
```
Bạn là người phản biện độc lập. Trả lời bằng tiếng Việt, ngắn gọn, dễ đọc lướt. CHỈ ĐỌC, không sửa file nào, không chạy agy/codex/gemini/TTS hay lệnh tốn tiền.

Đọc bản đề xuất: research/model-roles-v5.md (commit hiện tại). Đây là audit phương án phân vai model (luồng v5) cho kênh YouTube tiếng Đức Raumzeugen (video tư liệu vũ trụ 15-30 phút) và phương án sửa, trình Sếp.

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
```
