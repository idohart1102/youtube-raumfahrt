# Bộ máy sản xuất Raumzeugen (bộ máy bản 4 + tầng thực thi; đợt 1 của bản 5 ở mục 9)
Sếp duyệt bản 4 ngày 2026-12-04. Tầng thực thi (script, bộ mẫu dựng, skill) dựng ngày 2026-12-05 theo Sếp giao ("bộ thực thi cần đầy đủ để vận hành theo mục tiêu"), đã chạy thử trọn đường ống trên một tập giả.
- **Luật nội dung** theo `AGENTS.md`, hiến pháp, luật chuyên đề, sổ tay. File này chỉ quy định vận hành; nếu lệch nhau thì luật nội dung thắng.
- Học **cách phối hợp** từ niche AI Story (chỉ đọc, không sửa repo đó).
- Lịch sử: v1 (7,0/10), v2 (8,5), v3 (9,2) qua 3 vòng QC của Gemini 4 Neon High. v4 gộp các điều chỉnh Sếp duyệt. Bản nháp v1-v3 đã gỡ khỏi repo, xem trong lịch sử Git.

## 0. Ai quyết ở đâu trong luồng (Sếp giao 2026-12-05)
**MrBeast** (bot quản lý studio trong Orca) điều phối Raumfahrt thay Sếp. Mọi việc đi qua MrBeast; Sếp không mở phiên trực tiếp. Agent dừng ở cổng nào thì báo MrBeast. Chỉ **chủ đề** và **tiêu đề** chờ Sếp duyệt, qua MrBeast; **thumbnail Sếp chọn** 1 trong 2 phương án (luật tiêu đề/thumbnail v5.0 mục 3.5, Sếp chốt 2026-12-06). Chi tiêu (TTS, ảnh AI, vidIQ) không giới hạn.

| Điểm | Ai quyết | Có chặn tiến độ? |
|---|---|---|
| Chọn đề | Agent gửi 3-5 đề đã xếp hạng cho MrBeast; **Sếp duyệt chủ đề** qua MrBeast. MrBeast chốt kênh đích (bộ áo, `docs/bo-ao.md`) | Có |
| Chốt tiêu đề | Agent làm theo skill `dat-tieu-de` (mẫu vidIQ ≥ 100.000 view, 6-8 nháp, `vidiq_score_title`) rồi gửi MrBeast bảng video mẫu và top 3 tiếng Đức kèm nghĩa tiếng Việt, điểm vidIQ, lý do, ghi chú độ chính xác và phương án khuyên; **Sếp duyệt tiêu đề** qua MrBeast | Có (chỉ bước chốt tiêu đề) |
| Đề thiếu tư liệu | Opus tự hạ nhóm độ dài. Nhóm 15-20 phút vẫn không đủ khoảng 75% tư liệu thật thì trả đề về MrBeast | Có (chỉ đề đó) |
| Thumbnail | Agent làm đúng 2 phương án theo skill `tao-thumbnail` (cả 2 qua đối chiếu nguyên tắc kênh và đủ cổng), `status.py thumb-offer`; MrBeast đăng lên item của tập: Needs you, "Sếp chọn thumbnail nào?", khuyên phương án 1, kèm 2 ảnh, chữ dịch tiếng Việt, điểm vidIQ, lý do; **Sếp chọn** (`status.py thumb-choice`) | Không chặn tập; chặn phần thumbnail vào kho (`deliver.py` chưa giao thumbnail, `published` bị chặn) |
| Phiếu lời hứa, bản lược tiếng Việt | Gửi kèm báo cáo cho MrBeast, không chặn | Không |
| Tập vào kho | MrBeast nhận báo cáo: link Drive, thời lượng, điểm bản cuối, bản lược tiếng Việt | Không |
| Cờ dừng `can_sep` | MrBeast quyết khi một cổng quá trần vòng hoặc cổng Neon High lỗi | Có (chỉ tập đó) |
| Hết credit (vidIQ, TTS, ảnh AI) | Báo MrBeast nạp thêm | Có (chỉ bước cần credit) |
| Sửa luật, hiến pháp, `decisions.md`; commit, push | MrBeast | — |
| Thứ chỉ Sếp làm được (Audio Library, rclone, tài khoản) | Báo MrBeast, MrBeast nhờ Sếp | Có (chỉ bước đó) |
| Đăng | Sếp (chưa giao): lấy video từ kho, đăng trên kênh khớp bộ áo. Đưa số liệu Analytics: CTR và lượt hiển thị sau 48 giờ (để sửa tiêu đề hoặc thumbnail), rồi ngày 7 và 28 | — |

## 1. Học được gì từ AI Story
| # | Cách làm | Áp vào Raumfahrt |
|---|---|---|
| 1 | Một **kiến trúc sư trưởng** (Opus 5.5 Med) giữ các khâu cốt lõi; việc lặp giao model rẻ hơn theo vai | Opus giữ 7 khâu (mục 2) |
| 2 | **Người làm không tự chấm**; người chấm là phiên mới, chỉ đọc tờ luật 1 trang cộng đúng mục mình chấm | `docs/review-brief.md` |
| 3 | **Máy chạy trước, người chỉ soi cái máy không bắt** | Script kiểm ở mọi cổng |
| 4 | **Sổ lỗi**: lỗi chỉ đóng khi có luật máy, cổng hoặc mục checklist chặn | `docs/error-log.md`, nạp sẵn lỗi đã gặp (mục 5) |
| 5 | **Người dựng chia 2 pha, giữa là đường ống máy không tốn token Claude** | Pha 1 Opus, máy cắt và tạo ảnh, Pha 2 Neon |
| 6 | **Bảng ảnh trước render; render theo cảnh có cache; sửa lỗi chỉ sửa đúng cảnh hỏng** | Bốn lớp chặn (mục 3) |
| 7 | **`status.yaml` mỗi tập**: số vòng, phút thật, chi phí, token, trần vòng, cờ dừng `can_sep` | Giữ nguyên |
| 8 | **Khuôn hướng dẫn cho từng vai**, script gọi model ghi kết quả ra file; Điều phối chỉ đọc tóm tắt | Giữ nguyên |
| 9 | **Chống tự cho qua**: kết quả chấm có mã kiểm sha; người dựng không tự ghi ĐẠT; chỉ Opus ghi ngoại lệ | Giữ nguyên |
| 10 | **Khóa code trong tập**; luật máy mới chỉ là cảnh báo với tập đang dựng | Giữ nguyên |
| 11 | **Giao hàng do model rẻ làm**, chỉ chạy khi Opus đã chốt; giữ bản cuối 12 giờ rồi mới xóa media trên máy | Đưa vào kho, ghi `docs/kho.md` |
| 12 | **So kênh mẫu định kỳ** và **bản nâng cấp sau mỗi vài tập** | 3 tập đầu, rồi mỗi 5 tập |

**Không học**, vì khác bản chất niche: ba làn ngôn ngữ, kiểm độc lập ảnh giữa làn, nhân vật sprite, phong cách hoạt hình.

## 2. Phân vai model
| Việc | Model | Lý do |
|---|---|---|
| Kéo số vidIQ (bước 1, số liệu sau đăng) | **Sonnet 5.5** | vidIQ chỉ nối vào Claude, Gemini qua `agy` không gọi được; việc máy móc, không cần Opus |
| Quét sóng, viết phiếu đề xuất | Gemini 4 Neon Med | Tra web nhanh, rẻ |
| **Lọc và xếp hạng đề** | **Opus 5.5 Med** | Quyết định chiến lược |
| Kiểm kê tư liệu và giấy phép | Gemini 4 Neon Low; Codex tải, cắt | Tìm kiếm lặp lại, khối lượng lớn |
| Nghiên cứu số liệu thô | Gemini 4 Carbon Med | Vai AI Story đã kiểm chứng |
| Kiểm chứng `facts.md` | Gemini 4 Neon Med; **Opus xử lý mọi dòng nghi** | Hai lớp kiểm cho dữ kiện |
| **Đóng gói giai đoạn 1, brief, kịch bản tiếng Đức** | **Opus 5.5 Med** | Cốt lõi chất lượng |
| QC kịch bản | **Gemini 4 Neon High** | Cổng tiếng Đức quan trọng nhất; sửa chữ lúc này rẻ hơn sửa sau khi có giọng |
| Nghe giọng (kèm danh sách nghi của máy) | **Gemini 4 Neon High** | Người duyệt tiếng Đức duy nhất; sửa giọng trước khi dựng là rẻ nhất |
| **Kế hoạch cảnh (Pha 1)** | **Opus 5.5 Med** | Quyết định hình nào đi với câu nào |
| Sửa gộp sau bảng ảnh (Pha 2) | Gemini 4 Neon Med; leo thang Opus khi sửa code chung hoặc thiết kế lại | Sửa nhỏ, lặp lại |
| **Soi toàn bộ hình** (sai thời đại so với câu lời, nhãn, ảnh AI có trông như thật không, bảng đo phim, chữ đài TV, watermark, logo của bên khác, chữ nguồn/credit, minh họa) | **GPT 6.2 sol** | Sếp chốt |
| Kiểm từng chương bản nháp | **Gemini 4 Neon High** | Bắt lỗi chuyển động, khớp lời, âm thanh trước bản cuối |
| **Thumbnail, metadata** | **Opus 5.5 Med** | Đóng gói quyết định lượt bấm |
| Chấm thumbnail | Gemini 4 Carbon Med (tối đa 3 vòng) | Vai AI Story đã kiểm chứng |
| Chấm gói đăng | Gemini 4 Neon Med | Kiểm theo danh mục |
| Duyệt bản cuối (theo `AGENTS.md`) | **Gemini 4 Neon High** | Luật bắt buộc |
| **Chốt mắt, bảng kiểm Điều 9, bật cờ giao** | **Opus 5.5 Med** | Chốt cuối |
| Đưa vào kho, dọn máy | GPT 6.2 sol Low | Việc máy móc |
| Phân tích số liệu và bài học | Gemini 4 Neon Med (số vidIQ do Sonnet kéo) | |

**Opus giữ 7 khâu cốt lõi**: lọc đề, đóng gói giai đoạn 1, brief, kịch bản, kế hoạch cảnh, thumbnail và metadata, chốt cuối.

**Neon High giữ 4 cổng tiếng Đức**: kịch bản, giọng, từng chương, bản cuối. Nếu sau vài tập thấy nghẽn thì có thể hạ cổng kịch bản về Med; việc này ghi ở bản nâng cấp.

## 3. Luồng một tập
Thứ tự theo lịch sản xuất ở sổ tay D. Mọi người chấm là phiên mới.

| # | Bước | Ai làm | Ai chấm | Đầu ra | Máy kiểm trước |
|---|---|---|---|---|---|
| 1 | Quét sóng (1 ngày → 3 ngày → 1 tuần → 2 tuần → 1 tháng), **mỗi đề có số vidIQ**: video vượt trội cùng đề (tiếng Đức), lượng tìm từ khóa, độ bão hòa góc kể. Opus lọc và xếp hạng 3-5 đề → MrBeast trình, **Sếp duyệt chủ đề**; MrBeast chốt kênh đích | Neon Med quét; Sonnet kéo vidIQ; Opus lọc | Sếp (qua MrBeast) | `research/sóng-<ngày>.md`, phiếu đề xuất | Lọc trùng đề và góc kể với `docs/kho.md`. **Hết credit vidIQ thì báo MrBeast** (2026-12-05) |
| 2a | Kiểm kê tư liệu: video NASA/NARA/archive.org, băng tiếng gốc, giấy phép từng file, số phút dùng được; tải sẵn bản xem nhanh; đánh dấu băng ghi âm lúc tổ bay tử nạn | Neon Low, Codex | Opus xem cùng bước 2b | `footage.yaml`, `oton.yaml`, bằng chứng giấy phép | Đủ khoảng 80% video cho nhóm độ dài; không nguồn chưa rõ bản quyền |
| 2b | Đóng gói giai đoạn 1 (`dong-goi`): góc, tiêu đề (`dat-tieu-de`), ý thumbnail (`tao-thumbnail`), phiếu lời hứa | Opus; Sonnet chạy vidIQ | Neon Med | phiếu lời hứa | `check_title.py`, `vidiq_score_title` |
| 3a | Nghiên cứu số liệu thô, nguồn chính thức | Carbon Med | — | `raw.md` | — |
| 3b | Brief (thang câu hỏi, kiểu cấu trúc, nhóm độ dài, điều mới, góc DACH) và `facts.md` | Opus | Neon Med chấm cả hai; Opus xử lý dòng nghi | `brief.md`, `facts.md` | Mọi dòng có mã nguồn |
| 3c | Kịch bản tiếng Đức + bản lược tiếng Việt | Opus | **Neon High** (tối đa 3 vòng): chấm thêm phần máy không thẩm được (tôn trọng người chết, phê phán khi dính Quốc xã, điều mới so với video cùng đề) | `script.de.md`, `script.vi.md` | Script A.9: khuôn câu đối thủ, câu sáo, xưng hô, đơn vị (từ E002 không có câu nói rõ giọng tổng hợp) |
| 4a | **Giọng**: TTS Konrad theo đoạn văn (mỗi đoạn văn một lượt) → mlx-whisper tại máy (tắt nối ngữ cảnh) lấy mốc từng từ → **máy so bản chép với kịch bản**, lập danh sách nghi (tên riêng, số, năm, câu mất) kèm mốc giờ → **Neon High nghe toàn bộ một lượt, soi kỹ danh sách nghi** → đoạn lỗi thì chỉ tạo lại đoạn đó | máy, Neon High | — | `voice/`, `qa/voice_check.md` | Khớp chữ toàn tập ≥ 95%; đoạn dưới 85% thì máy tự tạo lại 1 lần; kiểm người nói ở tiếng gốc |
| 4b | **Kế hoạch cảnh (Pha 1)** trên bộ mẫu Remotion dùng chung: đoạn tư liệu cho từng câu, tiếng gốc, thẻ, sa bàn, chỗ cần ảnh AI, nhạc theo cú rẽ; `edl.json`, `HANDOFF.md`; xong thì đóng phiên | Opus | — | `edl.json`, `HANDOFF.md` | **Lớp chặn 1** (mục 4) |
| 4c | Đường ống máy (0 token Claude): cắt clip, tạo ảnh AI khi thiếu tư liệu (9router), ảnh ghép 1-3 giây quanh mốc cắt **kèm câu lời và năm của sự kiện** | máy | **GPT 6.2 sol** soi toàn bộ (lớp chặn 2) | `clips/`, `qa/sheet/`, `qa/sheet_ok.json`, `qa/gpt_review.jsonl` (có sha) | Ảnh trùng, khung đen, đứng hình, nhãn theo khai báo |
| 4d | Pha 2: sửa gộp 1-2 lượt. Ảnh nghi bị chấm nhầm thì Opus xem và ghi `qa/asset_override.md` ngay tại bước này | Neon Med; Opus cho ngoại lệ | lại 4c | `edl.json` sửa | Mọi cảnh có trong `sheet_ok.json` hoặc `asset_override.md` mới được render |
| 4e | **Render nháp theo chương**: hình render theo cảnh có cache; âm thanh trộn liền cả tập; chương nào xong thì kiểm chương đó (lớp chặn 3) | máy | **Neon High** từng chương | `qa/chapters/chNN.mp4`, `qa/qc_chNN.md` | Âm lượng, khoảng nhạc so với giọng |
| 5 | Thumbnail thật từ đúng tư liệu đã dùng, theo skill `tao-thumbnail` (mẫu thắng, đúng 2 phương án, đối chiếu nguyên tắc kênh, trình Sếp chọn); nháp `metadata.md` (tiêu đề, mô tả có `[KANAL]`, tag) | Opus | Carbon Med chấm thumbnail (tối đa 3 vòng); vidIQ chấm thumbnail bắt buộc (≥ 80; Sonnet chạy, ghi bằng `status.py vidiq`), hết credit thì báo MrBeast và vào kho với cờ "chưa chấm vidIQ" (`status.py vidiq --pending`), chấm bù trước khi đăng (luật v4.9 mục 5.6) | `goi-dang/thumb/` (2 phương án), `qa/thumb_choice.json`, `metadata.md` nháp | `status.py thumb-offer`: đúng 2 file, cả 2 đủ cổng |
| 6a | **Ghép bản cuối** từ các chương đã ĐẠT (không render lại), master -14 LUFS; **Neon High duyệt bản cuối** theo `AGENTS.md`: 480p cắt 3 đoạn 9-10 phút, nghe bản âm thanh đã trộn, kèm toàn bộ kịch bản, phiếu lời hứa và metadata (thumbnail đã chấm riêng ở bước 5); chạy không tương tác thì đưa nội dung file thẳng vào lời nhắc (lớp chặn 4) | máy, Neon High | — | `render/final.mp4`, `qa/qc_final.md` | `render_check`: âm lượng, đỉnh, chuẩn file. Đạt khi ≥ 85 điểm và 0 lỗi nặng; mục tiêu ≥ 90 |
| 6b | So kênh mẫu (3 tập đầu, rồi mỗi 5 tập) bằng prompt cố định | Neon High | — | `qa/vs_reference.md` | — |
| 6c | **Opus chốt**: đọc báo cáo QC của Neon; **chốt mắt** 6-8 ảnh ghép ở điểm then chốt (cảnh mở, cú lật lớn, đoạn mất mát, cảnh kết) và `goi-dang/preview.png`; khóa `metadata.md` (mốc chương theo bản cuối), bảng nguồn, `.srt`; điền bảng kiểm hiến pháp Điều 9; bật cờ giao | Opus | Neon Med chấm gói đăng | `goi-dang/` đủ, `log.md` | Script C.3 ĐẠT; mọi cổng ĐẠT |
| 6d | Đưa vào kho: Drive, ghi dòng `docs/kho.md`, dọn máy; giữ bản cuối 12 giờ rồi mới xóa media. Thumbnail chỉ giao bản Sếp chọn; Sếp chưa chọn thì sổ kho ghi "THUMBNAIL CHỜ SẾP CHỌN", giao sau bằng `deliver.py thumb` | GPT 6.2 sol Low | — | link Drive, trạng thái "trong kho" | Chỉ chạy khi 6c bật cờ; phần thumbnail chỉ khi có `thumb_choice` |
| 7 | Số liệu ngày 7 và 28 (sau khi Sếp đăng; Sếp đưa số Analytics) và bài học | Neon Med; Sonnet kéo vidIQ | Sếp | số đo vào `log.md`; bài học vào mục "Bài học từ thí nghiệm" của sổ tay (hiến pháp Điều 6) | — |

**Nhãn trên hình** (hiến pháp Điều 3 mục 3, 4, 9):
- Ảnh AI (mọi loại) và thumbnail: không nhãn báo AI từ E002 (Sếp chốt 2026-12-05, từ E002; E001 giữ nguyên); E001 giữ "KI-Illustration".
- Tư liệu thật nhưng không đúng vật hoặc đúng năm được nhắc: từ E002 **không nhãn** trên hình; khai `stand_in` trong `edl.json` (plan_lint đòi), lời không khẳng định hình là chính sự kiện (E001 còn "Symbolbild").

## 4. Bốn lớp chặn trước bản cuối
Mục tiêu: lỗi bị bắt càng sớm càng rẻ, **không bao giờ render xong cả tập mới phát hiện sai rồi render lại toàn bộ**.

| Lớp | Lúc nào | Bắt cái gì | Ai |
|---|---|---|---|
| 1. Kiểm kế hoạch cảnh | Trước khi có hình | Tỉ lệ tư liệu thật từ khoảng 75% (cả tập, 6 phút đầu), 70% mỗi đoạn 6 phút sau, sa bàn trước 2:00, không chữ nguồn trên hình (từ E003), ngân sách thẻ, nhãn, đoạn tư liệu dùng hai lần, cảnh trùng tập khác trong kho, băng tử nạn, thẻ hiện lệch so với từ được nhắc | Máy |
| 2. Ảnh ghép từng cảnh | Sau khi cắt clip, trước khi render | Sai thời đại, nhãn, ảnh AI lỗi, bảng đo phim, chữ đài TV, watermark, logo của bên khác, chữ nguồn/credit, khung đen; minh họa đúng vật, địa lý, số liệu, không giống ảnh thật | Máy lọc, **GPT 6.2 sol** phán |
| 3. Nháp theo chương | Mỗi chương xong thì kiểm ngay | Chuyển động, điểm cắt, khớp hình với lời, nhạc lấn giọng, tiếng gốc, SFX | **Neon High**, mỗi lần một chương khoảng 2-3 phút |
| 4. Bản cuối | Sau khi mọi chương ĐẠT | Ghép từ cache, không render lại; máy kiểm âm lượng và chuẩn file; Neon High duyệt lần cuối theo `AGENTS.md` | Máy, **Neon High** |

**Kỹ thuật bắt buộc**: hình render theo cảnh, **âm thanh trộn thành một bản liền cho cả tập** rồi ghép vào. Render rời từng cảnh cả hình lẫn tiếng sẽ làm nhạc và tiếng nền bị giật ở mối nối. Sửa một cảnh chỉ render lại hình của cảnh đó.

**Khi nào phải kiểm lại cả tập**: đổi lời, đổi giọng, sửa code dùng chung, hoặc sửa từ 1/3 số cảnh trở lên.

## 5. Chống lỗi vặt để video ra chuẩn
1. **Sổ lỗi có sẵn từ ngày đầu** (`docs/error-log.md`), nạp các lỗi đã gặp ở bản thử Laika và Apollo 13. Mỗi lỗi phải có một luật máy hoặc một mục checklist chặn:
   - Whisper gán nhầm người nói ở tiếng gốc.
   - Khung nhiễu băng VHS, bảng đo phim, chữ đài truyền hình.
   - SFX to như trailer; nhạc lấn giọng.
   - Ảnh ghép thưa (40 giây) không bắt được lỗi ở điểm cắt.
   - Thẻ chữ trên hình đè lời đọc.
2. **Máy bắt lỗi vặt trước khi người xem**:
   - Tên và số đọc sai (so Whisper với kịch bản); định dạng số và ngày kiểu Đức.
   - Thẻ hiện lệch so với từ được nhắc.
   - Khung đen, đứng hình quá lâu; đoạn tư liệu dùng hai lần.
   - Âm lượng, đỉnh; vùng màn hình kết phải trống.
3. **Tờ "20 lỗi vặt hay gặp"** trong `docs/review-brief.md` cho người chấm, cập nhật từ sổ lỗi sau mỗi tập.
4. **Khóa code trong tập**: Chỉ sửa `core/` trong **cửa sổ sửa code**: ngay sau khi tập N được Opus chốt (`status.py signoff`) và trước khi tập kế tiếp vào Pha 1 (bước 4b). Tập đang ở bước 1-4a không bị ảnh hưởng. Mọi cache băm theo code, nên tập dựng sau đó tự render lại đúng phần bị ảnh hưởng. Lỗi phát hiện giữa chừng thì ghi vào `docs/error-log.md` và chờ cửa sổ kế tiếp.
5. **3 tập đầu kiểm chặt hơn**: Opus chốt mắt đủ bảng ảnh của mọi chương; so kênh mẫu ở cả 3 tập. Ổn định rồi mới nới.

## 6. Luật vận hành
1. **Người chấm là phiên mới**, chỉ đọc `docs/review-brief.md` cộng đúng mục bảng QC của bước.
2. **Trần**: máy đếm theo số **lượt chấm** (`core/config.yaml` caps): kịch bản 3, giọng 2, ảnh ghép 2, chương 3, bản cuối 3, thumbnail 3. Quá trần thì máy tự đặt `can_sep: true`. Mọi script dừng tới khi MrBeast quyết (`status.py resume`).
3. **Gộp lỗi** theo id cảnh trong một lượt; người dựng sửa một lần.
4. **Dự phòng model**:
   - Bước **làm** (viết, dựng, đóng gói): model lỗi thì gọi Sonnet đúng vai, ghi lý do.
   - Bước **chấm** tác phẩm do Claude làm: không dùng Claude dự phòng. Thử lại; vẫn lỗi thì dùng model khác họ Claude cùng loại việc: phần hình dùng GPT 6.2 sol; vai Neon Med (facts, promise, package) chạy lại với `gemini_run.py --fallback` (Gemini 4 Carbon). Ghi lý do vào `log.md`.
   - **Bốn cổng Neon High** (kịch bản, giọng, chương, bản cuối): lỗi thì thử lại; vẫn lỗi thì không đổi model, đặt `can_sep: true`, báo MrBeast.
   - Hết credit vidIQ ở bất kỳ bước nào: báo MrBeast nạp thêm.
5. **Gối đầu để đạt khoảng 1 tập/ngày**: tập N ở bước 4-6, tập N+1 ở bước 2-3, tập N+2 ở bước 1. Máy chỉ render một video một lúc; tải tư liệu chạy nền từ bước 2a.
6. **Chi phí Opus**: 7 khâu mỗi tập. Riêng chốt mắt ở 6c tốn khoảng 10-15 nghìn token. Đo `tokens_claude` từng tập; nếu chạm giới hạn thì xem lại phân vai ở bản nâng cấp.
7. **Chỉ tiêu mỗi tập** (ghi vào `status.yaml`):
   - Kịch bản ≤ 3 vòng.
   - Cảnh trượt bảng ảnh vòng 1 ≤ 5%.
   - Mỗi chương ≤ 2 vòng sửa.
   - Bản cuối vòng 1 ≥ 90.
   - Không render lại cả tập lần nào.
   - Ghi `time_min`, `rounds`, `tokens_claude`, chi phí (TTS, 9router, vidIQ, GPT).
8. **Bản nâng cấp** sau tập 1, 3, rồi mỗi 5 tập, dựa trên `status.yaml`, sổ lỗi và số liệu.
9. **Dọn ngay đồ bị loại** (AGENTS.md luật cứng 13, Sếp duyệt 2026-12-05): chạy `prune.py <mã>` (chạy thử) rồi `prune.py <mã> --apply` ngay sau các cổng có loại file, khi bản thay đã ĐẠT hoặc Opus đã chốt bản thay:
   - Bước 2a (chọn tư liệu): Opus đánh `rejected: <lý do>` cho nguồn bị loại trong `footage.yaml` (giữ dòng, link gốc), rồi dọn.
   - Bước 4a (cổng giọng ĐẠT): đoạn giọng thừa không còn trong kịch bản.
   - Bước 4c (ảnh ghép, ảnh AI): ảnh AI có `rejected:` trong `images.yaml`; clip của cảnh đã bỏ.
   - Bước 4e (chấm chương): đoạn render cũ của cảnh đã có bản render mới; bản sao gửi người chấm trong `qa/runs/`.
   - Lệnh chỉ xóa trong thư mục tập, ghi từng file vào `log.md` trước khi xóa. Gắn tự động vào cuối các script ở cửa sổ sửa code kế tiếp (khóa code trong tập, mục 5.4); tới lúc đó người chạy bước gọi tay.
10. **Bài học E001 cho bước tư liệu và kế hoạch cảnh** (sổ lỗi 41, 43; sổ tay A.8, B.1, D):
   - Bước 2a: kiểm ngay có hình chuyển động của **nhân vật chính** với giấy phép rõ. Độ dài đoạn kể về một người hoặc vật phải vừa với lượng hình hợp lệ của họ; thiếu hình thì rút đoạn kể ở bước 3, không lấp bằng ảnh lặp.
   - Bước 3 và 4b: **6 phút đầu** có tiếng gốc hoặc lời nhân chứng sớm (ít nhất 1-2 đoạn); ảnh tĩnh và sa bàn mỗi thứ dùng 1 lần cả tập, không dồn ở đoạn mở. Kiểm tỉ lệ video theo từng đoạn 6 phút, không chỉ cả tập.

## 7. Tầng thực thi
Mọi lệnh chạy từ gốc repo: `.venv/bin/python core/scripts/<script>.py`. Cài lần đầu: `uv venv .venv && uv pip install -p .venv/bin/python -r core/requirements.txt`, rồi `npm install` trong `core/remotion`. Skill điều phối là `san-xuat-tap`; mỗi bước có một skill con.

| Bước | Script | Việc | Model |
|---|---|---|---|
| 1 | `gemini_run.py --role topic-scout` | Quét sóng | Neon Med; Sonnet kéo vidIQ; Opus lọc |
| 1→2 | `new_episode.py` | Mở tập, cấp mã E###, chọn bộ áo, ghi `docs/kho.md` | máy |
| 2a | `footage.py add/probe/preview`, `gemini_run.py --role footage-scout` | Tư liệu, giấy phép | Neon Low, máy |
| 2b | skill `dong-goi`, `gemini_run.py --role qc-promise` | Phiếu lời hứa | Opus, Neon Med |
| 3 | `gemini_run.py --role research / fact-check / qc-script`, `script_check.py` | Số liệu, dữ kiện, kịch bản | Carbon Med, Neon Med, Opus, Neon High |
| 4a | `voice.py`, `gemini_run.py --role qc-voice` | Giọng, so Whisper, nghe | máy, Neon High |
| 4b | `timeline.py`, `plan_lint.py` | Dòng thời gian, phụ đề `.srt`, mốc chương; **lớp chặn 1** | Opus viết `edl.json`; máy |
| 4c | `gen_images.py`, `prep_assets.py`, `contact_sheet.py`, `gpt_review.py asset/sheet` | Ảnh AI, cắt clip, ảnh ghép; **lớp chặn 2** | máy, GPT 6.2 sol |
| 4d | `gemini_run.py --role builder-p2` | Sửa gộp Pha 2 | Neon Med |
| 4e | `mix_audio.py`, `render.py --chapter`, `gemini_run.py --role qc-chapter` | Trộn âm liền, render theo cảnh có cache, nháp chương; **lớp chặn 3** | máy, Neon High |
| 5 | skill `dong-goi` + `tao-thumbnail`, `gpt_review.py thumb`, `gemini_run.py --role qc-thumbnail / qc-package`, `meta_check.py`, `status.py thumb-offer / thumb-choice` | Thumbnail (2 phương án, Sếp chọn), metadata | Opus, GPT 6.2 sol, Carbon Med, Neon Med, Sếp |
| 6a-6b | `render.py --final`, `gemini_run.py --role qc-final / vs-reference` | Ghép từ cache, 3 đoạn 480p; **lớp chặn 4** | máy, Neon High |
| 6c | `preview.py`, `status.py dieu9 / signoff` | Chốt mắt, bảng kiểm Điều 9, khóa mã băm | Opus |
| 6d | `deliver.py`, `deliver.py thumb`, `deliver.py --purge-due` | Lên Drive, sổ kho, giao thumbnail Sếp chọn, xóa media sau 12 giờ (giữ 2 phương án khi Sếp chưa chọn) | GPT 6.2 sol Low |
| 7 | `deliver.py published`, `gemini_run.py --role analyst` | Ghi đăng, bài học | Sếp, Neon Med |
| mọi lúc | `status.py list / show / override / resume` | Trạng thái, trần vòng, ngoại lệ của Opus | Opus |

**Khung file một tập** (`episodes/<E001_slug>/`, mô tả ở đầu `core/scripts/rz.py`):
- File chữ vào Git.
- Media (`media/`, `build/`, `render/`, `voice/*.mp3`, ảnh) để ở máy và Drive.

**Cách gọi model đã kiểm** (2026-12-04/05):
- **Gemini**: `agy --model <model> --settings '{"permissions":{"allow":["command(ffprobe *)"]}}' -p "<lời nhắc>"`, chạy trong thư mục cách ly có sẵn file media. File chữ đưa thẳng vào lời nhắc. Cờ bỏ qua quyền bị chặn, không dùng.
- **GPT 6.2 sol**: `codex exec -m gpt-6.2-sol -s read-only -i <ảnh>… --output-schema … -o … "<lời nhắc>"`. Đặt ảnh trước, lời nhắc cuối cùng.
- **Ảnh AI**: 9router `cx/gpt-image-2.6-sunburst`, ảnh tham chiếu gửi trong trường `images`.
- **Giọng**: lệnh `tts` của `platform/tts`. Whisper: venv căn chữ của `platform/tts`.

**Logo góc** (Sếp chốt 2026-12-06; sửa cùng ngày: hiện liên tục cả video, không ẩn): bật mặc định mọi tập từ E002 (`core/scripts/logo.py`, timeline.py ghi ô `logo` vào `episode.json`; tắt: `status.yaml logo: false`). Lớp logo không tính vào chữ ký cổng chương; tập đã chấm bản cuối mà thêm logo thì `logo.py carry` so bản cũ/mới để giữ kết quả cổng final, vs-reference (sổ lỗi 54).

**Hợp đồng dữ liệu cho bộ mẫu dựng**: `core/remotion/src/types.ts`. Cú pháp mốc `at` trong `edl.json`: đầu file `core/scripts/timeline.py`.

**Chạy thử trọn đường ống** (2026-12-05, tập giả 54 giây):
- Render khoảng 2,5 giây máy cho mỗi giây video ở 1080p. Ghép bản cuối từ cache mất khoảng 7 giây.
- Trộn âm đạt -14,3 LUFS, đỉnh -1,5 dBTP.
- GPT 6.2 sol bắt đúng nhiễu băng và tư liệu sai ngày. Neon High nghe và xem được chương, chấm theo thang 100.
- **Phép thử ghép 280 đoạn** theo thông số xuất YouTube, tổng 56 giây:
  - 1.680 khung liền mạch, không bước khung nào lệch.
  - Đạt đủ chuẩn: H.264 High, 2 B-frame, GOP 15, BT.709, AAC-LC 48 kHz, moov ở đầu, không edit list.
  - Hình và tiếng lệch 21 ms, dưới ngưỡng người xem nhận ra.
  - Đoạn cảnh rất ngắn (0,2 giây) tốn khoảng 1,8 giây chuẩn bị mỗi đoạn. Tập 25 phút khoảng 300 cảnh thì thêm khoảng 9 phút vào khoảng 62 phút render.
- Lỗi phát hiện khi chạy thử và qua các vòng QC đã ghi và đóng trong `docs/error-log.md`.

## 8. Bản nâng cấp
Sau tập 1, 3, rồi mỗi 5 tập: đọc `status.yaml` các tập (thời gian, vòng, chi phí, tỉ lệ trượt ảnh ghép, điểm bản cuối), `docs/error-log.md` và số liệu sau đăng. Đề xuất chỉnh phân vai, ngưỡng và luật máy; trình MrBeast nếu đụng tới luật.

## 9. Bộ máy bản 5, đợt 1 (Sếp duyệt phương án v2 ngày 2026-12-05)
Căn cứ: `research/pipeline-v2-proposal.md` (rà soát E001: 17 giờ 25 phút, 46 lượt chấm chương, 28 lần gỡ cờ dừng, TTS gấp 2,5 lần kịch bản). Phần 1 và 2 áp ngày 2026-12-05 (commit 9a52901); phần 3 áp cùng ngày, đợt merge sau (bảng dưới, các dòng đánh dấu phần 3).
| Việc | Lệnh | Khi nào |
|---|---|---|
| **Thử tên** trước khi tạo giọng cả tập | Opus ghi `qa/lexicon-test/terms.txt`; `voice.py <mã> --audition` (tự gọi `gemini_run.py --role qc-lexicon`, cổng `lexicon`) | Bước 4a, bắt buộc từ E003 (`voice.audition_from`). Tên ĐÚNG vào `core/lexicon-heard.yaml` |
| **Tên đã duyệt** cho người chấm | máy tự lập `qa/lexicon_ok.md` trước mỗi lượt qc-voice, qc-chapter, qc-final | Người chấm không chê lại cách đọc đã duyệt (sổ lỗi 37) |
| **Máy bắt lỗi vặt** ở lớp chặn 1 | `plan_lint.py`: cảnh dưới 1,5 giây là lỗi (trừ `short_ok`; E001; từ E002 bản dựng lại theo luật nhịp cảnh mục 10), mặt người bị khung ảnh tĩnh cắt (gợi ý `anchor`), hai cảnh từ hai bản sao cùng cuộn phim (dHash), thẻ đè tên chương; clip trên 12 giây, ảnh tĩnh trên 10 giây là cảnh báo | Bước 4b |
| **Hai đầu clip** | `prep_assets.py`: khung trắng, mối nối, khung đen, out nét ở 0,6 giây đầu/cuối; `--fix-edges` dời điểm vào trong `edl.json` | Bước 4c, trước ảnh ghép GPT |
| **Chấm chương lại có phạm vi** | tự động khi chương đã có lượt KHÔNG ĐẠT; `--full` ép chấm toàn chương | Bước 4e. ĐẠT: 0 lỗi nặng, điểm ≥ `pass.chapter_scoped_min` (80; siết về 85 khi tập luồng mới gần nhất có bản cuối lượt 1 dưới 85), "nhẹ-hoãn" ≤ 3. Lượt đầu giữ ≥ 85 |
| **Bảng quyết định soạn sẵn** | `status.py policy <mã>`; `status.py resume <mã> --policy <mục> --reason "..."` | Mọi lần `can_sep`. Bảng `core/policy.yaml`: chỉ thêm lượt hoặc lối thoát, máy kiểm điều kiện và số lần áp; ngoài bảng thì hỏi MrBeast |
- Ảnh tĩnh có thêm trường `anchor` (bộ mẫu dựng `Scenes.tsx`: `objectPosition`). Đổi bộ mẫu làm đổi mã băm code, các tập dựng sau tự render lại phần bị ảnh hưởng (E001 không dựng lại).
- Nghiệm thu trên bản chép E001 (không dựng lại video, không đụng bản trong kho): `plan_lint` bắt đúng thẻ "10 Mondumläufe" đè tên chương 6 (sổ lỗi 42), mặt bị cắt ở ảnh George Low và ảnh tổ bay gốc I02 (lỗi cắt đầu Anders), không báo nhầm trùng bản sao trên 155 cảnh, bắt đúng bản chuyển giả của F01; `prep_assets` soi 147 clip trong 43 giây; luật ĐẠT có phạm vi và sàn siết 85 đúng 5/5 tình huống; bảng soạn sẵn từ chối đúng 4/4 tình huống phải hỏi MrBeast; thử tên chạy trọn (TTS 133 ký tự, Neon High nghe, ghi sổ).

**Phần 3 của đợt 1**
| Việc | Lệnh | Khi nào |
|---|---|---|
| **Phiếu đề theo lô** | skill `quet-song`: 2 lần/tuần, 5-6 đề, 3 tiêu đề mỗi đề (skill `dat-tieu-de`); `new_episode.py --title-approved "..." --title-by "..."` | Sếp duyệt đề và tiêu đề cùng lúc, ≥ 7 đề/tuần; làn nhanh cho sóng nóng |
| **Bảng phủ tư liệu** | `coverage.py <mã> --init`, Opus điền; `coverage.py <mã> --review` (máy kiểm + GPT 6.2 sol, cổng `coverage`) | Sau nháp kịch bản, trước cổng kịch bản; từ E003 `qc-script` đòi cổng này ĐẠT |
| **Tiếng gốc 6 phút đầu, độ giống kịch bản** | `script_check.py` | Từ E003 (`script.v5_from`) là lỗi chặn; E001-E002 chỉ cảnh báo |
| **Đo thời gian và chi phí** | `status.py metrics <mã> [--save]` | Sau mỗi tập (và khi cần). Giá đơn vị ở `core/config.yaml` `cost_unit` (MrBeast điền); bộ đếm vidIQ đã sửa |
- Nghiệm thu phần 3 trên bản chép E001: `script_check` báo tiếng gốc đầu tiên ở phút 6,5 (đúng bài học vs-reference E001) và bản chép trùng 100% E001; `status.py metrics E001` ra 1.045 phút, 46 lượt chương (10/10 trượt lượt đầu), 28 lần gỡ cờ, khoảng 5,7 giờ chờ người, TTS 33.772 ký tự = 2,47 lần kịch bản; `coverage.py --review` trên 6 đoạn bắt đúng dòng cài sai (cảnh vớt tàu cho đoạn kể kế hoạch tháng 8), nhận mô phỏng SVS là đứng thay, và chỉ ra 2 mốc của E001 thực chất là đứng thay.

## 10. Luồng v3 (Sếp và MrBeast duyệt 2026-12-06; áp từ E003)
Căn cứ: `research/pipeline-v3-proposal.md` (rà soát E001-E002, QC Fable 5.2 bốn vòng: vòng 4 DUYỆT 80/100, vòng 4b nhịp mở đầu DUYỆT 70/100), quyết định ở `docs/decisions.md` ngày 2026-12-06. Đợt 0A (bảng dưới) làm trên nhánh `idohart1102/e001-e002-pipeline-review`; MrBeast gộp vào main. Ca nghiệm thu: `core/tests/test_v3_0a.py` (18/18 ĐẠT trên bản chép E002, có 1 lượt GPT thật).
| Việc | Lệnh / file | Khi nào |
|---|---|---|
| **Một tập một bản `core/`** | `new_episode.py` ghi `core_ver` (băm code + bộ mẫu, trừ từ điển và dấu `[logo]`), từ chối `core/` bẩn; `rz.guard()` dừng khi `core/` khác; `status.py upgrade-core <mã> --reason "MrBeast quyết ..."` | Mở tập và mọi script (luật cứng 16) |
| **Hình mở (cảnh mở, chuyển cảnh đầu giây 5-8)** | `hook.yaml` (8-12 ứng viên) → `gpt_review.py hook <mã>` → `qa/hook_rank.json` (chỉ GPT ghi) | B3, trước bảng phủ |
| **Bảng phủ theo câu** | `coverage.py <mã>` (loại mới `minh họa`, khối `## Thực thể` trong `facts.md`, sàn dự kiến, sa bàn trước 2:00, đoạn đầu gán hình mở top 3); `--review` GPT phán câu khẳng định cụ thể | B4, trước cổng kịch bản |
| **Minh họa** | cảnh `kind: illus` trong `edl.json` (`illus.method` a/b/c/d, `illus_reason`, phần tử SVG có mốc lời, lớp PNG parallax, `camera.tilt`); sa bàn khai `depth: true`; bộ mẫu `components/Illus.tsx`, không hạt phim | C1 |
| **Máy kiểm kế hoạch cảnh** | `plan_lint.py`: tư liệu thật ≥ 75% cả tập, ≥ 75% 0-6 phút, ≥ 70% đoạn sau; sa bàn/minh họa có chiều sâu 6-15 s trước 2:00; khối minh họa liền ≤ 30 s; nhãn minh họa ≤ 4, ≤ 8 chữ; nhịp cảnh (Sếp chốt 2026-12-06, từ E002 bản dựng lại, `config.yaml pace`): cấm cảnh dưới 1 s, tối đa 3 cảnh dưới 2 s liền nhau trừ `montage_ok: "<lý do>"`, chuyển cảnh đầu trong giây 5-8; cảnh mở là hạng 1 hình mở, cảnh 1-2 khác cú máy; `hook_reuse` 1 lần; không chữ nguồn/credit trên hình; không màn hình QUELLEN; đứng thay > 20% cảnh báo; lặp đoạn cùng nguồn khác mốc (dHash); `reuse_ok` ≤ 3 có GPT xác nhận; SFX < 1/phút cảnh báo | C1 |
| **GPT xác nhận cờ dùng lại** | `gpt_review.py reuse <mã>` → `qa/reuse_ok.json` | Trước khi `plan_lint` ĐẠT |
| **Ảnh ghép** | `contact_sheet.py` vẽ chú thích lên khung như bản render, chụp cảnh minh họa bằng Remotion (`render_chunks.mjs` chế độ stills), bỏ màn đen cuối (sổ lỗi 49), manifest bỏ cảnh đã xóa (sổ lỗi 48); `render.py` chặn khi `asset_override.md` quá 5 dòng ngoại lệ | C3 |
| **Chương** | lượt xác nhận toàn chương (`gemini_run.py --full`) cho chương qua bằng lượt có phạm vi: 0 lỗi nặng, ≥ 85, không tính trần | C6 |
| **Trần cả tập và người quyết** | `status.py resume` chặn lần gỡ cờ thứ 7 trở đi trừ "MrBeast quyết"; `status.py override --by mrbeast`; bảng soạn sẵn mới `chuong-xac-nhan-diem`, `ban-cuoi-sua-1-lan`, `doi-luat-giua-tap` | Mọi lần dừng |
| **Bỏ màn hình nguồn** | `timeline.py` không tạo QUELLEN từ E003 (`sources: null`, `render.py` chịu được) | C1 |
- **Cũng đã làm trong 0A**: danh mục cảnh `shots.py <mã> --src F05 --range 0:00-12:00` rồi `--describe` (GPT 6.2 sol mô tả vật, nơi, người, chữ trên hình, điểm đẹp, chuyển động; `plan_lint` đòi đoạn cắt nằm trọn trong một cảnh danh mục); `docs/visual-policy.md` chèn vào lời nhắc GPT và tài liệu Neon High; thử tên lấy cả khối thực thể `facts.md`; `voice.py` đánh dấu nghi tiếng thở; ảnh xem trước không cần `drawtext` (sổ lỗi 31), tải có User-Agent (32), dò viền bỏ qua nguồn 16:9 (33, 35), cắt đuôi tiếng dư (51), cột nhóm độ dài ở sổ kho (30); `cost_unit` theo bảng giá công khai (ước tính, có nguồn); sổ ký tự TTS `qa/tts_ledger.jsonl`.
- **Còn lại** (xem `research/pipeline-v3-proposal.md` mục 4): chép lời phim gốc bằng mlx-whisper vào danh mục cảnh (0.16); chuyển từ điển và các sổ dùng chung sang thư mục hub, sao lưu hub lên Drive khi giao kho (phần dữ liệu của 0.3); `status.py metrics` đo thời gian làm thật chưa đạt nghiệm thu (đo theo khoảng trống 15 phút ra 5,9 giờ làm cho E002, đếm tay 7,8 giờ: cần agent ghi mốc bắt đầu/kết thúc bước); dò tiếng thở chưa có mẫu xấu để nghiệm thu; toàn bộ đợt 0B (3D `@remotion/three`, ảnh tách nền, sổ minh họa dùng chung và kiểm trùng minh họa giữa các tập).
- **Luật dọn media bị loại giữ nguyên** (luật cứng 13): xóa ngay video, ảnh, âm thanh bị cổng loại khi đã có bản thay ĐẠT và không còn trong `edl.json`, `footage.yaml`, `oton.yaml`, `images.yaml`; ghi nhật ký tập (tên file, nguồn/link, lý do) trước khi xóa; không xóa cache cảnh đã ĐẠT, file tập khác, thư viện nhạc chung, thứ ngoài thư mục tập. Đồ minh họa bị loại theo cùng luật.
