# 8. niche Raumfahrt: kênh YouTube tiếng Đức kể chuyện có thật của các sứ mệnh vũ trụ
`AGENTS.md` là bản duy nhất. `CLAUDE.md` chỉ chứa dòng `@AGENTS.md`. "Sếp" là người dùng. "Raumfahrt" (ngành vũ trụ) là tên tạm của dự án. Tên kênh chưa chốt.

## Nhiệm vụ
- Sản xuất video dài 16:9, khoảng 10-12 phút, faceless (kênh không lộ mặt), tiếng Đức, cho khán giả Đức, Áo, Thụy Sĩ.
- Mỗi tập kể một chuyện có thật của ngành vũ trụ: sứ mệnh suýt hỏng, thảm họa, tàu thăm dò, con người, chuyện lạ trên quỹ đạo, cuộc đua vũ trụ.
- Ngách Sếp chốt ngày 2026-12-03 từ `projects/youtube/00. Dữ liệu - Nghiên cứu chung` (hồ sơ `niches/de-raumfahrt-geschichte.md`, 80/100). Bằng chứng: `docs/niche-brief.md`.
- Kênh tham chiếu để học công thức: Sternenakte (UC5rjGaEcdm-RmuRKcUD1y0A), hồ sơ `docs/reference-dna.md`.
  - **Không chép** lời, tiêu đề, hình, thumbnail, tên kênh, bảng màu của họ.
  - **Không làm lại** các đề họ đã làm (Voyager, Opportunity, Psyche, Mars 3, nhện trên Skylab, SpaceX), trừ khi có móc tin tức mới và góc khác hẳn.
- Không sửa repo niche khác.

## Ngôn ngữ
- Trao đổi, báo cáo với Sếp: tiếng Việt, ngắn gọn. Từ tiếng Đức luôn kèm nghĩa tiếng Việt.
- Nội dung video (kịch bản, tiêu đề, mô tả, thẻ trên hình): tiếng Đức tự nhiên. Mỗi kịch bản có bản lược tiếng Việt để Sếp duyệt ý.

## Bộ máy sản xuất
- **Kịch bản và kiểm dữ kiện**: Claude.
  - Khuôn 6 phần ở `docs/channel-dna.md`.
  - Mỗi con số và ngày tháng có nguồn trong `research/<mã tập>/facts.md`.
- **Tư liệu hình**: video tư liệu là ưu tiên số 1 (`docs/footage-sources.md`).
  - Cắt cảnh bằng ffmpeg (dò điểm cắt) và kiểm bằng ảnh ghép khung hình.
  - Mỗi tập có danh sách cắt dựng `edl.json` và một bảng nguồn.
- **Dựng**: Remotion. Bản mẫu đã chạy ở `pilot/laika/` (LaikaV4 là bản dùng video).
- **Giọng**: Konrad (`vYm4B0DErmDBF04R0grX`), model `eleven_v3`, stability khoảng 0,55, gọi qua `platform/tts` (skill `tts`). Không thêm API key vào dự án.
  - Mốc thời gian từng từ: chạy mlx-whisper tại máy, tắt nối ngữ cảnh. `tts align` có thể lặp ảo.
- **Ảnh minh họa AI**: chỉ dùng khi không có tư liệu thật.
  - Gọi qua 9router (`cx/gpt-image-2.6-sunburst`, runbook `operations/runbooks/9router-images.md`).
  - Ghi "KI-Illustration" trên hình.
- **Duyệt**: Gemini 4 (`agy --model gemini-4-neon-high`) xem và nghe bản dựng 480p trước khi đăng: soi khớp hình với lời, lỗi sai thời đại, lặp cảnh, lỗi đọc. Người duyệt không phải người dựng.

## Luật cứng
1. **Video trước, ảnh sau.**
   - Video tư liệu chuyển động chiếm ít nhất khoảng 80% thời lượng. Ảnh tĩnh và đồ họa chỉ để bổ sung.
   - Một video gốc được cắt thành nhiều cảnh. Mỗi đoạn chỉ dùng một lần, trừ khi thật cần.
2. **Chỉ nguồn hợp pháp**: phạm vi công cộng (NASA, Cục Lưu trữ Mỹ CC0) hoặc giấy phép cho phép (CC BY/BY-SA có ghi tên). Ghi giấy phép từng nguồn trong bảng nguồn của tập. Không dùng tư liệu chưa rõ bản quyền.
3. **Đúng thời đại.**
   - Hình phải khớp năm và sự vật được nhắc.
   - Hình chỉ minh họa thì ghi "Symbolbild".
   - Không để thiết bị hiện đại (ví dụ ISS) lọt vào cảnh của năm cũ.
4. **Thẻ trên hình theo `docs/card-rules.md`**: mặc định không đặt thẻ. Có ngân sách và mỗi hồi tối đa 1 thẻ. Thẻ không chép lại lời đọc.
5. **Đề tài có người chết** kể tôn trọng, không phô cảnh.
6. **Đề tài dính Quốc xã** (V2, Peenemünde, von Braun) phải kể kèm phê phán.
7. **Không giật tít sai sự thật** kiểu "NASA BESTÄTIGT: Signal…". Tiêu đề phải đúng với nội dung.
8. **Mỗi tập khác tập trước** ở câu chuyện, cú lật và đồ họa (chính sách inauthentic content, tức nội dung không chân thực, của YouTube).
9. **GitHub chỉ chứa hệ thống, cấu hình, tài liệu.** Media, tư liệu tải về và thành phẩm để ở máy hoặc trên Drive (đã gitignore).
10. **Đổi `docs/channel-dna.md`, `docs/card-rules.md` hoặc quyết định trong `docs/decisions.md` phải hỏi Sếp.**

## Tài liệu
- `docs/niche-brief.md`: vì sao chọn ngách, số liệu, rủi ro.
- `docs/reference-dna.md`: công thức kênh tham chiếu và bài học từ mổ video top.
- `docs/channel-dna.md`: DNA kênh mình (bản nháp).
- `docs/card-rules.md`: quy tắc đặt thẻ trên hình.
- `docs/footage-sources.md`: kho tư liệu hợp pháp và cách lấy.
- `docs/decisions.md`: quyết định đã chốt và đang chờ.
- `docs/topic-backlog.md`: 100 đề tài. Ưu tiên đề NASA/ESA vì kho video dày.
- `pilot/laika/`: mã Remotion và danh sách cắt dựng của video thử Laika. Media nằm ở `projects/youtube/00. Dữ liệu - Nghiên cứu chung/cache/pilot-laika/`.

## Trạng thái
- Khung dự án dựng ngày 2026-12-03.
- Video thử Laika bản 4 được Gemini chấm 7,0/10, với khoảng 88% thời lượng là video.
- Chưa chốt: tên kênh, bản 5 theo quy tắc thẻ mới, bộ mẫu Remotion dùng chung, nhạc nền, thumbnail.
