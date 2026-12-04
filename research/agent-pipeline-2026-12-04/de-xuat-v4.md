# Bộ máy nhiều agent cho niche Raumfahrt (bản 4, Sếp duyệt 2026-12-04)
Học **cách phối hợp** từ niche AI Story (`projects/youtube/6. niche AI Story`, chỉ đọc, không sửa).
- **Luật vẫn theo niche Raumfahrt**: `AGENTS.md`, hiến pháp 4.5, sổ tay 1.9, la bàn 1.6, `card-rules.md`, `title-thumbnail-rules.md` v4.4. Bản này không đổi luật nào.
- Cổng duyệt từng bước của Sếp sẽ quy định cùng trình tạo video nhiều agent của Sếp.
- Lịch sử:
  - v1 (7,0/10), v2 (8,5), v3 (9,2): QC 3 vòng bằng Gemini 4 Neon High, có ở `qc/`.
  - v4 gộp các điều chỉnh Sếp duyệt sau v3: vidIQ ở bước 1, Neon High nghe giọng, GPT 6.2 sol soi toàn bộ hình, Opus chốt mắt, bốn lớp chặn trước bản cuối, rà model từng việc.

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
| **Soi toàn bộ hình** (sai thời đại so với câu lời, nhãn, ảnh AI có trông như thật không, bảng đo phim, chữ đài TV, watermark, logo) | **GPT 6.2 sol** | Sếp chốt |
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
| 1 | Quét sóng (1 ngày → 3 ngày → 1 tuần → 2 tuần → 1 tháng), **mỗi đề có số vidIQ**: video vượt trội cùng đề (tiếng Đức), lượng tìm từ khóa, độ bão hòa góc kể. Opus lọc và xếp hạng 3-5 đề → **Sếp chọn đề** | Neon Med quét; Sonnet kéo vidIQ; Opus lọc | Sếp | `research/sóng-<ngày>.md`, phiếu đề xuất | Lọc trùng đề và góc kể với `docs/kho.md`. **Hết credit vidIQ thì dừng, nhắn Sếp, kèm đề xuất làm tiếp không vidIQ bằng nguồn dự phòng; Sếp gật mới làm** |
| 2a | Kiểm kê tư liệu: video NASA/NARA/archive.org, băng tiếng gốc, giấy phép từng file, số phút dùng được; tải sẵn bản xem nhanh; đánh dấu băng ghi âm lúc tổ bay tử nạn | Neon Low, Codex | Opus xem cùng bước 2b | `footage.md`, bằng chứng giấy phép | Đủ khoảng 80% video cho nhóm độ dài; không nguồn chưa rõ bản quyền |
| 2b | Đóng gói giai đoạn 1 (`dong-goi`): góc, tiêu đề, phiếu lời hứa | Opus | Neon Med | phiếu lời hứa | `check_title.py` |
| 3a | Nghiên cứu số liệu thô, nguồn chính thức | Carbon Med | — | `raw.md` | — |
| 3b | Brief (thang câu hỏi, kiểu cấu trúc, nhóm độ dài, điều mới, góc DACH) và `facts.md` | Opus | Neon Med chấm cả hai; Opus xử lý dòng nghi | `brief.md`, `facts.md` | Mọi dòng có mã nguồn |
| 3c | Kịch bản tiếng Đức + bản lược tiếng Việt | Opus | **Neon High** (tối đa 3 vòng): chấm thêm phần máy không thẩm được (tôn trọng người chết, phê phán khi dính Quốc xã, điều mới so với video cùng đề) | `script.de.md`, `script.vi.md` | Script A.9: khuôn câu đối thủ, câu sáo, xưng hô, đơn vị, câu nói rõ giọng tổng hợp ở đầu tập |
| 4a | **Giọng**: TTS Konrad theo chương → mlx-whisper tại máy (tắt nối ngữ cảnh) lấy mốc từng từ → **máy so bản chép với kịch bản**, lập danh sách nghi (tên riêng, số, năm, câu mất) kèm mốc giờ → **Neon High nghe toàn bộ một lượt, soi kỹ danh sách nghi** → chương lỗi thì chỉ tạo lại chương đó | máy, Neon High | — | `voice/`, `qa/voice_check.md` | Khớp chữ ≥ 85%; kiểm người nói ở tiếng gốc |
| 4b | **Kế hoạch cảnh (Pha 1)** trên bộ mẫu Remotion dùng chung: đoạn tư liệu cho từng câu, tiếng gốc, thẻ, sa bàn, chỗ cần ảnh AI, nhạc theo cú rẽ; `edl.json`, `HANDOFF.md`; xong thì đóng phiên | Opus | — | `edl.json`, `HANDOFF.md` | **Lớp chặn 1** (mục 4) |
| 4c | Đường ống máy (0 token Claude): cắt clip, tạo ảnh AI khi thiếu tư liệu (9router), ảnh ghép 1-3 giây quanh mốc cắt **kèm câu lời và năm của sự kiện** | máy | **GPT 6.2 sol** soi toàn bộ (lớp chặn 2) | `clips/`, `qa/sheet/`, `qa/sheet_ok.json`, `qa/gpt_review.jsonl` (có sha) | Ảnh trùng, khung đen, đứng hình, nhãn theo khai báo |
| 4d | Pha 2: sửa gộp 1-2 lượt. Ảnh nghi bị chấm nhầm thì Opus xem và ghi `qa/asset_override.md` ngay tại bước này | Neon Med; Opus cho ngoại lệ | lại 4c | `edl.json` sửa | Mọi cảnh có trong `sheet_ok.json` hoặc `asset_override.md` mới được render |
| 4e | **Render nháp theo chương**: hình render theo cảnh có cache; âm thanh trộn liền cả tập; chương nào xong thì kiểm chương đó (lớp chặn 3) | máy | **Neon High** từng chương | `qa/chapters/chNN.mp4`, `qa/qc_chNN.md` | Âm lượng, khoảng nhạc so với giọng |
| 5 | Thumbnail thật từ đúng tư liệu đã dùng; nháp `metadata.md` (tiêu đề, mô tả có `[KANAL]`, tag) | Opus | Carbon Med chấm thumbnail (tối đa 3 vòng); vidIQ chấm thumbnail khi còn credit, hết thì báo Sếp | `goi-dang/thumb/`, `metadata.md` nháp | — |
| 6a | **Ghép bản cuối** từ các chương đã ĐẠT (không render lại), master -14 LUFS; **Neon High duyệt bản cuối** theo `AGENTS.md`: 480p cắt 3 đoạn 9-10 phút, nghe bản âm thanh đã trộn, kèm toàn bộ kịch bản, phiếu lời hứa và thumbnail; chạy không tương tác thì đưa nội dung file thẳng vào lời nhắc (lớp chặn 4) | máy, Neon High | — | `render/final.mp4`, `qa/qc_final.md` | `render_check`: âm lượng, đỉnh, chuẩn file. Đạt khi ≥ 85 điểm và 0 lỗi nặng; mục tiêu ≥ 90 |
| 6b | So kênh mẫu (3 tập đầu, rồi mỗi 5 tập) bằng prompt cố định | Neon High | — | `qa/vs_reference.md` | — |
| 6c | **Opus chốt**: đọc báo cáo QC của Neon; **chốt mắt** 6-8 ảnh ghép ở điểm then chốt (cảnh mở, cú lật lớn, đoạn mất mát, cảnh kết) và `goi-dang/preview.png`; khóa `metadata.md` (mốc chương theo bản cuối), bảng nguồn, `.srt`; điền bảng kiểm hiến pháp Điều 9; bật cờ giao | Opus | Neon Med chấm gói đăng | `goi-dang/` đủ, `log.md` | Script C.3 ĐẠT; mọi cổng ĐẠT |
| 6d | Đưa vào kho: Drive, ghi dòng `docs/kho.md`, dọn máy; giữ bản cuối 12 giờ rồi mới xóa media | GPT 6.2 sol Low | — | link Drive, trạng thái "trong kho" | Chỉ chạy khi 6c bật cờ |
| 7 | Số liệu ngày 7 và 28 (sau khi Sếp đăng) và bài học | Neon Med; Sonnet kéo vidIQ | Sếp | số đo vào `log.md`; bài học vào mục "Bài học từ thí nghiệm" của sổ tay (hiến pháp Điều 6) | — |

**Ba loại nhãn trên hình** (hiến pháp Điều 3 mục 3, 4, 9):
- Ảnh AI trông như ảnh thật: "KI-Illustration", góc trên phải, độ mờ khoảng 70%.
- Ảnh AI kiểu minh họa và thumbnail: không nhãn.
- Tư liệu thật nhưng không đúng vật hoặc đúng năm được nhắc: "Symbolbild".

## 4. Bốn lớp chặn trước bản cuối
Mục tiêu: lỗi bị bắt càng sớm càng rẻ, **không bao giờ render xong cả tập mới phát hiện sai rồi render lại toàn bộ**.

| Lớp | Lúc nào | Bắt cái gì | Ai |
|---|---|---|---|
| 1. Kiểm kế hoạch cảnh | Trước khi có hình | Tỉ lệ video từ khoảng 80%, ngân sách thẻ, nhãn, đoạn tư liệu dùng hai lần, cảnh trùng tập khác trong kho, băng tử nạn, thẻ hiện lệch so với từ được nhắc | Máy |
| 2. Ảnh ghép từng cảnh | Sau khi cắt clip, trước khi render | Sai thời đại, nhãn, ảnh AI lỗi, bảng đo phim, chữ đài TV, watermark, logo, khung đen | Máy lọc, **GPT 6.2 sol** phán |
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
4. **Khóa bộ mẫu dựng trong tập**: chỉ sửa code giữa hai tập.
5. **3 tập đầu kiểm chặt hơn**: Opus chốt mắt đủ bảng ảnh của mọi chương; so kênh mẫu ở cả 3 tập. Ổn định rồi mới nới.

## 6. Luật vận hành
1. **Người chấm là phiên mới**, chỉ đọc `docs/review-brief.md` cộng đúng mục bảng QC của bước.
2. **Trần vòng**: kịch bản 3, bảng ảnh 2, QC chương và bản cuối 2 vòng sửa. Quá trần thì `can_sep: true`, dừng tập, báo Sếp.
3. **Gộp lỗi** theo id cảnh trong một lượt; người dựng sửa một lần.
4. **Dự phòng model**:
   - Bước **làm** (viết, dựng, đóng gói): model lỗi thì gọi Sonnet đúng vai, ghi lý do.
   - Bước **chấm** tác phẩm do Claude làm: không dùng Claude dự phòng; thử lại rồi dùng model khác họ Claude.
   - **Bốn cổng Neon High** (kịch bản, giọng, chương, bản cuối): lỗi thì thử lại; vẫn lỗi thì không đổi model, đặt `can_sep: true`, báo Sếp.
   - Hết credit vidIQ ở bất kỳ bước nào: dừng, nhắn Sếp.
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

## 7. File trình tạo video cần có
- **Bộ mẫu Remotion dùng chung** phong cách B (`pilot/apollo13-test/`):
  - Nhận `edl.json` làm dữ liệu.
  - Font IBM Plex và Barlow Condensed; ba loại nhãn; phụ đề tiếng gốc; thẻ; màn hình nguồn.
  - Khung màn hình kết trung lập về kênh (hiến pháp Điều 7a).
  - Render hình theo cảnh có cache, âm thanh trộn liền, ghép chương và bản cuối từ cache.
- `templates/episode/status.yaml` theo mẫu AI Story, thêm ô: tỉ lệ video, số ảnh AI theo loại nhãn, kênh (để trống tới khi đăng).
- Khuôn hướng dẫn cho từng vai ở mục 2.
- `docs/review-brief.md` (1 trang, có tờ 20 lỗi vặt), `docs/qc-checklist.md` (mục và điểm theo luật Raumfahrt), `docs/error-log.md` (nạp sẵn lỗi đã gặp).
- Script:
  - Kiểm kịch bản (A.9), kiểm metadata (C.3).
  - So bản chép Whisper với kịch bản, lập danh sách nghi.
  - Lint kế hoạch cảnh (lớp 1).
  - Ảnh ghép quanh mốc cắt kèm câu lời.
  - Trộn âm và cắt 3 đoạn.
  - `gemini_run` (đưa nội dung file vào lời nhắc khi chạy không tương tác), `gpt_review` (có sha), `deliver` vào kho.
- Chỉ mục dùng chung của kho: `docs/kho.md` thêm cột góc kể; file ghi đoạn tư liệu đã dùng theo tập (nguồn, mốc vào, mốc ra) để máy lọc trùng.
- Prompt cố định cho bước so kênh mẫu.
