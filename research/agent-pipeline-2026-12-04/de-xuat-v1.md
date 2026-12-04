# Đề xuất bộ máy nhiều agent cho niche Raumfahrt (v1)
Ngày 2026-12-04. Học **cách phối hợp** từ niche AI Story (`projects/youtube/6. niche AI Story`, chỉ đọc, không sửa). **Luật vẫn theo niche Raumfahrt** (hiến pháp 4.5, sổ tay 1.9, la bàn 1.6, `card-rules.md`, `title-thumbnail-rules.md` v4.4); đề xuất này không đổi luật nào. Cổng duyệt của Sếp để trống, Sếp quy định sau.

## 1. Học được gì từ AI Story
| # | Cách làm ở AI Story | Vì sao hiệu quả | Áp vào Raumfahrt |
|---|---|---|---|
| 1 | Một **kiến trúc sư trưởng** (Opus 5.5 Med) điều phối, viết phần khó, chốt cuối; việc lặp giao model rẻ hơn theo vai | Giữ chất lượng ở chỗ khó, giảm token ở chỗ dễ | Giữ nguyên |
| 2 | **Người làm không tự chấm**; người chấm là phiên mới, chỉ đọc tờ luật 1 trang + đúng một mục bảng QC | Tránh chấm thiên vị; một tập từng tốn 6,5 triệu token vì người chấm đọc lại cả bộ chuẩn | Viết tờ luật 1 trang cho người chấm Raumfahrt |
| 3 | **Máy chạy trước, người chỉ soi cái máy không bắt** (lint, kiểm nguồn, kiểm âm, kiểm file) | Lỗi lặp lại không tốn người | Script kiểm A.9, C.3, tỉ lệ video, card budget, nhãn AI |
| 4 | **Sổ lỗi**: lỗi chỉ đóng khi có luật máy, cổng hoặc mục checklist chặn | Lỗi không quay lại | Mở `docs/error-log.md` |
| 5 | **Builder 2 pha + đường ống máy 0 token ở giữa**: Pha 1 Opus thiết kế cảnh rồi đóng phiên; máy tạo/duyệt ảnh, dựng bảng ảnh; Pha 2 model rẻ sửa gộp, leo thang Opus khi cần | Phiên Opus không phải chờ máy | Giữ nguyên, thay "tạo ảnh" bằng "tải, cắt, soát tư liệu" |
| 6 | **Bảng ảnh trước render** (3 khung/cảnh), duyệt rồi mới render bản đủ | Sai bố cục bắt khi chưa tốn render | Ảnh ghép 1-3 giây quanh mỗi mốc cắt (sổ tay B.1) |
| 7 | **Render theo cảnh có cache; sửa theo cảnh**; QC vòng sau chỉ xem clip đã sửa ± 1 giây | Sửa 1 cảnh không phải render và chấm lại cả tập | Giữ nguyên |
| 8 | **`status.yaml` mỗi tập**: bước, điểm, số vòng, phút thật, chi phí, token; trần vòng; cờ `can_sep` dừng và báo Sếp | Biết bước nào tốn; không sửa vô tận | Giữ nguyên, thêm ô của Raumfahrt (tỉ lệ video, nhãn AI, kênh = trống) |
| 9 | **Khuôn brief theo vai** (`briefs/<role>.md`) và một script gọi Gemini (`gemini_run.py`) ghi kết quả ra file; Điều phối chỉ đọc tóm tắt | Phiên Điều phối gọn ngữ cảnh | Giữ nguyên |
| 10 | **Tách quyền duyệt**: Builder không được tự ghi ĐẠT hay tự chạy lại người chấm; kết quả chấm có xác thực sha | Không "tự cho qua" | Giữ nguyên |
| 11 | **Khóa code trong tập**: sửa code dùng chung chỉ giữa hai tập; luật máy mới là cảnh báo với tập đang dựng | Không vỡ tập đang chạy | Giữ nguyên |
| 12 | **Giao hàng do model rẻ** (GPT 6.2 sol Low) và **chỉ sau khi Opus chốt đủ cổng**; đặt tên file cố định, lên Drive, dọn máy | Không tốn model đắt cho việc máy móc | Giao vào kho, ghi `docs/kho.md` |
| 13 | **Dự phòng**: Gemini/GPT lỗi hoặc hết hạn mức thì gọi Sonnet cho đúng vai, ghi lý do | Không kẹt dây chuyền | Giữ nguyên; riêng vidIQ hết credit thì báo Sếp (luật Raumfahrt) |
| 14 | **Bản nâng cấp sau mỗi vài tập** dựa trên `status.yaml`, sổ lỗi, số đo | Cải tiến có số | Sau tập 1, 3, rồi mỗi 5 tập |

Những gì **không** học, vì khác bản chất niche: ba làn ngôn ngữ, độc lập ảnh giữa làn (pHash), nhân vật sprite, phong cách hoạt hình. Raumfahrt là một làn tiếng Đức, nền là tư liệu thật.

## 2. Phân vai model cho Raumfahrt
| Mã | Việc | Ai làm | Ai chấm / gọi bằng | Đầu ra | Cổng máy trước |
|---|---|---|---|---|---|
| A0 | Quét sóng, đề xuất 3-5 đề xếp hạng theo la bàn (vidIQ khi còn credit; hết thì báo Sếp) | Gemini 4 Neon Med (`topic-scout`) | Opus lọc theo lời hứa, kho tư liệu, trùng kho → **Sếp chọn đề** | `research/sóng-<ngày>.md`, phiếu đề xuất | Trùng đề với `docs/kho.md` |
| A1 | Brief: thang câu hỏi, kiểu cấu trúc, nhóm độ dài, điều mới, góc DACH | **Opus 5.5 Med** | — | `research/<mã>/brief.md` | — |
| A2 | Nghiên cứu số liệu thô, nguồn chính thức (Mission Report, NASA History) | Gemini 4 Carbon Med (`research`) | — | `research/<mã>/raw.md` | — |
| A2b | **Kiểm kê kho tư liệu**: tìm video NASA/NARA/archive.org, băng tiếng gốc, giấy phép từng file, ước số phút dùng được | Gemini 4 Neon Low (`footage-scout`), Codex phụ | Opus xem bảng tổng | `research/<mã>/footage.md`, bằng chứng giấy phép | Đủ khoảng 80% video cho nhóm độ dài; không có nguồn chưa rõ bản quyền |
| A3 | Kiểm chứng `facts.md` | Gemini 4 Neon Med (`fact-check`) | Opus xử lý mọi dòng nghi | `facts.md` có cột trạng thái | Mọi câu có mã nguồn |
| A4 | Đóng gói giai đoạn 1 (`dong-goi`): góc, tiêu đề, phiếu lời hứa | **Opus 5.5 Med** | Gemini Neon (`qc-package` rút gọn) | phiếu lời hứa | `check_title.py` |
| A5 | Kịch bản tiếng Đức + bản lược tiếng Việt | **Opus 5.5 Med** | Gemini 4 Neon Med (`qc-script-de`, ≤ 3 vòng) | `script.de.md`, `script.vi.md` | Script kiểm A.9 ĐẠT trước khi chấm |
| B6 | Giọng Konrad theo chương, mốc từng từ (mlx-whisper), phụ đề | máy | Gemini 4 Carbon Med nghe toàn bộ chương (`qc-voice`): tên riêng, số, ngày Đức | `voice/` | Khớp chữ ≥ 85%; kiểm người nói ở tiếng gốc |
| C7 | **Builder Pha 1**: kế hoạch cảnh theo mốc từ (đoạn tư liệu nào cho câu nào, tiếng gốc, thẻ, sa bàn, nhạc theo cú rẽ), `edl.json`, `HANDOFF.md`, rồi đóng phiên | **Opus 5.5 Med** | — | `edl.json`, `HANDOFF.md` | Lint kế hoạch: tỉ lệ video ≥ khoảng 80%, ngân sách thẻ, mỗi đoạn dùng một lần, nhãn AI |
| C8 | **Đường ống máy (0 token Claude)**: tải, cắt clip, tạo ảnh sa bàn (9router), ảnh ghép 1-3 giây quanh mốc cắt | máy | GPT 6.1 sol duyệt ảnh AI (`gpt_review asset`) và bảng ảnh (`sheet`): sai thời đại, bảng đo phim, chữ đài TV, logo, watermark, nhãn "KI-Illustration" | `clips/`, `qa/sheet/`, `qa/sheet_ok.json` | Ảnh trùng, chữ đài truyền hình, đoạn đứng hình |
| C9 | **Builder Pha 2**: sửa gộp 1-2 lượt (đổi đoạn tư liệu, tọa độ thẻ, prompt sa bàn); leo thang Opus nếu sửa code chung hoặc thiết kế lại | Gemini 4 Neon Med (`builder-p2`) | lại C8 | `edl.json` sửa | Lint |
| C10 | Render theo cảnh có cache, master -14 LUFS | máy | `render_check` | `render/final.mp4` | Âm lượng, đỉnh, chuẩn file |
| D11 | QC video vòng 1: nghe `voice.mp3` theo chương + xem khung cắt (Gemini không nghe tiếng trong MP4) | Gemini 4 Neon Med (người duyệt tiếng Đức duy nhất) | — | `qa/qc_v1.md` theo id cảnh | — |
| D12 | QC vòng 2+: chỉ clip cảnh đã sửa | Gemini 4 Neon Med (`qc-clip`) | — | `qa/qc_vN.md` | — |
| E13 | Đóng gói giai đoạn 2: thumbnail thật, `metadata.md` có `[KANAL]`, tag, chương | **Opus 5.5 Med** | Gemini 4 Carbon (`qc-thumbnail`, ≤ 3 vòng), Neon (`qc-package`) | `goi-dang/` | Script C.3 ĐẠT |
| F14 | Điều phối chốt: bảng kiểm hiến pháp Điều 9, cờ giao hàng | **Opus 5.5 Med** | — | `log.md` | Mọi cổng ĐẠT |
| F15 | Giao vào kho: Drive, ghi `docs/kho.md`, dọn máy | GPT 6.2 sol Low (`deliver`) | — | dòng trong `docs/kho.md`, link Drive | Chỉ chạy khi F14 bật cờ |
| G16 | Số liệu và bài học (sau khi Sếp đăng) | Gemini (analyst) | Sếp | `docs/learnings.md` | — |

## 3. Luật vận hành (không đổi luật nội dung)
1. **Người chấm là phiên mới**, đọc `docs/review-brief.md` (1 trang, sẽ viết) + đúng mục bảng QC của bước.
2. **Máy trước, người sau** ở mọi cổng có script.
3. **Trần vòng**: kịch bản 3, bảng ảnh 2, QC video 2 vòng sửa. Quá trần thì `can_sep: true`, dừng tập, báo Sếp.
4. **Gộp lỗi**: người chấm ghi đủ lỗi trong một lượt theo id cảnh; builder sửa một lần.
5. **Sửa theo cảnh**; QC lại cả tập chỉ khi đổi lời, đổi giọng, sửa code chung, hoặc sửa từ 1/3 số cảnh.
6. **Khóa code trong tập**; luật máy mới là cảnh báo với tập đang dựng.
7. **Sổ lỗi** `docs/error-log.md`: lỗi chỉ đóng khi có chốt chặn.
8. **Dự phòng model**: Gemini/GPT lỗi thì gọi Sonnet đúng vai, ghi lý do. vidIQ hết credit thì báo Sếp.
9. **Song song**: nhắm 1 tập/ngày bằng cách gối đầu: tập N dựng (C) trong khi tập N+1 viết (A) và tập N+2 quét đề (A0). Máy chỉ render một video một lúc.
10. **Đo**: mỗi tập ghi `status.yaml`; bản nâng cấp sau tập 1, 3, rồi mỗi 5 tập.

## 4. File cần có (trình tạo video của Sếp dựng)
- `templates/episode/status.yaml`, `briefs/<role>.md` cho từng vai ở bảng 2.
- `docs/review-brief.md` (tờ luật 1 trang), `docs/qc-checklist.md` (bảng QC có mục và điểm), `docs/error-log.md`.
- Script: kiểm kịch bản (A.9), kiểm metadata (C.3), lint kế hoạch cảnh (tỉ lệ video, thẻ, nhãn AI), ảnh ghép quanh mốc cắt, `gemini_run`, `gpt_review`, `deliver` vào kho.
