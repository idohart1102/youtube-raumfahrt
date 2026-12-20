Đã nghe trọn vẹn toàn bộ 11 file âm thanh ([ch00.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-voice_20261218-010357/ch00.mp3) đến [ch10.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-voice_20261218-010357/ch10.mp3), đủ 71 đoạn) và kiểm kỹ từng mốc trong danh sách nghi của `qa/voice_check.md` cũng như 5 đoạn vừa tạo lại (`ch07_4`, `ch07_6`, `ch09_6`, `ch09_8`, `ch09_9`).

### 1. Bảng lỗi theo đoạn

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| `ch09_6` | 16,1 s | Nhẹ | Tiếng hít hơi khá rõ và hơi gắt trong khoảng nghỉ giữa „zurückkamen.“ và „Als technische Ursachen…“. | Cắt gọn/hạ âm lượng khoảng hít hơi khi trộn âm (hoặc tạo lại đoạn `ch09_6` nếu muốn thoại khô sạch hẳn). |
| `ch01_5` | 0,0 s; 5,6 s | Nhẹ | Tiếng lấy hơi đầu câu nghe khá rõ trước „Bald melden…“ và „Aus einem Lautsprecher…“ (không vỡ tiếng). | Cắt nhẹ đầu đoạn / hạ dB tiếng hít khi trộn âm; không bắt buộc tạo lại. |
| `ch05_3` | 0,0 s; 10,0 s | Nhẹ | Tiếng lấy hơi rõ trước „Vor dem Flug…“ và trước câu hỏi „Halten die Triebwerke…“. | Cắt nhẹ/fade-in khi trộn âm; không bắt buộc tạo lại. |
| `ch10_3` | 0,0 s | Nhẹ | Tiếng lấy hơi rõ ngay đầu đoạn trước „Menschen könnte…“. | Cắt nhẹ/fade-in đầu đoạn khi trộn âm; không bắt buộc tạo lại. |
| `ch10_4` | 0,0 s | Nhẹ | Tiếng lấy hơi rõ ngay đầu đoạn trước „Ein Servicemodul…“. | Cắt nhẹ/fade-in đầu đoạn khi trộn âm; không bắt buộc tạo lại. |
| `ch07_8` | 6,5–7,8 s | Nhẹ | Hạ giọng cuối „SpaceX-Anzüge,“ như dấu chấm rồi ngắt sang „maßgeschneidert…“ (vẫn nghe tự nhiên kiểu nhấn bổ ngữ). | Không bắt buộc sửa; nếu muốn nối liền hơn theo dấu phẩy thì tạo lại đoạn `ch07_8`. |

### 2. Kiểm chứng danh sách nghi & 5 đoạn vừa tạo lại
- **11 mục nghi nặng (`khác ‼`) trong `qa/voice_check.md`**: đều **ĐẠT** khi nghe trực tiếp — chỉ do Whisper chép số/bỏ gạch nối (`zweihundert` → 200 ở `ch00_1` 0,44 s và `ch10_7` 5,28 s; `18-mal` ở `ch04_3` 4,22 s; `Crew-8` ở `ch06_3`; `Crew-9` ở `ch06_4`, `ch07_7`, `ch08_1`, `ch08_2`; `Crew-10` ở `ch08_6`; `Starliner-1` ở `ch10_2`; `Artemis I` đọc chuẩn „Artemis eins“ ở `ch10_4` 15,5 s).
- **5 đoạn vừa tạo lại**:
  - `ch07_4`: „Servicemodul“ và „GPS-Signal“ (Ge-Pe-Ess-Signal) đọc rõ, tự nhiên, không nuốt chữ.
  - `ch07_6`: „Pressekonferenz, selbst zu Wort“ tách nhịp sạch, không vấp.
  - `ch09_6`, `ch09_8`, `ch09_9`: „Jared Isaacman“ / „Isaacman“ đọc nhất quán 4/4 lần („Aisäkmen“); „Type-A Mishap“ và „Wilmore“ đọc đúng chuẩn đã duyệt; âm sắc liền mạch với các đoạn cũ (chỉ lưu ý tiếng hít hơi nhẹ ở `ch09_6` 16,1 s).
- **Tên riêng, số, ngày, từ ghép dài và độ thật**: mọi tên đã duyệt trong `lexicon_ok.md` (`Houston`/`in Houston`, `Calypso`, `Jacques-Yves Cousteau`, `Doghouses`, `Endeavour`, `Steve Stich`, `Zena Cardman`, `Nick Hague`, `Alexander Gorbunow`, `DLR-Kontrollzentrum`, `Oberpfaffenhofen`, `ArianeGroup`, `Lampoldshausen`, `Atlas V`, `Artemis I`…) đọc đúng và nhất quán; các từ ghép dài (`Lageregelungstriebwerke`, `NASA-Unfallklassifizierung`, `Teflondichtungen`, `Steuertriebwerke`, `Erdumrundungen`…) nhấn đúng âm tiết tiếng Đức.
- **Ngữ điệu & đầy đủ nội dung**: không sót câu, không lặp chữ, không nuốt chữ; ngữ điệu câu hỏi (`ch01_6`, `ch05_3`, `ch09_5`), lời trích (`ch09_9`) và 3 nhịp CTA (`ch00_4`, `ch09_5`, `ch10_8`) tự nhiên, đúng chất phim tài liệu tiếng Đức.

### 3. Bảng điểm chi tiết
| Mục | Điểm |
|---|---|
| Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán | 40/40 |
| Không nuốt chữ, lặp chữ, sót câu | 25/25 |
| Âm sắc đều, không tiếng thở gắt, không lạc giọng | 17/20 |
| Ngữ điệu: câu hỏi, câu chốt, liệt kê | 14/15 |

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
