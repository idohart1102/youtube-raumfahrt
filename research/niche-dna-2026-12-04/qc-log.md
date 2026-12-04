# Nhật ký QC: docs/channel-dna.md (2026-12-04)

## Vòng 1: tự soát (Claude), trên bản 1
- Khẩu hiệu "Echte Aufnahmen" trùng chữ ký của Tiefe & Ferne → đổi thành "Originalaufnahmen. Originalton."
- Bảng đối thủ thiếu Tiefe & Ferne → thêm.
- Ngày Soyuz 1 → sửa thành "phóng 23/04, rơi 24/04".
- Lệch độ dài với `AGENTS.md`, `channel-page.md`, `card-rules.md` → ghi vào mục chờ Sếp.

## Vòng 2: người soát độc lập (subagent), trên bản 1, chấm 5/10
Lỗi nặng:
- Dùng Akte Ernstfall quá tay làm bằng chứng: kênh có video 45-335k view, video Challenger chỉ gấp 1,9 lần mức thường.
- Các thiết bị kịch bản ghi [D] nhưng không đạt ngưỡng 70% video thắng.
- Luật ảnh AI mâu thuẫn với `title-thumbnail-rules.md`.
- Thiếu luật đạo đức cho băng ghi âm lúc tổ bay chết.
- Ngưỡng kho tư liệu không có dư.

Lỗi vừa:
- Sai số từ khóa ("mondlandung" khoảng 30k).
- Câu "không có phim tài liệu nào" vượt bằng chứng.
- Phần khán giả ghi [D] nhưng chỉ có 1 điểm dữ liệu.
- Mốc tham chiếu sai cỡ kênh.
- Tỉ lệ góc DACH ghi ba kiểu khác nhau.
- Chỉ nói rõ việc dùng AI ở mô tả.
- Gemini khó duyệt nổi video 27 phút.

## Vòng 3: Gemini 4 (agy, gemini-4-neon-high), trên bản 1, chấm 5,5/10
Trùng phần lớn với vòng 2. Thêm:
- Thiếu Impressum.
- Thiếu bước kiểm Content ID ở chế độ riêng tư.
- Bật nhãn AI cho cả giọng đọc có thể làm khán giả nghi tư liệu gốc bị làm giả.
- Khuôn 10 nhịp cứng có rủi ro bị coi là nội dung rập khuôn.
- Chưa có màn hình kết, danh sách phát, phụ đề CC, cách chèn quảng cáo giữa video.
- Chưa ánh xạ được nhịp kịch bản sang 5 hồi của card-rules.
- Thiếu cách viết quanh tiếng gốc.
- Thiếu khung cho dạng 12-15 phút.

## Đối chiếu bằng vidIQ: chấm mù 10 video (subagent, `dna-validation.md`)
- Checklist kịch bản của bản 1 không dự đoán được view: Spearman -0,08 với view, +0,20 với outlier, n=10.
- Ở Kosmos Archiv, 6 video cùng khuôn có điểm 16-24 nhưng view chênh khoảng 120 lần.
- Đề xuất:
  - Tách thành tầng đạt/trượt và tầng hướng dẫn.
  - Hook cho phép tới khoảng 140 giây.
  - Thêm cổng nhu cầu đề tài.
  - Thêm "đồng hồ người còn sống".
  - Đổi luật "một sự cố" thành "cấm lặp chương".

## Bản 2: các thay đổi chính
- Thêm mục 0 "Điều gì quyết định view": đề tài > đóng gói > kịch bản (sàn chất lượng).
- Thêm nhãn [S] cho tín hiệu mỏng. Hạ các [D] nói quá xuống [S] hoặc [Q].
- Kịch bản chia thành 6.1 đạt/trượt, 6.2 hướng dẫn, 6.3 bốn kiểu cấu trúc xoay vòng, 6.4 viết quanh tiếng gốc, 6.5 bản giao cho dựng.
- Thêm mục 7 đạo đức: không phát âm thanh lúc tổ bay chết, quy tắc bình luận.
- Kho tư liệu phải gấp ít nhất 1,25 lần số phút video cần dùng. Thêm cổng nhu cầu kiểm bằng vidIQ.
- Số chữ đã trừ 60-90 giây không lời.
- Ảnh AI thống nhất với `title-thumbnail-rules.md`. Không dùng AI phục chế tư liệu.
- Nhãn AI: nói rõ giọng tổng hợp trong mô tả và trên hình. Nhãn YouTube bật theo ảnh dựng như thật.
- Thêm mục 12 vận hành: Impressum, kiểm Content ID ở chế độ riêng tư, nhật ký tập, lịch sản xuất. Thêm mục 14 rủi ro chính sách.
- Cổng xét có ngưỡng tạm và nhóm đối chứng bắt buộc (3 tập dài + 2 tập ngắn).
- Trụ cột cộng đủ 100% (A 40, B 30, D 30). DACH là lớp phủ khoảng 1/3 số tập.
- Sửa số từ khóa, số tham chiếu và phiên bản title rules (v4.2).

## Vòng 4: Gemini 4, trên bản 2, chấm 7,0/10
- Lượt chạy đầu bị chặn quyền đọc file ở chế độ không tương tác. Lượt sau đưa nội dung file thẳng vào lời nhắc.
- 9 lỗi nặng cũ: 6 đã sửa, 3 sửa một phần (nhãn [D], nhãn AI cho giọng, cổng xét).
- Lỗi mới:
  - Impressum phải có từ tập 1, không đợi lúc bật kiếm tiền.
  - Mục đóng gói nói như nhân quả trong khi chỉ là tương quan.
  - Hiểu ngược lời khán giả về việc nói rõ dùng AI. Họ muốn nói bằng lời từ trước; chỉ chèn chữ nhỏ trên hình là chưa đủ.
  - Khi Gemini duyệt từng đoạn rời thì không bắt được lỗi lặp chương cách xa nhau.
  - Cổng nhu cầu quá lỏng.
  - Cổng xét định dạng lẫn hiệu ứng đề tài với độ dài.
  - Màn hình kết của tập 1 chưa có đích dẫn.
  - Khoảng trừ thời gian không lời hơi chặt.
  - Còn 6 nhãn [D] vượt dữ liệu.
- Claude đã kiểm từng nhận xét với file gốc: lời trích khán giả và các nhãn [D] đều đúng như Gemini nói.

## Bản 2.1 (sửa sau vòng 4)
- Hạ nhãn xuống [S]: đóng gói, kịch bản là sàn, người tin Mặt Trăng giả, bằng chứng trụ cột D, gỡ huyền thoại, vị trí cú lật.
- Sửa câu "13 kênh" thành "86 video ở 6 kênh".
- Nói rõ giọng tổng hợp bằng lời ngay sau hook, thêm chữ trên hình và một dòng trong mô tả.
- Impressum trước khi công khai tập 1.
- Gemini nhận kèm toàn bộ kịch bản khi duyệt từng đoạn. Người viết tự kiểm lặp chương và lời hứa của tiêu đề trên toàn kịch bản.
- Cổng nhu cầu: ít nhất 2 video vượt trội ở 2 kênh khác nhau (không tính kênh AI giật tít). Bão hòa nếu quá 3 video cùng góc kể trong 6 tháng.
- Cổng xét: thêm tổng giờ xem. Ít nhất 1 tập ngắn thuộc trụ cột A hoặc B. Ghi rõ n=5 chỉ là tín hiệu hướng.
- Trừ 2-2,5 phút không lời. Số chữ: 3.200 / 3.500 / 3.850.
- Màn hình kết có phương án khi chưa có tập cùng trụ cột.

## Còn lại sau bản 2.1
Các điểm đã biết, chờ Sếp hoặc chờ làm thật:
- Chọn giọng đọc.
- Thông tin Impressum.
- Nhạc nền, giấy phép font, bộ mẫu Remotion.
- Ngân sách thẻ cho dạng dài.
- Sửa `AGENTS.md` và `channel-page.md` nếu duyệt dạng dài.
- Đo tốc độ đọc thật của Konrad.
- Kiểm chính sách nhãn AI của YouTube ngay trước tập 1.

## Bản 3 và 3.1: mục 6 viết lại theo video tham chiếu (Sếp yêu cầu)
- Mổ giọng văn video Nhện của Sternenakte (`5gGPCWzLWMQ`, 679k): `style-reference-spinne.md`.
  - Số đo bằng Python trên transcript lấy qua vidIQ: 126 chữ/phút, câu trung bình 8,6 chữ, 28% câu ≤5 chữ, 4-5 câu hỏi, khoảng 20 cú rẽ (35-40 giây một cú).
- **Vòng QC 6, Gemini 4, chấm mục 6 bản 3: 6,5/10.**
  - Đếm sai cú rẽ và điệp khúc. Gán "nicht… sondern" sai chỗ.
  - Đặt nhiều định mức vi mô và định mức dạng dài không có căn cứ.
  - Số kết thúc giả mâu thuẫn giữa 6.3 và 6.4. Câu nói rõ giọng AI chưa có vị trí.
  - Rủi ro thành "Sternenakte bản dài". Thiếu đoạn mẫu riêng. Thiếu ngoại lệ cho đề thảm họa. Trích tiếng Đức thiếu nghĩa tiếng Việt.
- Đã sửa:
  - Thêm 6.0 bản sắc riêng (giọng điều tra quanh "nhân chứng", tức tiếng và tài liệu gốc).
  - Mở rộng danh sách khuôn cú pháp cấm chép.
  - Số đo thành "khoảng tham chiếu", số cho dạng dài gắn [T].
  - Gộp các mốc chung cho mọi kiểu cấu trúc, thêm ngoại lệ K1. Thêm đoạn mẫu Apollo 13 tự viết. Thêm nghĩa tiếng Việt cho trích dẫn tiếng Đức.
- **Vòng QC 7, Gemini 4, chấm mục 6 bản 3.1: 8,0/10.**
  - Còn: vị trí câu nói rõ giọng AI lệch giữa 6.3 và mục 11; script đếm cú rẽ chỉ bắt từ đứng đầu câu.
  - Đoạn mẫu: "một công tắc, nổ ngay" sai thực tế (nổ khoảng 93 giây sau), chưa nói ai đang nói, nên ghi giờ Houston.
  - Đã sửa hết các điểm trên.

## Chuyển sang mô hình 3 tầng (Sếp chốt 2026-12-04)
- Hiến pháp 4.0 (`docs/channel-dna.md`), sổ tay tay nghề 1.0 (`docs/craft-playbook.md`), la bàn đề tài 1.0 (`docs/topic-compass.md`). DNA 3.1 lưu ở `channel-dna-v3.1-luu.md`.
- **Vòng QC 8, Gemini 4, chấm 7,5/10** về mức đúng tinh thần Sếp. Các lỗi nêu ra:
  - Hiến pháp còn lẫn tay nghề và quy trình (giọng điều tra, 3 cách nói rõ AI, Content ID, giọng Konrad).
  - Tên tầng lệch với cách gọi của Sếp.
  - Bảng mốc 25-30 phút hở đoạn 60-65% và có các mốc chồng nhau.
  - La bàn: luật "sóng ≤3 ngày" mâu thuẫn với cơ chế lùi khung.
  - Còn vài chỗ đọc như đã chốt đề (đề Laika/Skylab/Apollo 13 trong mục "đang chờ", "tập Apollo").
  - `card-rules.md` lệch với hiến pháp về nhãn ảnh AI và có mâu thuẫn ngân sách thẻ.
- Đã sửa tất cả, trừ hai việc:
  - `card-rules.md` cần Sếp duyệt.
  - Luật video thật từ 80% và độ dài 25-30 phút vẫn giữ trong hiến pháp, vì đó là quyết định của Sếp, dù Gemini đề nghị chuyển xuống sổ tay.

## Hiến pháp 4.2, sổ tay 1.4, la bàn 1.4 (Sếp yêu cầu: Opus soát, rồi nâng cấp theo Gemini)
- **Opus tự soát**:
  - Hiến pháp thêm Điều 8 (vai trò) và Điều 9 (bảng kiểm trước khi đăng).
  - Ưu tiên số liệu của kênh mình khi đã có từ 5 tập.
  - Sổ tay: thêm hồ sơ khán giả, A.10 (cái chết và đề Quốc xã, phần bị rơi khi tách tầng), quản lý bình luận, các bước Sếp chọn đề và duyệt ý.
  - La bàn: thêm thời điểm chạy và từ khóa cho ngách lân cận.
- **Gemini vòng 1**: hiến pháp 8,5 / sổ tay 8,3 / la bàn 8,0 / đồng bộ 7,2. Đưa 12 nâng cấp.
  - Đã làm #3, #4, #6-#12.
  - #1-#2 (`card-rules.md`) chờ Sếp theo luật 10.
  - #5 (đánh số lại luật `AGENTS.md`) không làm.
- **Gemini vòng 2**: hiến pháp 9,3 / sổ tay 9,0 / la bàn 9,2 / đồng bộ 8,9. Chỉ ra 4 lỗi nhỏ mới, đã vá hết:
  - `footage-sources.md` trong `AGENTS.md`.
  - Thứ tự bước kiểm kê kho tư liệu.
  - Mốc Kết thành 96-100%.
  - Điều 9 #10, và nhánh bằng chứng cho sóng đoán trước.
