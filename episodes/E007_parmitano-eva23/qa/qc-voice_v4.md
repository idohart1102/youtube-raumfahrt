Đã nghe trực tiếp toàn bộ 11 file âm thanh ([ch00.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-voice_20261208-150144/ch00.mp3) đến [ch10.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-voice_20261208-150144/ch10.mp3), đủ 60 đoạn) và kiểm tra kỹ từng mục trong danh sách nghi của `qa/voice_check.md`.

### Bảng lỗi

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---|---|---|---|
| ch00_1 | 6,9 s | Nặng | Cụm „Raumstation ISS“ (Trạm vũ trụ ISS) bị đọc thành **„Raumstation ein SS“** (nghe như „ein S-S“, khác hẳn 5 đoạn còn lại đọc chuẩn `/iː ɛs ɛs/`). Nguyên nhân do mục lexicon `Raumstation ISS: Raumstation I-Ess-Ess` khiến chữ `I` không có `h` bị đọc kiểu Anh `/aɪ/` nối với đuôi `-n` của „Raumstation“. | Sửa trong `core/lexicon.yaml`: `"Raumstation ISS"` → `"Raumstation, Ih-Es-Es"` (tách âm nối `-n` và tránh cả lỗi „ein“ lẫn „Ace“ ở lượt trước), sau đó tạo lại đoạn `ch00_1`. |
| ch02_3, ch03_6, ch03_8, ch05_5 | 15,0 s (`ch02_3`); 20,7 s (`ch03_6`); 5,5 s (`ch03_8`); 22,5 s (`ch05_5`) | Nhẹ | Từ „Houston“ ở các cụm dùng mục `in Hjuuston` / `Hjuuston fragt` có âm H rõ nhưng đuôi „-ton“ đọc hơi nặng vần „o“ (`Hjuustohn`), hơi lệch sắc thái nhẹ so với „Hiuston“ đã duyệt ở `ch06_4` và `ch10_1` (vẫn nghe hiểu rõ là Houston, không bắt buộc tạo lại nếu không cần tối ưu thêm). | Nếu muốn đồng nhất 100%, cân nhắc giữ một cách đọc thống nhất trong `core/lexicon.yaml` (`"in Houston"` → `"in Hiuston"`, `"Houston fragt"` → `"Hiuston fragt"`) cho các lần tạo sau. |

### Xác nhận các mục còn lại
- **Hai đoạn mới tạo khác (`ch08_1`, `ch10_1`)**: **ĐẠT**. „Fan-Pump-Separator“ đọc rõ, „FPS“ ở cả hai đoạn đọc đúng 3 chữ `Ef-Pe-Es` (hết lỗi 5 chữ); „Tim Kopra“, „Tim Peake“, „3011“ (`dreißig elf`), „Zentimeter“ đều rõ và chuẩn.
- **Các mục nghi còn lại trong `qa/voice_check.md`**: đều **không phải lỗi** (chủ yếu là Whisper chép lệch chính tả tên nước ngoài hoặc số): `Paternò`, `Köln-Porz`, `Hervé Stevenin` (`Erweh Stewenäng`), `ESA-Ausbildung`, `Sojus TMA-09M`, `13:00` (`dreizehn Uhr`), `David Korth`, `Pawel Winogradow`, `Fjodor Jurtschichin`, `Karen Nyberg`, `innere Luke` (`Luhke`), `EVA-22`, `0,7 Millimeter`, `ALCLR`, `ISS-Programms`, `HAP`, `Reid Wiseman`, `ESA-Astronaut`, `ESA-Mission`, `Raja Chari`, `AMS-02`, `RWTH Aachen`, `KIT` đều đọc đúng cách đã duyệt và nhất quán.
- **Tiếng thở/âm rác**: tất cả các mốc máy cảnh báo đều là hơi lấy hơi tự nhiên giữa câu, không có tiếng thở gắt, không vỡ tiếng, không nuốt chữ, không lặp chữ hay sót câu.
- **Ngữ điệu & âm sắc**: giọng Konrad đều từ đầu đến cuối; toàn bộ các câu hỏi dẫn dắt và câu chốt trong tập có ngữ điệu tiếng Đức tự nhiên.

### Điểm chi tiết (theo `docs/qc-checklist.md`)
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **30/40** (1 lỗi nặng „ein SS“ ngay câu mở đầu `ch00_1` + 1 điểm trừ nhẹ sắc thái „-ton“ ở `Hjuuston`).
- Không nuốt chữ, lặp chữ, sót câu: **25/25**.
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **20/20**.
- Ngữ điệu (câu hỏi, câu chốt, liệt kê): **15/15**.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 90; LỖI NẶNG: 1
