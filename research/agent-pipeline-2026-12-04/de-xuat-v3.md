# Đề xuất bộ máy nhiều agent cho niche Raumfahrt (v3)
Ngày 2026-12-04. Học **cách phối hợp** từ niche AI Story (`projects/youtube/6. niche AI Story`, chỉ đọc, không sửa).
- **Luật vẫn theo niche Raumfahrt**: `AGENTS.md`, hiến pháp 4.5, sổ tay 1.9, la bàn 1.6, `card-rules.md`, `title-thumbnail-rules.md` v4.4. Đề xuất này không đổi luật nào.
- Cổng duyệt của Sếp để trống, Sếp quy định sau.
- v3 sửa theo QC vòng 1 (7,0/10) và vòng 2 (8,5/10). QC vòng 3: **9,2/10, được chọn trình Sếp**; đã sửa thêm 3 lỗi nhỏ vòng 3 nêu (không chạy vòng 4 theo giới hạn 3 vòng).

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
| 1 | Quét sóng, đề xuất 3-5 đề xếp hạng theo la bàn | Gemini 4 Neon Med (`topic-scout`) | Opus lọc theo lời hứa, khả năng có tư liệu → **Sếp chọn đề** | `research/sóng-<ngày>.md`, phiếu đề xuất | Máy lọc trùng đề và góc kể với `docs/kho.md` (hiến pháp Điều 3 mục 10); hết credit vidIQ thì báo Sếp |
| 2a | **Kiểm kê kho tư liệu**: video NASA/NARA/archive.org, băng tiếng gốc, giấy phép từng file, số phút dùng được; máy tải sẵn bản xem nhanh (proxy). **Đánh dấu băng ghi âm lúc tổ bay tử nạn** để loại khỏi kế hoạch cảnh | Gemini 4 Neon Low (`footage-scout`), Codex phụ | Opus xem bảng tổng cùng lúc với bước 2b | `research/<mã>/footage.md`, bằng chứng giấy phép | Đủ khoảng 80% video cho nhóm độ dài; không có nguồn chưa rõ bản quyền |
| 2b | Đóng gói giai đoạn 1 (`dong-goi`): góc, tiêu đề, phiếu lời hứa | **Opus 5.5 Med** | Gemini 4 Neon Med (`qc-package` rút gọn) | phiếu lời hứa | `check_title.py` |
| 3a | Nghiên cứu số liệu thô, nguồn chính thức | Gemini 4 Carbon Med (`research`) | — | `research/<mã>/raw.md` | — |
| 3b | Brief (thang câu hỏi, kiểu cấu trúc, nhóm độ dài, điều mới, góc DACH) và `facts.md` từ `raw.md` | **Opus 5.5 Med** | Gemini 4 Neon Med (`fact-check`) chấm cả brief và `facts.md`; Opus xử lý mọi dòng nghi | `brief.md`, `facts.md` có cột trạng thái | Mọi dòng có mã nguồn |
| 3c | Kịch bản tiếng Đức + bản lược tiếng Việt | **Opus 5.5 Med** | Gemini 4 Neon Med (`qc-script-de`, ≤ 3 vòng): chấm thêm phần máy không thẩm được (tôn trọng người chết, phê phán khi dính Quốc xã, điều mới so với video cùng đề, hiến pháp Điều 3 mục 5, 6, 10) | `script.de.md`, `script.vi.md` | Script A.9 ĐẠT trước khi chấm: phần đo được (khuôn câu đối thủ A.1, câu sáo, xưng hô, đơn vị, câu nói rõ giọng tổng hợp ở đầu tập, Điều 3 mục 9) |
| 4a | Giọng Konrad theo chương, mốc từng từ bằng **mlx-whisper tại máy, tắt nối ngữ cảnh** (`tts align` có thể lặp ảo), phụ đề | máy | Gemini 4 Carbon Med (`qc-voice`) nghe toàn bộ, bắt lỗi kỹ thuật và đọc sai; chỉ đoạn bị gắn cờ mới chuyển Gemini 4 Neon High phán. Phán cuối tiếng Đức nằm ở bước 6a | `voice/` | Khớp chữ ≥ 85%; kiểm người nói ở tiếng gốc |
| 4b | **Builder Pha 1**: kế hoạch cảnh theo mốc từ trên **bộ mẫu Remotion dùng chung** (đoạn tư liệu cho từng câu, tiếng gốc, thẻ, sa bàn, chỗ cần ảnh AI, nhạc theo cú rẽ), `edl.json`, `HANDOFF.md`, rồi đóng phiên | **Opus 5.5 Med** | — | `edl.json`, `HANDOFF.md` | Lint kế hoạch: tỉ lệ video ≥ khoảng 80%, ngân sách thẻ, mỗi đoạn dùng một lần, nhãn đúng loại (dưới), không dùng đoạn băng đã đánh dấu tử nạn, cảnh không trùng cảnh đã dùng ở tập khác trong kho |
| 4c | **Đường ống máy (0 token Claude)**: cắt clip, tạo ảnh minh họa AI khi thiếu tư liệu (9router, trong phần ≤ 20%), ảnh ghép 1-3 giây quanh mốc cắt kèm câu lời tương ứng | máy | GPT 6.1 sol: duyệt ảnh AI (`gpt_review asset`) và bảng ảnh (`sheet`): sai thời đại so với câu lời, bảng đo phim, chữ đài TV, watermark, đủ nhãn | `clips/`, `qa/sheet/`, `qa/sheet_ok.json`, `qa/gpt_review.jsonl` | Ảnh trùng, đoạn đứng hình, nhãn thiếu |
| 4d | **Builder Pha 2**: sửa gộp 1-2 lượt; leo thang Opus nếu sửa code chung hoặc thiết kế lại. Ảnh nghi bị người chấm bắt nhầm: **Opus xem và ghi `qa/asset_override.md` ngay tại bước này**, trước khi render | Gemini 4 Neon Med (`builder-p2`); Opus cho ngoại lệ | lại 4c | `edl.json` sửa, `qa/asset_override.md` | Lint; mọi cảnh có trong `qa/sheet_ok.json` hoặc `asset_override.md` mới được render |
| 4e | Render theo cảnh có cache, master -14 LUFS; xuất thêm **âm thanh tổng đã trộn** (giọng, tiếng gốc, nhạc, SFX) cắt theo 3 đoạn | máy | `render_check` | `render/final.mp4`, `qa/mix_part1-3.mp3` | Âm lượng, đỉnh, chuẩn file |
| 5 | Đóng gói giai đoạn 2: **thumbnail thật** từ đúng tư liệu đã dùng; nháp `metadata.md` (tiêu đề, mô tả có `[KANAL]`, tag). Chương và bảng nguồn để mở tới khi qua bước 6a | **Opus 5.5 Med** | Gemini 4 Carbon (`qc-thumbnail`, ≤ 3 vòng); vidIQ chấm thumbnail khi còn credit, hết thì báo Sếp | `goi-dang/thumb/`, `metadata.md` nháp | — |
| 6a | **QC video** (đúng `AGENTS.md`): bản 480p cắt 3 đoạn 9-10 phút, nghe `qa/mix_part*.mp3`, gửi kèm toàn bộ kịch bản, phiếu lời hứa và thumbnail thật. Chạy không tương tác thì **đưa nội dung file thẳng vào lời nhắc**. Chấm cả hiến pháp Điều 3 mục 5, 6, 10 trên bản dựng. Vòng sau chỉ clip cảnh đã sửa | **Gemini 4 Neon High** | — | `qa/qc_vN.md` theo id cảnh | Đạt khi điểm ≥ 85 và 0 lỗi nặng; mục tiêu vòng 1 ≥ 90; tối đa 2 vòng sửa |
| 6b | **So kênh mẫu** (3 tập đầu, rồi mỗi 5 tập) bằng prompt cố định | Gemini 4 Neon High (`vs-reference`) | — | `qa/vs_reference.md` | — |
| 6c | **Điều phối chốt**: khóa `metadata.md` (mốc chương theo bản dựng cuối), bảng nguồn và giấy phép, phụ đề `.srt`; chạy script C.3; chốt mắt `goi-dang/preview.png`; điền bảng kiểm hiến pháp Điều 9; bật cờ giao | **Opus 5.5 Med** | Gemini 4 Neon Med (`qc-package`) chấm gói | `goi-dang/` đủ, `log.md` (bản sao ở `research/<mã>/log.md`) | Script C.3 ĐẠT; mọi cổng ĐẠT |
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
   - **Bước chấm tác phẩm do Claude làm** (3b, 3c, 5, 6c gói): **không** dùng Claude dự phòng. Model chấm lỗi thì thử lại, rồi dùng model khác họ Claude, ghi lý do.
   - **Bước 6a và 6b** (Gemini 4 Neon High là người duyệt tiếng Đức duy nhất, `AGENTS.md`): lỗi thì thử lại; vẫn lỗi thì **không đổi model**, đặt `can_sep: true` và báo Sếp.
   - vidIQ hết credit: báo Sếp.
9. **Gối đầu để đạt khoảng 1 tập/ngày**: tập N ở bước 4-6, tập N+1 ở bước 2-3, tập N+2 ở bước 1. Máy chỉ render một video một lúc. Tải proxy tư liệu chạy nền ngay từ bước 2a.
10. **Đỡ tải cho Opus**: Opus giữ phần khó (đóng gói giai đoạn 1 cùng xem bảng tư liệu, brief và `facts.md`, kịch bản, Pha 1, thumbnail, chốt), 7 lượt mỗi tập (bước 1 lọc đề, 2b, 3b, 3c, 4b, 5, 6c). Mọi việc tra cứu, tải, lọc trùng, chấm giao model khác hoặc máy. Đo `tokens_claude` mỗi tập; nếu chạm giới hạn thì xem lại phân vai ở bản nâng cấp.
11. **Chỉ tiêu mỗi tập** (ghi vào `status.yaml`): QC video ≤ 2 vòng, vòng 1 ≥ 90; render bản đủ ≤ 1 lần; cảnh trượt bảng ảnh vòng 1 ≤ 5%; ghi `time_min`, `rounds`, `tokens_claude`, chi phí.

## 4. File trình tạo video cần có
- `templates/episode/status.yaml` (dựa mẫu AI Story, thêm ô: tỉ lệ video, số ảnh AI theo loại nhãn, kênh = trống tới khi đăng).
- Khuôn brief cho từng vai ở bảng 2.
- `docs/review-brief.md`, `docs/qc-checklist.md` (mục và điểm theo luật Raumfahrt), `docs/error-log.md`.
- **Bộ mẫu Remotion dùng chung** theo phong cách B (`pilot/apollo13-test/`), nhận `edl.json` làm dữ liệu, có sẵn font IBM Plex và Barlow Condensed, ba loại nhãn, phụ đề tiếng gốc, thẻ, màn hình nguồn, và **khung màn hình kết trung lập về kênh** (tên kênh, lời mời đăng ký chỉ gắn lúc đăng, hiến pháp Điều 7a).
- **Chỉ mục dùng chung của kho** để máy lọc trùng: `docs/kho.md` thêm cột góc kể; thêm file chỉ mục đoạn tư liệu đã dùng theo tập (nguồn, mốc vào, mốc ra) cho lint bước 4b.
- Script:
  - Kiểm kịch bản (A.9), kiểm metadata (C.3).
  - Lint kế hoạch cảnh: tỉ lệ video, thẻ, nhãn, băng tử nạn, cảnh trùng trong kho.
  - Ảnh ghép quanh mốc cắt; trộn âm và cắt 3 đoạn.
  - `gemini_run` (nhúng nội dung file vào lời nhắc khi chạy không tương tác), `gpt_review` (có sha), `deliver` vào kho.
- Prompt cố định cho bước so kênh mẫu (6b).
