# Báo cáo qc-chapter: E012, chương ch00 (hook, 0:00–1:02)

**Đã kiểm gì:** em đã đọc hết 6 tờ khung hình (giây 0–62), bản chép lời Whisper và số đo tiếng. Em không phát trực tiếp được video và tiếng, nên những phần sau **không kiểm được bằng tờ khung/bản chép**:
- Tỉ lệ nhạc so với giọng, SFX, độ sạch của giọng.
- Cảnh hoặc lóe hình ngắn hơn 1 s, và độ mượt ở mối nối cảnh.

## Diễn biến hình theo mốc
| Đoạn | Hình | Lời |
|---|---|---|
| 0–5 s | Starliner lơ lửng trên rìa Trái Đất, tư liệu NASA | „Rund 200 Meter vor der ISS…“ khớp |
| 6–12 s | Bóng tối mô-đun ISS, Starliner nhỏ phía xa. Thẻ hook Cấp 1 hiện từ 7 s đến khoảng 11 s: „6. JUNI 2024 · 200 M VOR DER ISS / 5 TRIEBWERKE AUS“ | „Es ist Boeings Starliner… 6. Juni 2024“ khớp |
| 13–16 s | Mặt trước Starliner tiến lại, có rìa Trái Đất | khớp |
| 17–23 s | Camera ghép nối ban đêm, ánh xanh, cổng ghép có đèn | „Wilmore… Handsteuerung… Haltepunkt“ khớp hành động |
| 24–29 s | Starliner thấy rõ mô-đun dịch vụ, cạnh khối ISS | „Am Servicemodul… Steuertriebwerk“ khớp |
| 30–36 s | Mặt trước Starliner, nền đen | „5 von 28…“ khớp |
| 37–42 s | **Lặp lại đúng cú máy 24–29 s** | „Rückzug von der Station“ |
| 43–48 s | Wilmore và Williams bên máy bay T-38 | „Geplant… acht Tage… Wilmore und seine Pilotin“ khớp, cắt đúng đầu câu |
| 49–52 s | Nhìn từ trên cao: tàu vớt và khoang Dragon dưới biển | „…nicht mit Boeing“ khớp tốt. **Có logo NASA của nguồn đè sát logo R** |
| 53–62 s | Starliner nhìn từ trên xuống Trái Đất | Nhịp 1 „…in den Akten – abonnier…“ |

## Bảng lỗi
| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 49–52 s | nhẹ | Logo NASA của phim nguồn nằm ngay góc phải trên, chồng vào logo R (khung đọc thành „NA‑R“). Đây là logo bên khác, lại nằm dưới logo kênh. | Phóng 110–115% và đặt `anchor` lệch trái-dưới để cắt mất logo nguồn, hoặc lấy bản tư liệu sạch không logo. |
| 37–42 s | nhẹ | Dùng lại đúng đoạn tư liệu của 24–29 s, cùng khung, chỉ cách nhau 7 s. | Đổi sang đoạn khác cùng sự kiện, ví dụ cảnh Starliner giữ vị trí hoặc một góc ISS khác từ cùng băng. Hoặc bỏ 24–29 s và kéo 30–36 s dài ra. |
| 6–12 s | nhẹ | Cảnh rất tối. Starliner chỉ là chấm nhỏ, mô-đun ISS gần như chỉ còn bóng đen. Trên điện thoại khó nhận ra chủ thể trong 60 s đầu. | Nâng sáng và tương phản vùng trung tính, hoặc đẩy máy vào Starliner. |
| 24–29 s, 37–42 s | nhẹ | Khối ISS ở mép phải bị nhòe vệt ngang, có thể do nén hoặc xen dòng của băng gốc. | Khử xen dòng hoặc cắt cúp lệch trái để mép nhòe ra khỏi khung. |
| 0:00–0:01 | nhẹ | Số đo cho thấy 1 s im lặng ở đầu chương (< −45 dB), trong khi đây là giây đầu của tập. | Kéo giọng lên sớm hơn khoảng 0,5–0,8 s, hoặc đặt tiếng nền không gian nhẹ lên giây đầu. |
| 10,8–11,0 s | không kiểm được | Whisper tách „6.“ và „Juni“ thành hai đoạn. Có thể giọng ngắt giữa ngày và tháng, cũng có thể chỉ do Whisper chia câu. | Nghe lại đoạn này. Nếu có ngắt thì tạo lại đoạn giọng. |

## Các mục đã soát và đạt
- **Nhịp mở:** lần chuyển cảnh đầu nằm trong khoảng 5–6 s, đạt khung 5,0–6,5 s. Thẻ hook Cấp 1 hiện ở cảnh thứ hai, đã có trên khung 7 s nên đạt ≤ 7,0 s. Thẻ đứng khoảng 5 s.
- **Thẻ hook:** ngày 6/6/2024, 200 m và 5 động cơ tắt đều khớp kịch bản. Thẻ nằm ở góc trên trái, không chạm Starliner hay logo, không có chữ trong dải 40 px đáy. Thẻ không chép lời: câu „5 von 28“ chỉ đọc ở giây 30.
- **Chữ trên hình:** không có nhãn Symbolbild, nhãn AI, chữ nguồn hay vòng nét đứt. Cả chương không có cảnh minh họa hay sa bàn, nên không có SVG. Đúng danh sách là không có chú thích, thẻ thông tin hay thanh dòng thời gian (ch00).
- **Cảnh:** không cảnh nào dưới 1 s, không chuỗi cảnh ngắn. Cảnh dài nhất là 53–62 s, khoảng 9 s, dưới ngưỡng 12 s.
- **Logo R:** thấy ở mọi khung đã xem.
- **Thời đại và vật:** toàn bộ là tư liệu CFT năm 2024 và cảnh Crew-9 đáp biển năm 2025, đúng tàu. Cảnh Dragon dưới biển đặt dưới câu „nicht mit Boeing“ là đúng. Tư liệu thật gần như 100%, vượt sàn của tập.
- **Ba câu hỏi bắt buộc cho ảnh tĩnh (ảnh tổ bay ở 43–48 s):** đúng người, không khẳng định thời điểm cụ thể, sắc thái trung tính. Đạt.
- **Lời:** theo bản chép, lời khớp kịch bản từng câu, không lặp chữ hay nuốt chữ. Tên Starliner, NASA, ISS, Butch Wilmore, Boeing nằm trong danh sách đã duyệt. Các số „200 Meter“, „5 von 28“, „286 Tagen“, „8 Tage“ đều đúng.
- **Âm thanh:** chương không có tiếng gốc. Độ to tích hợp −14,4 LUFS, LRA 3,3 LU, đỉnh thật −1,7 dBFS, đều trong ngưỡng an toàn. Riêng nhạc so với giọng và SFX thì không kiểm được bằng số đo tổng.

## Điểm
| Mục | Điểm |
|---|---|
| Hình khớp lời | 23/25 |
| Âm thanh (phần kiểm được) | 18/20 |
| Chữ trên hình | 15/15 |
| Chuyển động, điểm cắt, rác tư liệu | 11/15 |
| Đúng thời đại, đúng vật | 15/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **91/100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 91; LỖI NẶNG: 0
