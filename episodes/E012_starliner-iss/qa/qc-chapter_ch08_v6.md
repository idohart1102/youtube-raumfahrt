# Báo cáo qc-chapter: E012, chương ch08 „Neun Monate“

**Cách chấm:** em đã đọc hết 11 tờ khung hình (0–122,8 s), bản chép lời Whisper và số đo tiếng. Em không nghe trực tiếp được audio.mp3, nên phần độ to tương đối nhạc/giọng, chỗ nhạc tắt và SFX em không kiểm được bằng tờ khung hay bản chép lời. Tờ khung lấy 1 khung mỗi giây, nên cảnh ngắn hơn 1 s có thể không thấy.

## Đối chiếu lời và hình theo mốc

| Lời (mốc) | Hình | Đánh giá |
|---|---|---|
| 0,0–7,1 Williams nhận quyền chỉ huy ISS | 0–8 Falcon 9 cất cánh (chụp từ trên không), tên chương „Neun Monate“ | Lệch lời (s122) |
| 7,7–12,7 Kononenko bàn giao trạm | 8–14 ảnh chân dung Kononenko, ảnh tĩnh | Đúng người, nhưng không phải lễ bàn giao (s002) |
| 13,9–19,2 tàu chở hàng Mỹ và Nga | 14–19 mô-đun hàng trong phòng sạch dưới mặt đất | Yếu |
| 19,7–28,0 khoảng 150 thí nghiệm | 19–29 thao tác mẫu, rau trồng, Williams/Wilmore trong phòng thí nghiệm | Khớp |
| 28,8–43,5 ra ngoài trạm, kỷ lục, Whitson | 29–35 camera mũ EVA kèm thẻ; 35–41 ảnh EVA; 41–44 chân dung Whitson | Khớp, đổi hình đúng lúc |
| 44,4–52,5 Columbus / Oberpfaffenhofen | 44–53 hộp găng thí nghiệm (glovebox) | Không thấy Columbus hay trung tâm Col-CC |
| 52,9–62,2 suất ghế châu Âu, Crew Dragon | 53–58 Dragon trên quỹ đạo; 58–63 Falcon 9 rời bệ | Chấp nhận được (lời nói chung) |
| 62,8–68,4 Gerst, Maurer, Sieber | 63–65 Gerst; khoảng 65 Maurer; 66–69 Sieber cùng Bill Nelson | Đổi hình đúng tên, nhưng chữ đè người (xem bảng lỗi) |
| 69,3–93,3 CNN, „vorbereitet und entschlossen“ | 69–72 glovebox; 72–76 Williams và Wilmore trả lời phỏng vấn từ ISS; 76–83 Wilmore; 83–88 EVA; 88–94 sinh hoạt trên trạm | Khớp |
| 94,0–114,8 Crew-10, tách cập, đáp biển, cá heo | 94–98 khung chia đôi ISS kèm thẻ; 98–105 Dragon tách cập; 105–111 dù; 111–115 khoang nổi trên biển, cá heo thấy rõ | Khớp tốt, đổi hình đúng từ khóa |
| khoảng 115–121 o08 | Phòng điều khiển nhìn màn hình đáp biển; phụ đề „Splashdown – Crew-9 ist zurück auf der Erde!“ / „Sprecherin, NASA · 2025“ | Phụ đề đúng luật: 1 dòng, không ngoặc kép, có vai trò + nguồn + năm |

**Thẻ và thanh dòng thời gian:**
- Thẻ „30. Januar 2025 · Außeneinsatz US-EVA 92“ (29–34 s): ngày và số hiệu EVA khớp lời („Im Winter… fünfeinhalb Stunden“). Thẻ cho thông tin mới, không chép lời, một dòng góc dưới trái. Đạt.
- Thẻ „16. März 2025 · Ankunft Crew-10“ (95–98 s): đúng ngày, hiện ngay sau „Mitte März… Crew-10“, nằm trên dải nền tối, không đè hình. Đạt.
- Thanh chương „Sept. 2024 → 18. März 2025“ hiện từ khoảng 4 s sau tên chương, chấm tiến độ chạy đều. Mảnh, không giống slide.

**Các mục khác:**
- Tên chương chỉ ghi tên, đọc rõ.
- Không có SVG hay hình vẽ phẳng. Không có nhãn Symbolbild hay chữ báo AI. Không có khung đen.
- Logo R thấy ở mọi khung.
- s303 (Whitson, 41–44 s): ở tờ khung, mốc „18. März 2025“ cách vai áo cam khoảng 20 px tờ (≈ 55 px ở 720p). Có vẻ đã sửa, nhưng cần xác nhận trên khung gốc.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 0,0–14,0 (s122 + s002) | **nặng** | Câu mở chương nói Williams nhận quyền chỉ huy từ Kononenko trước vụ phóng. Hình lại là Crew-9 cất cánh (0–8), rồi một ảnh chân dung Kononenko không phải lúc bàn giao (8–14). Suốt 14 giây sự kiện then chốt không lần nào lên hình. | Thay 0–8 bằng tư liệu NASA lễ bàn giao trên ISS ngày 22/09/2024 (đưa chìa khóa tượng trưng, Kononenko và Williams cùng khung). Dời cảnh phóng sang chỗ khác hoặc bỏ. Giữ chân dung tối đa 2–3 s, hoặc thay bằng khung trích từ chính lễ bàn giao. Sửa năm sự kiện trong dữ liệu thành 2024. |
| khoảng 65 (s050_m) | **nặng** | LỖI NẶNG v5.9: cả hai mốc chữ của thanh chương („Sept. 2024“ trái, „18. März 2025“ phải) đè lên bộ đồ của Matthias Maurer. | Thu nhỏ và nâng chân dung, chừa dải nền tối dưới bộ đồ cho hai mốc. Giữ nguyên độ cao chuẩn của thanh chương. |
| 66–69 (s050_s) | **nặng** | LỖI NẶNG v5.9: mốc „18. März 2025“ đè tay áo xanh (cờ Thụy Sĩ) của Marco Sieber. Mốc „Sept. 2024“ cũng chạm áo vest của người bên trái. | Đổi bố cục hoặc chọn ảnh Sieber có nền trống ở hai góc dưới. Hoặc cắt và nâng khung để hai người cách đáy ≥ 120 px. |
| 63–66 | nhẹ | Cảnh Maurer chỉ thấy ở 1 ô khung (≈ 1–2 s), nằm giữa Gerst (≈ 2 s) và Sieber. Có nguy cơ dưới 1 s, nhịp giật. | Đo lại độ dài. Kéo cảnh Maurer lên ≥ 1,5 s bằng cách cắt bớt Gerst, hoặc gộp Gerst và Maurer vào một ảnh chung. |
| 8–14 | nhẹ | Chân dung Kononenko đứng gần như yên 6 s. Thanh chương chạy ngang thân bộ đồ ở mép dưới. | Rút còn ≤ 3 s, thêm chuyển động máy nhẹ, nâng khung. |
| 14–19 | nhẹ | Lời nói tàu chở hàng Mỹ và Nga tiếp tế định kỳ. Hình là một mô-đun đang xử lý dưới phòng sạch, gần như đứng yên, không thấy tàu Nga. | Đổi sang tư liệu NASA cảnh Cygnus/Dragon CRS hoặc Progress cập ISS trong giai đoạn 10/2024–3/2025. |
| 44–53 | nhẹ | Câu góc DACH (Columbus, DLR Oberpfaffenhofen) đặt trên một glovebox không xác định được là trong Columbus. Không có hình Col-CC. | Chèn 3–4 s tư liệu ESA/DLR phòng Col-CC Oberpfaffenhofen, hoặc tư liệu bên trong Columbus. |
| 53–58 (s304) | nhẹ | Dragon (nhiều khả năng là Freedom/Crew-9) minh họa „Europas Astronauten erreichen die Station…“, nhưng chưa khai stand_in. Lời nói chung nên không nặng. | Khai stand_in, hoặc đổi sang Dragon chở phi hành gia ESA (vd Ax-3/Wandt, Crew-3/Maurer). |
| 72–76 | nhẹ | Biểu tượng NASA tròn của bản phát gốc nằm ngay dưới logo R (chữ tư liệu dưới logo). | Phóng hoặc cắt khung (anchor) để đẩy biểu tượng NASA ra ngoài, hoặc làm mờ góc phải trên của nguồn. |
| 111–115 | nhẹ | Chữ watermark „NASA“ của nguồn đè chồng vào logo R. | Phóng/cắt khung đẩy watermark ra ngoài khung. |
| toàn chương | không kiểm được | Nhạc dưới giọng, nhạc tắt khi o08 (mute_music), SFX: không nghe được. Số đo chung bình thường (−14,3 LUFS, LRA 2,5, đỉnh thật −1,8 dBFS, không có khoảng im > 0,8 s). Whisper không chép câu tiếng Anh của o08 nên không xác nhận được tiếng gốc có rõ không. | Người chấm nghe được cần xác nhận nhạc tắt ở khoảng 114,8–121 s và o08 nghe rõ. |

**Giọng đọc (theo bản chép lời):** không thấy lặp chữ hay nuốt chữ. Các con số đọc đúng: 150, 900, 62, fünfeinhalb, 18. März 2025. „Haig“ và „Gorbunov“ chỉ là cách Whisper chép tên, đều nằm trong lexicon_ok, không chê. Âm sắc và độ thật của giọng thì em không kiểm được.

**Tư liệu thật:** em ước khoảng 80–85% thời lượng chương (phần lớn là video NASA; chân dung tĩnh không tính). Đạt sàn riêng 65% của tập.

## Điểm (docs/qc-checklist.md, mục Chương)

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 17/25 |
| Âm thanh (chủ yếu chưa kiểm được) | 16/20 |
| Chữ trên hình | 7/15 |
| Chuyển động, điểm cắt, rác tư liệu | 12/15 |
| Đúng thời đại, đúng vật | 12/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **73/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 73; LỖI NẶNG: 3
