# Đề xuất bộ máy nhiều agent cho niche Raumfahrt (v2)
Ngày 2026-12-04. Học **cách phối hợp** từ niche AI Story (`projects/youtube/6. niche AI Story`, chỉ đọc, không sửa).
- **Luật vẫn theo niche Raumfahrt**: `AGENTS.md`, hiến pháp 4.5, sổ tay 1.9, la bàn 1.6, `card-rules.md`, `title-thumbnail-rules.md` v4.4. Đề xuất này không đổi luật nào.
- Cổng duyệt của Sếp để trống, Sếp quy định sau.
- v2 sửa theo QC vòng 1 của Gemini 4 Neon (7,0/10).

## 1. Học được gì từ AI Story
| # | Cách làm ở AI Story | Áp vào Raumfahrt |
|---|---|---|
| 1 | Một **kiến trúc sư trưởng** (Opus 5.5 Med) điều phối, làm phần khó, chốt cuối; việc lặp giao model rẻ hơn theo vai | Giữ nguyên |
| 2 | **Người làm không tự chấm**; người chấm là phiên mới, chỉ đọc tờ luật 1 trang + đúng một mục bảng QC | Viết `docs/review-brief.md` cho Raumfahrt |
| 3 | **Máy chạy trước, người chỉ soi cái máy không bắt** | Script kiểm A.9, C.3, lint kế hoạch cảnh |
| 4 | **Sổ lỗi**: lỗi chỉ đóng khi có luật máy, cổng hoặc mục checklist chặn | `docs/error-log.md` |
| 5 | **Builder 2 pha + đường ống máy 0 token ở giữa** | Thay "tạo ảnh" bằng "tải, cắt, soát tư liệu, tạo ảnh minh họa khi thiếu tư liệu" |
| 6 | **Bảng ảnh trước render** | Ảnh ghép 1-3 giây quanh mỗi mốc cắt (sổ tay B.1), kèm câu lời tương ứng |
| 7 | **Render theo cảnh có cache; sửa theo cảnh**; QC vòng sau chỉ xem clip đã sửa ± 1 giây | Giữ nguyên |
| 8 | **`status.yaml` mỗi tập**: bước, điểm, số vòng, phút thật, chi phí, token, trần vòng, cờ `can_sep` | Giữ nguyên, thêm ô của Raumfahrt |
| 9 | **Khuôn brief theo vai** và script gọi Gemini ghi kết quả ra file; Điều phối chỉ đọc tóm tắt | Giữ nguyên |
| 10 | **Tách quyền duyệt**: người chấm ghi kết quả kèm xác thực sha (`qa/gpt_review.jsonl`); Builder không tự ghi ĐẠT, không tự chạy lại người chấm; chỉ Opus được ghi ngoại lệ (`qa/asset_override.md`) | Giữ nguyên |
| 11 | **Khóa code trong tập** | Giữ nguyên |
| 12 | **Opus chốt mắt bản xem trước thumbnail** trước khi bật cờ giao | Giữ nguyên (`goi-dang/preview.png`) |
| 13 | **Giao hàng bằng model rẻ, chỉ sau khi Opus chốt**; giữ bản cuối 12 giờ trước khi xóa media trên máy | Giao vào kho, ghi `docs/kho.md` |
| 14 | **So với kênh mẫu định kỳ** (3 tập đầu, rồi mỗi 5 tập) bằng prompt cố định | So với Sternenakte và Akte Ernstfall |
| 15 | **Chỉ tiêu mỗi tập**: QC video ≤ 2 vòng, vòng 1 ≥ 90; render bản đủ ≤ 1 lần; cảnh trượt bảng ảnh vòng 1 ≤ 5% | Giữ nguyên |
| 16 | **Bản nâng cấp sau mỗi vài tập** dựa trên số đo | Sau tập 1, 3, rồi mỗi 5 tập |

**Không học**, vì khác bản chất niche: ba làn ngôn ngữ, kiểm độc lập ảnh giữa làn, nhân vật sprite, phong cách hoạt hình, duyệt chữ Nhật/Đài Loan.

## 2. Luồng một tập và phân vai
Thứ tự theo lịch sản xuất ở sổ tay D. Cột "Cổng" là phần máy kiểm trước khi người chấm xem.

| # | Bước | Ai làm | Ai chấm (phiên mới) | Đầu ra | Cổng |
|---|---|---|---|---|---|
| 1 | Quét sóng, đề xuất 3-5 đề xếp hạng theo la bàn | Gemini 4 Neon Med (`topic-scout`) | Opus lọc: lời hứa, trùng kho, khả năng có tư liệu → **Sếp chọn đề** | `research/sóng-<ngày>.md`, phiếu đề xuất | Trùng đề với `docs/kho.md`; hết credit vidIQ thì báo Sếp |
| 2a | **Kiểm kê kho tư liệu**: video NASA/NARA/archive.org, băng tiếng gốc, giấy phép từng file, số phút dùng được; máy tải sẵn bản xem nhanh (proxy) | Gemini 4 Neon Low (`footage-scout`), Codex phụ | Opus xem bảng tổng | `research/<mã>/footage.md`, bằng chứng giấy phép | Đủ khoảng 80% video cho nhóm độ dài; không có nguồn chưa rõ bản quyền |
| 2b | Đóng gói giai đoạn 1 (`dong-goi`): góc, tiêu đề, phiếu lời hứa | **Opus 5.5 Med** | Gemini 4 Neon Med (`qc-package` rút gọn) | phiếu lời hứa | `check_title.py` |
| 3a | Nghiên cứu số liệu thô, nguồn chính thức | Gemini 4 Carbon Med (`research`) | — | `research/<mã>/raw.md` | — |
| 3b | Brief (thang câu hỏi, kiểu cấu trúc, nhóm độ dài, điều mới, góc DACH) và `facts.md` từ `raw.md` | **Opus 5.5 Med** | Gemini 4 Neon Med (`fact-check`) chấm cả brief và `facts.md`; Opus xử lý mọi dòng nghi | `brief.md`, `facts.md` có cột trạng thái | Mọi dòng có mã nguồn |
| 3c | Kịch bản tiếng Đức + bản lược tiếng Việt | **Opus 5.5 Med** | Gemini 4 Neon Med (`qc-script-de`, ≤ 3 vòng) | `script.de.md`, `script.vi.md` | Script A.9 ĐẠT trước khi chấm (A.1, A.9, và luật Điều 3 mục 5, 6, 9, 10) |
| 4a | Giọng Konrad theo chương, mốc từng từ, phụ đề | máy | Gemini 4 Carbon Med (`qc-voice`) nghe lần đầu bắt lỗi kỹ thuật và đọc sai; Gemini 4 Neon High phán cuối phần tiếng Đức (tên, số, ngày) | `voice/` | Khớp chữ ≥ 85%; kiểm người nói ở tiếng gốc |
| 4b | **Builder Pha 1**: kế hoạch cảnh theo mốc từ (đoạn tư liệu cho từng câu, tiếng gốc, thẻ, sa bàn, chỗ cần ảnh AI, nhạc theo cú rẽ), `edl.json`, `HANDOFF.md`, rồi đóng phiên | **Opus 5.5 Med** | — | `edl.json`, `HANDOFF.md` | Lint kế hoạch: tỉ lệ video ≥ khoảng 80%, ngân sách thẻ, mỗi đoạn dùng một lần, nhãn đúng loại (dưới) |
| 4c | **Đường ống máy (0 token Claude)**: cắt clip, tạo ảnh minh họa AI khi thiếu tư liệu (9router, trong phần ≤ 20%), ảnh ghép 1-3 giây quanh mốc cắt kèm câu lời tương ứng | máy | GPT 6.1 sol: duyệt ảnh AI (`gpt_review asset`) và bảng ảnh (`sheet`): sai thời đại so với câu lời, bảng đo phim, chữ đài TV, watermark, đủ nhãn | `clips/`, `qa/sheet/`, `qa/sheet_ok.json`, `qa/gpt_review.jsonl` | Ảnh trùng, đoạn đứng hình, nhãn thiếu |
| 4d | **Builder Pha 2**: sửa gộp 1-2 lượt; leo thang Opus nếu sửa code chung hoặc thiết kế lại | Gemini 4 Neon Med (`builder-p2`) | lại 4c | `edl.json` sửa | Lint |
| 4e | Render theo cảnh có cache, master -14 LUFS; xuất thêm **âm thanh tổng đã trộn** (giọng, tiếng gốc, nhạc, SFX) cắt theo 3 đoạn | máy | `render_check` | `render/final.mp4`, `qa/mix_part1-3.mp3` | Âm lượng, đỉnh, chuẩn file |
| 5 | Đóng gói giai đoạn 2: thumbnail thật, `metadata.md` có `[KANAL]`, tag, chương | **Opus 5.5 Med** | Gemini 4 Carbon (`qc-thumbnail`, ≤ 3 vòng), Neon Med (`qc-package`); vidIQ chấm thumbnail khi còn credit, hết thì báo Sếp | `goi-dang/` | Script C.3 ĐẠT |
| 6a | **QC video** (đúng luật): bản 480p cắt 3 đoạn 9-10 phút, nghe `qa/mix_part*.mp3`, gửi kèm toàn bộ kịch bản và phiếu lời hứa; vòng sau chỉ clip cảnh đã sửa | **Gemini 4 Neon High** | — | `qa/qc_vN.md` theo id cảnh | — |
| 6b | **So kênh mẫu** (3 tập đầu, rồi mỗi 5 tập) bằng prompt cố định | Gemini 4 Neon High (`vs-reference`) | — | `qa/vs_reference.md` | — |
| 6c | **Điều phối chốt**: chốt mắt `preview.png`, xử lý ngoại lệ `asset_override.md`, điền bảng kiểm hiến pháp Điều 9, bật cờ giao | **Opus 5.5 Med** | — | `log.md` | Mọi cổng ĐẠT |
| 6d | Giao vào kho: Drive, ghi dòng `docs/kho.md`, dọn máy; giữ bản cuối 12 giờ rồi mới xóa media | GPT 6.2 sol Low (`deliver`) | — | link Drive, trạng thái "trong kho" | Chỉ chạy khi 6c bật cờ |
| 7 | Số liệu ngày 7 và ngày 28 (sau khi Sếp đăng), bài học | Gemini 4 Neon Med (`analyst`) | Sếp | số đo vào `log.md`; bài học vào mục "Bài học từ thí nghiệm" của sổ tay (hiến pháp Điều 6) | — |

**Ba loại nhãn trên hình** (lint 4b và bảng ảnh 4c kiểm), đúng hiến pháp Điều 3 mục 3, 4, 9:
- Ảnh AI trông như ảnh thật: "KI-Illustration", góc trên phải, độ mờ khoảng 70%.
- Ảnh AI kiểu minh họa (sa bàn, sơ đồ) và thumbnail: không nhãn.
- Tư liệu thật nhưng không đúng vật hoặc đúng năm được nhắc: "Symbolbild".

## 3. Luật vận hành
1. **Người chấm là phiên mới**, đọc `docs/review-brief.md` (1 trang) + đúng mục bảng QC của bước.
2. **Máy trước, người sau** ở mọi cổng có script.
3. **Trần vòng**: kịch bản 3, bảng ảnh 2, QC video 2 vòng sửa. Quá trần thì `can_sep: true`, dừng tập, báo Sếp.
4. **Gộp lỗi** theo id cảnh trong một lượt; builder sửa một lần.
5. **Sửa theo cảnh**; QC lại cả tập chỉ khi đổi lời, đổi giọng, sửa code chung, hoặc sửa từ 1/3 số cảnh.
6. **Khóa code trong tập**; luật máy mới là cảnh báo với tập đang dựng.
7. **Sổ lỗi**: lỗi chỉ đóng khi có chốt chặn.
8. **Dự phòng model**:
   - Bước làm (viết, dựng, đóng gói): Gemini hoặc GPT lỗi thì gọi Sonnet đúng vai, ghi lý do.
   - **Bước chấm** (6a, 6b và mọi bước chấm tác phẩm do Claude làm): **không** dùng Claude dự phòng. Neon High lỗi thì thử lại, rồi dùng model khác họ Claude; vẫn không được thì `can_sep: true`, báo Sếp.
   - vidIQ hết credit: báo Sếp.
9. **Gối đầu để đạt khoảng 1 tập/ngày**: tập N ở bước 4-6, tập N+1 ở bước 2-3, tập N+2 ở bước 1. Máy chỉ render một video một lúc. Tải proxy tư liệu chạy nền ngay từ bước 2a.
10. **Đỡ tải cho Opus**: Opus giữ phần khó (brief, kịch bản, Pha 1, đóng gói, chốt). Mọi việc tra cứu, tải, chấm giao model khác. Đo `tokens_claude` mỗi tập; nếu chạm giới hạn thì xem lại phân vai ở bản nâng cấp.
11. **Chỉ tiêu mỗi tập** (ghi vào `status.yaml`): QC video ≤ 2 vòng, vòng 1 ≥ 90; render bản đủ ≤ 1 lần; cảnh trượt bảng ảnh vòng 1 ≤ 5%; ghi `time_min`, `rounds`, `tokens_claude`, chi phí.

## 4. File trình tạo video cần có
- `templates/episode/status.yaml` (dựa mẫu AI Story, thêm ô: tỉ lệ video, số ảnh AI theo loại nhãn, kênh = trống tới khi đăng).
- Khuôn brief cho từng vai ở bảng 2.
- `docs/review-brief.md`, `docs/qc-checklist.md` (mục và điểm theo luật Raumfahrt), `docs/error-log.md`.
- Script: kiểm kịch bản (A.9), kiểm metadata (C.3), lint kế hoạch cảnh (tỉ lệ video, thẻ, nhãn), ảnh ghép quanh mốc cắt, trộn âm và cắt 3 đoạn, `gemini_run`, `gpt_review` (có sha), `deliver` vào kho.
- Prompt cố định cho bước so kênh mẫu (6b).
