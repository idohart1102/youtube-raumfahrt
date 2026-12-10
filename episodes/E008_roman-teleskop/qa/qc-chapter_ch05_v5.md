### Báo cáo kiểm nháp chương `ch05` ("Auf der Streichliste" – Tập E008)

Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch05_20261211-012813/video.mp4) (720p, 02:39.87) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch05_20261211-012813/audio.mp3).

#### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:09 | nhẹ | Ở cuối cảnh sa bàn hồ sơ và búa tòa án, một nét gạch ngang nhỏ vừa kịp hiện ra giữa hai vật ngay sát điểm cắt sang 00:10 (đường nối/hoạt ảnh chạy muộn rồi bị cắt ngang). | Bỏ hoạt ảnh đường nối ở giây cuối cảnh sa bàn hoặc dời mốc bắt đầu sớm hơn (khoảng 00:07 khi lời nhắc „Kongress“). |
| 00:12–00:13; 01:17–01:19 | nhẹ | Dòng phụ màu đỏ sẫm trong hộp chú thích kỹ thuật (`nicht im Vorschlag` và `Vorschlag des Präsidenten`) có độ tương phản hơi thấp trên nền hộp tối, có thể hơi khó đọc khi xem trên điện thoại (480p). | Đổi màu chữ dòng phụ sang sắc đỏ sáng hơn hoặc trắng ngà/xám sáng để tăng độ tương phản. |
| 01:59–02:16 | nhẹ | Chủ thể tàu Roman hoàn thiện bên trái sa bàn đặt hơi thấp (mép dưới ước chỉ cách đáy khung khoảng 70–90 px theo thang 1080p, thấp hơn ngưỡng ≥ 180 px của v5.9); tuy chưa chạm thanh dòng thời gian và không có thẻ đè lên nhưng khoảng thở đáy hơi chật. | Thu nhỏ nhẹ (~10%) hoặc nâng chủ thể bên trái lên cao hơn cho thoáng vùng thanh dòng thời gian. |
| 02:19–02:24 | nhẹ | Trong cảnh sa bàn phòng sạch (`2011 / NRO → NASA`), khối cắt nền chiếc gương hơi lơ lửng giữa phòng, thiếu bóng đổ/chân đế và hơi lệch phối cảnh so với nền phòng sạch. | Thêm bóng đổ nhẹ/bệ đỡ để đồng bộ phối cảnh, hoặc đặt trên nền lưới sa bàn tối đồng bộ với các cảnh sa bàn khác trong chương. |

#### 2. Kiểm tra các hạng mục bắt buộc

- **Hình khớp lời & đúng thời đại/vật**: Tư liệu phòng sạch NASA Goddard/KSC khớp tốt với lời kể về quá trình lắp ráp, kiểm thử Roman, các tấm pin mặt trời (đúng nhịp từ „Solarzellen“ lúc 01:00), mô hình CGI Roman trên quỹ đạo (01:30–01:32), phóng xe kéo chóp mũi „NASA ROMAN“ (02:29–02:32) và tên lửa Falcon Heavy trên bệ phóng 39A (02:33–02:39). Không có tư liệu sai thời đại hay nhầm tàu.
- **Âm thanh & tiếng gốc (`o02`, 00:37–00:48)**: Nhạc nền nằm gọn dưới giọng Konrad, tắt sạch trong toàn bộ đoạn tiếng gốc của Julie McEnery và chuyển nhịp êm trước điểm rẽ 01:06; SFX tiết chế. Tiếng gốc rõ, phụ đề tiếng Đức khớp `oton.yaml`, tối đa 2 dòng, không ngoặc kép; dòng `Julie McEnery · 2026` chỉ hiện ở khối đầu, rõ trên cỡ điện thoại, không đè thanh dòng thời gian.
- **Chữ trên hình, thẻ thông tin & thanh dòng thời gian**:
  - Tên chương `Auf der Streichliste` (00:00–00:03): đúng luật (không „KAPITEL“, không số chương), dễ đọc.
  - Chú thích hình khó hiểu: không có (các cảnh tư liệu đều tự rõ theo lời kể, đúng là không cần).
  - Thẻ thông tin `Ende August 2026 · Kennedy Space Center` (02:33.5–02:38.1, 4,6 s): khớp sự thật và kịch bản, bổ sung thông tin địa điểm mới („Kennedy Space Center“), 1 dòng gọn góc dưới trái, không đè tên lửa hay thanh dòng thời gian.
  - Thanh dòng thời gian `2021 → Aug. 2026`: hiện gọn từ 00:04 đến hết chương, mảnh và dễ đọc kể cả trên nền sáng cuối chương.
  - Không có nhãn cấm („Symbolbild“, nhãn AI, credit/nguồn) và không có vòng tròn nét đứt; logo R hiện liên tục góc phải trên suốt chương, không bị chữ va chạm.
- **Giọng đọc**: Konrad đọc chuẩn và nhất quán mọi tên riêng, số liệu, năm theo `qa/lexicon_ok.md` (`Julie McEnery`, `Roman`, `Scientific American`, `Rochester`, `NRO`, `3,5 Milliarden Dollar`, `2021`, `2025`, `2026`, `2027`); không lặp chữ, nuốt chữ hay vỡ tiếng.

#### 3. Bảng điểm (theo `docs/qc-checklist.md` mục "Chương")

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 24/25 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20/20 |
| Chữ trên hình (tên chương, thẻ thông tin, phụ đề, thanh dòng thời gian, v5.9) | 13/15 |
| Chuyển động, điểm cắt, không rác tư liệu | 14/15 |
| Đúng thời đại, đúng vật | 15/15 |
| Giọng đọc đúng | 10/10 |
| **Tổng** | **96/100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
