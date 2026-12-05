# QC vòng 1: Fable 5.2 (claude-fable-5-2), nguyên văn
Lệnh: `claude -p --model claude-fable-5-2`, chỉ đọc. Lời nhắc: `qc-prompt.txt` (chép ở cuối file).

# Phản biện `research/pipeline-v2-proposal.md`

Em chỉ đọc, không sửa file nào. Phần rà soát E001 phần lớn đúng số, nhưng đề xuất chưa dùng được nguyên trạng: có 4 lỗi nặng, trong đó một con số then chốt sai và cơ chế giảm lượt chấm chương không chạy được với bộ máy hiện có.

## Điểm từng phần (thang 1-10)

| Phần | (a) Chất lượng, đề xuất YouTube | (b) Tốc độ | (c) Hàng loạt | (d) Rủi ro chính sách |
|---|---|---|---|---|
| Tóm tắt 1 trang | 6 | 6 | 6 | 6 |
| 1. Rà soát E001 | 7 | 7 | 6 | 7 |
| 2. Luồng mới | 6 | 6 | 6 | 5 |
| 3. Dự kiến | 5 | 4 | 5 | 6 |
| 4. Danh sách thay đổi | 6 | 6 | 6 | 4 |

- **Rà soát E001** là phần tốt nhất: số gốc khớp nguồn, nhưng phân tích nguyên nhân chấm chương còn thiếu.
- **Dự kiến** yếu nhất: mọi con số là ước tính trên 0 tập đo theo luồng mới, và bài toán kiếm tiền bỏ sót việc chia kênh.
- **Danh sách thay đổi** điểm (d) thấp vì bỏ nhãn "Symbolbild" (hình minh họa) nhưng sót nhiều file luật, kể cả câu hứa công khai trên trang kênh.

## Số đã kiểm, khớp nguồn

- **17 giờ 25 phút**: `log.md` 02:02:44 → 19:27:45.
- **208 dòng sổ cổng, 83 KHÔNG ĐẠT**: `gates.jsonl`.
- **46 lượt chấm chương**: 10/10 chương trượt lượt đầu; ch08 13 lượt, ch03 6, ch01 5.
- **28 lần dừng**: 28 dòng "gỡ cờ dừng" trong `log.md`.
- **33.772 ký tự TTS**: cộng các dòng "giọng: … ký tự" ra đúng số này; lượt đầu 13.717, tỉ lệ 2,46.
- **73/159 (46%)**: `log.md:77`, `status.yaml` ghi 0,459; vòng 2 là 28/156.
- **Gemini 82 lần, 67 Neon High, 306 phút, riêng chương 166 phút**: `gemini_runs.jsonl`.
- **GPT 122 bản ghi**: 102 ảnh ghép, 12 ảnh AI, 8 thumbnail.
- **Giọng 11 lượt; bản cuối 84,3; so kênh mẫu 67,3; ảnh tĩnh 34,5% ở 6 phút đầu**: khớp.
- **Kênh mẫu 985 sub / 1.184.189 view = 0,83 sub/1.000 view**: `reference-dna.md:17`.
- **Chờ khoảng 6 giờ**: em tính lại ra khoảng 6,2 giờ.

## Lỗi NẶNG

**N1. "Khoảng một nửa lỗi chương là lỗi nhãn Symbolbild" sai.** (dòng 15, 75)
- Chính dòng 75 ghi 40/153, tức 26%.
- Em đếm lại 46 file `qc-chapter_*.md`: 409 dòng lỗi, 68 dòng nhắc Symbolbild (17%); gộp cả nhãn thời điểm là 81 dòng (20%).
- Ở lỗi nặng: 25/67 dòng (37%), không phải "8 lỗi nặng". Riêng lượt đầu: 11/24.
- Hệ quả: bỏ nhãn chỉ gỡ khoảng 1/5 dòng lỗi và hơn 1/3 lỗi nặng. Lượt đầu vẫn còn 13 lỗi nặng trên 10 chương, nên mức "46 → 15-20 lượt" thiếu căn cứ.
- Cách sửa: thay bằng số đếm lại, ghi rõ cách đếm (có gộp trùng giữa các lượt hay không), rồi ước lại số lượt.

**N2. "Lỗi nhẹ thì sửa gộp, máy kiểm lại, không chấm lại chương" không chạy được.** (dòng 134, 151, 280)
- Chương ĐẠT khi ≥ 85 điểm (`config.yaml:60`, `gemini_run.py:248`). ch01 lượt 3 được 81 điểm, 0 lỗi nặng, vẫn KHÔNG ĐẠT.
- Sửa xong thì mã băm chương đổi (sổ lỗi 17, 20, 22). Bản cuối chỉ ghép từ chương đã ĐẠT (`pipeline.md:87`).
- Opus bị cấm ghi ngoại lệ ở cổng Neon High (sổ lỗi 18), máy không được tự ghi ĐẠT (sổ lỗi 25).
- Vậy chương đó không có ai ghi ĐẠT. Dòng 161 lại ghi "thêm 1 lượt chấm", mâu thuẫn với dòng 134.
- Cách sửa: chọn một trong hai. (1) Vẫn chấm lại bằng Neon High nhưng lượt chấm lại chỉ kiểm danh sách lỗi cũ và các cảnh đã đổi. (2) Đổi luật ĐẠT thành "0 lỗi nặng và ≥ 80", MrBeast duyệt, ghi vào `config.yaml`.

**N3. Bỏ nhãn Symbolbild áp chưa đủ, sót file luật và câu hứa công khai.** (dòng 262-265)
- Repo hiện vẫn ghi "giữ nhãn": `decisions.md:175`, `channel-dna.md:28-29, 98`. Danh sách chỉ nêu hiến pháp, AGENTS, review-brief, qc-checklist và 4 chỗ code.
- Sót:
  - `card-rules.md:22, 49` (văn bản thuộc luật cứng 10).
  - `title-thumbnail-rules.md:283, 367`.
  - `pipeline.md:95`, `bo-ao.md:10`, `craft-playbook.md:247, 255`.
  - `contact_sheet.py:118`, `plan_lint.py:90`.
  - Mục quyết định mới trong `decisions.md`.
  - `footage-coverage.md` và `footage-plan.md` của E002 vẫn lên kế hoạch gắn Symbolbild.
- Nặng nhất là `channel-page.md:29, 50`: mô tả kênh hứa "Symbolbilder im Bild" (hình minh họa được ghi ngay trên hình). Bỏ nhãn mà giữ câu này là nói sai với người xem.
- Cách sửa: thêm đủ các file trên vào đợt 1, sửa câu trong mô tả kênh cùng lúc.

**N4. Bài toán kiếm tiền bỏ sót việc chia kênh và thiếu căn cứ.** (dòng 36, 247-248)
- Hiến pháp Điều 7a: ngách có 2-3 kênh, mỗi video chỉ đăng một kênh. Ngưỡng 1.000 sub và 4.000 giờ tính theo từng kênh. Chia 1 tập/ngày cho 2-3 kênh thì mỗi kênh chỉ còn 20-30 video trong 2 tháng. Đề xuất không nhắc điều này.
- "4.000 giờ là làm được" không có nguồn: thời lượng xem 6-8 phút là giả định, chưa có video nào đăng.
- Ngay cả khi đạt 2-3 sub/1.000 view vẫn cần 330-500 nghìn view, gấp 10 lần mức 30-40 nghìn view của giờ xem. Đề xuất không nêu con số này.
- Cách sửa: khuyến nghị dồn toàn bộ sản lượng 2 tháng đầu vào một kênh; tính lại theo view cần cho sub; ghi rõ đây là giả định cho tới khi có số ngày 7 của 5 tập đầu.

## Lỗi VỪA

**V1. Bảng điểm nghẽn cộng trùng, thổi phồng lợi ích của bảng quyết định soạn sẵn.** (dòng 71-73)
- 9 giờ chấm chương đã gồm 4 giờ của ch08 và 96 phút chờ.
- Khoảng 5,6 trong 6 giờ chờ đến từ 2 lần dừng: 03:49 → 07:49 và 11:42 → 13:18. Lần đầu đã hết khi MrBeast nhận điều phối.
- 26 lần còn lại cộng khoảng 30 phút.
- Cách sửa: ghi rõ phần chồng nhau; nói thẳng bảng soạn sẵn giảm số lần hỏi, tiết kiệm khoảng 0,5-1,5 giờ.

**V2. Thiếu nguyên nhân gốc của chấm chương: người chấm không hội tụ.** (dòng 71, 134, 211)
- ch08: 71, 73, 68, 71, 81, 80, 81, 69, 75, 74, 83, 79, 80. ch03: 66, 76, 74, 69, 74, 88. Mỗi lượt ra lỗi mới.
- Chấm song song 3 chương chỉ tiết kiệm phần máy chấm: tổng 166 phút, trung bình 3,6 phút/lượt. Đợt chấm đầu đã gần như liền nhau (7 chương trong 50 phút).
- Cách sửa: lượt chấm lại nhận danh sách lỗi lượt trước, chỉ được báo lỗi mới ở cảnh đã đổi; đo số lỗi mới mỗi lượt.

**V3. "1 tập/ngày chắc chắn" và "7-8 giờ" là khẳng định quá mức.** (dòng 31, 213-214, 221)
- E002 mở lúc 14:00, đến 19:49 mới ĐẠT giọng: 5 giờ 49 phút cho phần đề xuất ước 2,7-3,3 giờ (có lẫn thời gian đổi luật giữa chừng).
- Cộng các dòng mục 3.1 ra 4,7-5,8 giờ, không phải 4,5-5.
- Mọi ước tính dựa trên tập 17-18 phút, trong khi mức chuẩn của hiến pháp là 22-26 phút.
- Cách sửa: bỏ chữ "chắc chắn", ghi khoảng theo cả hai nhóm độ dài, chốt sau khi đo E003-E005.

**V4. Duyệt lô theo tuần trái với la bàn đề tài.** (dòng 18, 120, 197)
- `topic-compass.md:17`: sóng lý tưởng không quá 3 ngày; độ mới có trọng số 3. Phiếu 5-7 đề dùng trong 5-7 ngày thì đề cuối lô đã cũ.
- Phiếu lô cũng giảm từ 3-5 xuống 2-3 phương án tiêu đề (`pipeline.md:13`).
- Cách sửa: lô 3-4 đề, hai lần mỗi tuần, cộng một làn nhanh cho sóng nóng (1 đề, duyệt trong ngày).

**V5. Bảng phủ tư liệu đặt sai thứ tự và thành tự chấm.** (dòng 123, 271)
- Bảng phủ theo đoạn lời cần có kịch bản, nhưng đặt ở B1, trước facts và kịch bản. Ở E002 nó làm sau khi kịch bản qua cổng.
- "Đoạn này đã có hình đúng chưa" là phán đoán, máy không tự quyết được. Opus vừa lập vừa chấm là trái nguyên tắc người làm không tự chấm.
- Cách sửa: tách hai bước. B1 chỉ kiểm hình nhân vật và sự kiện chính. Bảng phủ nằm giữa nháp kịch bản và cổng Neon High, do GPT 6.2 sol soi.

**V6. Luật cứng 13 và xóa media 12 giờ chưa được đưa vào luồng mới.** (dòng 115, 124, 187, 281)
- Không bước nào nhắc `prune.py` hay `--purge-due`.
- Lô 3-5 tập tải tư liệu cùng lúc (E002 riêng đã 1,4 GB), 2-3 tập có giọng nằm chờ, clip thử tên: đều chưa có điểm dọn.
- Thư viện cảnh "media ở Drive/máy" nằm ngoài thư mục tập, chưa rõ có được miễn xóa không.
- Cảnh báo trùng tư liệu "trong 30 ngày" yếu hơn kiểm hiện có, vốn không giới hạn thời gian (`plan_lint.py:119-129`). Ghép với "3-4 tập Apollo liền" thì tăng rủi ro nội dung dùng lại.
- Cách sửa: thêm cột dọn vào bảng 2.3, trần dung lượng cho lô, quy chế riêng cho thư viện cảnh, giữ cảnh báo không giới hạn thời gian.

**V7. Phân quyền áp chưa đúng.** (dòng 38-41, 252)
- Mục "Sếp cần quyết" có 3 việc, nhưng nhãn trên hình và Shorts thuộc MrBeast (`pipeline.md:20`). Điều này mâu thuẫn với mục 2.8 "chỗ duy nhất cần Sếp".
- Câu hỏi 2 mở lại chuyện nhãn Sếp đã chốt bỏ.
- Bước C12 cần Sếp đưa số Analytics 48 giờ, và 60 lần đăng trong 2 tháng cũng là việc của Sếp, nhưng không được tính.
- Cách sửa: chuyển câu 2 và 3 sang "MrBeast quyết"; ghi rõ tải lượng đăng và số liệu của Sếp.

**V8. Luật "chấm chương chỉ báo phát âm khi là lỗi nặng" không gỡ được vấn đề.** (dòng 134, 264)
- Các lỗi phát âm gây tắc ở E001 (Houston, MIT) chính là lỗi nặng, nên luật mới không đổi gì.
- Nguyên nhân là hai cổng cùng model chấm lệch nhau (sổ lỗi 37).
- Cách sửa: đưa cho người chấm chương từ điển "đã nghe đạt", cấm chê cách đọc đã duyệt.

## Lỗi NHẸ

- **L1** (dòng 11, 52, 208): thời gian kịch bản ghi ba số khác nhau (1,5 giờ, 70 phút, 1,8 giờ). Đo được 02:02 → 03:26 là 84 phút cho cả tư liệu và kịch bản. "Khoảng 9 giờ" chấm chương thực là 8 giờ 41 phút.
- **L2** (dòng 88): chuỗi ch08 chạy lại cổng kịch bản 5 lượt (lượt 4-8), không phải 4.
- **L3** (dòng 66): 128 + 23 + 3 = 154, thiếu 1 cảnh loại `black` cho đủ 155.
- **L4** (dòng 61-64): ghi nguồn `status.yaml` nhưng file đó ghi `gemini_calls: 86` và `vidiq_calls: 0`; số 82 và 3 lấy từ file khác. Nên ghi đúng nguồn và nêu chỗ lệch.
- **L5** (dòng 54): "còn thêm 43 lượt plan-lint" thì 43 là tổng cả buổi.
- **L6** (dòng 79, 274): sổ lỗi có hai mục số 36; lỗi đang mở là 14, 30-35 và mục 36 thứ hai. "5 lỗi vẫn mở" chưa chính xác, đợt 1 bỏ sót lỗi 14.
- **L7** (dòng 21, 77, 129): ngưỡng ảnh tĩnh lúc 10 giây, lúc 12 giây; người chấm đang dùng 12 giây.
- **L8** (dòng 127, 176): "thử tên: mới, hiện không có" chưa đúng. E002 đã nghe thử từ điển bằng tay (commit 606433a, d0025d8) và giọng ĐẠT ở lượt 2. Nên dẫn làm bằng chứng.
- **L9** (dòng 181): "so tư liệu với tập trước: không có" sai; `plan_lint.py` đã cảnh báo qua `docs/footage-used.tsv`. Chỉ phần so kịch bản là mới.

Chưa kiểm được: con số "7 lỗi nặng phát âm ở chương" (em đếm theo từ khóa chỉ ra 3) và các số đếm theo loại lỗi ở dòng 76-77, vì đề xuất không ghi cách đếm.

KẾT LUẬN: 4 LỖI NẶNG, 8 VỪA, 9 NHẸ.

---
## Lời nhắc đã gửi
```
Bạn là người phản biện độc lập. Trả lời bằng tiếng Việt. CHỈ ĐỌC, không sửa file nào.

Đọc bản đề xuất: research/pipeline-v2-proposal.md (phương án luồng sản xuất v2 cho kênh YouTube tiếng Đức Raumzeugen, video tư liệu vũ trụ 15-30 phút, giọng tổng hợp, mục tiêu ~1 tập/ngày và bật kiếm tiền trong 2 tháng: 1.000 sub + 4.000 giờ xem).

Tự đọc nguồn để kiểm số liệu và lập luận: AGENTS.md, docs/channel-dna.md, docs/pipeline.md, docs/decisions.md, docs/error-log.md, docs/reference-dna.md, docs/niche-brief.md, .claude/skills/*/SKILL.md, core/config.yaml, core/scripts/ (đọc lướt), episodes/E001_apollo8-weihnachten/ (status.yaml, log.md, HANDOFF.md, qa/gates.jsonl, qa/gemini_runs.jsonl, qa/qc-chapter_*.md, qa/qc-final_v1.md, qa/vs-reference_v1.md), episodes/E002_starfish-prime-1962/status.yaml và footage-coverage.md, và git log.

Bối cảnh đã chốt (không phản biện việc này, chỉ kiểm đề xuất có áp đúng không): Sếp bỏ thẻ "Symbolbild"/nhãn ảnh minh hoạ trên hình; từ E002 không có câu/nhãn báo AI trong video, chỉ ghi ở mô tả; luật dọn ngay media bị loại (luật cứng 13). Sếp chỉ duyệt chủ đề + tiêu đề; MrBeast quyết phần còn lại. Neon High giữ 4 cổng tiếng Đức, Opus giữ 7 khâu cốt lõi.

Chấm từng phần (Tóm tắt 1 trang; 1 Rà soát E001; 2 Luồng mới; 3 Dự kiến; 4 Danh sách thay đổi) theo thang 1-10 cho 4 tiêu chí:
(a) chất lượng video và khả năng được YouTube đề xuất (CTR, giữ chân, giờ xem, chuyển đổi đăng ký);
(b) tốc độ;
(c) khả năng sản xuất hàng loạt;
(d) rủi ro chính sách YouTube (inauthentic content / nội dung lặp lại hàng loạt, bản quyền, nội dung tổng hợp, gây hiểu nhầm).

Sau đó liệt kê lỗi theo mức: NẶNG (sai số liệu so với nguồn, lập luận sai, thiếu sót làm phương án hỏng hoặc vi phạm luật/chính sách), VỪA, NHẸ. Mỗi lỗi: vị trí trong file, mô tả, bằng chứng (file:dòng hoặc số đo), cách sửa cụ thể. Kiểm kỹ các con số (17h25, 46 lượt chấm chương, 28 lần dừng, 33.772 ký tự TTS, 73/159, v.v.) bằng nguồn.
Kết thúc bằng dòng: KẾT LUẬN: <số lỗi nặng> LỖI NẶNG, <số> VỪA, <số> NHẸ.
```
