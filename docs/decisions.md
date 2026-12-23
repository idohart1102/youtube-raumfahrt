# Quyết định

## Cách đọc
Quyết định ghi theo thứ tự thời gian. **Quyết định sau thay quyết định trước** khi cùng nói về một việc. Bảng hiện hành luôn nằm trong hiến pháp (`channel-dna.md`), sổ tay, la bàn và các file luật, không nằm ở các dòng cũ dưới đây. Các dòng đã bị thay có nhãn "(đã thay)".

## Đã chốt
- 2026-12-03: Sếp chốt ngách Raumfahrt-Geschichte. Mở dự án `8. niche Raumfahrt` (tên tạm). Trong Orca, repo đặt tên 2.10 vì 2.8 là repo Nghiên cứu chung và 2.9 dành cho Marken.
- 2026-12-03: Video tư liệu là ưu tiên số 1. Cắt một nguồn thành nhiều cảnh, hạn chế lặp (Sếp yêu cầu sau khi xem video thử bản 1-3, "như slide trình chiếu").
- 2026-12-03: Ảnh minh họa AI tạo qua 9router.
- 2026-12-03: Quy tắc thẻ trên hình theo `card-rules.md` (5 tiêu chí đắt giá, ngân sách, mỗi hồi tối đa 1 thẻ, thẻ không chép lời đọc). (đã thay: ngân sách và mật độ theo nhóm độ dài, 2026-12-04)
- 2026-12-03: Giọng Konrad + `eleven_v3` (Gemini 4 chấm cao nhất trong 3 giọng × 3 model, xem nghiên cứu giọng ở repo Nghiên cứu chung `reports/2026-12-03-giong-mau/`).

- 2026-12-04: Sếp duyệt **nguyên tắc tiêu đề và thumbnail** `docs/title-thumbnail-rules.md` v4.2.
  - Căn cứ: 45 video trên 100k view, so sánh thắng thua trong 6 kênh, 6 lần đổi tiêu đề hoặc thumbnail. QC 2 chu kỳ: v3.1 được 8,0/8,7; v4.2 được 8,0/8,4 (Opus/Gemini).
  - Điểm chính:
    - Chọn góc trước khi đóng gói. Áp cho 30 tập đầu: có tên neo lớn, móc DACH gắn biến cố, hoặc thiên thể quen thuộc kèm tư liệu hiếm.
    - Có 9 khuôn tiêu đề, chỉ được lặp sau 2 tập khác khuôn.
    - Thumbnail dùng ảnh lưu trữ thật, chữ trắng và xanh băng, nhãn thời điểm font Menlo (đã thay: IBM Plex Mono, 2026-12-04), 3 bố cục xoay vòng.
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

- 2026-12-04 (đã thay từ E014 bằng chuẩn 12-16 phút, 2026-12-23): Sếp duyệt **độ dài 15-30 phút, mức chuẩn khoảng 22-26 phút** (hiến pháp 4.4, sổ tay 1.6, la bàn 1.5, `card-rules.md`):
  - Chất liệu của chuyện quyết định độ dài. Độ dài chốt từ lúc đề xuất đề, kèm số bậc câu hỏi.
  - 3 nhóm:
    - 15-20 phút: chi tiết lạ, một thí nghiệm, sóng nóng; 4-5 bậc câu hỏi.
    - 22-26 phút (chuẩn): sự cố có nhân vật và điều tra; 6-7 bậc.
    - 27-30 phút: chuyện lớn, kho tư liệu dày; 8-9 bậc.
  - Căn cứ [S]: nhóm 24-31 phút có view gấp 1,27-1,36 lần trung vị kênh (mẫu 13 kênh). Hit lớn nhất của ngách lại dài 9-13 phút. Sau khoảng 8-10 tập, so tổng giờ xem và view/ngày theo nhóm rồi chỉnh.
  - Ngân sách thẻ: video 15-20 phút tối đa khoảng 13 thẻ, video 22-30 phút tối đa khoảng 18 thẻ.
  - Thay độ dài "25-30 phút" ở các mục trên.

- 2026-12-04: Sếp chốt sau **rà soát tổng thể** (`research/audit-2026-12-04/tong-ra-soat.md`), thành hiến pháp 4.5, sổ tay 1.9, la bàn 1.6:
  1. **Impressum**: bỏ khỏi quy trình sản xuất, Sếp tự xử lý ở cấp tài khoản.
  2. **Ảnh AI**:
     - Ảnh AI **trông như ảnh thật** trong video có nhãn nhỏ "KI-Illustration" ở góc màn hình, độ mờ khoảng 70%.
     - Ảnh AI kiểu minh họa không cần nhãn.
     - Thumbnail không ghi nhãn.
     - Luôn nói rõ trong mô tả.
     - Điều này thay quyết định "bỏ mọi chữ ghi AI trên hình" cùng ngày ở trên.
  3. **Giấy phép CC BY-SA**: giữ như luật hiện hành.
  4. **Font video**: Google Fonts, giấy phép OFL. Barlow Condensed cho tên chương; IBM Plex Sans, Mono, Serif cho thẻ, nhãn và lời trích. Nhãn thumbnail đổi từ Menlo sang IBM Plex Mono.
  5. **Cổng duyệt**: quy định sau, cùng trình tạo video nhiều agent (mỗi agent một model).
  6. **Sản lượng và kho**:
     - Nhắm khoảng 1 tập/ngày.
     - Video vào kho kèm gói đăng. Sếp lấy ra, chọn 1 trong 2-3 kênh của ngách và lịch đăng.
     - Video và metadata trung lập về kênh (chỗ `[KANAL]`).
     - Mỗi video chỉ đăng trên một kênh.
     - Sổ kho ở `docs/kho.md`. Mã tập dạng `E001-<đề>`.
  7. **Tài sản kênh**: làm lại logo và banner. Kênh 1 là Raumzeugen.
  8. **Shorts**: chưa làm.
  9. **Hết credit vidIQ**: báo Sếp xác nhận có bỏ qua bước được không, không tự bỏ qua.
  10. **Duyệt tiếng Đức**: không có người bản ngữ. Gemini 4 Neon nghe lại và duyệt.
  11. **Giọng đọc**: giữ Konrad như đã duyệt.
  - Không làm video thí điểm.

- 2026-12-04: Sếp duyệt **bộ máy nhiều agent bản 4** (nay là `docs/pipeline.md`). Học cách phối hợp từ niche AI Story; luật Raumfahrt giữ nguyên.
  - Bản 1-3 qua QC 3 vòng bằng Gemini 4 Neon High (7,0 → 8,5 → 9,2). Bản 4 gộp các điều chỉnh của Sếp.
  - **Opus 5.5 giữ 7 khâu cốt lõi**: lọc đề, đóng gói giai đoạn 1, brief, kịch bản, kế hoạch cảnh, thumbnail và metadata, chốt cuối (có chốt mắt các điểm then chốt).
  - **Gemini 4 Neon High giữ 4 cổng tiếng Đức**: kịch bản, giọng (máy so Whisper với kịch bản trước), từng chương bản nháp, bản cuối.
  - **GPT 6.2 sol soi toàn bộ hình**.
  - **Sonnet kéo số vidIQ**, vì vidIQ chỉ nối vào Claude. Bước 1 bắt buộc có số vidIQ; hết credit thì dừng, nhắn Sếp.
  - **Bốn lớp chặn trước bản cuối**: kiểm kế hoạch, ảnh ghép từng cảnh, nháp theo chương, ghép bản cuối từ cache. Hình render theo cảnh, âm thanh trộn liền cả tập; không render lại cả tập.
  - Bước Neon High lỗi thì dừng, báo Sếp, không đổi model.
- 2026-12-04: Bản thử Laika (Gemini chấm 7,0/10) và Apollo 13 (phong cách B, 8,5/10; chi tiết sổ tay B, research/apollo13-test/ket-qua.md).

- 2026-12-05: Sếp trả lời rà soát lần 2 (`research/audit-2026-12-04/lan-2-tong-hop.md`); Opus dựng tầng thực thi và chạy thử trọn đường ống trên tập giả.
  1. **Tầng thực thi do Claude làm**: bộ mẫu Remotion dùng chung `core/remotion/`, 18 script ở `core/scripts/`, 10 skill, tài liệu QC. Xem `docs/pipeline.md` mục 7.
  2. **Cổng duyệt của Sếp** (Sếp giao Opus đề xuất): Sếp chỉ chặn ở bước chọn đề kèm kênh đích, ở cờ dừng `can_sep`, và khi hết credit vidIQ. Phiếu lời hứa và bản lược tiếng Việt gửi Sếp đọc, không chặn. Chi tiết ở `docs/pipeline.md` mục 0. Sếp đổi lúc nào cũng được.
  3. **Tiêu đề và thumbnail đi theo video.** Luật xoay vòng (khuôn tiêu đề, bố cục) và mốc "10 tập đầu", "30 tập đầu" tính **theo từng kênh**, tức theo bộ áo.
  4. **Ảnh AI**: không tìm được tư liệu thật thì tạo ảnh AI, nhưng phải căn cứ tri thức và hình ảnh thực tế (ảnh tham chiếu thật cộng `facts.md`). Hiến pháp 4.6 Điều 3 mục 3.
  5. **Drive**: tập render xong thì lên `Youtube/10 Raumfahrt (Raumzeugen)/Kho` (đã tạo), giữ trên máy 12 giờ rồi xóa media. Tập đã đăng chuyển sang `Đã đăng/<kênh>`.
  6. **Hết credit vidIQ: nhắn Sếp nâng gói.** Thay quyết định ngày 2026-12-04 mục 9 ("báo Sếp xác nhận có bỏ qua được không").
  7. **Nhạc**: Audio Library không có API. Sếp chốt tải trên YouTube qua Chrome, không cần đúng kênh Raumzeugen. Studio vẫn cần một tài khoản có kênh (kênh nào cũng được). Chrome hiện chưa có kênh (`docs/music-library.md`).
  8. **Tập 1**: chưa bàn ở phiên này.
  9. **Giọng Konrad** sau 2 vòng nghe mù của Neon High: `eleven_multilingual_v2`, stability 0,45, similarity 0,8, style 0,15, speed 1,0, khoảng 130 chữ/phút (`docs/voice-konrad.md`). Thay `eleven_v3` của ngày 2026-12-03.
  10. **Số liệu sau đăng**: Sếp tự xem Analytics và phản hồi.
  11. **Mỗi kênh một bộ áo riêng** (`docs/bo-ao.md`, hiến pháp 4.6 Điều 7a). Kênh đích chốt lúc chọn đề.
  12. **Dọn phần gây nhiễu**:
      - Gỡ bản nháp bộ máy v1-v3 và các vòng QC của chúng.
      - Gỡ mã dựng thử `pilot/` (bộ mẫu `core/remotion/` đã thay thế; kết quả thử còn ở `research/`).
      - Gỡ bản lưu DNA 3.1.
      - Tất cả vẫn xem lại được trong lịch sử Git.
  13. **Chuẩn file xuất theo khuyến nghị YouTube cho 1080p** (Sếp chốt 2026-12-05):
      - Hình: H.264 High, 2 B-frame, GOP đóng nửa giây, VBR 8 Mbps (khoảng 1,5 GB cho tập 25 phút), BT.709.
      - Âm: AAC-LC 48 kHz stereo, đặt 384 kbps.
      - File: MP4, moov ở đầu, không edit list.
      - Thay mức 16 Mbps lấy theo AI Story. `render.py` kiểm từng mục.

- 2026-12-05: **Sếp duyệt bảng sửa luật tầng 1** (`research/audit-2026-12-04/de-xuat-sua-luat-2026-12-05.md`), sau 3 vòng QC độc lập của tầng thực thi:
  - Hiến pháp 4.6:
    - Ảnh AI bám tham chiếu thật.
    - Mỗi kênh một bộ áo; kênh đích chốt lúc chọn đề; Sếp chọn lịch đăng trên kênh đã định.
    - Claude phân tích số liệu Sếp đưa.
  - `title-thumbnail-rules.md` v4.5:
    - Xoay vòng và các mốc "N tập đầu" tính theo từng kênh, theo thứ tự chốt tiêu đề (sửa sau đăng tính theo thứ tự đăng).
    - Màu và font thumbnail theo bộ áo.
    - vidIQ ≥ 80 bắt buộc; hết credit thì nhắn Sếp nâng gói.
  - `card-rules.md`: mã màu theo bộ áo, nghĩa của màu giữ chung.
  - Chuẩn file xuất theo khuyến nghị YouTube 1080p (đã ghi ở mục 13 phía trên).

- 2026-12-05: **Sếp giao MrBeast điều phối Raumfahrt** (MrBeast là bot quản lý studio trong Orca).
  - Sếp chỉ duyệt **chủ đề** và **tiêu đề** từng video. Agent gửi phương án cho MrBeast, MrBeast trình Sếp. Không chốt khi chưa có duyệt.
  - MrBeast quyết thay Sếp mọi việc khác: kênh đích, thumbnail (thay từ 2026-12-06: Sếp chọn thumbnail, luật v5.0, mục cuối "Đã chốt"), cờ dừng `can_sep`, sửa luật, hiến pháp và quyết định trong file này, commit, push GitHub.
  - Chi tiêu không giới hạn (TTS, ảnh AI, vidIQ). Hết credit thì báo MrBeast, không dừng chờ Sếp. Thay các dòng "hết credit vidIQ thì nhắn Sếp nâng gói" phía trên.
  - Đăng video vẫn do Sếp, chưa giao.
  - Mọi việc Raumfahrt đi qua MrBeast; Sếp không mở phiên trực tiếp nữa. Agent dừng ở cổng nào thì báo MrBeast.
  - Đã sửa: `AGENTS.md` (mục "Ai điều phối, Sếp ở đâu", luật cứng 10), `docs/pipeline.md` mục 0, la bàn 1.9, `title-thumbnail-rules.md`, sổ tay, `qc-checklist.md`, hiến pháp mục 6 (báo MrBeast), các skill. Chuỗi báo lỗi trong `core/scripts` còn ghi "báo Sếp", sửa ở cửa sổ sửa code kế tiếp; hiểu là báo MrBeast.

- 2026-12-05: **Sếp chốt bỏ câu nói rõ giọng tổng hợp trong video, từ E002** (qua MrBeast).
  - Từ E002, lời đọc và chữ trên hình không nhắc giọng kể là giọng máy hoặc AI. E001 giữ nguyên câu đã có.
  - Vẫn giữ: dòng minh bạch trong mô tả video, nhãn nội dung tổng hợp của YouTube khi đăng (ô tick lúc tải lên). (Phần "giữ nhãn KI-Illustration, vẫn nói rõ ảnh AI" đã thay bởi quyết định ngay dưới.)
  - Thay các dòng cũ: "Nói rõ giọng tổng hợp bằng lời" (2026-12-04) và hiến pháp 4.6 Điều 3 mục 9.
  - Đã sửa: hiến pháp 4.7 (Điều 1 mục 3, Điều 3 mục 9, bảng Điều 9 dòng 9), `AGENTS.md` luật cứng 12, sổ tay 1.12, `qc-checklist.md`, `review-brief.md`, `pipeline.md`, skill `viet-kich-ban`.
  - Chưa sửa (khóa code tới khi E001 signoff, ghi ở `episodes/E002_starfish-prime-1962/HANDOFF.md`): `core/scripts/script_check.py` (đang đòi câu này, lỗi chặn), `core/templates/episode/script.de.md`, `core/templates/briefs/qc-script.md` tiêu chí 7, `qc-final.md`. Tạm thời: Opus ghi ngoại lệ cổng `script-machine`, chấm `qc-script` kèm `--note`.

- 2026-12-05: **Sếp chốt bỏ mọi câu và nhãn báo AI trong video, từ E002** (qua MrBeast; bổ sung quyết định trên).
  - Lời đọc, chữ trên hình, nhãn trên hình: không còn bất kỳ câu hay nhãn nào báo AI, kể cả câu báo ảnh AI và nhãn "KI-Illustration". E001 giữ nguyên.
  - Việc dùng AI (giọng, ảnh) chỉ ghi ở dòng minh bạch trong mô tả video. Ô nhãn nội dung tổng hợp của YouTube khi đăng vẫn giữ (luật nền tảng, không hiện trong nội dung).
  - Nhãn "Symbolbild" (tư liệu thật không đúng vật hoặc năm) vẫn giữ: đó là luật đúng thời đại, không phải nhãn AI.
  - Thay: hiến pháp 4.5 và 4.7 phần nhãn "KI-Illustration"; các dòng "ảnh AI trông như thật có nhãn KI-Illustration" ở trên.
  - Đã sửa: hiến pháp 4.8 (Điều 3 mục 3, 9; bảng Điều 9 dòng 9), `AGENTS.md` (mục Ảnh AI, luật cứng 12), sổ tay 1.13 (A.9, B.1), `card-rules.md`, `pipeline.md`, `footage-sources.md`, `bo-ao.md`, `review-brief.md`, `qc-checklist.md`, skill `viet-kich-ban`.
  - Chưa sửa (khóa code tới khi E001 signoff, ghi ở `episodes/E002_starfish-prime-1962/HANDOFF.md`): bộ mẫu dựng in nhãn "KI-Illustration" (`core/remotion` Labels, Episode, `timeline.py` gán `label: ki`), `plan_lint.py` đòi nhãn ki cho ảnh photoreal, `script_check.py` đòi câu báo ảnh AI, `gpt_review.py`, `contact_sheet.py`, các tờ brief và mẫu tập.

- 2026-12-05: **E001 qua 3 cổng bằng ngoại lệ Sếp quyết** (MrBeast chuyển lời; Sếp tự chạy lệnh cho 2 cổng Neon).
  - `chapter:ch08` ở 80 điểm (gắn bản 41037aa9094f): còn lỗi thiếu ảnh Margaret Hamilton có giấy phép rõ (luật cứng 2), không phải lỗi dựng. Đã tìm ảnh NASA tự ghi credit "NASA" trong 20 phút, không có.
  - `final` ở 84,3 điểm (gắn bản 4a41e433696e): Sếp chấp nhận tập 1 như hiện tại, không sửa chương 0-2.
  - `vs-reference` 67,3 điểm: Opus ghi ngoại lệ thường theo quyết định trên.
  - Công cụ mới: `status.py override --by sep`. Chỉ dùng cho cổng Neon High khi Sếp quyết. Lý do phải có "Sếp quyết". Chỉ gắn bản đã chấm ở lượt cuối (in_sha khớp). Sửa bản sau đó thì ngoại lệ mất hiệu lực.
  - Bài học cho tập sau ở `docs/error-log.md` mục 39-44.
  - Tên video trong kho giống tiêu đề, ":" đổi thành " –" (`deliver.py`, Sếp yêu cầu).

- 2026-12-05: **Sếp chốt bỏ nhãn "Symbolbild" trên hình, từ E002** (sau khi xem E001; MrBeast chuyển lời).
  - Không có thẻ "Symbolbild" hay bất kỳ nhãn ảnh minh họa, ảnh tượng trưng nào trên hình video.
  - Vẫn giữ việc chọn hình đúng thời đại. Hình đứng thay (đúng loại, khác vật hoặc năm) khai nội bộ `stand_in` trong `edl.json`; `plan_lint` đòi khi năm tư liệu khác năm sự kiện. Lời đoạn đó không khẳng định hình là chính sự kiện; cổng chương soi điểm này. Tính chất ảnh ghi trong nhật ký tập và mô tả khi cần.
  - E001 giữ bản cũ qua cờ legacy (`rz.symbolbild_legacy`). Dựng lại E001 không nhãn: phiên khác làm sau khi core/ mới lên main.
  - Đã sửa: luật cứng 3 (`AGENTS.md`), hiến pháp 4.9 (Điều 3 mục 4, bảng Điều 9 dòng 4), `pipeline.md`, sổ tay 1.15, `card-rules.md`, `bo-ao.md`, `review-brief.md`, `channel-page.md`, skill `dung-tap`; core/ (`rz.py`, `timeline.py`, `plan_lint.py`, `contact_sheet.py`, `gpt_review.py`, briefs `qc-chapter`, `builder-p2`, mẫu `footage.yaml`, Remotion `Episode.tsx`, `types.ts`, `Root.tsx`, `Labels.tsx`).
  - Thumbnail (MrBeast chốt cùng ngày): bỏ luôn nhãn "Symbolbild" ở góc thumbnail cho tập mới, `title-thumbnail-rules.md` v4.6. Thumbnail vẫn không được gây hiểu nhầm: ảnh nền khác sự kiện chỉ dùng khi chữ trên thumbnail không khẳng định đó là chính sự kiện. `render_thumb.py` từ chối góc "Symbolbild". T1b của E002 là khung phim thật của Starfish, không bị ảnh hưởng.

- 2026-12-05: **Sếp duyệt phương án luồng sản xuất v2** (`research/pipeline-v2-proposal.md`, 3 vòng QC Fable 5.2; MrBeast chuyển lời).
  - Duyệt đề + tiêu đề theo lô 2 lần/tuần. Việc đăng Sếp tự quyết, không đưa vào luồng.
  - Áp đợt 1 ngay, dùng được cho E002. Phần 1 và 2 đã áp (bộ máy bản 5, `docs/pipeline.md` mục 9): thử tên trước khi tạo giọng, danh sách tên đã duyệt cho người chấm, máy bắt lỗi vặt trước người chấm, chấm chương lại có phạm vi với sàn 80 (siết 85 khi bản cuối lượt 1 của tập luồng mới gần nhất dưới 85), bảng quyết định soạn sẵn `core/policy.yaml`.
  - Phần 3 của đợt 1 áp cùng ngày, merge sau phần 1-2: phiếu đề theo lô (2 lần/tuần, 5-6 đề, 3 tiêu đề mỗi đề, ≥ 7 đề duyệt/tuần, làn nhanh), bảng phủ tư liệu có GPT soi (`coverage.py`, bắt buộc từ E003 trước cổng kịch bản), so độ giống kịch bản và tiếng gốc 6 phút đầu (`script_check.py`, lỗi chặn từ E003), đo thời gian và chi phí (`status.py metrics`; giá đơn vị `cost_unit` chờ MrBeast điền).
- 2026-12-06 Sếp chốt: mọi tập từ E002 có logo R 3 màu góc phải trên, đậm 85%.
  - Bản 3 màu (R trắng, quỹ đạo xanh băng, vệ tinh đỏ), không dùng bản trắng một màu; độ đậm 85% do MrBeast chọn. Logo chốt Orbit-R (`assets/brand/logo-r/`, phương án `research/brand/logo-r/on-video.md`).
  - (đã thay 2026-12-06: hiện liên tục cả video) Hiện sau hook (từ chương 1) tới trước end screen; ẩn ở tên chương, lời trích, sa bàn, màn nguồn, end screen. Không ident. Thumbnail không logo. E001 giữ nguyên, không dựng lại; E002 dựng lại với logo và thay video trong kho.
  - MrBeast duyệt thay Sếp (luật 10): hiến pháp 4.10 Điều 7, `title-thumbnail-rules.md` v4.7 mục 3.3, sổ tay 1.16 B.1, `bo-ao.md`. Máy: `core/scripts/logo.py`, bộ áo `skins.ts` ô `logo`, bật mặc định, cờ tắt `status.yaml logo: false`.

- 2026-12-06: **Sếp và MrBeast duyệt phương án luồng v3** (`research/pipeline-v3-proposal.md`; Fable 5.2 QC 4 vòng, vòng 4 chấm 80/100, DUYỆT). Áp **từ E003** trừ chỗ ghi khác.
  - **Sếp quyết**: sàn tư liệu thật **75%** cả tập (thay 80%) và **6 phút đầu ≥ 75%**; phần ≤ 25% còn lại là minh họa theo 4 cách (a code/Remotion, b ảnh thật hợp pháp tách nền + chuyển động, c asset PNG qua 9router + chuyển động, d 3D), chọn theo cảnh, ghi lý do; hình rõ là minh họa/sa bàn, không giả ảnh/phim thật; không nhãn/câu báo AI. Bắt buộc ≥ 1 cảnh sa bàn hoặc tương đương có chiều sâu **trước 2:00**, máy kiểm. Thư viện dùng lại chỉ làm khi thật tiết kiệm giờ, phải đẹp; cấm cảnh minh họa giống nhau giữa các tập, máy kiểm.
  - **Sếp quyết**: **không chữ nguồn, credit, giấy phép trên hình**; nguồn + giấy phép ảnh/phim và prompt + model asset 9router chỉ ghi ở nhật ký tập, hồ sơ nội bộ và mô tả video khi giấy phép bắt buộc ghi công; nguồn đòi ghi công trên hình thì không dùng. Bỏ màn hình QUELLEN cuối tập và tiền tố "Foto:" ở chú thích thời điểm (từ E003). E002 sửa trong lượt dựng lại có logo; E001 không dựng lại.
  - **Sếp quyết**: **logo chữ R** bản 3 màu, góc phải trên, độ đậm 85%, **mọi tập từ E002**, không ident, thumbnail không logo; bước cố định của khâu dựng. Thông số (MrBeast chốt): 88 px ở 1080p, lề phải 52 px, lề trên 44 px; (đã thay 2026-12-06: hiện liên tục cả video, không ẩn) hiện từ tên chương 1 (sau hook); ẩn khi tên chương, lời trích toàn màn, cảnh tư liệu có chữ góc phải trên, vùng màn hình kết; có hiện trên sa bàn/minh họa; logo là ô của bộ áo. Logo do worker logo đưa vào `core/remotion` (thành phần `LogoBug`, ngoài chữ ký cổng chương).
  - **MrBeast chốt** (11 mục): luật "câu khẳng định cụ thể không dùng hình đứng thay"; trần đứng thay 20% là cảnh báo, thành lỗi sau khi thử trên kịch bản E002 đạt; mỗi đoạn 6 phút sau ≥ 70%; khối minh họa liền ≤ 30 s; sa bàn mở đầu 6-15 s; chữ trong minh họa không tính ngân sách thẻ (≤ 4 nhãn, 8 chữ mỗi khối); đóng băng `core/` theo tập (`core_ver`, dữ liệu dùng chung ở hub, sao lưu hub lên Drive mỗi lần giao kho, nhánh `ep/E00x-slug`, không gộp main giữa tập trừ `upgrade-core`); trần cứng gỡ cờ/ngoại lệ cả tập; **lượt xác nhận toàn chương giữ 0 lỗi nặng và ≥ 85** (sàn 80 chỉ cho lượt có phạm vi); Opus viết code minh họa mỗi tập trong khâu kế hoạch cảnh; `cost_unit` theo bảng giá công khai, ghi nguồn và ngày, đánh dấu ước tính; trần tạm `reuse_ok` 3/tập và ngoại lệ ảnh ghép 5 dòng/tập, chốt sau nghiệm thu trên nguồn E002.
  - **Sửa hiến pháp Điều 8, 10** cho khớp luật cứng 10: Sếp đã giao MrBeast quyền sửa luật và hiến pháp (2026-12-05), trừ quyền duyệt chủ đề + tiêu đề của Sếp; mỗi lần sửa ghi file này và báo trong bản 21:00.
  - (đã thay 2026-12-06 bởi mục "Sếp chốt nhịp cảnh và hình mở" phía dưới) **Sếp chốt nhịp hình mở đầu** (từ E003; Fable 5.2 vòng 4b DUYỆT 70/100): 5 giây đầu là hình đẹp nhất tập (GPT 6.2 sol xếp hạng ứng viên, `qa/hook_rank.json`); trong giây 3,0-5,0 có đúng 1 điểm cắt (luật mở đầu, không phải nhịp cả tập); không cảnh dưới 3 giây trên toàn tập, bỏ `short_ok`. MrBeast chọn: hình mở được dùng lại ở cao trào đúng 1 lần mỗi tập (`hook_reuse`, GPT xác nhận, không trùng hoàn toàn trừ khi nguồn quá ngắn).
  - **Hoãn xóa media** E001 và E002 tới 2026-12-12T12:00 (nghiệm thu v3, dựng lại E002 có logo).
  - Đã sửa (đợt 0A, nhánh `idohart1102/e001-e002-pipeline-review`, MrBeast gộp vào main): xem `docs/pipeline.md` mục 10.

- 2026-12-06 Sếp sửa: logo hiện từ đầu đến cuối, không ẩn.
  - Logo R (3 màu, 88 px, đậm 0,85, góc phải trên, quầng tối tự động ở cảnh sáng) hiện liên tục từ giây đầu tới giây cuối, kể cả hook, tên chương, lời trích, sa bàn, màn nguồn, end screen. Phần tử nào đụng góc phải trên thì dời phần tử đó, không dời hay ẩn logo. Thay các dòng "hiện sau hook / ẩn ở …" phía trên (đã thay).
  - E002 giữ bản trong kho (luật cũ), không dựng lại. MrBeast duyệt thay Sếp (luật 10): hiến pháp 5.1, sổ tay 1.18 B.1, `research/brand/logo-r/on-video.md`, `core/scripts/logo.py`, `LogoBug.tsx`.

- 2026-12-06 **Sếp chốt nhịp cảnh và hình mở** (áp từ E002 bản dựng lại; MrBeast giao; thay luật "5 giây đầu, cắt giây 3-5, không cảnh dưới 3 giây" ở mục luồng v3 phía trên):
  - Cấm cảnh dưới **1 giây** trên toàn tập, không ngoại lệ (thay 3 giây; `plan_lint` trước đây 1,5 giây với `short_ok`).
  - Không quá **3 cảnh dưới 2 giây liền nhau**, trừ đoạn dựng nhanh có chủ ý được khai rõ: mọi cảnh trong chuỗi ghi `montage_ok: "<lý do>"` trong `edl.json`. Bỏ `short_ok`.
  - **Hook**: cảnh mở là hình ấn tượng nhất, có tính hook nhất của tập (hạng 1 `qa/hook_rank.json` khi tập có xếp hạng); **lần chuyển cảnh đầu nằm trong giây 5-8**. Lời đọc trên cảnh mở không khẳng định hình là nơi/sự việc khác (khai `stand_in` nếu cần).
  - Giữ nguyên: sa bàn/mô hình 3D có chiều sâu trước 2:00 (áp cả E002 bản dựng lại), sàn tư liệu thật 75% (từ E003), không chữ nguồn trên hình và không màn hình QUELLEN (áp cả E002 bản dựng lại), logo R liên tục đầu-cuối.
  - Máy: `core/config.yaml` mục `pace` (from: 2), `rz.pace()`, `plan_lint.pace_checks` và `depth_check`; `timeline.py` bỏ màn hình nguồn từ E002. E001 giữ luật cũ.
- 2026-12-06 **MrBeast duyệt** (Sếp giao quyền sửa luật): luật tiêu đề v4.8, mục 1 điểm 6 cho dùng lại cụm mở đầu phổ thông của tiếng Đức, không đặc trưng riêng của một kênh (vd "Das wichtigste Teleskop der Welt", "Das mächtigste …"); phần ngoặt, con số, chi tiết phải là của mình, lấy từ nghiên cứu của tập; không chép nguyên tiêu đề hay vế ngoặt của video mẫu. Ví dụ hợp lệ: tiêu đề E003. Quy trình đặt tiêu đề ở skill `dat-tieu-de` (Sếp duyệt phương pháp 2026-12-06).
- 2026-12-06 **MrBeast quyết 6 chỗ luật thumbnail** (Sếp giao quyền sửa luật/hiến pháp, luật cứng 10), `title-thumbnail-rules.md` v4.9, quy trình ở skill `tao-thumbnail`:
  1. **Nền thumbnail**: ảnh thật / tư liệu thật có giấy phép → asset 9router hoặc ảnh minh họa tách nền (khi không có ảnh thật phù hợp) → ảnh AI khác. Nền 9router/minh họa không được trông như ảnh chụp thật của một sự kiện cụ thể đến mức đánh lừa (mục 3.1 điểm 2).
  2. **Cấm mặt người thật do AI vẽ hoặc AI sửa** trên thumbnail; người thật chỉ bằng ảnh thật có giấy phép; nhân vật minh họa không giống người thật cụ thể (mục 3.3).
  3. **Ảnh `vidiq_refine_thumbnail` vẽ lại tính là ảnh AI**: áp điểm 1 và 2; không refine ảnh có mặt người thật; được dùng gợi ý bố cục của refine để tự làm lại (mục 3.2).
  4. **Thiếu credit vidIQ** (mục 5.6): tập được xong và vào kho với cờ "chưa chấm vidIQ" (phiếu, `log.md`, `signoff.json`, `docs/kho.md`); bắt buộc chấm bù trước khi đăng; dưới 80 thì làm lại thumbnail trước khi đăng. Máy: `status.py vidiq <mã> --pending --reason`, `sigs.vidiq_state`, `deliver.py` ghi cờ vào sổ kho, `dang-tai` kiểm.
  5. **Dọn nháp thumbnail**: luật cứng 13 và `prune.py` quét `goi-dang/thumb-nhap/` (ô `rejected:` trong `thumb-nhap/nhap.yaml`, xóa khi bộ thumbnail chốt đã qua đủ cổng) và ảnh mẫu `research/thumb-mau/`; ghi `log.md` trước khi xóa, giữ dòng với `deleted:`. Chạy thử trên thư mục giả.
  6. **Hiến pháp Điều 5**: thumbnail "thực hiện bằng skill `tao-thumbnail` (`dong-goi` gọi tới)".
  - Áp từ: luật 1-3 cho mọi thumbnail làm từ 2026-12-06. Phần máy (điểm 4, 5) có ở bản `core/` từ commit này; tập đang chạy trên `core_ver` cũ (luật cứng 16) thiếu credit thì báo MrBeast (cờ ghi tay vào phiếu, `log.md`, sổ kho; hoặc `status.py upgrade-core`), nháp thumbnail dọn tay theo skill `tao-thumbnail` mục 8.

- 2026-12-06 **Sếp chốt trực tiếp: Sếp chọn thumbnail** (luật cứng 10 thỏa vì Sếp quyết), `title-thumbnail-rules.md` **v5.0** mục 3.5, hiến pháp 5.2 (Điều 8, 10). Thay phần "thumbnail MrBeast quyết" của quyết định 2026-12-05 và v4.9.
  1. **Đúng 2 phương án mỗi tập**: phương án 1 là bản MrBeast khuyên (điểm vidIQ và đối chiếu nguyên tắc kênh tốt nhất); phương án 2 là bản thay thế khác hướng rõ (chủ thể, bố cục hoặc cảm xúc; chỉ đổi màu, chữ thì không tính). Cả 2 qua đủ bảng đối chiếu nguyên tắc kênh (`tao-thumbnail` mục 5) và đủ cổng (Carbon, GPT, vidIQ ≥ 80 hoặc cờ "chưa chấm vidIQ").
  2. **Trình Sếp trên item của tập**: Needs you, "Sếp chọn thumbnail nào?", 2 lựa chọn, khuyên phương án 1, kèm cả 2 ảnh, chữ trên ảnh dịch tiếng Việt, điểm vidIQ, lý do. Sếp có thể chọn "cả 2" để chạy Test & Compare (thay mốc "10 tập đầu dùng 2, sau đó 3").
  3. **Cổng máy**: phần thumbnail chưa giao kho tới khi Sếp chọn; tập không dừng chờ. `status.py thumb-offer` (đúng 2 file trong `goi-dang/thumb/`, cả 2 đủ cổng; soạn `goi-dang/thumb-chon.md` + ảnh ghép), `status.py thumb-choice --pick 1|2|both --note` (ghi `qa/thumb_choice.json`, ô `thumb_choice` của `qa/signoff.json`, phiếu `thumb-phieu.md`, `log.md`); `signoff` khóa cặp đã trình; `deliver.py` chỉ giao bản Sếp chọn, chưa chọn thì sổ kho ghi "THUMBNAIL CHỜ SẾP CHỌN", `--purge-due` giữ 2 phương án, `published` bị chặn; `deliver.py thumb <mã>` giao sau khi Sếp chọn. `config.yaml` `thumb_choice.from: 2`.
  4. **Dọn**: bản không được chọn và nháp dọn theo luật cứng 13 **sau khi Sếp chọn** (`prune.py` mục 7, ghi `log.md` trước khi xóa, `deleted:` trong `qa/thumb_choice.json` / `nhap.yaml`); Sếp chưa chọn thì `prune.py` không xóa phương án hay nháp nào. Ý phương án 2 giữ trong phiếu để dựng lại khi sửa sau đăng.
  - Nghiệm thu: `core/tests/test_thumb_choice.py` 19/19 ĐẠT trên tập giả E901-E905 (không đụng `episodes/`, sổ kho thật, Drive). Tập đã chốt theo luật cũ (signoff không có ô `thumb_choice`, chưa từng trình Sếp, vd E002 bản trong kho) không bị chặn ngược (`sigs.thumb_choice_active`).
  - Đã sửa: `title-thumbnail-rules.md` (đầu file, 2.3, 3.4, 3.5 mới, 5 điểm 8), hiến pháp 5.2, `AGENTS.md`, `docs/pipeline.md` (mục 0, bảng luồng, bảng lệnh), skill `tao-thumbnail`, `dong-goi`, `qc-tap`, `giao-kho`, `dang-tai`, `san-xuat-tap`, `dat-tieu-de`; máy `status.py`, `deliver.py`, `prune.py`, `sigs.py`, `config.yaml`.
  - **Tập đang chạy `core_ver` cũ** (E003-E005, luật cứng 16): luật áp ngay (2 phương án, Sếp chọn trên item) nhưng máy cũ chưa có cổng. Cách 1 (khuyên): MrBeast cho `status.py upgrade-core <mã> --reason "MrBeast quyết 2026-12-06: luật thumbnail v5.0 (Sếp chốt)"` ở cửa sổ sửa code (trước Pha 1, hoặc ngay sau một lượt chấm, vì các cổng tính theo mã băm tự giữ/mất đúng). Cách 2 (giữ core cũ): trình Sếp như trên trước `signoff`; Sếp chọn rồi mới `signoff` + `deliver.py` với cả 2 file trong `goi-dang/thumb/` (core cũ tính cổng theo cả cặp, rút 1 file ra thì mất ĐẠT), ghi lựa chọn tay vào phiếu, `log.md` và cột Ghi chú `docs/kho.md` ("Thumbnail: Sếp chọn P…; P… không dùng"), xóa file không chọn trên Drive và ở máy sau khi giao (ghi `log.md` trước khi xóa). Tập đã giao kho trước 2026-12-06 (E001; E002 nếu đã giao bản cuối) không làm lại.

- 2026-12-06 **MrBeast duyệt luồng v4** (`research/pipeline-v4-proposal.md`; Fable 5.2 vòng 1 PHẢI SỬA 73/100, vòng 2 DUYỆT 82/100; Sếp giao quyền sửa luật/quy trình, luật cứng 10). Áp đầy đủ từ E006 (`core/config.yaml v4.from: 6`), đợt 4A đã lên main (09e35ac, 5c68e7c), `docs/pipeline.md` mục 11. Không đổi luật nào Sếp đã chốt. Kiến nghị K1-K5 (phần cứng và máy riêng, xoay vòng thumbnail theo thứ tự đăng, tài khoản thư viện nhạc, ≥ 8 đề mỗi lô, quyền dùng chung `.claude/settings.json`) chờ Sếp quyết.
  - **M1** duyệt: xóa media E001 trên máy trước hạn 2026-12-12, sau khi kiểm bản trên Drive kho (rclone lsl mở được, video khớp dung lượng và md5 với bản cuối trên máy) và ghi `log.md`. Đã làm 2026-12-06 (14.725 MiB). **Giữ media E002 tới khi Sếp chọn thumbnail E002.**
  - **M2** duyệt: thay đổi luật/skill/`core/` không do Sếp chốt gộp vào main 2 đợt/ngày (12:30, 21:00); luật Sếp chốt trực tiếp có hiệu lực ngay, MrBeast ghi tập nào áp (V14).
  - **M3** duyệt: E003-E005 `status.py upgrade-core` ở ranh giới bước, trước bước chấm chương (4e), để nhận bản sửa người chấm chương/bản cuối thiếu tờ luật (sổ lỗi 65) và phần máy v4; worker của từng tập tự chạy, không đụng worker đang dựng.
  - **M4** duyệt: mục soạn sẵn `phu-khong-tu-lieu-hop-phap` trong `core/policy.yaml` (câu khẳng định cụ thể không có tư liệu hợp pháp: đổi sang minh họa hoặc viết lại câu; ngoại lệ chỉ khi cả hai không được).
  - **M5**: `rclone` client_id riêng thuộc tài khoản Sếp, để nguyên ở mục Đang chờ.
  - **M6** duyệt: E003-E005 (trên `core_ver` cũ) bọc lệnh nặng bằng `heavy.py` của main (`heavy.py run --what <việc> --ep <mã> -- <lệnh>`) để dùng chung hàng đợi việc nặng toàn máy.

- 2026-12-06 **Sếp chốt trực tiếp: thẻ chương không ghi "KAPITEL" hay số chương** (luật cứng 10 thỏa vì Sếp quyết; hiệu lực ngay, không chờ đợt gộp M2). Tên chương trên hình chỉ ghi tên/nội dung chương, kiểu phim tài liệu. Danh sách chương trong mô tả YouTube giữ nguyên. Dòng phụ kiểu phim tài liệu (năm, địa điểm) chưa làm, để việc khác.
  - Máy: `core/remotion` bỏ dòng kicker (`theme.ts`, `skins.ts` bỏ ô `titleKicker`; `ChapterTitle.tsx` chỉ còn vạch xanh băng và tên chương, neo đáy nên tên chương giữ chỗ cũ); font, màu bộ áo không đổi. `plan_lint.py` báo lỗi tên chương mở bằng "Kapitel"/"Teil n"/"1."/"II.".
  - Docs: `card-rules.md` mục 3.1, `craft-playbook.md` B.1, `bo-ao.md`, `review-brief.md` lỗi vặt 18, `qc-checklist.md`, `core/remotion/README.md`.
  - Áp cho tập nào: đổi `core/remotion/src` làm đổi mã băm mọi cảnh và chữ ký chương. E001, E002 (trong kho) không dựng lại. **E003, E004, E005** (chưa render chương) phải `status.py upgrade-core <mã> --reason "MrBeast quyết 2026-12-06: thẻ chương bỏ KAPITEL (Sếp chốt)"` trước bước render chương (4d-4e) để nhận; worker của từng tập tự chạy ở ranh giới bước, gộp chung với M3. Tập mở từ commit này nhận sẵn.
- 2026-12-06 **Sếp chốt trực tiếp 4 mục chữ trên hình** (luật cứng 10 thỏa vì Sếp quyết; hiệu lực ngay; hiến pháp 5.3, card-rules mục 6), từ việc rà "chi tiết lộ khuôn mẫu / kênh AI":
  1. Logo R đậm **0,80** (thay 0,85), vẫn góc phải trên, hiện liên tục. Máy: `skins.ts` ô `logo.opacity` (dòng `[logo]`: đổi mã băm cache cảnh, không đổi chữ ký cổng chương).
  2. **Bỏ mọi nhãn giải thích loại hình** ("Fernsehbild", "Testbild", "Aufnahme", "Animation", "Visualisierung"…) và **mọi nhãn trên hình đứng thay** (tên sứ mệnh/vật/năm khác). Lời ở cảnh đứng thay không chỉ thẳng vào hình ("hier sehen wir", "dieses Foto").
  3. Dấu **FALSCH / X đỏ** giữ nhưng tối đa **1 mỗi tập** (`config.yaml labels.stamp_max`).
  4. Nhãn Mono người/nơi/thời điểm **chỉ ở lần đầu**, không lặp (thẻ `place` tính chung).
  - Máy: `plan_lint.label_checks` (từ E002 bản dựng lại, `labels.from: 2`), thử `core/tests/test_labels.py`. Nhãn thật của E002 bản kho bị bắt 12 lỗi (Telstar-Testbild, 8 nhãn trên hình đứng thay, Kennedy/Telstar/Washington lặp); E001 bị bắt 18 nhãn loại hình, 71 nhãn lặp, 3 dấu X.
  - Docs: `card-rules.md` mục 6, `channel-dna.md` 5.3, `craft-playbook.md` B.1/B.3 (1.20), `bo-ao.md`, `visual-policy.md`, `review-brief.md`, `qc-checklist.md`, `AGENTS.md`.
  - Áp cho tập nào: **E002 bản dựng lại** sửa `caption` trong `edl.json` theo lỗi `plan_lint` rồi render lại. **E003, E004, E005** nhận qua `status.py upgrade-core <mã> --reason "Sếp chốt 2026-12-06: logo 0,80 + nhãn kiểu phim tài liệu"` ở ranh giới bước, trước render chương; worker của từng tập tự chạy. E001 không dựng lại.
- 2026-12-06 **Rà "khuôn mẫu / kênh AI" trên E002 bản kho** (MrBeast giao; Fable 5.2 vòng 1: 11 SỬA, 2 GIỮ; phiếu `research/ra-khuon-mau-2026-12-06.md`). Không đụng luật Sếp chốt. MrBeast quyết thay Sếp theo luật cứng 10:
  - Bộ dựng (`core/remotion`, áp cho mọi tập render bằng core mới): phụ đề tiếng gốc không ngoặc kép, khối ≤ 2 dòng, tên người nói chỉ khối đầu, ẩn người đọc vô danh; nhãn góc ẩn khi tên chương đang hiện; clip đứng yên 1,03 (đẩy chậm chỉ khi `push`), viền tối 0,25; hình hiện đại/mô phỏng không lọc màu, viền tối, hạt phim (`timeline.py` gắn `modern`); tài liệu bỏ sepia. `prep_assets`: dò viền đen ở từng cảnh + cắt thêm 1% mép.
  - Máy kiểm (`plan_lint.doc_look_checks`, `config doc_look.from: 3`): tên người nói ngắn, hình người nói ở tiếng gốc, push, tài liệu có focus, trần đứng thay theo nguồn; `v3.stand_in_error: true`. Người soi: `review-brief` Soi hình mục 10, `visual-policy`.
  - GIỮ: dấu X vẽ tay trong minh họa (chỉ thêm việc GPT đếm), đoạn kết dựng lại hình mở. Kiến nghị Sếp: nhãn góc đổi từ Mono trong hộp sang Plex Sans không hộp (ảnh so sánh trong phiếu). Không kiến nghị đổi cỡ logo.
  - Áp cho tập nào: E002 bản dựng lại nhận phần bộ dựng nếu render bằng core mới (máy kiểm `doc_look` không áp cho E002). E003-E005 qua `status.py upgrade-core`; đổi `core/remotion/src` và `prep_assets` làm đổi mã băm cảnh, clip (render lại cảnh, không render lại cả tập).
- 2026-12-06 **Sếp chốt: tên người nói dưới phụ đề tiếng gốc** (sửa M1 của đợt rà khuôn mẫu, hiệu lực ngay): tên + ngày chỉ ở khối đầu của lời trích, và chỉ ở lời trích quan trọng: lần đầu người đó nói; lời trích then chốt (`edl.json` `otons.<id>.speaker: true`, tối đa 3 mỗi tập, `config doc_look.key_oton_max`); người nói quay lại sau người khác hoặc sau 60 s (`who_return_gap`). Máy: `timeline.who_plan` ghi `showWho` vào `episode.json`, `OTonSub` vẽ; `plan_lint.key_oton_checks` (từ E002 bản dựng lại). Cờ cảnh hình người nói (M3) đổi tên `speaker_shot` để khỏi trùng. Docs: `card-rules` mục 6.5, `craft-playbook` B.1, `review-brief`.
- 2026-12-06 **Sàn tư liệu thật riêng theo tập** (MrBeast giao, theo quyết định Sếp hạ sàn riêng E005 Apollo 11 xuống >65% vì không có tư liệu hợp pháp quay đúng lúc ở Houston): ô `floor_override` trong `status.yaml`, ghi bằng `status.py floor` (lý do bắt buộc "Sếp quyết", sàn ≥ 0,5), máy đọc qua `rz.floors()`. Sàn chung 75% của kênh không đổi; tập không có ô hành vi như cũ. Áp: E005 nhận qua `status.py upgrade-core` rồi `status.py floor`.
- 2026-12-06 **Sếp chốt: chú thích hình khó hiểu và vai trò người nói vô danh** (áp từ E003; E001, E002 giữ nguyên; hiến pháp 5.4, `card-rules.md` mục 6.2, 6.6, 6.7):
  - Người nói không rõ tên (thuyết minh phim, phóng viên…) ghi **vai trò + nguồn + năm** ở khối phụ đề đầu của lần đầu nói („Sprecher, US-Militärfilm · 1962“); lần sau của cùng người không lặp, trừ khi người khác xen giữa hoặc cách > 60 s (`timeline.who_plan` roles, `plan_lint` M1b). Dòng tên/vai trò to hơn, chữ trắng trên hộp đậm hơn (bản E002 xanh nhạt nhỏ, khó đọc trên điện thoại); kiểm ở khung 480p.
  - **Chú thích hình khó hiểu** kiểu phim tài liệu, không kiểu slide: chỉ khi người xem khó tự hiểu hình; một dòng ≤ 10 chữ, ≤ 70 ký tự (không tính năm/số; **Sếp sửa cùng ngày, thay 6 chữ**, hiệu lực ngay, áp từ E003), Mono nhỏ góc dưới trái, không hộp to, không gạch đầu dòng, tiêu đề, icon, mờ vào/ra ~3,5 s đầu cảnh; nội dung là sự thật của hình, không nhãn loại hình, không credit; hình đứng thay chỉ mô tả đúng cái trong hình. Mật độ: **tối đa 3 chú thích trong mỗi phút** (Sếp sửa cùng ngày, thay ~1/phút), không 2 trong 10 s, không trong 8 s đầu. Trường `caption` trên cảnh `edl.json`; `plan_lint.caption_checks` kiểm; brief qc-chapter, qc-final nhận danh sách chú thích để soi đúng sự thật, có cần không, có giống slide không.

- 2026-12-06 **Thumbnail không mép cứng** (Sếp nhận xét E002 phương án 1 trông như 2 nửa ảnh ghép; MrBeast chốt, luật tiêu đề/thumbnail v5.1 mục 3.1):
  - Ảnh nền trải toàn khung; lớp tối đặc sau khối chữ rồi chuyển mượt (smoothstep) sang trong suốt trên khoảng 25-35% chiều ngang; không dán ảnh cắt khung lên nền đen để lộ mép.
  - Mẫu `.agents/skills/dong-goi/scripts/render_thumb.py` mặc định: bố cục C `scrim: {solid 0,36, fade 0,30, alpha 245}` (spec cũ muốn dốc tuyến tính thì ghi `"scrim": "linear"`); bố cục A/B chuyển mượt ≥ 30% chiều ngang. Áp ngay, mọi tập.
  - E002: P1b thay bằng P1c (cùng chữ, nhãn, nguồn F01 giây 420,8), vidIQ 87 (cũ 86), Carbon 91 (cũ 88), GPT ĐẠT; đã trình lại Sếp, ghi đè file PA1 trong kho.

- 2026-12-06 **Sếp chốt: luật mô tả video** (hiệu lực ngay, mọi tập từ E002; MrBeast giao; sổ tay C.1 mục 11-12, C.3):
  - Mô tả **không có link nào** (không URL, "www.", tên miền, kể cả link giấy phép CC). Nguồn vẫn ghi đủ bằng chữ: cơ quan/kho + mã hồ sơ/tên phim + giấy phép. Link gốc giữ ở `facts.md`, `footage.yaml`, `images.yaml`, `oton.yaml`.
  - **Chuẩn SEO**: ≥ 3 từ khóa chính (vidIQ `keyword_research` DE khi có credit, không thì từ phiếu đề/tiêu đề), khai khối `## Keywords (keywords_main)` trong `metadata.md`; mỗi từ khóa ≥ 3 lần, tự nhiên; từ khóa chính nhất trong 150 ký tự đầu. Giữ chương có mốc giờ, Transparenz, hashtag hợp lệ.
  - Máy: `meta_check.py` (`desc_rules`, áp từ E002), test `core/tests/test_meta_desc.py`. Docs: `craft-playbook.md` 1.23, `title-thumbnail-rules.md` (ghi công CC không link), `card-rules.md` mục 5, `footage-sources.md`, skill `dong-goi`, `qc-tap`, `dang-tai`, mẫu `metadata.md`, brief `qc-package`.
  - Rủi ro đã biết: CC BY 2.0/3.0 về chữ đòi kèm URI giấy phép; mô tả chỉ ghi tên đầy đủ + phiên bản. Ưu tiên ảnh phạm vi công cộng hoặc CC 4.0 từ nay.

- 2026-12-06 **Sếp chốt: luật thumbnail v5.2** (qua MrBeast, hiệu lực ngay, mọi tập; `title-thumbnail-rules.md` mục 2.3, 3.1 điểm 0, 3, 5; skill `tao-thumbnail`, `dong-goi`; máy `check_title.py --topic`, `render_thumb.py`):
  - **Phép thử 1 giây**: che tiêu đề, chỉ nhìn ảnh + chữ vẫn biết chủ đề, chủ thể nhận ra ngay.
  - Chữ chính **tối đa 6 từ** (Sếp sửa từ 5 thành 6 cùng ngày); **được dùng từ khóa chủ đề dù tiêu đề đã có** (hoặc từ đồng nghĩa), bỏ phần cấm lặp chữ tiêu đề cho từ khóa chủ đề.
  - **Bỏ ô ngày giờ chữ Mono** (nhãn thời điểm) trên thumbnail; nhãn thời điểm trong video giữ nguyên.
  - Căn cứ: Sếp xem 13 thumbnail viral cùng ngách, nhận xét 2 phương án E002 (P1c „1.450 KM ZU SEHEN“, PA2n „90× HIROSHIMA“) chưa đạt; nghiên cứu 71 thumbnail `research/thumbnail-ctr-proposal.md`. Các điểm khác của nghiên cứu (màu, con số, bảng kiểm M1-M9) vẫn chỉ là đề xuất.
  - E002: 2 phương án mới thay P1c và PA2n: mẫu 1 „ATOMBOMBE / 400 KM HOCH“ (vidIQ 94), mẫu 2 „ATOMBOMBE / STRAHLUNG UM DIE ERDE“ (vidIQ 81). **MrBeast quyết**: mẫu 1 xếp biến thể C (con số 400 km là cú lật, theo tiền lệ P1c), không phạm 3.4; mẫu 2 cũng C.
  - E002: mô tả viết lại (từ khóa Starfish Prime, Atomwaffe, Kalter Krieg; meta_check ĐẠT), file metadata trong kho Drive cập nhật; video và thumbnail không đổi. E001 (đã vào kho trước luật) giữ nguyên.
- 2026-12-06 **Sửa máy: cảnh clip có `speed`** (MrBeast giao, lỗi chặn E005): `plan_lint.py` coi khoảng nguồn là `in..in+dur` trong khi `prep_assets.py` cắt `dur × speed`, nên E005 (phim 16 mm Apollo 11 F01, F03 HQ-194 phát 0,5× vì file chạy khoảng 2× tốc độ thật) bị báo giả 82 lỗi chồng đoạn và 46 lỗi vắt qua cảnh danh mục. Mọi chỗ tính khoảng nguồn clip đổi sang `rz.src_span` (`in..in+dur×speed`), speed hợp lệ 0,25-4. Tập không dùng `speed` hành vi không đổi. Áp: E005 nhận qua `status.py upgrade-core`.
- 2026-12-06 **Sửa máy: so lặp hình trên vùng động khi camera cố định** (MrBeast giao, lỗi chặn E005): `checks.copies` so dHash cả khung nên phim 16 mm qua cửa sổ LM (F01, F03 HQ-194, F04) bị báo 67 cặp lặp vì khung LM và viền đen đứng yên. Nay cặp bị báo được tính lại trên vùng động chung của hai cảnh (mặt nạ vùng tĩnh, `checks.static_pairs`); không nới ngưỡng, không cờ tự khai, mặt đất giống thật vẫn bị bắt. Trên dữ liệu E005: 67 → 22 cặp (F03 hết; còn F01 2007-2053 s tam giác đất mịn gần như giống hệt, F04 đi bộ cùng nền đất). Nguồn bình thường không đổi. Áp: E005 nhận qua `status.py upgrade-core`.
- 2026-12-06 **Sếp chốt trực tiếp: tên file thumbnail mang điểm vidIQ và nghĩa tiếng Việt** (luật cứng 10 thỏa vì Sếp quyết; MrBeast giao), `title-thumbnail-rules.md` **v5.3** mục 3.5 điểm 6, mục 5 điểm 6.
  1. Tên: `PA<n>-<mô tả ngắn>-vidiq<điểm>-vi-<nghĩa tiếng Việt không dấu>.jpg` ở `goi-dang/thumb/`, `<mã>_thumb_` + cùng tên trên kho Drive (ví dụ `E002_thumb_PA1-atombombe-400km-vidiq94-vi-bom-nguyen-tu-cao-400-km.jpg`); mọi phương án trình Sếp và bản giao kho; điểm làm tròn số nguyên; phần nghĩa (Sếp chốt thêm cùng lượt) lấy từ chữ trên ảnh lúc `thumb-offer`, thiếu thì chặn trình; phần nào chưa có thì không chèn.
  2. **Thumbnail chưa có điểm vidIQ không vào kho**: thay một phần v4.9 điểm 4 (cờ "chưa chấm vidIQ" vẫn cho tập xong và **video** vào kho, nhưng thumbnail giữ ở máy tới khi chấm, rồi `deliver.py thumb`).
  - Máy: `sigs.py` (`thumb_vidiq_name`, `kho_thumb_name`, `vi_slug`, `thumb_vi`, `vidiq_scores`, `tag_thumbs`; mọi so khớp tên theo tên gốc nên đổi tên không làm mất ĐẠT của cổng Carbon, GPT, vidIQ hay cặp đã trình Sếp), `status.py vidiq` (đổi tên khi ghi điểm, `--score` nhận số lẻ), `status.py thumb-offer` (chèn nghĩa tiếng Việt và đổi tên trước khi trình, `--vi1/--vi2` tùy chọn, `--p1/--p2` nhận tên gốc), `deliver.py` (tên trên kho, giữ thumbnail chưa chấm, `deliver.py thumb`/`published` chặn, `--purge-due` giữ thumbnail chưa giao). Nghiệm thu `core/tests/test_thumb_vidiq_name.py` 3/3, `test_thumb_choice.py` 19/19 (sửa tên mong đợi).
  - E002 (MrBeast chọn cách 1): nhận riêng `core/scripts/sigs.py` từ main (như tiền lệ `gpt_review.py`; `sigs.py` của E002 giống main trước thay đổi này) để đổi tên không mất ĐẠT 3 cổng thumbnail; đổi tên ở máy (`goi-dang/thumb/`, kèm tờ kiểm) và trên Drive bằng `rclone moveto` (cùng ID file, cùng md5, không tải lại): `E002_thumb_PA1-atombombe-400km-vidiq94-vi-bom-nguyen-tu-cao-400-km.jpg`, `E002_thumb_PA2-atombombe-strahlung-vidiq81-vi-bom-nguyen-tu-buc-xa-quanh-trai-dat.jpg`; sửa `qa/thumb_choice.json`, `qa/vidiq_thumb.md`, README, `log.md`; commit nhánh `ep/E002-starfish-prime-1962`.
- 2026-12-06 **Sếp chốt: LUẬT DỰNG SA BÀN / MINH HỌA** (qua MrBeast, hiệu lực ngay; luật cứng 10 thỏa vì Sếp quyết). Áp: E003 (đang dựng bản cuối) chỉ cảnh phải sửa mới; E004 các cảnh còn soi/sửa; E005 trở đi từ đầu; E001, E002 giữ nguyên. Ghi ở `craft-playbook.md` **B.5** (bản 1.24), `review-brief.md` Soi hình mục 7, 11, 12, `visual-policy.md`, `pipeline.md` mục 10, `footage-sources.md`, skill `dung-tap`, mẫu `images.yaml`, `AGENTS.md`.
  1. Sa bàn dựng bằng asset PNG nền trong, Remotion lo chuyển động (camera, mũi tên, quỹ đạo, nhãn); không để Remotion tự vẽ khối/đường/mặt phẳng làm chủ thể.
  2. Thứ tự asset: ảnh thật (NASA/phạm vi công cộng hoặc CC hợp lệ) cắt nền → mô hình 3D chính thức NASA chụp ra PNG → PNG nền trong bằng 9router.
  3. 9router chỉ cho vật không cần đúng chi tiết; tàu/thiết bị thật có tên không 9router, buộc phải thì đối chiếu ảnh gốc và qua mục soi "đúng chi tiết". **[Đã thay bởi quyết định 2026-12-07, dòng cuối mục này.]**
  4. Kiểm mép cắt tự động mọi PNG cắt nền; 5. lớp phủ chung (màu, hạt) + mục soi "đồng bộ"; 6. asset đạt vào kho asset chung của niche (nguồn + giấy phép từng file); 7. ảnh CC cắt/chỉnh ghi công kèm "bearbeitet"; 8. sàn tư liệu giữ định nghĩa của core (`plan_lint` chỉ đếm cảnh `clip`; cảnh sa bàn từ ảnh thật là tư liệu thật dùng lại nhưng vẫn nằm trong phần không phải video như ảnh tĩnh; **đã thay 2026-12-06**: ảnh/tài liệu gốc có chuyển động camera được cộng, sa bàn vẫn không, xem mục "Sàn tư liệu thật tính cả ảnh chụp" bên dưới), asset 9router không bao giờ là tư liệu thật; 9. luật dọn đồ bị loại vẫn áp.
  - **MrBeast giao thêm cùng đợt** (bộ mẫu Remotion): (a) thứ tự lớp PNG trong minh họa: `illus.layers[].role` `"bg"` vẽ dưới SVG (nhãn, mũi tên, đường bay nổi trên; `episode.json illus.under`), `"subject"`/không khai vẽ trên như cũ; (b) lớp phủ đồng bộ màu + hạt (`components/Unify.tsx`): cấu hình theo tập (`config.yaml sabaan_assets.unify` mặc định từ E005; `edl.json`/`status.yaml` `unify` ghi đè, `false` tắt), ghi đè theo cảnh (`unify` của cảnh), phủ cảnh sa bàn/minh họa cùng thẻ chữ, nhãn trên chúng, dưới logo; E003-E004 mặc định tắt.
  - **Băm cảnh đã đạt không đổi**: phần bộ mẫu chọn bật mang dấu `[optin]` (dòng) / `[optin:file]` (file), không vào `render.code_sha` (cả bản neutral của chữ ký cổng chương, `sigs.code_sha_at`); cảnh dùng lớp này (`render.uses_optin`) băm thêm `render.optin_sha()` + cấu hình phủ. Đã đo: `code_sha` neutral `6c1eb53dba5b` và đủ `594cda06cf1a` giống hệt trước đợt này.
  - Máy: `core/scripts/check_cutout.py` (`file`, `ep <mã> [--soften]`, `soften`, `lib-add`; viền trắng/tối, răng cưa, chạm biên; ngưỡng `config.yaml sabaan_assets`), `prep_assets.py` gọi cho mọi PNG lớp/vật sa bàn, minh họa → `qa/cutout.json` (chặn từ `sabaan_assets.from: 5`, trước đó cảnh báo); `plan_lint.sabaan_asset_checks` (minh họa có chiều sâu không có lớp PNG: lỗi từ E005); `timeline.py` (`role`, `unify`); kho asset chung `config.yaml paths.asset_library` + `index.yaml`. Thử: `core/tests/test_cutout.py` 25/25, `core/tests/test_unify.py` 18/18 (có render Remotion thật). Thử trên PNG thật của E005: `cut-garman.png` bị bắt viền tối (thấy rõ ở mép mặt), `sab-terrain-anflug.png` là lớp nền đặc.
  - **core_ver mới `a1b6e55d3346`** (trước `10cb4af10832`). E003, E004, E005 nhận phần máy qua `status.py upgrade-core <mã> --reason "MrBeast quyết 2026-12-06: luật dựng sa bàn"` khi MrBeast cho; E003-E004 không cần upgrade vẫn áp được luật bằng tay (chạy `check_cutout.py` của main cho cảnh sửa).
- 2026-12-06 **Sếp chốt: sàn tư liệu thật tính cả ảnh chụp và trang tài liệu gốc có chuyển động camera** (qua MrBeast, áp cho mọi tập đang làm và về sau; luật cứng 10 thỏa vì Sếp quyết). Thay mục 8 của luật dựng sa bàn ("`plan_lint` chỉ đếm cảnh `clip`").
  - Định nghĩa: tư liệu thật = video tư liệu **cộng** ảnh chụp thật và trang tài liệu thật đúng vật, đúng năm/đúng sự kiện (ảnh gốc, bản ghi, tài liệu gốc) **có chuyển động camera**; **không cộng**: sa bàn (kể cả dựng từ ảnh thật cắt nền), đồ họa, minh họa, ảnh 9router/AI, thẻ chữ, ảnh đứng yên (`motion: "none"`), ảnh/tài liệu đứng thay. Áp cho sàn chung 75/75/70% và sàn riêng theo tập (`floor_override`).
  - Máy: `rz.archive_still_problem` / `rz.real_archive_seconds` (`plan_lint` cả tập + từng đoạn 6 phút; in riêng video thuần; `status.yaml` `real_ratio`, `video_ratio` = video thuần, `still_ratio`); trường `edl.json` `archival` (không khai = máy tự xét, `false` = không cộng, `true` không đè điều kiện cứng); `coverage.py` không cộng đoạn "đứng thay" chỉ có ảnh, và sửa mẫu số cộng nhầm đứng thay hai lần. Thử `core/tests/test_archive_floor.py`.
  - Áp: E003-E005 nhận qua `status.py upgrade-core <mã> --reason "Sếp chốt 2026-12-06: sàn tư liệu tính ảnh/tài liệu gốc có chuyển động"`.

- 2026-12-06 **Sếp chốt trực tiếp: thumbnail không chờ Sếp chọn, giao kho cả 2** (luật cứng 10 thỏa vì Sếp quyết; MrBeast giao), `title-thumbnail-rules.md` **v5.4** mục 3.5 điểm 2-4 và mục 5 điểm 8. Thay điểm 2-4 của quyết định v5.0 cùng ngày (trình trên item chờ Sếp chọn, thumbnail chưa giao kho tới khi chọn, chỉ dọn sau khi chọn).
  1. Vẫn **đúng 2 phương án** (1 = bản khuyên, 2 = khác hướng rõ), cả 2 qua đối chiếu nguyên tắc kênh và đủ cổng.
  2. **Không chờ Sếp chọn**: điều kiện đủ để giao kho và dọn là đã `status.py thumb-offer` đúng 2 phương án, ảnh đúng mã băm lúc trình, Carbon `thumbnail` + GPT `thumbnail-gpt` ĐẠT, mỗi file có điểm vidIQ trong tên (`sigs.thumb_offer_ready`). `deliver.py` giao **cả 2** lên kho Drive, tên v5.3 `<mã>_thumb_PA<n>-<mô tả>-vidiq<điểm>-vi-<nghĩa không dấu>.jpg`; sổ kho ghi "Thumbnail: 2 phương án (PA1 khuyên), Sếp chọn khi đăng"; `deliver.py published` không chờ lựa chọn. **Sếp tự chọn khi đăng** (skill `dang-tai`). Thiếu điểm vidIQ thì giữ luật v5.3 (thumbnail chưa vào kho, `deliver.py thumb` sau khi chấm).
  3. **Dọn**: đủ điều kiện điểm 2 thì `prune.py` xóa nháp có ô `rejected:` và ảnh mẫu tải về (ghi `log.md` trước, `deleted:` trong `nhap.yaml`); 2 bản đã trình không bao giờ bị xóa (máy chặn bằng assert). Chưa `thumb-offer` thì không xóa gì của thumbnail.
  4. **Lựa chọn của Sếp không bắt buộc, có thì tôn trọng**: `status.py thumb-choice` vẫn ghi được (kể cả sau khi đã giao và máy đã dọn 12 giờ); chọn trước khi giao thì `deliver.py` chỉ giao bản được chọn và `prune.py` dọn bản kia ở máy; chọn sau khi giao thì kho giữ cả 2.
  - Nghiệm thu: `core/tests/test_thumb_choice.py` viết lại theo v5.4, 19/19 ĐẠT trên tập giả E901-E906 (thêm E906: cờ chưa chấm vidIQ → không dọn, không giao thumbnail; chấm xong → dọn nháp, `deliver.py thumb` giao cả 2). Toàn bộ test core: 17/20 ĐẠT, 3 lỗi có sẵn trên main (`test_carry_overlay`, `test_chapter_carry`, `test_labels`) giữ nguyên.
  - Đã sửa: `core/scripts/sigs.py`, `prune.py`, `deliver.py`, `status.py`, `core/config.yaml` (chú thích); `title-thumbnail-rules.md` v5.4; `AGENTS.md`; `docs/pipeline.md`; skill `tao-thumbnail`, `dong-goi`, `dang-tai`, `giao-kho`, `qc-tap`, `san-xuat-tap`. Hiến pháp không đổi (Điều 10 "Sếp chọn thumbnail 1 trong 2 phương án" vẫn đúng: Sếp chọn khi đăng).
  - **core_ver mới `ba4a841bf883`** (trước `96cd789b10eb`). Luật hiệu lực ngay; tập đang làm (E003-E006) nhận phần máy qua `status.py upgrade-core <mã> --reason "Sếp chốt 2026-12-06: luật thumbnail v5.4, giao kho cả 2"`. Tập đã vào kho với "THUMBNAIL CHỜ SẾP CHỌN" (nếu có): sau upgrade-core chạy `deliver.py thumb <mã>` để giao cả 2.

- 2026-12-07 **Sếp chốt: PHÂN VAI MODEL v5** (qua MrBeast, hiệu lực **từ E006**; E004, E005 giữ cách cũ tới khi xong; luật cứng 10 thỏa vì Sếp quyết). Căn cứ `research/model-roles-v5.md` (Fable 5.2 vòng 3 ĐẠT 84/100) + 8 điểm mục 10, **kèm 3 điều chỉnh của Sếp**:
  1. **Điều phối tập**: Gemini 4 Neon Medium (mặc định) **hoặc** Sonnet 5.5 Medium (Gemini hết hạn mức / hỏng 2 lần / bước cần vidIQ); bỏ ràng buộc cũ "không dùng Gemini cho điều phối"; người điều phối không quyết nội dung.
  2. **Thêm vai TẠO ẢNH AI**: 9router `cx/gpt-image-2.6-sunburst`, đúng chỗ luật đã cho ảnh 9router (minh họa/sa bàn; ảnh thật cắt nền → 3D NASA → 9router; tàu/thiết bị có tên theo luật 2026-12-07; không tính vào sàn 75%). Opus viết ý đồ/prompt, người chạy máy gọi 9router, GPT soi.
  3. **Mức**: Sonnet 5.5 Medium (vidIQ, dự phòng người chạy máy); Codex `gpt-6.2-sol` Medium khi làm người chạy máy dự phòng; GPT 6.2 sol soi hình giữ Medium; Opus High ở chọn hình/viết/chốt, Medium ở lọc đề, đóng gói, thumbnail + metadata; Gemini theo tên model (Neon High chỉ chấm; Neon Medium chạy máy + chấm dữ kiện/lời hứa/gói + tóm `script.vi.md` + quét sóng + sau đăng; Neon Low tìm tư liệu + chạy máy thumbnail; Carbon Medium nghiên cứu + chấm thumbnail).
  - Làm rõ "Opus giữ 7 khâu cốt lõi" (quyết 2026-12-04): Opus quyết và viết phần sáng tạo của 7 khâu; việc máy trong các khâu do người chạy máy. Thay v4 V3 (Sonnet chạy vòng máy) bằng chuỗi người chạy máy Neon Medium → Codex → Sonnet (người chạy máy khác model với người chấm của bước). Hiến pháp Điều 8 không đổi chữ (Neon High vẫn là người duyệt độc lập; Neon Medium chỉ chạy máy, không duyệt).
  - Ghi: `docs/pipeline.md` mục 12, `core/config.yaml roles_v5` + `models`, `AGENTS.md`, skill `san-xuat-tap`, `dung-tap`. Lượt sau (đã làm 2026-12-07, `pipeline.md` 12.7): sổ tay đạo diễn (`craft-playbook.md` H), `candidates.py`, `pack.py`, cảnh báo nguồn tập trung, vai `script-vi`/`facts-xcheck`; chạy khô trên bản sao E003/E005 (A3 tổng kết E001-E005). Còn: mở E006.

### 2026-12-07: luật sa bàn / minh họa, nới 9router (Sếp chốt)
- Thay giới hạn 9router của 2026-12-06. Nền/background luôn 9router; chủ thể: ảnh thật cắt nền → 3D NASA → 9router, kể cả tàu/thiết bị thật có tên khi không có ảnh thật/3D dùng được, bắt buộc ref ảnh/bản vẽ trong prompt + soi "đúng chi tiết" ĐẠT (sai thì làm lại). Giữ nguyên các luật khác (không giả ảnh thật, không nhãn, không tính sàn 75%, không lặp cảnh, không AI giả người thật có tên). Ghi prompt, ref, kết quả soi trong hồ sơ tập. Hiệu lực: E006 từ đầu; E005 chỉ cảnh còn đang làm/sửa.

### 2026-12-07: thẻ thông tin trên hình (Sếp chốt, qua MrBeast; áp từ E006, E001-E005 không dựng lại)
- Phương án A+B, trần 4 lớp chữ mỗi phút (thẻ thông tin + chú thích hình khó hiểu; thanh dòng thời gian chương không tính), CÓ thẻ trong 8 giây đầu. Ba loại thẻ: nhân vật (tên · vai trò, tuổi lúc đó), mốc (ngày · giờ · nơi, mỗi mốc then chốt 1 lần, thay luật "nhãn thời gian/địa điểm chỉ lần đầu"), tàu/thiết bị (tên · 1 con số). Cảnh quan trọng được có thẻ khi mang thông tin mới; mỗi chương có thanh dòng thời gian chạy. Thẻ ≤ 10 chữ, góc dưới trái, 3-4 s, cùng kiểu chữ chú thích; không nguồn/loại hình/AI; không đè phụ đề tiếng gốc, không thẻ nhân vật khi phụ đề hiện tên người nói; tên/ngày/số qua cổng kiểm sự thật; bản dịch tiếng Việt có phần thẻ; logo R không đổi.
- Ghi: `docs/card-rules.md` mục 7 (6.4, 6.7 thêm chú thích chuyển tiếp), `AGENTS.md` luật cứng 4, `core/config.yaml infocards`, `plan_lint.infocard_checks`, `timeline.py` (`infocard`, `chapter_bars`), bộ dựng `cards6` (`DocCaption`, `ChapterBar`), `gemini_run.infocard_block`, `ban_dich.py`, test `core/tests/test_infocards.py`. Cách hiểu máy đang dùng ở các chỗ luật chưa nói rõ (a-f, `research/audit-truoc-e006.md` mục 6.3): Sếp duyệt toàn bộ 2026-12-08 (mục dưới).

### 2026-12-07: bản dịch tiếng Việt mỗi tập trong kho (Sếp chốt, mọi tập)
- Mỗi thư mục tập trên kho Drive có <Tiêu đề chính> - ban dich tieng Viet.md (ban_dich.py; deliver.py không giao khi thiếu). E001-E004 đã bổ sung. Từ E011+ khâu dịch chuyển sang Gemini 4 Neon Low (v5.4, mục 2026-12-13).

### 2026-12-08: các mục của audit trước E006 (MrBeast quyết, `research/audit-truoc-e006.md` mục 6 và 8)
- **Mã kỹ thuật kèm chữ giải thích** (Sếp chốt 2026-12-07): mã/thuật ngữ kỹ thuật khó hiểu trong **tiêu đề và chữ thumbnail** phải kèm chữ giải thích („Alarm 1202“, không để „1202“ trơ một mình); lời đọc không thuộc luật này. Ghi `title-thumbnail-rules.md` v5.6 mục 2.1 điểm 6b, 3.1 điểm 3b; máy `sigs.bare_codes` (`meta_check.py`, `status.py thumb-offer`, `check_title.py`), chặn từ E006.
- **Sửa thumbnail sau đăng** (v5.5): chưa làm máy chặn; người sửa ghi tay vào `log.md` của tập ngày đổi và vòng thứ mấy.
- **Hai luật siết từ E006** được xác nhận: thẻ lớn chép lại lời đọc và tên chương vắt qua điểm cắt là lỗi chặn từ E006; E001-E005 giữ cảnh báo.
- **Xoay vòng đóng gói theo thứ tự chốt tiêu đề** như luật: sổ đóng gói có cột "Ngày chốt tiêu đề" (E001-E005 điền lại từ `status.yaml`/ngày ghi sổ); `sigs.pack_order` xếp theo cột đó, cùng ngày theo mã tập; thiếu ngày thì so theo mã tập và cảnh báo.
- **Số vẽ trên minh họa**: thêm lối khai `num_ok: "<lý do>"` trên phần tử minh họa/sa bàn cho tỉ lệ, đếm ngược, vạch thang đo; máy chuẩn hóa dấu nghìn và mốc giờ cắt ngắn trước khi so `facts.md`.
- `mix_audio` dọn tiến trình con khi bị kill. Ngưỡng bắt hai mảnh cùng cú máy (`look_alike`) đưa ra `config.yaml`; cảnh tối (không băm được) để E006 đo.
- Luật thẻ thông tin (mục 6.3) và xung đột vidIQ / „khác hướng“ của thumbnail (mục 6.7) đang trình Sếp; chưa đổi gì. (Mục 6.7 đã quyết 2026-12-08, xem dưới: phương án 2 ≥ 70 khi khác hướng rõ.)

### 2026-12-08: thumbnail ghép layer AI (Sếp duyệt, qua MrBeast; áp từ E006, làm thử trên E002)
- Ảnh thumbnail ghép từ nhiều layer: nền, chủ thể, không khí / ánh sáng, hình mờ; layer AI render qua 9router (`cx/gpt-image-2.6-sunburst`, phân vai v5). Chữ giữ nguyên luật hiện tại (≤ 6 chữ, phép thử 1 giây, mã kỹ thuật kèm chữ giải thích, tên file kèm điểm vidIQ + nghĩa tiếng Việt, 2 phương án, không logo).
- Bố cục: bên trái tối đặt chữ, phía sau có hình mờ (nhoè mạnh, độ đậm thấp, không tranh chữ), vẫn đủ tương phản; gradient mượt, không chia cứng 2 nửa.
- Plan từ video viral: vidIQ, cùng ngách, tiếng Đức, ≥ 100.000 view; phân tích bố cục/màu trước khi tạo layer. QC tối đa 2 lượt mỗi phương án.
- Điều kiện: (1) chủ thể ưu tiên ảnh thật NASA tách nền, AI chỉ khi không có ảnh thật đủ tốt, có ảnh/bản vẽ tham chiếu và GPT soi đúng chi tiết; (2) không tạo mặt người thật bằng AI (ảnh thật, dáng người, bóng lưng, kính mũ phản chiếu); (3) không vẽ cảnh chưa từng xảy ra; (4) máy kiểm tương phản vùng chữ; (5) plan từ vidIQ; (6) áp từ E006, E001-E005 giữ nguyên trừ tập CTR thấp.
- **Điểm vidIQ**: phương án 1 giữ ≥ 80; phương án 2 chỉ cần ≥ 70 nếu khác hướng rõ. **Thay** luật cũ đòi cả 2 phương án ≥ 80 (luật v4.9 mục 3.1 điểm 6 / 5 điểm 6, áp cho mọi bản) từ E006; E001-E005 giữ ngưỡng 80, trừ tập CTR thấp đã optin. Giải quyết mục 6.7 của audit trước E006 (xung đột vidIQ / „khác hướng“).
- Ghi: `title-thumbnail-rules.md` v5.7 mục 3.6 (và 3.1 điểm 6, 3.5 điểm 1, 5 điểm 6), skill `tao-thumbnail` mục 3A, 4A, 5, `docs/pipeline.md` mục 12 điểm 11, `AGENTS.md`. Máy: `core/scripts/thumb_layers.py` (plan, gen, cutout, render, optin), `core/config.yaml thumb_layers`, `sigs.vidiq_min` / `thumb_layers_on` / `thumb_pa`, `status.py vidiq` (ngưỡng theo phương án, `--vong3`), `status.py thumb-offer` (plan + báo cáo layer + `--khac2`), `doctor.py` bắt chữ luật cũ "cả 2 ≥ 80" (`v4.retired`), test `core/tests/test_thumb_layers.py`.
- Làm thử E002 (không thay kho Drive): nháp ở `episodes/E002_starfish-prime-1962/goi-dang/thumb-nhap/ai-layer/` (máy làm việc), so với 2 bản đang trong kho (84 / 81). Kết quả: PA1 „ATOMBOMBE IM ALL / HAWAIIS HIMMEL GLÜHT“ vidIQ 96 (lượt 1); PA2 „ATOMBOMBE IM ALL / 400 KM HOCH“ (nhìn từ quỹ đạo) vidIQ 91 (lượt 1); hướng Telstar „SATELLITEN STERBEN“ trượt 50 → 60 sau 2 lượt QC nên đổi hướng. Chưa chạy GPT 6.2 sol / Carbon cho bộ thử; số dư vidIQ còn khoảng 144 credit (dưới 150, báo MrBeast nạp).

### 2026-12-08: Sếp duyệt bản rà soát lần 2 trước E006 (không qua Fable; `research/audit-truoc-e006.md` mục 6)
- **Luật mới áp từ tập mở sau** (B2 tổng kết E001-E005): luật Sếp chốt mới mặc định áp từ tập mở sau; chỉ áp cho tập đang làm khi Sếp ghi rõ. Máy: `status.py upgrade-core --kind sep` từ chối khi lý do không chép lời Sếp ghi rõ áp cho đúng mã tập. Ghi `AGENTS.md` luật cứng 17.
- **Đề có sàn tư liệu thật ước dưới 75%** (B4): trình kèm mức sàn đề nghị trong phiếu đề (cả tập, 6 phút đầu, mỗi đoạn 6 phút sau), Sếp duyệt một lần cùng đề; tiền lệ E005 55%, mỗi đoạn ≥ 50%. Máy: `phieu_de.py check` chặn phiếu thiếu sàn khi ước < 75%; `new_episode.py --phieu <file> --de <số>` không mở tập khi thiếu, có thì ghi `status.yaml floor_override` ("Sếp quyết <ngày>: duyệt sàn cùng đề"). Skill `quet-song`, `san-xuat-tap`.
- **Xóa media sớm hơn mốc 12 giờ** (B7): được khi video đã lên Drive, đối chiếu md5 xong và ổ trống dưới 30 GB. Máy: `deliver.py` đối chiếu md5 lúc giao (`drive_md5_ok`), `--purge-due` xóa sớm khi đủ điều kiện và ghi log; `doctor` tự dọn mọi worktree có tập đã giao khi ổ < 30 GB. A9 làm tiếp phần chặn cứng: sau khi dọn mà ổ vẫn dưới 20 GB thì hàng đợi nặng dừng (`rz.disk_block`), không chờ rồi chạy cố (cùng ngày 2026-12-08 Sếp chốt hạ xuống **10 GB**, xem mục bên dưới). Luật cứng 13 phần dọn đồ bị loại giữ nguyên.
- **Luật thẻ thông tin**: Sếp đồng ý toàn bộ cách hiểu a-f (`card-rules.md` mục 7 bỏ chữ "cách hiểu tạm"). Điểm a chốt: thẻ trong 8 giây đầu chỉ từ giây 5-8, cảnh mở sạch (`config.yaml infocards.hook_from`, `plan_lint.infocard_checks`).
- Quyết định MrBeast ở mục 4-6 của bản rà soát (2026-12-08, mục trên) giữ nguyên. Mục 7 (thumbnail vidIQ / khác hướng) làm riêng ở luật thumbnail ghép layer.

### 2026-12-08: phân vai model v5.1 — Cách A (Sếp chốt, áp từ E006)
- Mục tiêu: giảm ~65-70% chi phí token Opus 5.5 mà vẫn sạch Điều 8 ("người làm không tự chấm").
- **Hạ toàn bộ 9 phiên Opus 5.5 còn lại về mức `medium`** (không còn vai nào dùng Opus `high`): `loc-de`, `dong-goi`, `brief`, `viet-kich-ban`, `sua-kich-ban`, `bang-phu`, `minh-hoa`, `thumbnail`, `chot`.
- **Chuyển 2 vai tốn token nhất sang `gemini-4-neon-medium` (effort `medium`)**:
  - `ke-hoach-chuong` (#7: chọn từng cảnh trên tờ ứng viên + viết `edl.json` từng chương).
  - `sua-noi-dung` (#9: sửa cảnh lỗi nội dung theo phiếu `sheet_review` / `qc-chapter`).
  - Sạch Điều 8: `gemini-4-neon-medium` làm ≠ `cx/gpt-6.2-sol` soi ảnh ghép ≠ `gemini-4-neon-high` chấm chương và bản cuối.
- **Luật cứng mới**: **Cấm gọi Opus sửa lỗi cơ học `plan_lint`** — 100% lỗi `plan_lint` do người chạy máy (`gemini-4-neon-medium`) xử lý.
- Ghi: `core/config.yaml` (`roles_v5.efforts`, `roles_v5.opus_sessions`, `roles_v5.neon_sessions`, `v4.retired`), `core/scripts/roles.py` (`session_spec`, `check` kiểm sạch Điều 8 + không còn Opus high), `core/scripts/pack.py` (ghi đúng model + mức vào đầu gói), `core/tests/test_v5.py`, `docs/pipeline.md` mục 12, `AGENTS.md` (phân vai v5.1 + luật cứng 18), skill `san-xuat-tap`, `dung-tap`, `viet-kich-ban`, `qc-tap`.

### 2026-12-08: luật dữ liệu tiêu đề / thumbnail / kịch bản / kho v5.8 (Sếp duyệt hết R1-R14, qua MrBeast)
- Căn cứ: `research/thumb-title-rules-2026-12-08/report.md` (108 video: 62 thắng ≥ 100.000 view, 42 đối chứng < 10.000; Fisher + BH, mã mù; QC Neon High 8,0).
- Thumbnail (từ E007): R1 khuyên 2-4 từ, trần 6 giữ; R2a không tông sốc/chết chóc; R2b ưu tiên điều lạ có thật (`cam_xuc` trong plan); R3 một chủ thể; R4 mặt người chỉ khi là chuyện, ảnh thật, nét mặt khớp lời hứa; R5 ≤ 1 con số; R11 kiểm đa thiết bị. Đúng 2 phương án, PA1 vidIQ ≥ 80, PA2 ≥ 70 khi khác hướng rõ giữ nguyên.
- Tiêu đề (từ E008): R6 45-70 ký tự giữ, R7 tên trong 40 ký tự đầu giữ, R8 xung đột bằng chi tiết (cảnh báo nhãn thảm họa), R9 đề chết chóc bão hòa cần góc mới (cột `quet-song`). Ngưỡng vidIQ tiêu đề ≥ 85 giữ.
- Sau đăng (áp ngay): R12 đổi thumbnail theo CTR từng nguồn (Trang chủ ≥ 1.000 & < 4%, Gợi ý ≥ 3.000 & < 1%; tạm, hiệu chỉnh sau 10 tập), thay vế CTR tổng ở §2.3; R13 Test & Compare chỉ khi 48 giờ đầu ≥ 3.000 lượt; R14 tập cũ theo số từng nguồn. **E003 Hubble không làm lại thumbnail, chờ số CTR theo nguồn** (Sếp chốt).
- Kịch bản (từ E008): 30 giây đầu so E001 khi có số; nghe mù "độ thật" giọng AI, ưu tiên băng radio gốc có phụ đề; 1 câu mời đăng ký 3-5 s sau điểm giải tỏa; câu hỏi gợi tranh luận gần cuối → bình luận ghim; 8-10 s cuối là cầu nối, không lời chào.
- Kho (từ E008): `goi-dang/sau-dang.md` (bình luận ghim Đức + Việt, end screen cùng mạch, danh sách phát Mondmissionen / Beinahe-Katastrophen im All / Kalter Krieg im All).
- Ghi: hiến pháp 5.6 (Điều 3 mục 5, 7; Điều 7a; Điều 9 dòng 5, 11), `title-thumbnail-rules.md` v5.8 (2.1 điểm 14-15, 2.3, 2.4 điểm 8, 3.7, 5), sổ tay 1.27 (A.12, C.4, C.5), `pipeline.md` mục 14, `review-brief.md`, skill `tao-thumbnail`, `dat-tieu-de`, `viet-kich-ban`, `giong`, `dang-tai`, `dong-goi`, `quet-song`, `qc-tap`, `giao-kho`. Máy: `core/config.yaml pack_v58`, `check_title.py`, `thumb_layers.py`, `gpt_review.py`, `script_check.py`, `deliver.py`; test `test_pack_v58.py`, `test_sau_dang.py`, `test_thumb_layers.py`, `test_gpt_thumb_rule.py`.
- Tập đang dựng không sửa (luật cứng 16, 17): E006 giữ nguyên (thumbnail + kịch bản đã ĐẠT); E007 phần thumbnail nhận qua `status.py upgrade-core` khi MrBeast cho.

### 2026-12-08: hạ ngưỡng chặn cứng ổ đĩa A9 từ 20 GB xuống 10 GB (Sếp chốt, áp ngay cho cả E006 và E007)
- Hạ ngưỡng dừng / chặn cứng hàng đợi việc nặng khi thiếu ổ đĩa (`v4.heavy.disk_free_min_gb`, `rz.disk_block`) từ **20 GB** xuống **10 GB** (thay mức cũ 20 GB ở bản rà soát lần 2 cùng ngày).
- Giữ nguyên ngưỡng cảnh báo và tự dọn media sớm (`v4.heavy.disk_low_gb`): **< 30 GB** (`deliver.early_ok`, `doctor.py`).
- Áp ngay cho cả **E006** và **E007** (Sếp ghi rõ, hợp lệ luật cứng 17).
- Ghi: `core/config.yaml`, `core/scripts/rz.py`, `core/scripts/doctor.py`, `core/tests/test_regress_audit2.py`, `docs/pipeline.md`, `AGENTS.md`, skill `giao-kho`.

### 2026-12-08: nâng ngưỡng swap hàng đợi việc nặng từ 4,0 GB lên 8,0 GB (MrBeast tự quyết, áp ngay E006 & E007)
- Lý do: trên macOS Apple Silicon 16 GB, hệ điều hành thường giữ 5–6 GB trang nền trong swap ngay cả khi RAM trống + lấy lại được còn 7–8 GB, khiến mỗi lệnh trong `heavy_slot` (`contact_sheet`, `render`) phải treo 60 phút chờ vô ích. Khóa đơn `heavy.lock` và ngưỡng `ram_free_min_gb: 2.5` đã chống OOM; nâng `v4.heavy.swap_max_gb` từ `4.0` lên `8.0` vẫn chặn swap bão hòa trong khi gỡ treo cho E006 và E007.
- Ghi: `core/config.yaml`, `core/scripts/rz.py`, `core/tests/test_regress_audit2.py`.

### 2026-12-08: nhịp đăng video (Sếp chốt)
- **10 video đầu**: đăng mỗi ngày 1 video. **Sau đó**: 2–3 video/tuần.
- Sản xuất vẫn theo kế hoạch (mục tiêu tối thiểu 2 tập/ngày); phần dư làm **kho đệm** (`docs/kho.md`). Sếp vẫn tự lấy từ kho và chọn lịch đăng.

### 2026-12-09: tối ưu tốc độ + QC v5.2 Final — F1–F10 (Sếp duyệt toàn bộ, áp từ E008+, không đụng E006/E007)
- Căn cứ: `research/pipeline-v52-speed-qc.md` (đo thời gian thật trên E006 18,3 giờ và E007 ≥ 14,7 giờ; 2 vòng QC Opus 5.5).
- **Quyết định cấp Sếp (xung đột luật)**:
  1. **F1 — Thu hẹp luật cứng 17 ("Tập đang chạy không chờ luật")**: từ lúc mở tập tới giao kho, luật/core mới chỉ áp tập mở sau; ngoại lệ duy nhất là lỗi chặn (`--kind chan`). Sếp cam kết không áp luật mới vào tập đã vào/qua bước `4b`, trừ khi chấp nhận dừng tập. Máy (`status.py upgrade-core --kind sep`) chặn sau `4b` nếu lý do không có cụm `"chấp nhận dừng tập"`.
  2. **F2 — Ngoại lệ đứng sẵn cho Điều 8 / phân vai v5.1**: duyệt sẵn chuỗi dự phòng soi hình / kiểm chéo `cx/gpt-6.2-sol` → `gemini-4-neon-high` (`config.yaml v52.fallback_review`). Khi 9router lỗi 2 lần liên tiếp, `gpt_review.py`, `facts_xcheck.py`, `coverage.py --review` tự chuyển sang `gemini-4-neon-high`, ghi `fallback: true` vào `qa/gates.jsonl` và ghi `log.md`; không dừng chờ ngoại lệ từng lần. Ở `qc-final`, Neon High xem lại các cảnh đã duyệt bằng dự phòng.
- **Hạng mục vận hành F3–F10** (cùng đợt duyệt, áp từ E008):
  - **F3**: săn ảnh NASA PD đúng sự kiện + trang báo cáo gốc ở `tu-lieu` (đánh dấu `time_of_day`/`event_date`, trần 45 phút); `coverage.py` và `plan_lint.py` cảnh báo khi `stand_in` > 15% thời lượng một chương.
  - **F4**: `docs/review-brief.md` mục 13 bổ sung 3 câu hỏi bắt buộc cho ảnh tĩnh/`stand_in` (đúng vật, đúng thời điểm, đúng sắc thái); `plan_lint.py` chặn `stand_in` ở câu có tên riêng/mốc giờ, kiểm phụ đề tiếng gốc khớp `speakers`/`who` và kiểm không cắt giữa từ bằng Whisper (`checks.oton_cut_midword`).
  - **F5**: chạy 2 tập lệch pha 5–6 giờ; `doctor.py` cảnh báo khi ≥ 2 tập cùng ở bước nặng `4c–4e`.
  - **F6**: trần 2 lượt mỗi asset AI (`v52.asset_retry_max: 2`, không trần tổng số asset), vượt trần đổi cách theo B.5; tự chạy `check_cutout --soften` ngay sau `gen_images` (và trong `prep_assets`).
  - **F7**: `ledger_main.py --push` gộp theo khóa (không ghi đè khóa xung đột, báo cảnh báo) và đẩy thêm `core/lexicon.yaml` + `core/lexicon-heard.yaml` về `main`; nâng `caps.voice` 2 → 3 với điều kiện lượt 3 chỉ tự chạy khi số lỗi nặng giảm so với lượt 2.
  - **F8**: thumbnail + nháp metadata chạy song song ngay sau cổng giọng; bản dịch VI và metadata chốt chạy sau khi mọi chương ĐẠT, `meta_check` chạy lại sau `render-check`.
  - **F9**: sửa `status.py metrics` lấy `step` & `time_min` từ cổng thật, thêm `chet_phut` tách theo lý do (`cho_luat`, `cho_nguoi`, `cho_hang_doi_nang`); `rz.heavy_slot` ghi phút chờ vào `log.md`.
  - **F10**: lưới an toàn E008 cho `ke-hoach-chuong` bằng Neon Medium (báo MrBeast nếu `first_pass_sheet_fail` > 35% hoặc > 50% chương trượt lượt đầu).
- **Các mục nháp đã bỏ**: không gộp `ke-hoach-chuong` thành 3 phiên, không đặt trần 8–10 asset/tập, không tắt A14, không bỏ điều kiện ổ < 30 GB của B7.
- Ghi: `core/config.yaml`, `core/scripts/{rz,roles,status,gpt_review,facts_xcheck,coverage,checks,plan_lint,gen_images,prep_assets,ledger_main,doctor,gemini_run}.py`, `core/tests/test_v52.py`, `docs/{review-brief,craft-playbook,pipeline,decisions}.md`, `AGENTS.md`, skill `{san-xuat-tap,tu-lieu,dung-tap,giong,qc-tap,giao-kho}`. Không đụng `channel-dna.md`, `card-rules.md`, `title-thumbnail-rules.md`.

### 2026-12-09: đồ họa & thẻ v5.9 (Sếp duyệt, qua MrBeast; áp từ E008, E001-E007 giữ nguyên)
- Sếp xem 4 khung mẫu `research/visual-v59-proto/frames/` và duyệt toàn bộ: "Ok. Nhìn xịn hơn hẳn. Đưa vào luật để từ giờ trở đi theo phong cách này nhé". MrBeast duyệt sửa `docs/card-rules.md` (mục 8 mới) và `docs/visual-policy.md` (luật cứng 10).
- Nội dung: thẻ 2 cấp (Cấp 1 Barlow Condensed 104 px cho thẻ hook + mốc trọng đại; Cấp 2 Mono 38 px đáy 104 px), **thẻ hook Cấp 1 bắt buộc** bật ≤ 7,0 s với lần chuyển cảnh đầu thu hẹp 5,0-6,5 s (cảnh mở vẫn sạch theo quyết định 2026-12-08), thẻ hiện 3-6 s tự co theo cảnh, thanh chương đáy 40 px Mono 26 px, vùng 40 px đáy không chữ, chủ thể sa bàn/minh họa cách đáy ≥ 180 px, chú thích kỹ thuật (neo + đường gập 45° + hộp nhãn) và khung 4 góc **thay chữ đặt tay và vòng tròn nét đứt** (máy chặn cứng), máy kiểm chữ đè vật theo mặt nạ từng điểm ảnh / `keepout`, GPT và Neon High xử chữ đè chủ thể / vòng nét đứt là **lỗi nặng bắt buộc sửa**.
- Ghi: `core/config.yaml v59`, `core/scripts/{rz,timeline,render,plan_lint,gpt_review}.py`, `core/remotion/src/{types.ts,Episode.tsx,components/Illus.tsx,components/V59.tsx,components/Callout.tsx}`, `core/tests/test_v59.py`, `docs/{card-rules,visual-policy,craft-playbook,pipeline,review-brief}.md`, `AGENTS.md`, skill `dung-tap`, `qc-tap`.

### 2026-12-11: thumbnail chuẩn bố cục E008 (Sếp chốt, qua MrBeast; áp từ E009, dùng để làm lại thumbnail E009)
- Chuẩn: chủ thể ảnh thật NASA/ESA tách nền lớn bên phải (~35-40%, tràn trên-dưới); đồ họa chuyển đổi + mũi tên trắng dày + mốc năm / nhãn ngắn bên trái-trên; hook 2 dòng IN HOA góc dưới-trái, dòng 1 trắng, dòng 2 to hơn màu vàng `#FFD400`/`#FFC800`, viền đen. Vẫn đúng 2 phương án khác hướng rõ.
- **Gỡ lệnh cấm chữ vàng/cam trên thumbnail** (bộ áo raumzeugen, câu dặn người chấm). Màu trong video không đổi.
- Luật cũ bị thay (chỉ thumbnail, E009+): hình mờ bắt buộc, chủ thể 45-55%, góc dưới phải trống tuyệt đối, "mũi tên + đồ họa = 2 điểm nhìn / chỉ khoảng trống", xoay vòng biến thể A/B/C.
- **Hai cách hiểu của người cài luật, MrBeast đổi được**: (a) phép thử 1 giây xét cả ảnh + đồ họa + chữ, chữ không bắt buộc có từ khóa chủ đề (PA1 E008 đã chốt không có); (b) bỏ xoay vòng A/B/C vì chuẩn chỉ có một bố cục.
- Bối cảnh: ở E008 Carbon (48 điểm) và GPT trượt đúng phong cách này, Opus phải ghi ngoại lệ hai cổng (`log.md` E008 2026-12-11).
- Ghi: `docs/{title-thumbnail-rules,bo-ao,pipeline,review-brief,visual-policy,qc-checklist,craft-playbook,decisions}.md`, `AGENTS.md`, skill `{tao-thumbnail,dong-goi}`, `core/config.yaml thumb_e008`, `core/scripts/{thumb_layers,gpt_review,sigs,status}.py`, `check_title.py`, brief `qc-thumbnail`/`qc-promise`, `core/tests/test_thumb_e008.py`. Skin video (`skins.ts`) và hiến pháp không đổi.

### 2026-12-11: bảng chấm kịch bản mới (Sếp duyệt, qua MrBeast; áp từ E010)
- Neon High, tối đa 3 vòng, 100 điểm: Hook 30 giây và khoảng trống tò mò 15; Giữ chân (retention, open loops, chống tụt nhịp) 15; Sức hút cốt truyện 15; Dữ kiện khớp `facts.md` 15 + lời hứa tiêu đề 10; Tiếng Đức tự nhiên, nhịp nói 20; Điều mới và góc nhìn riêng 10. Thay bảng 7 mục cũ.
- Điều kiện Đạt/Trượt (0 điểm, vi phạm là lỗi nặng): không khai báo AI trong lời đọc; đạo đức; đủ 3 CTA luật v5.8 (thiếu CTA từ nay là lỗi nặng, trước là lỗi nhẹ).
- Phiếu `qc-script` bắt buộc có "Bản đồ rủi ro tụt retention theo phút"; gói `sua-kich-ban` mang mục này cho Opus.
- Thang lỗi nặng/nhẹ và dòng kết luận giữ nguyên (`ĐẠT|KHÔNG ĐẠT`; parser nhận thêm `SỬA` và tính như không ĐẠT).
- E001-E009 giữ bảng cũ (luật cứng 17); máy chọn bảng theo `core/config.yaml script_rubric.from: 10`.
- Ghi: `docs/{qc-checklist,review-brief,craft-playbook,pipeline,decisions}.md`, `AGENTS.md`, skill `{viet-kich-ban,san-xuat-tap}`, `core/config.yaml`, `core/scripts/{rz,gemini_run,pack}.py`, `core/templates/briefs/qc-script-e010.md`, `core/tests/test_script_rubric.py`.

### 2026-12-11: luật phân vai & tốc độ cố định v5.3 (Sếp duyệt, áp từ E010+, không đụng E009)
- Mục tiêu: **6–8 giờ/tập**, chi phí Claude **~$55–$70/tập**, chống nổ ngữ cảnh và xử lý dứt điểm 4 nút thắt tốc độ.
- **Phân vai cố định**:
  - **Điều phối tập**: bắt buộc mở worker trên **Antigravity (`gemini-4-neon-medium`)**; cấm mở 1 phiên dài Claude Sonnet/Opus điều phối xuyên suốt tập.
  - **11 vai sáng tạo cốt lõi cố định Opus 5.5 Medium**: `loc-de`, `brief`, `viet-kich-ban`, `sua-kich-ban`, `bang-phu`, `ke-hoach-chuong`, `minh-hoa`, `sua-noi-dung` (chỉ lỗi nội dung thật), `thumbnail`, `dong-goi`, `chot`.
  - **Luật cứng chống nổ ngữ cảnh**: chia phiên ngắn **≤ 35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên, `pack.py` chặn > 2); cấm gom 8–10 chương hay toàn bộ ảnh ghép vào 1 phiên dài 150–230 lượt.
  - **Sửa lỗi cơ học (`plan_lint`, căn đáy ≥ 180 px, YAML/JSON)**: cấm gọi Opus — chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`.
  - **Giữ sạch Điều 8 & SOUL**: Neon High chỉ chấm; 9router `cx/gpt-6.2-sol` soi hình/bảng phủ/kiểm chéo; Carbon nghiên cứu & chấm thumbnail; `cx/gpt-image-2.6-sunburst` tạo ảnh AI; giữ nguyên luật dọn ngay media bị loại có log trước khi xóa (luật cứng 13).
- **4 nút thắt tốc độ trong `core/`**:
  1. `plan_lint.py --auto-fix`: tự sửa an toàn & idempotent lỗi cơ học EDL (nhịp `< 1 s`, `> 3` cảnh `< 2 s`, đẩy vật chính khỏi đáy `< 180 px`, chồng lấn thẻ/callout v5.9, vòng nét đứt, trường chuẩn) rồi báo rõ mục đã tự sửa vs còn cần AI sửa.
  2. Siết trần `asset` (cứng 2 lượt/ảnh AI → tự động đánh dấu fallback sang ảnh thật NASA hoặc đồ họa tối giản ở `qa/asset_fallback.json` & `images.yaml`) và `sheet-run` (tách LỖI NẶNG chặn vs cảnh báo nhẹ không chặn; cứng trần 2 lượt sửa ảnh ghép, phần còn lại tự chuyển vòng chấm chương Neon High ở `qa/sheet_handoff.json`).
  3. Song song tối đa 3–4 chương ở EDL (`candidates.py`, nhiều phiên `pack.py` ngắn), render nháp/chương (`render.py --chapter ch01,ch02,ch03` trong 1 `heavy_slot` có kiểm RAM), `frame_check.py`, và chấm chương (`gemini_run.py --role qc-chapter --chapter ch01,ch02,ch03`).
  4. Tự động bỏ qua vidIQ khi hết credit/quota (`status.py vidiq --error / --balance / --pending` tự gắn `thumb_hold_vidiq=true` + lý do trong `status.yaml`, tiếp tục chốt & giao kho, chấm bù trước khi đăng, không dựng `can_sep`).
- Ghi: `AGENTS.md`, `core/config.yaml`, `core/scripts/{rz,roles,pack,plan_lint,gen_images,gpt_review,candidates,render,frame_check,gemini_run,status,sigs,deliver}.py`, `core/tests/{test_v5,test_v53}.py`, `docs/{pipeline,decisions,review-brief}.md`, skill `{san-xuat-tap,dung-tap,qc-tap,viet-kich-ban,tao-thumbnail,dat-tieu-de,giao-kho}`. Không đụng `channel-dna.md`, `card-rules.md`, `title-thumbnail-rules.md` và các worktree tập đang chạy (E009).

### 2026-12-13: gói tối ưu v5.4 — Bản Thuần Opus + `ban-dich` Neon Low (Sếp chốt, áp từ E011+)
- **Phân vai cốt lõi**: giữ **100% tay Opus 5.5 Medium** cho toàn bộ 11 vai sáng tạo (`loc-de`, `brief`, `viet-kich-ban`, `sua-kich-ban`, `bang-phu`, `ke-hoach-chuong`, `minh-hoa`, `sua-noi-dung` *mọi vòng*, `thumbnail`, `dong-goi`, `chot`).
- **Cấm tự đổi model khi chạm `weekly limit` Claude**: gặp `weekly limit` / quota tuần phải dừng sạch ngay tại checkpoint (ghi `HANDOFF.md` + trạng thái chương đã xong/đang dở + giờ reset) và báo Sếp tự quyết chờ reset hoặc chọn model thay thế.
- **Duy nhất 1 đổi vai**: dịch `goi-dang/ban-dich-vi.md` (chỉ lưu Drive cho Sếp đọc, không vào video) chuyển sang **Gemini 4 Neon Low ("Neon Light", `gemini-4-neon-low`)** qua `gemini_run.py --role ban-dich` / `ban_dich.py --translate`.
- **9 hạng mục kỹ thuật (V1, V2, V4–V10)**:
  - **V1**: `pack.py` gom 2 chương/phiên Opus cho `ke-hoach-chuong` & `sua-noi-dung` khi đồng thời thỏa ≤ 60.000 token VÀ ≤ 35 cảnh (≤ 12 cảnh lỗi với `sua-noi-dung`), vượt ngưỡng tự tách về 1 chương/phiên; cấm mở phiên Opus lẻ cho ≤ 3 cảnh lỗi; `runner.py claude` ép mặc định `--max-turns 35`, tắt MCP thừa (`--strict-mcp-config`), chặn > 2 chương/phiên, nhận diện `weekly limit` thoát mã `75` + ghi checkpoint `HANDOFF.md`.
  - **V2**: `doctor.py --quota` quét `~/.claude/projects/*/*.jsonl` & `*/subagents/*.jsonl` 7 ngày gần nhất, khử trùng `message.id`, quy đổi API-eq USD theo `gia-claude.md`, cảnh báo **VÀNG ≥ $1.000**, **ĐỎ ≥ $1.400**.
  - **V4 (đóng `#119`)**: `plan_lint.py` + `mix_audio.py` chặn cứng `sfx[].vol` ngoài `(0, 1.0]` & cấm khai đồng thời `vol`/`db` + kiểm đỉnh ngắn 0,2 s sau trộn so với RMS lời đọc.
  - **V5 (đóng `#120`)**: `plan_lint.py` hỗ trợ `footage.yaml tags` + `edl.json chapter_forbid_tags` và chặn lệch > 2 năm giữa năm nguồn với năm trên `infocard(type: time)` / `caption` (trừ `stand_in` / `era_ok: true`).
  - **V6 (đóng `#116`, `#118`)**: `frame_check.py` quét va chạm pixel thật hộp chữ v5.9 (`callout`/`hero`/`infocard`) với mặt nạ alpha > 32 chủ thể PNG và `ChapterBar59` 40 px đáy; vá `#118` (`Mio.` → `Millionen` chỉ sau chữ số trong `lexicon.yaml regex_entries`); vá `#116` (`coverage.refs_of` nhận đuôi chữ `F12a`, `I14b`).
  - **V7**: `doctor.py --preflight` (< 10 s: KingCong TTS `< 250` ĐỎ, `agy`, `9router`, Claude `--quota`, vidIQ) tích hợp trong `new_episode.py` (`--skip-preflight` cho test offline).
  - **V8**: `new_episode.py` chặn mở tập khi tụt sau `origin/main` (`--allow-behind`); `run_all.py` thêm smoke-test `plan_lint.py --auto-fix --dry-run` & đầy đủ chống lỗi kiểu `#117`.
  - **V9**: `coverage.py` tiền kiểm ảnh chân dung xác minh `P0x` cho nhân vật thật; `prep_assets.py` mở rộng tự cắt viền đen đều 4:3 (`≤ 30%`, không cắt nhầm nền vũ trụ đen) cho ảnh tĩnh `still`.
  - **V10**: `status.py metrics` tính `time_min` theo tổng cụm sự kiện liền kề (ngắt khoảng nghỉ > 30 phút), giữ nguyên `wall_clock_phut` tổng.
- Ghi: `core/config.yaml`, `core/lexicon.yaml`, `core/runner_perms.yaml`, `core/templates/briefs/ban-dich.md`, `core/scripts/{rz,roles,pack,runner,doctor,new_episode,timeline,plan_lint,mix_audio,frame_check,coverage,prep_assets,status,ban_dich,gemini_run}.py`, `core/tests/{run_all,test_v54}.py`, `AGENTS.md`, `docs/{pipeline,decisions,error-log}.md`, skill `{san-xuat-tap,dung-tap,giao-kho}`.

### 2026-12-13: chuẩn sa bàn 3D có màu vật liệu chuẩn (`3D Technical Studio Model`) (Sếp chốt, áp từ E011+)
- Sau khi xem ảnh mẫu so sánh, Sếp chốt đổi chuẩn mặc định cho chủ thể sa bàn/minh họa 3D từ **"đất sét trắng (clay white)"** sang **"Mô hình 3D Kỹ thuật Có màu Vật liệu Chuẩn (`3D Technical Studio Model`)"**, áp từ **E011+** (không dựng lại tập cũ E001–E010).
- **Phong cách chuẩn mới cho tàu/thiết bị/vật thể thật**: mô hình 3D kỹ thuật chất liệu mờ-satin (`matte-satin`), giữ đúng màu vật liệu thực tế (ví dụ: vỏ sứ trắng, lớp bọc vàng chống nhiệt MLI ánh kim mờ, cánh pin mặt trời xanh cobalt có lưới cell, động cơ kim loại tối màu), ánh sáng studio mềm 2 nguồn + viền sáng xanh băng `#8fd3ff` (cool rim-light) giúp hòa khối trên nền tối `#05080f`.
- **Ràng buộc bất biến**: nhìn rõ 100% là **mô hình 3D kỹ thuật/sa bàn**, TUYỆT ĐỐI không giả ảnh/phim chụp thật (không hạt phim giả, không lens flare, không nền ảnh chụp giả); `gpt_review.py asset` tự động LOẠI khi `looks_photo: true` cho cả `illustration`, `sabaan`, `sabaan_abstract`.
- **Ngoại lệ giữ đơn sắc**: chỉ dùng kiểu đất sét trắng/đơn sắc (`kind: sabaan_abstract` trong `gen_images.py` / `images.yaml`) cho các **khối trừu tượng không có màu thật** (như hộp lọc vuông/lỗ tròn, khối so sánh lực/áp suất).
- **Thứ tự nguồn & quy trình soi giữ nguyên**: ảnh thật cắt nền → mô hình 3D NASA → 9router (`cx/gpt-image-2.6-sunburst`). Khi tạo tàu/thiết bị có tên qua 9router, bắt buộc kèm ảnh/bản vẽ tham chiếu (`refs`) **+ ghi rõ bảng màu vật liệu thật trong prompt** (trường `materials` hoặc trong `prompt`) để GPT soi "đúng chi tiết" đạt nhanh.
- Ghi: `docs/{craft-playbook,decisions,review-brief,visual-policy}.md`, `AGENTS.md`, `core/config.yaml`, `core/scripts/{gen_images,gpt_review}.py`, `core/templates/episode/images.yaml`, `core/remotion/src/components/Sabaan.tsx`, `core/tests/test_sabaan_style.py`, skill `{dung-tap,tu-lieu}`.

### 2026-12-13: triển khai 7 gói vá hệ thống T1–T7 từ QC kiểm toán độc lập Vòng 2 (Sếp duyệt)
- **T1 (`P0`, 4 bug dây chuyền `X1, X2, X3, X6`)**: (1) `ledger_main.py` chèn `entries:` vào cuối đúng khối trước `regex_entries:`, giới hạn quét `src_lines` trong đúng section và hỗ trợ gộp `regex_entries`; (2) `Callout.tsx` (`SceneCallouts59`) & `Episode.tsx` (giữ `/* [optin] */`, bảo toàn 100% `render.code_sha()`, không đụng `Sabaan.tsx`) bọc `BracketAt`/`CalloutAt` ngoài `illus` trong `<Sequence>` theo khung tương đối cảnh; (3) `frame_check.py` kiểm `callouts`/`hero`/`infocard` trước mọi `return ''` của `clip`/`doc`/`still`/`ai` và khóa đọc-gộp-ghi nguyên tử `qa/frame_check.json` bằng `threading.Lock()` + `os.replace()`; (4) khóa kép `X6`: `rz.image_origins()` chỉ bỏ qua `fallback == 'nasa_real_or_minimal'` khi đồng thời `past_4b(ep)` là True VÀ không còn tham chiếu trong `edl.json`, đồng thời `plan_lint.py` chặn cứng mọi cảnh còn dùng ảnh `fallback`/`rejected`.
- **T2 (`P0`, `X4, X8`)**: bổ sung `thumb_layers.py`, `check_cutout.py` và `.venv/bin/python .agents/skills/dong-goi/scripts/check_title.py` vào `core/runner_perms.yaml`; `gen_images.runner_problem(runner, step=...)` cho `thumb_layers.py` truyền `step='thumbnail'` (chấp nhận Neon Low, giữ sạch Điều 8); `runner.py` tách cờ `enforce_opus_chapters` & `allow_mcp` để Sonnet ở `runner.py cmd` không bị chặn lô 3–4 chương `dung` và giữ MCP vidIQ cho bước `thumbnail`, đồng thời bảo toàn 100% khóa cứng V1 cho mọi phiên Opus.
- **T3 (`P0`, `X9`)**: `pack.py` dùng `_chapter_scene_ids()` ưu tiên ánh xạ `id → ch` từ `build/episode.json` cho đủ 4 hàm (không rơi cảnh `[O-TON]`), và trích chọn lọc mục `2.1 + 2.3 + 3.8 E008` của `docs/title-thumbnail-rules.md` thay vì cắt cụt `cap=14000`.
- **T4–T5 (`P0`/`P1`, `X7, X10, X12`)**: quét sạch chỉ dẫn cũ trái v5.4/v5.3 ("model lỗi thì gọi Sonnet", Opus điền `ban-dich-vi.md`, số mục trỏ nhầm `12 & 17`), thêm chốt chặn `retired` trong `core/config.yaml`; đồng bộ prompt QC (`review-brief.md`, `qc-checklist.md`, `qc-chapter.md`, `qc-final.md`, `hook.yaml`) và skills (`craft-playbook.md`, `dung-tap`, `dat-tieu-de`, `phieu-loi-hua.md`, `quet-song`, `dang-tai`) với v5.9, v5.7 (`PA2 ≥ 70`), v5.4, v5.3, F7 (`voice: 3`).
- **T6–T7 (`P1`, `X11, X5, X13`)**: `ban_dich.py` trích thêm `hero` và `callouts` v5.9; `prep_assets.py` lưu sidecar hash cấu hình `crop`/`no_crop` cho ảnh tĩnh `still`; vá `doctor.py:404` (`ninerouter_key()`), `check_title.py:92` (`\s-\s`), `status.py:936` (khử trùng `message.id` theo `rank` cao nhất), `plan_lint.py:1433` (`color == 'red'` → `tone: 'danger'`); bổ sung bộ test hồi quy `core/tests/test_audit_v54_fixes.py`.

### 2026-12-13: quy trình duyệt đầu tập 2 bước — Chọn Chủ đề → Chọn đồng thời Tiêu đề & Hook text trên Thumbnail (Sếp chốt, áp từ E011+)
- **Trình tự bắt buộc trước khi viết kịch bản / sản xuất tập**:
  1. **Bước 1 — Chọn chủ đề (`quet-song`)**: trình Sếp chốt chủ đề (góc kể, dữ kiện thật, bảng cảnh then chốt, mức sàn tư liệu thật nếu ước < 75%).
  2. **Bước 2 — Chọn đồng thời Tiêu đề & Hook text trên thumbnail (`dat-tieu-de` / `dong-goi`)**: ngay sau khi Sếp chốt chủ đề, nghiên cứu mẫu vidIQ (≥ 100.000 view) và trình Sếp duyệt đồng thời bộ đôi **Tiêu đề** (DE + nghĩa VI, 45–70 ký tự) + **Hook text trên thumbnail** (2 dòng chữ IN HOA chuẩn E008: dòng 1 trắng, dòng 2 vàng rực, 2–6 từ, kèm nghĩa VI, không lặp chữ tiêu đề; có thể kèm PA1 khuyên / PA2 khác hướng rõ).
- **Hậu kiểm**: lưu cố định cặp `Tiêu đề đã chốt` + `Hook text thumbnail đã chốt` vào phiếu lời hứa (`promise.md`) để kịch bản bám trọn lời hứa của cả hai. Ở bước dựng thumbnail (`tao-thumbnail` / `thumb_layers.py`): **PA1 (bản khuyên) bắt buộc dùng đúng Hook text Sếp đã chốt ở Bước 2** (không tự ý đổi chữ nếu chưa báo Sếp); nếu Sếp chốt cả hook text cho PA2 thì bám đúng, còn nếu Sếp chỉ chốt 1 hook text thì PA2 tạo hướng bổ trợ khác rõ đúng chuẩn E008; vẫn giữ nguyên luật **giao kho đủ cả 2 phương án ảnh thumbnail không chờ Sếp duyệt lại ảnh** (Sếp tự chọn khi đăng).
- Ghi: `AGENTS.md`, `docs/{pipeline,title-thumbnail-rules,decisions}.md`, `.agents/skills/{quet-song,dat-tieu-de,dong-goi,tao-thumbnail,san-xuat-tap}/SKILL.md`, `.agents/skills/dong-goi/templates/phieu-loi-hua.md`.

### 2026-12-13: khóa luật cứng "TUYỆT ĐỐI KHÔNG DÙNG SVG TRONG VIDEO" (Sếp chốt, áp từ E011+, không sửa E010)
- Sau khi xem cảnh `s201` của E010 (vẽ 2 hình tròn SVG phẳng cho Trái Đất & Sao Thủy), Sếp ra luật cứng áp từ **E011+** (không đụng E010 hay tập cũ):
  1. **TUYỆT ĐỐI KHÔNG DÙNG `<svg>` TRONG VIDEO**: không vẽ hình tròn, hộp, path, đường nét hay đồ họa bằng `<svg>` trong cảnh video; bỏ hoàn toàn `illus_method: "a"` thuần SVG. Toàn bộ `core/remotion/src/` có **0 thẻ `<svg>`** (`Illus.tsx` bỏ nhánh vẽ `<svg>`, `Callout.tsx` & `Sabaan.tsx` chuyển sang HTML/CSS `div` giữ 100% thẩm mỹ v5.9, `Fx.tsx` `Grain` chuyển sang mẫu hạt PNG lặp cố định theo `seed % 12`).
  2. **Mọi đối tượng minh họa/sa bàn bắt buộc PNG nền trong** (`illus.layers` phải có ≥ 1 lớp chủ thể `role != "bg"`, KHÔNG tính lớp nền `role: "bg"`/`under`) theo thứ tự ưu tiên: **#1 (Tốt nhất)** = PNG nền trong **3D Technical Studio Model qua 9router** (lưu tái sử dụng vào kho `paths.asset_library`) → **#2** = **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong).
  3. **Fallback khi vượt trần `asset=2`**: cấm rơi về nền đen + hình vẽ SVG/vòng tròn trống; chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.
  4. **Nâng mức lỗi ở mọi cổng chấm**: vẽ vật thể/đồ họa bằng SVG hoặc hình tròn/hộp/nét phẳng thay vì PNG 3D 9router / ảnh thật tách nền là **LỖI NẶNG (CHẶN)** ở `plan_lint.py` (`E`), `gpt_review.py` (`severity == "major"`, `is_sheet_blocking`), và Neon High (`qc-chapter`, `qc-final`).
- Ghi: `AGENTS.md`, `core/config.yaml`, `docs/{visual-policy,review-brief,craft-playbook,pipeline,decisions}.md`, `core/templates/{briefs/qc-chapter.md,briefs/qc-final.md,episode/images.yaml}`, `core/scripts/{plan_lint,gpt_review,pack,gen_images}.py`, `core/remotion/src/components/{Illus,Callout,Sabaan,Fx}.tsx`, `.agents/skills/{dung-tap,tu-lieu,qc-tap,san-xuat-tap}/SKILL.md`, `core/tests/{test_no_svg,test_cutout,test_unify}.py`.

### 2026-12-17 — Phát hành Cinema Storytelling & Anti-AI Fingerprint Standard v1.5 (`space-studio-core v1.5.0`)
- **Người duyệt:** MrBeast & Sếp (luật cứng 10; đổi sổ tay Điều 6 trên bằng chứng chẩn đoán & đo thực nghiệm E011/E012 DE và E001 EN tại `research/storytelling-v15-calib.md`).
- **Nội dung:**
  - Chuẩn kể chuyện điện ảnh **L0–L7** (sổ tay A.13 DE / blueprint §5 EN) và danh mục chống dấu vân tay AI **AI-01…AI-15** trên 3 tầng (T1 Opus viết, T2 `storytelling_v15.py` + `script_check.py` chỉ trả `warns`/`rows`/`info` với **0 `errs` mới**, T3 Neon High `qc-script` chấm nguyên tắc "một bệnh, một mục, một mã").
  - **Ngoại lệ L0 > 5 mốc ngày lịch (Sếp chốt 2026-12-17):** giữ trần mặc định ≤ 5 mốc/tập (tập ngắn DE 15–20p / EN 12–18p: ≤ 4), nhưng **chấp nhận ngoại lệ > 5 (hoặc > 4) nếu mốc thời gian đó thực sự rất quan trọng và người xem cần biết chính xác**. Máy vẫn cảnh báo mềm `[L0]`, Neon High ghi `bỏ: [L0] ~dòng N — mốc bản lề đặc biệt quan trọng cần biết chính xác (ngoại lệ L0)` (0 điểm trừ); ngược lại ngày phụ/ngày họp/ký biên bản/nộp báo cáo vẫn bị trừ −2 ở `L0-ii` kể cả khi dưới trần 5.
  - Luồng tự sửa 1 lượt (`self_fix` ≤ 6 lượt trong cùng phiên Opus ≤ 35 lượt) + bắt buộc chạy lại `script_check.py` chốt `in_sha`.
  - Mục 5 DE tách **12 Native + 8 Anti-AI**; Mục 5 EN giữ **14 Native + 6 TTS** + nhãn `ai-fingerprint` trần 6 (Phương án C).
- **Phạm vi áp dụng (Luật cứng 16/17):** DE từ **E013+** (`core/config.yaml storytelling_v15.from: E013`), EN từ **E002+** (`profile/config.yaml storytelling_v15.from: E002`). Tập đang chạy giữ chuẩn cũ. Rollback tức thì bằng `storytelling_v15.enabled: false`.

### 2026-12-17 — Tối ưu mức Reasoning/Effort `High` (Phương án 1, `space-studio-core v1.6.0`)
- **Người duyệt:** Sếp chốt trực tiếp Phương án 1 (căn cứ báo cáo thực đo `E010`/`E011` DE và `E001` EN: riêng `qc-chapter` chiếm 81,6% tổng compute-time `Neon High`, trong khi `Neon Medium` nhanh hơn 35–40% và `qc-final` ở High đóng vai trò lưới an toàn cuối).
- **Nội dung triển khai (`space-studio-core v1.6.0`, đồng bộ cả DE & EN):**
  1. **Phân tầng lại Gemini 4 Neon:**
     - **Giữ `gemini_high` (`gemini-4-neon-high`) cho đúng 3 cổng:** `qc-final`, `qc-script`, `qc-voice`.
     - **Hạ xuống `gemini_med` (`gemini-4-neon-medium`) cho 4 hạng mục:** `qc-chapter` (mặc định Medium + escalation lên High có điều kiện), `vs-reference`, `qc-lexicon`, và `v52.fallback_review` (F2 dự phòng khi `cx/gpt-6.2-sol` lỗi 2 lần).
  2. **Cơ chế escalation có điều kiện cho `qc-chapter` (`chapter_high_escalation` trong `config.defaults.yaml` / `core/config.yaml` & `gemini_run.py`):** tự động nâng lên `gemini-4-neon-high` khi thỏa một trong 3 điều kiện: (a) chương vào lượt cuối `3/3` (`--full`) sau 2 lượt trượt; (b) điểm chấm Medium nằm vùng sát ngưỡng `[80, 86]` và `0 lỗi nặng` → gọi xác nhận High ngay (không tính vượt trần `<= 3` vòng); (c) chương có cờ dự phòng F2 (`fallback: true` từ `gpt_review.py`). Ghi rõ model thực chạy + lý do escalation vào `qa/gemini_runs.jsonl` và `qa/gates.jsonl`.
  3. **Vá 4 lỗi kiến trúc & bất nhất:**
     - `roles.py` (Điều 8 bước `dung`): tách bạch `authors` (`claude-opus-5-5`), `mechanical_runner_ok` (`gemini-4-neon-medium` chạy lệnh máy cơ học), và `graders` (`cx/gpt-6.2-sol`, `gemini-4-neon-medium`, `gemini-4-neon-high`) → `roles.py runner dung` vẫn giữ `gemini-4-neon-medium` (không đẩy sang `claude-sonnet-5-5`) và `roles.check()` PASS 100%.
     - `rz.py allowed_by()`: bỏ hardcode `[m['gemini_high']]`, đọc động từ `roles_v5.gemini_roles`; `chapter` nhận cả `gemini_med` & `gemini_high`; `lexicon`/`vs-reference` nhận `gemini_med` + tương thích lịch sử `gemini_high`; `_record_valid()` PASS cả bản ghi cũ lẫn mới (gồm F2 fallback).
     - `core/templates/briefs/qc-thumbnail.md`: sửa dòng 1 về đúng `gemini-4-carbon-medium` (tối đa 3 vòng).
     - `gemini_run.py`: bỏ hardcode chuỗi `"kênh YouTube tiếng Đức 'Raumzeugen'"`, đọc động tên kênh & ngôn ngữ từ `studio-profile.yaml` (`channel_prompt_header`).
  4. **Đồng bộ `DE/core/config.yaml`:** bổ sung đủ 5 khóa `v54.quota`/`v54.preflight` còn thiếu (`de_reserve_usd`, `en_buffer_adapt_usd`, `en_buffer_standalone_usd`, `en_cap_usd`, `vidiq_de_reserve`) cùng `roles_v5`, `v52.fallback_review`, `chapter_high_escalation`.
- **Kiểm soát rủi ro:** theo dõi tỷ lệ `qc-final` ĐẠT ngay vòng 1 trên 3 tập đầu áp dụng (mục tiêu ≥ 80%, điểm ≥ 88); có thể tinh chỉnh dải `chapter_high_escalation.borderline_score` ngay trong config nếu cần.

### 2026-12-17 — Cấm nhắc tên kênh chính xác trong kịch bản (`space-studio-core v1.6.1`)
- **Người duyệt:** Sếp chốt trực tiếp (2026-12-17, đồng bộ cả DE & EN từ `space-studio-core v1.6.1`).
- **Nội dung:**
  - **TUYỆT ĐỐI KHÔNG nhắc chính xác tên kênh vào trong lời đọc kịch bản** (cấm *Raumzeugen*, *Raumfahrt Archiv*, *Spaceflight Archive*, hoặc bất kỳ alias nào khai trong `studio-profile.yaml` `forbidden_channel_names`).
  - Khi cần nhắc đến kênh (ở CTA Nhịp 1, Nhịp 3 hoặc bất kỳ chỗ nào trong lời đọc), **chỉ nói chung chung là kênh** (*DE: „diesen Kanal“, „diesem Kanal“, „den Kanal“, „hier auf dem Kanal“; EN: „this channel“, „the channel“*).
  - `script_check.py`: gỡ yêu cầu cũ bắt buộc có tên kênh trong 25 s cuối (`close_tail`), thêm chốt chặn cứng (`errs`) theo word-boundary (không phân biệt hoa thường) cho mọi tên/alias trong `rz.forbidden_channel_names()` xuất hiện trong lời đọc (không tính comment/metadata).
  - `storytelling_v15.py`: cập nhật miễn trừ `brand` ở 25 s cuối (`close_n`) nhận diện bằng tín hiệu CTA kết (Like/Comment/kênh chung chung hoặc `cta_brand.signature` mới không chứa tên kênh).
  - `studio-profile.yaml` (DE & EN): cập nhật `cta_brand.signature` bỏ hẳn tên kênh và khai rõ `forbidden_channel_names`.
- **Phạm vi áp dụng:** từ `cta_v6.from` (DE `E013+`, EN `E001+`); không đụng `episodes/` lịch sử.

### 2026-12-17 — Hook Standard v1.7: H1–H6 (`space-studio-core v1.7.0`)
- **Người duyệt:** Sếp duyệt (2026-12-17) qua MrBeast; bản luật qua 3 vòng Neon High QC (62 → 91 → 94/100, 0 lỗi nặng). Đồng bộ cả DE & EN.
- **Bằng chứng:** vidIQ 17/12/2026, 9/9 outlier EN 3–6 tháng ngách tàu vũ trụ (kênh nhỏ, bứt phá 25x–2.781x) xoay quanh 1 bí ẩn cụ thể; đọc 4 transcript (Rocketyard, Rewynd3D, Beyond Measure, Charlotte M. Quin). Nhãn **[S] cho EN**, **[T] cho DE** (không có outlier DE đúng ngách trong 6 tháng → ngoại suy).
- **Nội dung:**
  - Sổ tay A.4 thay "Hook: hai cách mặc định" bằng **H1–H6**: H1 giây 0–7 cảnh cụ thể (nơi chốn + người/vật + 1 con số) hoặc O-Ton tự rõ nghĩa; H2 khoảng trống trung tâm (câu hỏi hoặc câu khẳng định treo) trước giây 35 lời đọc ≈ 76 chữ DE / 90 từ EN và trước Nhịp 1 (mở bằng O-Ton ≥ 12 s: ≤ 20–25 s); H3 người/nhóm cụ thể ≤ 30 s, người có tên ≤ 90 s; H4 hé 1–3 vật chứng hoặc 1 độ vênh trước Nhịp 1; H5 neo lại mỗi 25–30% kèm bằng chứng mới; **H6 bỏ hook dài 95–140 s** (liệt kê điều lạ dời sang mở Chương 1 bằng câu khẳng định, lộ trình gộp vào câu Nhịp 1 dùng hết suất meta AI-09).
  - `qc-checklist.md` Mục 1 (15đ): H1 4 · H2 5 · H3 3 (2 + 1) · H4 3; Mục 2: `H5` −1 mỗi dải 25–30% không neo, trong trần −6 v1.5; Mục 4 giữ nguyên (không chấm kép).
  - Máy `hook_v17.py` (gọi từ `script_check.py`): chỉ cảnh báo/info, **0 `errs`**. Cờ rollback `hook_v17.enabled`.
  - Giữ nguyên: L0–L7, AI-01…AI-15, CTA v6.0 (Nhịp 1 0:35–0:60), Ad-Safety, cấm tên kênh, Zero Spoiler, 100% Native.
- **Phạm vi áp dụng (luật cứng 16/17):** DE từ **E013+**, EN từ **E003+** (`hook_v17.from`); tập cũ không bị chấm; không đụng `episodes/`.
- **Hiệu lực:** thí nghiệm 3 tập; đo giữ chân 30 s / 60 s khi có số liệu; giữ hoặc bỏ sau 3 tập. CTA Nhịp 1 chỉ xét dời khi vidIQ nối kênh và có biểu đồ giữ chân phút 0–2 của ≥ 3 tập.

### 2026-12-23 — Chuẩn độ dài kênh Đức: 12-16 phút, áp từ E014
- **Người duyệt:** Sếp chốt 2026-12-23.
- **Nội dung:** tập mở sau (**E014+**) dài **12-16 phút**, thay chuẩn 22-26 (khung 15-30) của 2026-12-04. **E013 đang chạy giữ 22-26**, tập cũ không đụng (luật cứng 16, 17).
- **Đã sửa:** `AGENTS.md`, `studio-profile.yaml` (`length_groups` thêm `12-16`), hiến pháp 5.8 Điều 7, sổ tay 1.31 A.4, `card-rules.md` mục 3, la bàn 1.10, `pipeline.md` mục 0 và lệnh mở tập, `voice-konrad.md`, `review-brief.md`.
- **Số đi kèm là mức suy ra [T], chưa đo:** 3-4 bậc câu hỏi, 5-7 chương, khoảng 1.400-1.900 chữ, 3-5 đoạn tiếng gốc. Chỉnh sau 3 tập.
- **Mở tập:** `new_episode.py --length-group 12-16`. Ba nhóm cũ còn trong cấu hình cho E013 trở về trước; `core/` chưa chặn theo mã tập, nên người mở tập phải chọn đúng nhóm.
- **Chưa sửa vì là bản đồng bộ:** `core/rules/*.md`, skill `tu-lieu` và `viet-kich-ban` còn nêu ví dụ 22-26; sửa ở `space-studio-core` rồi sync.

## Đang chờ
- **Thư viện nhạc**: Chrome cần một tài khoản có kênh YouTube (kênh nào cũng được) để vào Audio Library (bộ đầu đã tải bằng tài khoản Sếp 2026-12-05; mở rộng vẫn cần tài khoản này).
- Banner làm lại (logo đã chốt 2026-12-06, avatar mới chờ Sếp thay trên YouTube Studio); tên các kênh 2-3 và bộ áo của chúng.
- Thư viện nhạc mở rộng lên 40-60 bài (18 bài trong thư viện, đếm 2026-12-07; E001-E005 dùng 17 bài khác nhau): cần tài khoản Google có kênh YouTube; chặn nhịp 1 tập/ngày từ khoảng E004.
- rclone đang dùng client_id chung của rclone, sẽ ngừng chạy trong năm 2026. Cần tạo client_id riêng cho remote `youtube-drive`.
