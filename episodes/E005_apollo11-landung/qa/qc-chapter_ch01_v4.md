Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch01_20261207-100456/video.mp4) (103,0 s, 1280×720, 30 fps) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch01_20261207-100456/audio.mp3) (103,0 s) của chương `ch01` („Der Graben“), đối chiếu với kịch bản, `qa/lexicon_ok.md`, `docs/review-brief.md` và `docs/visual-policy.md`.

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 01:35–01:36 | **Nặng** | Sơ đồ chuỗi quyết định 4 người („Garman → Bales → Kranz → Duke“) bị **cắt cảnh sớm ngay lúc lời đọc „Kranz zu Duke“**: màn hình chỉ kịp hiện `GARMAN` (01:32), đường nối + `BALES` (01:33), đường nối + `KRANZ` (01:35); dưới ảnh Charlie Duke hoàn toàn **không có đường nối và không hiện chữ `DUKE`**, rồi 01:36 đã cắt đột ngột sang phim phòng điều khiển lúc đọc „Duke zum Mond“. Đây là chỗ then chốt tổng kết cấu trúc của chương. | Kéo dài cảnh sơ đồ chuỗi thêm ~1,5–2,0 s (đến hết câu „Duke zum Mond“, rút tương ứng cảnh tư liệu 01:36–01:38) và đẩy nhanh nhịp xuất hiện từng mắt xích để đường nối `KRANZ → DUKE` và nhãn `DUKE` hiện đủ đúng lúc lời đọc „Kranz zu Duke“. |
| 00:50–00:59 | Nhẹ | Cảnh minh họa phòng phụ („Nebenräume“) dùng ảnh lọc đường viền trắng/xanh (edge-detect) cộng 3 khung chữ nhật rỗng vẽ bằng code (00:56–00:59), **lộ đồ họa máy** (vi phạm luật dựng sa bàn áp từ E005: chủ thể phải là asset PNG, không lấy hình khối/đường vẽ máy làm chủ thể). Hình rất khó hiểu, 3 khung trống không nhãn và không có đường nối nên không diễn tả được „Nebenräume“ hay „eigene Leitung“; ngoài ra nét vẽ dọc ở góc trên phải đâm xuyên khung chữ nhật thứ 3 và nằm quá sát vùng logo R. | Thay cảnh này bằng tư liệu phòng điều khiển/phòng hỗ trợ thật (ưu tiên) hoặc dựng lại sa bàn đúng luật E005 dùng asset PNG cắt nền rõ ràng (tách rõ lớp phòng trước – phòng phụ, có đường truyền nối liền mạch và nhãn tiếng Đức ngắn), chừa khoảng thoáng quanh logo R góc phải trên. |
| 00:28–00:47 | Nhẹ | (1) Cảnh minh họa tiểu sử Steve Bales kéo dài 20 s trên cùng một khung tĩnh; đoạn 00:34–00:41 (8 s kể về gia đình) màn hình đứng nguyên ở mốc `1942`, gây hơi chùng nhịp. (2) Ảnh cắt nền Steve Bales bị đẩy tương phản quá gắt (da mặt cháy trắng, vùng kính và tóc bết đen), khiến khi ghép chung với ảnh Gene Kranz và Charlie Duke ở 01:31–01:35 bị lệch tông và độ nét (lỗi đồng bộ sa bàn). | Dùng bản ảnh gốc Steve Bales ít cháy sáng hơn hoặc chỉnh lại tương phản/lớp phủ đồng bộ (`unify`) cho khớp sắc xám với ảnh Kranz và Duke; có thể chen thêm 1 cảnh tư liệu ngắn hoặc thêm điểm nhấn thị giác nhẹ trong đoạn 00:34–00:41 để giảm độ chùng. |
| 01:26–01:35 | Nhẹ | Ảnh cắt nền Charlie Duke có phần cánh tay áo bên trái bị làm mờ cụt ngang lơ lửng giữa khung hình, mép chuyển chưa gọn (lỗi mép cắt/chủ thể bị cụt trong sa bàn). | Cắt khung/chỉnh lại mặt nạ ảnh Charlie Duke (dùng ảnh bán thân gọn vai hoặc bo chuyển sắc đều ở cạnh dưới thay vì để cánh tay chìa ra rồi cụt ngang). |

### 2. Các hạng mục đạt yêu cầu
- **Âm thanh & giọng đọc**: Giọng Konrad rõ ràng, ngữ điệu tự nhiên, không nuốt chữ, không lặp chữ, không vỡ tiếng; mọi tên riêng (`Houston`, `Trench`, `GUIDO`, `Steve Bales`, `Ottumwa`, `Iowa`, `Jack Garman`, `Gene Kranz`, `Capcom`, `Charlie Duke`) đọc khớp và nhất quán với `qa/lexicon_ok.md`. Nhạc nền giữ dưới giọng ổn định, không lấn giọng; SFX tiết chế. (Chương không có O-TON).
- **Chữ trên hình & Logo R**: Tên chương `Der Graben` (00:00–00:02) đúng luật (không „KAPITEL“, không số chương), dễ đọc. Không có nhãn `Symbolbild`, không có chữ báo AI, không có chữ nguồn/credit. Logo R có mặt liên tục suốt 00:00–01:42.
- **Đúng thời đại, đúng vật & sàn tư liệu thật**: Tư liệu phòng điều khiển MOCR, phòng máy tính RTCC và ảnh nhân vật (Bales, Garman, Kranz, Duke) đều đúng thời kỳ Apollo 1969 và đúng người; mốc `1966` ứng với năm Bales 23 tuổi chính xác. Tỉ lệ tư liệu thật trong chương ước khoảng **61%** (~63 s / 103 s), đạt sàn riêng ≥ 55% của tập E005; khối minh họa liền dài nhất 20 s (≤ 30 s); không có cảnh dưới 1 s, không có khung đen hay rác tư liệu.

### 3. Bảng điểm (`docs/qc-checklist.md` – mục Chương)

| Mục | Điểm | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 18 | 25 | Trừ lỗi nặng cắt cụt mắt xích `DUKE` ở 01:35–01:36 và đồ họa 00:50–00:59 chưa thể hiện rõ ý lời đọc |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 20 | Cân bằng tốt, không lỗi |
| Chữ trên hình | 13 | 15 | Thiếu nhãn `DUKE` do cắt sớm; 3 khung trống chữ ở 00:56–00:59 sát vùng logo R |
| Chuyển động, điểm cắt, không rác tư liệu | 11 | 15 | Cảnh 00:50–00:59 lộ đồ họa máy trái luật sa bàn E005; đoạn 00:28–00:47 hơi chùng; ảnh Bales/Duke chưa đồng bộ tông và mép cắt |
| Đúng thời đại, đúng vật | 15 | 15 | Đúng người, đúng thiết bị và bối cảnh Apollo 1969 |
| Giọng đọc đúng | 10 | 10 | Đọc chuẩn, nhất quán theo `qa/lexicon_ok.md` |
| **Tổng** | **87** | **100** | Còn 1 lỗi nặng nên chưa đạt |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 87; LỖI NẶNG: 1
