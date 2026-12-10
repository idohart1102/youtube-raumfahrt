Đã xem toàn bộ hình `video.mp4` (1280×720, 141,7 giây) và nghe toàn bộ tiếng `audio.mp3` (48 kHz, 141,7 giây) của chương **ch09 — „Der zweite Spiegel“** (E008).

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:07–00:20 | nhẹ | Dải đen dọc ở mép trái nền Sao Hỏa (rộng ~5–7% khung ở 00:07, thu hẹp còn ~2–3% tới 00:20) do lớp nền Sao Hỏa chưa đủ rộng khi camera đẩy/trượt. | Phóng to nhẹ lớp nền `bg` Sao Hỏa (khoảng +8–10%) hoặc dịch tâm neo sang phải để nền tràn kín mép trái suốt cảnh. |
| 00:21–00:23 | nhẹ | Hai dải/góc tam giác đen lớn ở mép trái và mép phải ảnh ghép bề mặt Sao Hỏa (ảnh gốc xoay nghiêng chưa phóng cắt tràn khung 16:9). | Phóng cắt (`scale` / `crop`) ảnh bề mặt Sao Hỏa để tràn kín khung 16:9, bỏ hẳn hai viền đen chéo hai bên. |
| 01:08–01:09 | nhẹ | Điểm cắt nhảy hình (jump cut) giữa hai cảnh sa bàn dùng cùng một ảnh nền nhà kho tối: sang 01:09 kiện hàng biến mất, thân kính bọc bạt đột ngột thu nhỏ và dịch sang phải; đồng thời lời ở 01:09 nhắc „Reinraum“ (phòng sạch) trong khi nền vẫn là nhà kho tối. | Đổi góc nền hoặc chuyển mượt bằng chuyển động thu phóng liền mạch (hoặc đổi nền sang phòng sạch mờ tối cho khớp chữ „Reinraum“). |
| 01:23 | nhẹ | Cảnh chớp ngắn (~1 giây) rất tối, hầu như đen kịt (chỉ lờ mờ đường tròn ống kính), khó nhận ra chủ thể khi chen giữa hai cảnh rất sáng (01:22 phòng sạch trắng → 01:24 bảo tàng sáng). | Thay bằng một đoạn tư liệu rõ sáng hơn của gương/thân kính hoặc kéo dài nhẹ cảnh phòng sạch 01:22 nối sang cảnh kế tiếp. |
| 01:24–01:28 | nhẹ | Ảnh đứng thay là vệ tinh chụp phim KH-9 Hexagon (thập niên 1970–1980) trưng bày công khai trong bảo tàng (thấy rõ bảng thuyết minh, dây chắn, máy bay phía sau), hơi lệch thời đại và sắc thái với câu „gebaut für einen Auftrag, der nie öffentlich wurde, dann aussortiert“ (dù không sai sự thật vì lời không khẳng định đây là chính gương Roman). | Giữ được ở mức chấp nhận nếu không còn ảnh thay; tốt hơn nên phóng cắt gọn bỏ bảng thuyết minh/dây chắn bảo tàng hoặc thay bằng tư liệu phòng sạch/thiết bị đóng kín. |

### Ghi nhận thêm (không trừ điểm)
- **Tiếng gốc `o04` (00:43–00:47)**: Âm thanh rõ, nhạc nền tắt sạch trước và trong suốt đoạn nói, quay lại mượt ở 00:48. Phụ đề 2 dòng không ngoặc kép, khớp `oton.yaml`, dòng `Shawn Domagal-Goldman · 2026` đọc tốt ở cỡ điện thoại, không chạm thanh dòng thời gian.
- **Đồ họa & chữ v5.9**: Tên chương `Der zweite Spiegel` (00:00–00:02) đúng luật (không „KAPITEL“, không số chương); thanh dòng thời gian `2011 → heute` mảnh gọn, chạy đúng tiến độ và tắt sạch ở 02:03; các chú thích kỹ thuật (`ROMAN / Ziel: Sonne-Erde-L2`, `≈ 4× SCHÄRFER / als HiRISE (MRO)`, `SPIEGELFEHLER / eines der übrigen`, `TELESKOP 2 / Verbleib unbekannt`) và khung 4 góc đều đặt ở vùng trống, không đè chủ thể, không vòng nét đứt, không chữ nguồn/nhãn AI/Symbolbild. Logo R hiện liên tục từ 00:00 tới 02:21.
- **Vùng màn hình kết (02:03–02:21)**: Không có chữ hay nhãn lọt vào (thanh chương đã tắt xong ở 02:03–02:04), giữ nền Hubble tối nhẹ + logo R trong ~18 giây cuối; nhạc nền tắt hẳn từ ~02:04 (để trống theo thiết kế, không chấm).

### Bảng chấm điểm (thang 100 — mục „Chương“)

| Mục | Điểm đạt | Tối đa | Nhận xét ngắn |
|---|---|---|---|
| Hình khớp lời, đúng lúc | 23 | 25 | Các mốc chính (L2, 4× HiRISE, Trái Đất, họp báo/O-Ton, sa bàn kho, 7 ảnh Roman, cầu nối Hubble) khớp đúng nhịp; trừ nhẹ cảnh 01:09 nền kho dưới chữ „Reinraum“ và cảnh 01:23 quá tối. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 20 | Nhạc nền êm dưới giọng, tắt sạch khi vào `o04`, SFX tiết chế, tiếng gốc rõ. |
| Chữ trên hình | 15 | 15 | Đúng đầy đủ luật tên chương, thanh dòng thời gian, phụ đề tiếng gốc và đồ họa v5.9; không nhãn cấm hay chữ nguồn. |
| Chuyển động, điểm cắt, không rác tư liệu | 11 | 15 | Trừ 4 lỗi nhẹ: dải đen mép trái nền Sao Hỏa (00:07–00:20), góc đen hai bên ảnh bề mặt Sao Hỏa (00:21–00:23), jump cut cùng nền (01:08–01:09), cảnh tối chớp ngắn (01:23). |
| Đúng thời đại, đúng vật | 14 | 15 | Tư liệu Roman và Hubble chuẩn; trừ 1 điểm nhẹ cho ảnh đứng thay KH-9 trưng bày bảo tàng (01:24–01:28). |
| Giọng đọc đúng | 10 | 10 | Đọc chuẩn, tự nhiên, khớp `qa/lexicon_ok.md` (Rochester, Roman, L2, HiRISE, Mars Reconnaissance Orbiter, Shawn Domagal-Goldman, Scientific American, NRO, Hubble), không nuốt hay lặp chữ. |
| **Tổng** | **93** | **100** | **0 lỗi nặng, 5 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
