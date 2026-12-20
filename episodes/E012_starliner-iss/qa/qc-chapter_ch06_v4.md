# Kiểm nháp chương ch06 „Einstimmig“, tập E012 (vai qc-chapter)

**Giới hạn của lượt chấm:** Tôi không có công cụ và không nghe được tiếng. Phần hình chấm trên 7 trang khung hình, mỗi 2 s một ô, nên cảnh dưới 2 s có thể lọt và không thấy chuyển động camera. Phần tiếng chấm trên bản Whisper và số đo âm lượng. Mức nhạc so với giọng, nhạc có tắt dưới tiếng gốc không, độ rõ tiếng gốc, chất giọng và âm sắc: **không nghe được**, không trừ điểm vì giới hạn này.

## Dựng lại mốc chương (từ khung hình)

| Khoảng | Hình | Lời |
|---|---|---|
| 0:00–~0:08 | Toàn cảnh họp báo NASA, tên chương „Einstimmig“ ở 0:01 | Houston, 24. August 2024 |
| ~0:08–0:12 | Bill Nelson cận | „Die Runde entscheidet…“ |
| ~0:12–0:16 | Trong ISS: Wilmore và Williams | „…bleiben an der ISS“ ✓ |
| 0:16–0:40 | Nelson cận, o03 từ ~0:24 có phụ đề | Nelson, Challenger/Columbia ✓ |
| 0:40–0:44 | Cận vỏ Starliner với cờ Mỹ (**s224**) | „Boeing hält seine Kapsel…“ ✓ |
| 0:44–0:50 | Bàn họp báo, góc khác, phông Starliner CFT | „Podium… niemand von Boeing“ ✓ |
| 0:50–0:58 | Starliner tách nền trên nền đen | „Heimflug… ohne Station“ ✓ |
| 0:58–1:04 | Suni Williams làm việc ở cửa nối | „Bewiesen ist kein Defekt…“ |
| 1:04–~1:20 | Crew Dragon nhỏ tách nền trên nền đen | Notfall, Endeavour, Kabinenboden |
| ~1:20–1:28 | Cửa nối ISS, Williams lướt qua | „blauen Boeing-Anzüge…“ ✗ |
| 1:28–1:34 | Dragon trên nền chân trời Trái Đất | „leere Dragon als Rettungsboot“ ✓ |
| 1:34–1:42 | Trong ISS: Wilmore và Williams (**trùng 0:13**) | „Stammbesatzung… Crew-9“ ✓ |
| 1:42–1:50 | Ảnh chân dung Steve Stich | Giới thiệu Stich ✓ |
| 1:50–2:05 | Stich tại họp báo, o04 có phụ đề | o04 ✓ |

## Đối chiếu Whisper với kịch bản

- **Lời dẫn:** đủ mọi câu từ „In Houston kommt…“ đến „…in einem Satz zusammen“. Không thiếu câu, không thừa câu, không lặp chữ.
- **Số và năm:** „24. August 2024“, „Crew 8“, „Crew 9“ đọc đúng.
- **Tên:** „Steve Stitch“ khớp cách đọc đã duyệt trong lexicon_ok, nên không chê.
- **Tiếng gốc o03 (0:23,5–0:40,0):** Whisper không ghi dòng nào. Tôi không xác nhận được tiếng gốc có rõ không.
- **Tiếng gốc o04 (1:50–2:03):** Whisper ép tiếng Đức nên ghi lệch („отдел? Schuld?“, „ABOUT? … Thrusters? passieren“). Đuôi câu khớp bản tiếng Anh „…happen to the thrusters“, nên tiếng gốc có mặt đúng chỗ.
- **Số đo:** -14,8 LUFS, đỉnh thật -1,8 dBTP, LRA 4,0 LU, đều trong ngưỡng.

## 3 câu hỏi bắt buộc cho ảnh tĩnh và cảnh tách nền

| Cảnh | Đúng vật? | Đúng thời điểm? | Đúng sắc thái? |
|---|---|---|---|
| 0:40 vỏ Starliner (s224) | Có, Starliner | Có | Có. Lỗi nằm ở chữ đè lên vỏ (xem bảng lỗi) |
| 0:50 Starliner tách nền | Có | Có, ảnh tiếp cận năm 2024 | Có, tàu đơn độc khớp ý „ohne Station“ |
| 1:04 Dragon tách nền | Có Dragon, nhưng **không xác định được có phải Endeavour** không trong khi lời gọi tên Endeavour | Không xác định | Trung tính |
| 1:42 chân dung Stich | Khuôn mặt và tóc khớp người nói ở o04 | Ảnh chân dung chính thức, không gắn ngày | Mỉm cười nhưng trung tính, không ngược sắc thái |

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 0:40–0:44 (s224) | **nặng** | LỖI NẶNG v5.9: cận vỏ Starliner phủ kín khung. Thanh chương („Entscheidung“ và đường tiến độ, ô 0:41 và 0:43) nằm thẳng trên lớp bọc trắng của vỏ, tức chữ đè chủ thể. Ghi chú ảnh ghép đã chuyển sang vòng này và tôi thấy tận mắt trên khung. | Đổi sang ảnh Starliner bố cục rộng, ví dụ Starliner đậu ở Harmony nhìn từ camera ngoài ISS, để vỏ cách đáy ít nhất 180 px. Giữ nguyên vị trí thanh chương. Cận cảnh kín khung không thể chỉnh khung cho thoáng đáy, nên phải thay ảnh. |
| ~1:20–1:28 | nhẹ | Lời nói cụ thể „Ihre blauen Boeing-Anzüge passen nicht an die Anschlüsse von SpaceX“, nhưng hình là cửa nối ISS và Williams mặc đồ thường, không thấy bộ đồ xanh nào. Câu này là cài trước #4, không phải câu mở, rẽ hay kết chương, nên xếp nhẹ. | Thay bằng tư liệu NASA cảnh Wilmore và Williams mặc bộ đồ xanh Boeing (mặc đồ ngày phóng 5/6/2024) có máy đẩy. |
| 1:04–~1:20 | nhẹ | Khoảng 16 s một chiếc Dragon nhỏ (chừng 5% khung) trên nền đen trơn, gần như khung trống, gây chùng. Từ 1:13 sang 1:15 chiếc tàu đổi vị trí và hướng: nếu đó là hai cảnh kề thì gần trùng hình. Câu „provisorische Plätze am Kabinenboden, unter den regulären Sitzen“ (1:15–1:21) nói về bên trong khoang mà hình là vỏ ngoài. | Tách đoạn: phần câu Endeavour dùng tư liệu thật Endeavour (Crew-8) đậu ở ISS. Phần câu Kabinenboden dùng cảnh bên trong khoang Crew Dragon. Không có tư liệu thì phóng to chủ thể lên khoảng 30–40% khung và rút cảnh dưới 8 s. |
| 1:04–~1:20 | nhẹ | Không xác định được chiếc Dragon tách nền là Endeavour, trong khi lời gọi đích danh. Nếu là chiếc khác thì phải khai `stand_in`, và đặt dưới câu gọi tên cụ thể sẽ thành lỗi nặng. | Kiểm nguồn ảnh. Nếu không phải Endeavour, đổi sang ảnh Endeavour. |
| 0:12–0:16 và 1:34–1:42 | nhẹ | Cùng một đoạn tư liệu dùng hai lần trong chương: cùng góc máy, cùng cảnh Wilmore cầm vật, Williams cúi lấy túi lạnh (lỗi vặt #16). | Giữ lần ở 1:34 (câu „Stammbesatzung“). Thay lần ở 0:12 bằng cảnh ISS khác có cả hai người, ví dụ ảnh nhóm Expedition 71. |
| 0:58–1:04 và ~1:20–1:28 | nhẹ | Hai cảnh cùng một cửa nối, cùng nhãn vàng, gần như cùng clip, chỉ cách nhau 16 s. | Thay một trong hai, ưu tiên thay cảnh 1:20 theo hàng sửa bộ đồ xanh ở trên. |
| 1:55–2:02 | nhẹ | Phụ đề o04 khối hai chạy **3 dòng** („sondern eine technische / Meinungsverschiedenheit über das Risiko für die / Triebwerke.“), vượt trần 2 dòng. | Ngắt lại thành 2 dòng, ví dụ „sondern eine technische Meinungsverschiedenheit / über das Risiko für die Triebwerke.“, hoặc tách thành hai khối. |
| 1:43–1:49 | nhẹ, cần nghe lại | Whisper ghi „Commercial Crew Programm?“ có dấu nghi, nghi đọc kém ở từ ghép Anh–Đức. Không nghe được để xác nhận. | Nghe lại đoạn giọng. Nếu vỡ âm, thêm „Commercial-Crew-Programm“ vào lexicon rồi tạo lại đoạn giọng. |
| 0:23,5–0:40,0 | ghi chú, không trừ | Whisper không ghi dòng nào ở o03, nên không xác nhận được tiếng gốc rõ hay nhạc đã tắt. Không nghe được. | Người nghe kiểm tay: o03 có tiếng, nhạc tắt đúng `mute_music: true`. |

## Phần đạt

- **Chữ trên hình:**
  - Tên chương chỉ ghi „Einstimmig“, không có „KAPITEL“ hay số chương, đọc được.
  - Thanh chương „24. Aug. 2024 ——— Entscheidung“ đúng danh sách, mảnh, không giống slide.
  - Logo R có mặt ở mọi ô.
  - Không có nhãn Symbolbild, nhãn AI hay chữ nguồn.
  - Không có SVG; các cảnh tách nền đều là ảnh thật.
- **Phụ đề tiếng gốc:** dòng tên „Bill Nelson · 2024“ và „Steve Stich · 2024“ chỉ ở khối đầu, đúng chính tả, nội dung khớp `oton.yaml`. Phụ đề không đè thanh chương.
- **Khớp hình–lời ở các câu then chốt:** họp báo, Nelson, Starliner, „niemand von Boeing“ và cú cắt sang Stich đúng lúc o04 bắt đầu.
- **Tư liệu thật:** ước khoảng 75–80% chương (phần tách nền khoảng 24 s), trên sàn riêng 65%.

## Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời | 20/25 |
| Âm thanh | 18/20 |
| Chữ trên hình | 8/15 |
| Chuyển động, điểm cắt | 11/15 |
| Thời đại, đúng vật | 14/15 |
| Giọng | 9/10 |
| **Tổng** | **80/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 80; LỖI NẶNG: 1
