# Quyết định

## Đã chốt
- 2026-12-03: Sếp chốt ngách Raumfahrt-Geschichte. Mở dự án `8. niche Raumfahrt` (tên tạm). Trong Orca, repo đặt tên 2.10 vì 2.8 là repo Nghiên cứu chung và 2.9 dành cho Marken.
- 2026-12-03: Video tư liệu là ưu tiên số 1. Cắt một nguồn thành nhiều cảnh, hạn chế lặp (Sếp yêu cầu sau khi xem video thử bản 1-3, "như slide trình chiếu").
- 2026-12-03: Ảnh minh họa AI tạo qua 9router.
- 2026-12-03: Quy tắc thẻ trên hình theo `card-rules.md` (5 tiêu chí đắt giá, ngân sách, mỗi hồi tối đa 1 thẻ, thẻ không chép lời đọc).
- 2026-12-03: Giọng Konrad + `eleven_v3` (Gemini 4 chấm cao nhất trong 3 giọng × 3 model, xem nghiên cứu giọng ở repo Nghiên cứu chung `reports/2026-12-03-giong-mau/`).

- 2026-12-04: Sếp duyệt **nguyên tắc tiêu đề và thumbnail** `docs/title-thumbnail-rules.md` v4.2.
  - Căn cứ: 45 video trên 100k view, so sánh thắng thua trong 6 kênh, 6 lần đổi tiêu đề hoặc thumbnail. QC 2 chu kỳ: v3.1 được 8,0/8,7; v4.2 được 8,0/8,4 (Opus/Gemini).
  - Điểm chính:
    - Chọn góc trước khi đóng gói. Áp cho 30 tập đầu: có tên neo lớn, móc DACH gắn biến cố, hoặc thiên thể quen thuộc kèm tư liệu hiếm.
    - Có 9 khuôn tiêu đề, chỉ được lặp sau 2 tập khác khuôn.
    - Thumbnail dùng ảnh lưu trữ thật, chữ trắng và xanh băng, nhãn thời điểm font Menlo, 3 bố cục xoay vòng.
    - Điểm vidIQ dưới 80 thì sửa, từ 85 thì dừng. Điểm này không đoán được view.
    - Câu trích thật chỉ dùng làm móc khi biến cố không có người chết.
  - Đổi file này phải hỏi Sếp.
- 2026-12-04: Sếp duyệt thêm **khuôn tiêu đề K10** `[Tên] [năm]: [thành tựu] – dann [biến cố]` (treo tình huống) vào `title-thumbnail-rules.md`, thành v4.3. Không dùng K10 cho đề có người chết.
- 2026-12-04: Sếp chốt quy trình đóng gói 3 giai đoạn, dùng skill `dong-goi`:
  1. Trước khi viết kịch bản: chốt góc kể, tiêu đề và ý thumbnail, xuất "phiếu lời hứa".
  2. Sau khi dựng: dựng thumbnail thật.
  3. Sau khi đăng: sửa theo mục 2.4.

  Đã sửa câu tương ứng ở `channel-dna.md` mục 10 và trong lịch sản xuất.
- 2026-12-04: Sếp chốt tên kênh **Raumzeugen** (nhân chứng vũ trụ), handle `@raumzeugen`. vidIQ không thấy kênh trùng. Điểm chấm: Opus 5.5 8,13, Gemini 4 7,31. Erdaufgang (Trái Đất mọc) được cả hai chấm cao hơn (8,56 và 8,63), nhưng Sếp chọn Raumzeugen vì tên nói chung được cho cả chủ đề vũ trụ. Rủi ro: dễ đọc nhầm thành "Trauzeugen" (phù dâu, phù rể), nên mô tả và banner phải nói rõ "Raumfahrt". Mô tả và từ khóa kênh ở `docs/channel-page.md`.

- 2026-12-04: Sếp duyệt **DNA kênh** `docs/channel-dna.md` bản 3.1 và đưa vào nguyên tắc kênh (`AGENTS.md`).
  - Căn cứ: thư mục `research/niche-dna-2026-12-04/`:
    - 12 kịch bản mổ từ 9 kênh.
    - Khoảng 400 video dài từ 13 kênh.
    - 13 cụm đề.
    - Chấm mù 10 video bằng vidIQ.
  - QC 7 vòng: tự soát, người soát độc lập 5/10, Gemini 5,5 → 7,0, mục 6 được 6,5 → 8,0.
  - Điểm chính:
    - Đề tài và đóng gói quyết định view nhiều hơn kịch bản. Chấm mù cho thấy điểm kịch bản không dự đoán được view (n=10).
    - Chọn đề qua bộ lọc 5 điều kiện và cổng nhu cầu kiểm bằng vidIQ.
    - Dạng chính đang thử là 25-30 phút, có dạng ngắn 12-15 phút làm đối chứng. Xét lại sau 3 tập dài và 2 tập ngắn theo ngưỡng ở mục 13.
    - **Chuẩn tay nghề kịch bản** lấy từ video nhiều view nhất của Sternenakte ("Spinne ins All", 679k):
      - Thì hiện tại kể chuyện, câu trung bình 8-10 chữ.
      - Thang câu hỏi, cú rẽ khoảng 30-60 giây một lần.
      - Không chép câu chữ và khuôn câu.
      - Bản sắc riêng: giọng điều tra quanh "nhân chứng" (tiếng và tài liệu gốc).
    - Có 4 kiểu cấu trúc xoay vòng (K1-K4) và tầng đạt/trượt bắt buộc.
    - Không phát âm thanh lúc tổ bay tử nạn. Nói rõ giọng tổng hợp bằng lời, trên hình và trong mô tả. Impressum từ tập 1.
  - Đổi file này phải hỏi Sếp.
- 2026-12-04: Sếp chốt **mô hình 3 tầng**, thay DNA 3.1:
  - **Tầng 1, hiến pháp** `docs/channel-dna.md` 4.0: lời hứa, giá trị, luật bất biến, vùng tự do sáng tạo. Các luật chuyên đề (tiêu đề và thumbnail, thẻ, nguồn tư liệu) là phụ lục của hiến pháp. Hiến pháp quy định điều kênh hứa và điều không được làm, không quy định cách sáng tạo.
  - **Tầng 2, sổ tay tay nghề** `docs/craft-playbook.md`:
    - Mặc định là tuân theo tay nghề đã tổng hợp từ các video tham chiếu dài 12-40 phút, cho dạng 25-30 phút.
    - Làm khác thì phải có bằng chứng (vidIQ khi lấy được dữ liệu), hoặc khai báo thí nghiệm có kiểm soát.
    - Sếp sẽ phản hồi bằng view thực tế của các kênh.
  - **Tầng 3, la bàn đề tài** `docs/topic-compass.md`:
    - Bám sóng mới nhất và nóng nhất, sóng còn trong 3 ngày lúc bắt đầu làm.
    - Quét theo thứ tự 1 ngày → 3 ngày → 1 tuần → 2 tuần → 1 tháng.
    - Kết hợp sóng ngoài ngách khi được.
    - Mỗi đề xuất có xếp hạng và giải thích rõ sóng đang bám. Tiêu đề theo luật riêng.
  - **Ảnh AI** được dùng khi không tìm được tư liệu, trong phần khoảng 20% không phải video, luôn có chữ nhỏ "KI-Illustration" ở góc màn hình.
  - **Tốc độ sản xuất**: nhắm 2-4 ngày cho một tập 25-30 phút.
  - **Chưa chọn đề nào.** Mọi vùng đề và ví dụ chỉ là định hướng.

- 2026-12-04: Sếp duyệt **hiến pháp 4.2** (sổ tay tay nghề 1.4, la bàn đề tài 1.4) và bản sửa **`card-rules.md`**:
  - Ngân sách thẻ cho video 25-30 phút: tối đa khoảng 18 thẻ, mỗi chương tối đa 2 thẻ, cách nhau ít nhất 30 giây.
  - Video 10-12 phút: mỗi hồi tối đa 2 thẻ, để sửa mâu thuẫn với ngân sách 10 thẻ.
  - Tên chương, chữ báo giọng tổng hợp, các nhãn và phụ đề tiếng gốc không tính vào ngân sách.
  - Mọi ảnh AI luôn có nhãn "KI-Illustration".
  - QC: Opus tự soát, Gemini chấm 2 vòng (hiến pháp 9,3; sổ tay 9,0; la bàn 9,2; đồng bộ 8,9), rồi vá các lỗi còn lại.

- 2026-12-04: Sếp duyệt **phong cách dựng B** sau bản test Apollo 13 (`research/apollo13-test/ket-qua.md`) và **bỏ mọi chữ ghi AI trên hình** (hiến pháp 4.3, sổ tay 1.5):
  - Bỏ nhãn "KI-Illustration" và chữ "Erzählstimme: KI-generiert/synthetisch" trên hình. Minh bạch về AI chuyển sang câu nói ở đầu tập, dòng trong mô tả video, và nhãn nội dung tổng hợp của YouTube khi chính sách yêu cầu.
  - Phong cách B thành mặc định ở sổ tay B.1-B.3: tư liệu là nền, sa bàn giải thích cơ chế, tiếng gốc làm điểm ngắt nhịp, nhạc tự hạ theo giọng và tắt đúng lúc, SFX gắn với cảnh.
  - Nhạc: YouTube Audio Library (Sếp chốt).
  - Sau đó Sếp chốt **bỏ cả chữ "KI-Illustration" trên thumbnail**: `title-thumbnail-rules.md` lên v4.4, sửa skill `dong-goi` theo.
  - Thay dòng "Ảnh AI … luôn có chữ nhỏ KI-Illustration" ở các mục trên.

- 2026-12-04: Sếp duyệt **độ dài 15-30 phút, mức chuẩn khoảng 22-26 phút** (hiến pháp 4.4, sổ tay 1.6, la bàn 1.5, `card-rules.md`):
  - Chất liệu của chuyện quyết định độ dài. Độ dài chốt từ lúc đề xuất đề, kèm số bậc câu hỏi.
  - 3 nhóm:
    - 15-20 phút: chi tiết lạ, một thí nghiệm, sóng nóng; 4-5 bậc câu hỏi.
    - 22-26 phút (chuẩn): sự cố có nhân vật và điều tra; 6-7 bậc.
    - 27-30 phút: chuyện lớn, kho tư liệu dày; 8-9 bậc.
  - Căn cứ [S]: nhóm 24-31 phút có view gấp 1,27-1,36 lần trung vị kênh (mẫu 13 kênh). Hit lớn nhất của ngách lại dài 9-13 phút. Sau khoảng 8-10 tập, so tổng giờ xem và view/ngày theo nhóm rồi chỉnh.
  - Ngân sách thẻ: video 15-20 phút tối đa khoảng 13 thẻ, video 22-30 phút tối đa khoảng 18 thẻ.
  - Thay độ dài "25-30 phút" ở các mục trên.

## Đang chờ
- Giọng đọc: giữ Konrad (đang áp dụng, có nói rõ là giọng tổng hợp) hay thuê người đọc tiếng Đức cho dạng dài.
- Thông tin pháp nhân cho Impressum.
- Bản 5 video Laika theo quy tắc thẻ mới, hoặc làm video thử với một đề Sếp chọn từ la bàn.
- Nguồn nhạc nền, giấy phép font, bộ mẫu Remotion.
