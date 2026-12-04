# 8. niche Raumfahrt: kênh YouTube tiếng Đức kể chuyện có thật của các sứ mệnh vũ trụ
`AGENTS.md` là bản duy nhất. `CLAUDE.md` chỉ chứa dòng `@AGENTS.md`. "Sếp" là người dùng. "Raumfahrt" (ngành vũ trụ) là tên tạm của dự án. Tên kênh: **Raumzeugen** (chốt 2026-12-04).

## Nhiệm vụ
- Sản xuất video dài 16:9, faceless (kênh không lộ mặt), tiếng Đức, cho khán giả Đức, Áo, Thụy Sĩ.
  - Độ dài 15-30 phút, mức chuẩn khoảng 22-26 phút. Chất liệu của chuyện quyết định độ dài; không kể chậm để kéo dài (hiến pháp Điều 7).
  - Sản lượng nhắm khoảng 1 tập/ngày. Tập xong vào **kho** kèm gói đăng; **Sếp lấy từ kho, chọn kênh (2-3 kênh trong ngách) và lịch đăng**. Video và metadata trong kho trung lập về kênh; mỗi video chỉ đăng trên một kênh (hiến pháp Điều 7a, sổ kho `docs/kho.md`).
- **Hiến pháp kênh** là `docs/channel-dna.md`. Mọi việc tuân theo hiến pháp. Bên dưới hiến pháp có:
  - Luật chuyên đề (phụ lục hiến pháp): `title-thumbnail-rules.md`, `card-rules.md`.
  - Sổ tay tay nghề `docs/craft-playbook.md` (kèm danh mục kho tư liệu `footage-sources.md`): mặc định; làm khác thì phải có bằng chứng, hoặc khai báo thí nghiệm (hiến pháp Điều 6).
  - La bàn đề tài `docs/topic-compass.md`: tìm sóng, xếp hạng đề xuất. Không chốt đề thay Sếp.
- Mỗi tập kể một chuyện có thật của ngành vũ trụ: sứ mệnh suýt hỏng, thảm họa, tàu thăm dò, con người, chuyện lạ trên quỹ đạo, cuộc đua vũ trụ.
- Ngách Sếp chốt ngày 2026-12-03 từ `projects/youtube/00. Dữ liệu - Nghiên cứu chung` (hồ sơ `niches/de-raumfahrt-geschichte.md`, 80/100). Bằng chứng: `docs/niche-brief.md`.
- Kênh tham chiếu để học công thức: Sternenakte (UC5rjGaEcdm-RmuRKcUD1y0A), hồ sơ `docs/reference-dna.md`.
  - **Không chép** lời, tiêu đề, hình, thumbnail, tên kênh, bảng màu của họ, kể cả khuôn câu đặc trưng (danh sách ở `docs/craft-playbook.md` A.1).
  - **Chuẩn tay nghề kịch bản**: video nhiều view nhất của họ, "Spinne ins All" (con nhện lên vũ trụ, 679k view), ghép với khung lớn của các video dài thắng (Challenger 32 phút, Apollo 40 phút). Học tay nghề, không học câu chữ. Áp dụng ở `docs/craft-playbook.md` A.
  - **Không làm lại** các đề họ đã làm (Voyager, Opportunity, Psyche, Mars 3, nhện trên Skylab, SpaceX suýt phá sản năm 2008), trừ khi có móc tin tức mới và góc khác hẳn.
- Không sửa repo niche khác.

## Ngôn ngữ
- Trao đổi, báo cáo với Sếp: tiếng Việt, ngắn gọn. Từ tiếng Đức luôn kèm nghĩa tiếng Việt.
- Nội dung video (kịch bản, tiêu đề, mô tả, thẻ trên hình): tiếng Đức tự nhiên. Mỗi kịch bản có bản lược tiếng Việt để Sếp duyệt ý.

## Bộ máy sản xuất
- **Đề xuất đề**: theo `docs/topic-compass.md`.
  - Quét sóng mới nhất (1 ngày → 3 ngày → 1 tuần → 2 tuần → 1 tháng), cả trong ngách lẫn ngách lân cận. Dùng vidIQ khi lấy được dữ liệu.
  - Đưa Sếp 3-5 đề đã xếp hạng, mỗi đề giải thích rõ sóng đang bám. **Sếp chọn đề.** Các cổng duyệt khác sẽ quy định cùng trình tạo video nhiều agent.
  - Hết credit vidIQ ở bất kỳ bước nào: báo Sếp xác nhận có bỏ qua được không, không tự bỏ qua.
- **Kịch bản và kiểm dữ kiện**: Claude, theo `docs/craft-playbook.md` A.
  - Gồm: thang câu hỏi, khung tập theo nhóm độ dài, kiểu cấu trúc, giọng điều tra quanh "nhân chứng" (tiếng và tài liệu gốc).
  - Chạy script tự kiểm trước TTS (A.9). Ghi vào nhật ký tập.
  - Mỗi con số và ngày tháng có nguồn trong `research/<mã tập>/facts.md`.
- **Tư liệu hình**: video tư liệu là ưu tiên số 1 (`docs/footage-sources.md`).
  - Cắt cảnh bằng ffmpeg (dò điểm cắt) và kiểm bằng ảnh ghép khung hình.
  - Mỗi tập có danh sách cắt dựng `edl.json` và một bảng nguồn.
- **Dựng**: Remotion theo phong cách B (`craft-playbook.md` B.1-B.3). Mẫu mới nhất: `pilot/apollo13-test/` (bản B: sa bàn, tiếng gốc, nhạc tự hạ theo giọng, SFX). Mẫu cũ: `pilot/laika/`.
- **Giọng**: Konrad (`vYm4B0DErmDBF04R0grX`), model `eleven_v3`, stability khoảng 0,55, gọi qua `platform/tts` (skill `tts`). Không thêm API key vào dự án.
  - Mốc thời gian từng từ: chạy mlx-whisper tại máy, tắt nối ngữ cảnh. `tts align` có thể lặp ảo.
- **Ảnh minh họa AI**: dùng khi không tìm được tư liệu thật, nằm trong phần tối đa khoảng 20% không phải video.
  - Gọi qua 9router (`cx/gpt-image-2.6-sunburst`, runbook `operations/runbooks/9router-images.md`).
  - Ảnh AI **trông như ảnh thật**: nhãn nhỏ "KI-Illustration" ở góc trên phải, độ mờ khoảng 70%. Ảnh AI kiểu minh họa: không nhãn. Thumbnail: không nhãn. Luôn nói rõ trong mô tả (Sếp chốt 2026-12-04, `craft-playbook.md` B.1).
- **Font video**: Barlow Condensed (tên chương), IBM Plex Sans, IBM Plex Mono, IBM Plex Serif (Google Fonts, OFL), theo `craft-playbook.md` B.1.
- **Duyệt**: Gemini 4 Neon (`agy --model gemini-4-neon-high`) xem và nghe bản dựng 480p trước khi vào kho: soi khớp hình với lời, lỗi sai thời đại, lặp cảnh, lỗi đọc. Người duyệt không phải người dựng. Đây là người duyệt tiếng Đức duy nhất (không có người bản ngữ).
  - Dạng dài cắt thành 3 đoạn khoảng 9-10 phút, mỗi đoạn gửi kèm toàn bộ kịch bản.
  - Chạy không tương tác thì đưa nội dung file thẳng vào lời nhắc, vì chế độ này bị chặn quyền đọc file.
- **Khi đăng** (người đăng làm, lúc lấy từ kho): gắn phần riêng của kênh, cài đặt theo `craft-playbook.md` C.2, đăng chế độ riêng tư chờ kiểm Content ID rồi mới công khai. Impressum do Sếp xử lý ở cấp tài khoản, ngoài quy trình sản xuất.

## Luật cứng
1. **Video trước, ảnh sau.**
   - Video tư liệu chuyển động chiếm ít nhất khoảng 80% thời lượng. Ảnh tĩnh và đồ họa chỉ để bổ sung.
   - Một video gốc được cắt thành nhiều cảnh. Mỗi đoạn chỉ dùng một lần, trừ khi thật cần.
2. **Chỉ nguồn hợp pháp**: phạm vi công cộng (NASA; Cục Lưu trữ Mỹ NARA thì đọc "Use Restriction" từng hồ sơ) hoặc giấy phép cho phép (CC BY/BY-SA có ghi tên). Ghi giấy phép từng nguồn trong bảng nguồn của tập. Không dùng tư liệu chưa rõ bản quyền.
3. **Đúng thời đại.**
   - Hình phải khớp năm và sự vật được nhắc.
   - Hình chỉ minh họa thì ghi "Symbolbild".
   - Không để thiết bị hiện đại (ví dụ ISS) lọt vào cảnh của năm cũ.
4. **Thẻ trên hình theo `docs/card-rules.md`**: mặc định không đặt thẻ. Có ngân sách và giới hạn mật độ theo độ dài video. Thẻ không chép lại lời đọc.
5. **Đề tài có người chết** kể tôn trọng, không phô cảnh. Không phát âm thanh ghi lại lúc tổ bay tử nạn (hiến pháp Điều 3 mục 5).
6. **Đề tài dính Quốc xã** (V2, Peenemünde, von Braun) phải kể kèm phê phán.
7. **Không giật tít sai sự thật** kiểu "NASA BESTÄTIGT: Signal…". Tiêu đề phải đúng với nội dung.
8. **Mỗi tập khác tập trước** ở câu chuyện, cú lật và đồ họa (chính sách inauthentic content, tức nội dung không chân thực, của YouTube).
9. **GitHub chỉ chứa hệ thống, cấu hình, tài liệu.** Media, tư liệu tải về và thành phẩm để ở máy hoặc trên Drive (đã gitignore).
10. **Đổi `docs/channel-dna.md`, `docs/card-rules.md`, `docs/title-thumbnail-rules.md` hoặc quyết định trong `docs/decisions.md` phải hỏi Sếp.**
11. **Dữ kiện có nguồn, không chép đối thủ.** Mọi lời trích có nguồn trong `facts.md`. Không chép câu và khuôn câu đặc trưng của đối thủ (hiến pháp Điều 3 mục 1 và 8). Kịch bản qua bước kiểm ở `craft-playbook.md` A.1 trước khi chạy TTS.
12. **Minh bạch về AI**: luôn nói rõ giọng kể là giọng tổng hợp và có dùng ảnh AI, bằng câu nói ở đầu tập và dòng trong mô tả; bật nhãn YouTube khi chính sách yêu cầu. **Trên hình chỉ có nhãn nhỏ "KI-Illustration" cho ảnh AI trông như thật; thumbnail không nhãn** (hiến pháp Điều 3 mục 9, Sếp chốt 2026-12-04).

## Tài liệu
- `docs/niche-brief.md`: vì sao chọn ngách, số liệu, rủi ro.
- `docs/reference-dna.md`: công thức kênh tham chiếu và bài học từ mổ video top.
- `docs/kho.md`: sổ kho video (mã tập, trạng thái, kênh được giao).
- `research/agent-pipeline-2026-12-04/de-xuat-v4.md`: bộ máy nhiều agent (phân vai model, luồng một tập, bốn lớp chặn trước bản cuối), Sếp duyệt 2026-12-04. Đây là đầu vào cho trình tạo video của Sếp; không đổi luật nào.
- `docs/channel-dna.md`: **hiến pháp kênh** (bản 4.5, Sếp duyệt 2026-12-04). Căn cứ và nhật ký QC ở `research/niche-dna-2026-12-04/`.
- `docs/craft-playbook.md`: sổ tay tay nghề gồm kịch bản, hình, âm thanh, đóng gói, vận hành, đo lường, bài học từ thí nghiệm.
- `docs/topic-compass.md`: la bàn đề tài gồm quét sóng, lọc, tìm góc mới, mẫu đề xuất có xếp hạng.
- `docs/card-rules.md`: quy tắc đặt thẻ trên hình.
- `docs/title-thumbnail-rules.md`: nguyên tắc tiêu đề và thumbnail (v4.4, Sếp duyệt 2026-12-04). Dữ liệu và nhật ký QC ở `research/packaging-2026-12-04/`.
- `docs/channel-page.md`: tên, mô tả, từ khóa kênh.
- `docs/footage-sources.md`: kho tư liệu hợp pháp và cách lấy (tầng 2, được bổ sung nguồn mới; luật giấy phép ở hiến pháp Điều 3 mục 2).
- `docs/decisions.md`: quyết định đã chốt và đang chờ.
- `docs/topic-backlog.md`: 100 đề tài tham khảo, không phải đề đã chốt. Đề NASA/ESA có kho video dày hơn.
- `pilot/laika/`: mã Remotion và danh sách cắt dựng của video thử Laika. Media nằm ở `projects/youtube/00. Dữ liệu - Nghiên cứu chung/cache/pilot-laika/`.

## Trạng thái
- Khung dự án dựng ngày 2026-12-03.
- Video thử Laika bản 4 được Gemini chấm 7,0/10, với khoảng 88% thời lượng là video.
- Nguyên tắc tiêu đề và thumbnail v4.4 đã duyệt ngày 2026-12-04.
- Ngày 2026-12-04: hiến pháp 4.5, sổ tay tay nghề 1.9, la bàn đề tài 1.6 (Sếp duyệt sau rà soát tổng thể `research/audit-2026-12-04/`). Đã chốt: giọng Konrad, nhạc YouTube Audio Library, font IBM Plex + Barlow Condensed. Không làm video thí điểm.
- Chưa chốt:
  - Chưa chọn đề nào; mọi vùng đề mới là định hướng.
  - Cổng duyệt từng bước (quy định cùng trình tạo video nhiều agent).
  - Logo và banner làm lại; tên các kênh 2-3 của ngách.
  - Shorts: chưa làm.
  - Bộ mẫu Remotion dùng chung, khung file cho mỗi tập, các script kiểm (A.9, C.3, tỉ lệ video).
