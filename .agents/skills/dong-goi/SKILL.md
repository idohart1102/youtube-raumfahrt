---
name: dong-goi
description: Đóng gói tập video Raumzeugen gồm góc kể, tiêu đề tiếng Đức, thumbnail, sửa sau đăng, theo docs/title-thumbnail-rules.md v4.6. Dùng khi chọn đề hoặc chốt tiêu đề trước khi viết kịch bản (giai đoạn 1), khi dựng thumbnail sau khi dựng video (giai đoạn 2), hoặc khi sửa tiêu đề hay thumbnail theo CTR sau khi đăng (giai đoạn 3). Không dùng để viết kịch bản.
---

# Đóng gói tập Raumzeugen

Luật gốc nằm ở `docs/title-thumbnail-rules.md` (v4.6, Sếp duyệt 2026-12-05). Đọc file đó trước khi làm. Skill này chỉ là quy trình. Nếu skill mâu thuẫn với file luật thì **file luật thắng**. Đổi file luật phải hỏi MrBeast (người điều phối, quyết thay Sếp từ 2026-12-05).

Khuôn tiêu đề K1-K10 là khuôn trong file luật, khác với kiểu cấu trúc kịch bản K1-K4 ở `docs/craft-playbook.md` A.6. Khi ghi sổ, viết rõ "khuôn tiêu đề K…".

Công cụ:
- `scripts/check_title.py`: kiểm phần đo được của tiêu đề. Chạy bằng `python3`, không cần cài thêm gì.
- `scripts/render_thumb.py`: dựng thumbnail theo 3 bố cục. Chạy bằng `uv run --with pillow python …`.
  - Font Barlow Condensed (giấy phép OFL) tự tải về `cache/fonts/`.
- `templates/phieu-loi-hua.md`: mẫu phiếu cho giai đoạn 1.
- `research/so-dong-goi.md`: sổ đóng gói, dùng để kiểm luật xoay vòng. **Ghi dòng ngay khi chốt giai đoạn 1** (trạng thái "đang làm"), để tập gối đầu sau thấy được. **Xoay vòng tính theo kênh, tức theo bộ áo** (`docs/bo-ao.md`): chỉ so với các tập cùng bộ áo, theo thứ tự chốt tiêu đề (Sếp chốt 2026-12-05: tiêu đề và thumbnail đi theo video, kênh đích chốt lúc chọn đề). Mốc "10 tập đầu", "30 tập đầu" cũng đếm theo từng kênh.
- vidIQ: `vidiq_upload_image` rồi `vidiq_score_thumbnail`. Lệnh chấm cần một `videoId` cùng chủ đề làm chỗ gắn ảnh, và `title` là tiêu đề của mình.
- Hết credit vidIQ ở bất kỳ bước nào: báo MrBeast nạp thêm. Không tự bỏ qua (2026-12-05).
- **Tiêu đề chờ Sếp duyệt qua MrBeast** (2026-12-05): gửi MrBeast 3-5 phương án tiếng Đức kèm nghĩa tiếng Việt, điểm vidIQ, khuôn, lý do và phương án đề xuất. Không chốt khi chưa có duyệt. Thumbnail do MrBeast quyết, không chờ Sếp.

## Giai đoạn 1: trước khi viết kịch bản (chốt lời hứa)
Đầu ra: `episodes/<mã tập>/promise.md`, theo mẫu phiếu. Neon Med chấm (`gemini_run.py --role qc-promise <mã>`). Phiếu gửi kèm báo cáo cho MrBeast, không chặn tiến độ. Riêng tiêu đề trong phiếu là tiêu đề dự kiến: kịch bản được viết tiếp, nhưng tiêu đề chỉ chốt khi Sếp duyệt qua MrBeast.

1. **Góc kể** (mục 0 của file luật):
   - Đề phải đạt 1 trong 3 điều kiện:
     - Tên neo lớn.
     - Móc DACH gắn với một biến cố cụ thể.
     - Thiên thể quen thuộc cộng tư liệu hiếm.
   - Kiểm danh sách đề Sternenakte đã làm trong `AGENTS.md`.
   - Không đạt điều kiện nào thì đề xuất góc khác, hoặc dời đề sang sau tập 30. Không đóng gói cố.
2. **Kiểm nhanh thị trường bằng vidIQ**: dùng lại số vidIQ đã kéo ở bước 1 (`research/sóng-<ngày>.md`); chỉ gọi thêm khi thiếu (tối đa 2-3 lệnh, Sonnet chạy). Ngân sách vidIQ mỗi tập khoảng 10 lệnh, chưa tính phần quét sóng dùng chung: `vidiq_outliers` với từ khóa của đề, `language=de`, cộng `vidiq_youtube_search` vùng DE. Mục đích:
   - Xem đề đã có ai làm.
   - Tránh trùng câu chữ tiêu đề của họ.
   - Tìm chi tiết họ bỏ sót.
3. **Viết 5 tiêu đề** theo các khuôn hợp lệ:
   - Đọc sổ để loại khuôn đã dùng ở 2 tập gần nhất.
   - Mỗi tiêu đề chạy `check_title.py "<tiêu đề>" --anchor "<tên neo>" --khuon K<n> --register research/so-dong-goi.md --skin <bộ áo của tập>`.
   - Ghi nghĩa tiếng Việt cho từng tiêu đề.
   - Ưu tiên chi tiết cụ thể và mốc số, không dùng câu hỏi chung chung (mục 2.4).
4. **Phác ý thumbnail** cho 2 phương án, khác bố cục (A vật thể, B chân dung, C dữ liệu), và khác bố cục của tập trước:
   - Chữ tối đa 4 từ.
   - Kiểm lặp chữ bằng `check_title.py … --thumb "<chữ thumbnail>"`.
   - Ghi ảnh tư liệu dự kiến kèm nguồn và giấy phép, theo thứ tự ưu tiên ở mục 3.2 của file luật.
5. **Ghi lời hứa** kịch bản phải trả:
   - Con số xuất hiện trong 60 giây đầu.
   - Câu hỏi được trả lời trước mốc 75%.
   - Câu trích (nếu dùng K9) đủ điều kiện: nguyên văn, nguồn, biến cố không có người chết.
6. **Liệt kê dữ kiện cần kiểm.** Con số nào chưa có nguồn thì đánh dấu "chưa kiểm". Không chốt tiêu đề có con số chưa kiểm.
7. **Gửi duyệt** tiêu đề: 3-5 phương án (gồm phương án đề xuất và dự phòng) gửi MrBeast để trình Sếp; 2 ý thumbnail MrBeast quyết. Các việc khác cứ đi tiếp.

## Giai đoạn 2: sau khi dựng video (thumbnail thật)
Đầu ra: thumbnail trong `episodes/<mã tập>/goi-dang/thumb/` (media không vào Git), metadata ở `goi-dang/metadata.md`. Cập nhật phiếu và sổ.

1. **Đối chiếu tiêu đề với video thật.** Nếu kịch bản đổi hướng hoặc lời hứa chưa được trả thì sửa tiêu đề ngay bây giờ, trước khi dựng thumbnail.
2. **Chọn ảnh**: lấy đúng khung hình hoặc ảnh đã dùng trong video, có giấy phép trong bảng nguồn.
   - Tư liệu thật có trước, ảnh AI chỉ dùng khi không còn cách khác.
   - Nếu dùng ảnh AI: không ghi chữ AI trên thumbnail (luật v4.4); ghi trong mô tả video, bật nhãn nội dung tổng hợp khi chính sách yêu cầu. Không ghi "Symbolbild" hay nhãn minh họa ở góc (v4.6); nếu hình không đúng vật hoặc đúng năm được nhắc thì chữ trên thumbnail không được khẳng định đó là chính sự kiện.
3. **Dựng** bằng `render_thumb.py`, mỗi phương án một file spec JSON (xem phần đầu script).
   - Chủ thể phải sáng, chiếm 45-55% khung.
   - Nhãn thời điểm dài tối đa 28 ký tự, theo giờ địa phương nơi điều khiển sứ mệnh.
4. **Kiểm**:
   - Mở tờ kiểm `*-check.jpg`: ở cỡ 168×94 và trắng đen vẫn đọc được chữ và nhận ra chủ thể. Góc dưới phải trống.
   - Chấm bằng vidIQ: dưới 80 thì sửa theo nhận xét của vidIQ; 80-84 thì xem nhanh; từ 85 thì dừng.
   - Không chỉnh ảnh thật cho giống ảnh AI để lấy điểm.
5. **Chốt**: 2 phương án cho Test & Compare (10 tập đầu dùng 2, sau đó 3).
   - Viết phần ghi công ảnh CC cho mô tả video: tác giả, nguồn, giấy phép kèm link, ghi "bearbeitet".
   - Câu trích ghi nguyên văn và người nói (§63 UrhG).
6. **Ghi sổ** `research/so-dong-goi.md`: mã tập, bộ áo (kênh), khuôn tiêu đề, bố cục, có dấu "|" hay không, tiêu đề, ngày đăng (ghi lúc đăng).

## Giai đoạn 3: sau khi đăng (sửa)
1. Sau 48 giờ, đọc CTR (tỉ lệ bấm) và số lượt hiển thị. Ngưỡng đổi ở mục 2.3 của file luật:
   - 10 tập đầu: dưới 4% và đã có trên 1.000 lượt hiển thị.
   - Từ tập 11: thấp hơn trung vị CTR của 10 tập gần nhất từ 30% trở lên.
2. Nếu chạm ngưỡng thì sửa theo mục 2.4:
   - Nếu Test & Compare đang chạy thì dừng thử trước.
   - Mỗi lần chỉ đổi một thứ, ưu tiên tiêu đề dự phòng trong phiếu.
3. Chờ 72 giờ, so view mỗi giờ trước và sau khi đổi. Ghi kết quả vào sổ (cột "Sửa sau đăng").
4. Sau 10 tập, tổng hợp sổ thành báo cáo ngắn: các luật v4.5 đứng vững hay cần sửa. Luật nào cần sửa thì đề xuất MrBeast.

## Không làm
- Không chốt tiêu đề có con số chưa có trong `facts.md`.
- Không chép công thức câu chữ của kênh khác, kể cả khi vidIQ cho thấy công thức đó đang thắng.
- Không dùng câu trích của biến cố có người chết làm móc.
- Không đăng lại cùng một đề dưới tiêu đề gần giống.
