Đã nghe trực tiếp toàn bộ 11 file âm thanh từ `ch00.mp3` đến `ch10.mp3` (61 đoạn giọng nối liền) và đối chiếu từng mục trong danh sách nghi của [voice_check.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/voice_check.md), [lexicon_ok.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/lexicon_ok.md) và [script.de.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/script.de.md).

### 1. Bảng lỗi phát hiện (toàn bộ là lỗi nhẹ, không có lỗi nặng)

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch02_3 | 14,1 | Nhẹ | Cụm „in Houston“ (ở Houston) đọc đuôi `-ton` hơi cứng kiểu âm „o“ Đức („Hjuu-stohn“), hơi lệch nhẹ so với „Hiuston“ mềm hơn ở `ch04_4`, `ch06_4`, `ch10_1` (nhưng vẫn rõ âm H và dễ hiểu) | Không bắt buộc sửa ngay; nếu muốn đồng nhất hoàn toàn thì bỏ mục riêng hoặc đổi lexicon: `"in Houston"` → `"in Hiuston"` rồi tạo lại đoạn |
| ch03_3 | 0,0 | Nhẹ | Có tiếng hít hơi hơi rõ ngay đầu đoạn trước câu „Wie beim letzten Mal.“ (Như lần trước.) | Không bắt buộc; có thể cắt tỉa nhẹ ~0,2 s đầu đoạn khi dựng hoặc tạo lại đoạn `ch03_3` |
| ch03_6 | 20,4 | Nhẹ | Cụm „Houston fragt“ (Houston hỏi) đọc đuôi `-ton` hơi cứng („Hjuu-stohn“), giống `ch02_3` | Không bắt buộc; nếu đồng nhất thì đổi lexicon: `"Houston fragt"` → `"Hiuston fragt"` |
| ch03_8 | 5,2 | Nhẹ | Cụm „in Houston“ (ở Houston) đọc đuôi `-ton` hơi cứng („Hjuu-stohn“), giống `ch02_3` | Không bắt buộc; xử lý chung với `ch02_3` |
| ch05_5 | 22,0 | Nhẹ | Cụm „in Houston“ (ở Houston) đọc đuôi `-ton` hơi cứng („Hjuu-stohn“), giống `ch02_3` | Không bắt buộc; xử lý chung với `ch02_3` |
| ch08_3 | 0,0 | Nhẹ | Có tiếng hít hơi hơi rõ ngay đầu đoạn trước câu „Acht solcher Löcher“ (Tám lỗ như vậy) | Không bắt buộc; có thể cắt tỉa nhẹ đầu đoạn khi dựng hoặc tạo lại đoạn `ch08_3` |
| ch09_5 | 18,0 | Nhẹ | Có tiếng hít hơi hơi rõ giữa đoạn trước câu „Läuft der Helm voll“ (Nếu mũ đầy nước), chưa tới mức gắt | Không bắt buộc; giữ nguyên vẫn đạt |

### 2. Kết quả kiểm tra danh sách nghi của máy (`voice_check.md`)
- **Đoạn mới tạo `ch00_1`**: „Raumstation ISS“ (Trạm Vũ trụ Quốc tế ISS) đọc tách rõ „Raumstation, I-Es-Es“, hết hẳn lỗi nối âm; khớp nhất quán với `ch00_3`, `ch02_4`, `ch04_5`, `ch09_1`, `ch10_5`.
- **4 chỗ nghi nặng (‼) đều ĐẠT khi nghe thật**:
  - `ch02_3` (6,62 s): `Hervé Stevenin` đọc đúng theo cách đã duyệt „Erweh Stewenäng“ trong `lexicon_ok.md` (Whisper chỉ chép nhầm „Erweh“ thành „R.W.“).
  - `ch03_5` (7,14 s): `13:00` đọc đúng chuẩn tiếng Đức „Um dreizehn Uhr“ (lúc 13 giờ); Whisper chỉ chép gọn là „13“.
  - `ch07_4` (9,18 s): `EVA-22` đọc rõ „E-Vau-A zweiundzwanzig“, khớp `lexicon_ok.md`.
  - `ch10_5` (24,64 s): `AMS-02` đọc rõ „A-Em-Es Null-Zwei“, khớp `lexicon_ok.md`.
- **Các mục khác trong danh sách nghi đều ĐẠT**:
  - `ESA-Ausbildung` (`ch02_3`, đào tạo của ESA), `ESA-Astronaut` (`ch09_7`, phi hành gia ESA), `ESA-Mission` (`ch10_2`, sứ mệnh ESA) đều đọc rõ „E-S-A-...“ (Whisper nhận nhầm thành „ISA“).
  - `Paternò` (`ch02_1`), `Köln-Porz` (`ch02_2`), `Sojus TMA-09M` (`ch02_4`), `Columbus-Kontrollzentrum` (`ch02_4`, Trung tâm điều khiển Columbus), `David Korth` (`ch04_1`), `innere Luke` (`ch06_4`, cửa nắp trong), `Pawel Winogradow`, `Fjodor Jurtschichin`, `Karen Nyberg` (`ch06_4`), `Fan-Pump-Separator` và `FPS` (`ch08_1`, `ch10_1`), `0,7 Millimeter` (`ch08_3`, 0,7 milimét), `Beinahe-Unfall` (`ch09_1`, suýt tai nạn), `ISS-Programms` (`ch09_1`), `Kohlendioxid-Sensor` (`ch09_3`, cảm biến CO2), `Ammoniak-Kühlsystem` (`ch09_6`, hệ thống làm mát amoniac), `Reid Wiseman` (`ch09_7`), `Tim Kopra`, `Tim Peake`, `acht Zentimeter` (`ch10_1`, 8 xăng-ti-mét), `Raja Chari` (`ch10_2`), `3011` (`ch02_7`, `ch07_3`, `ch10_1`) đều đọc đúng, rõ, khớp `lexicon_ok.md` và nhất quán toàn tập.
  - Các mốc máy báo „tiếng thở/âm rác“ trong `voice_check.md` qua nghe trực tiếp đều là khoảng nghỉ hoặc hơi thở nhẹ tự nhiên giữa câu, không bị gắt hay vỡ tiếng.

### 3. Chấm điểm theo `docs/qc-checklist.md`
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán**: 38/40 (đúng và rõ toàn tập; trừ nhẹ 2 điểm do đuôi `-ton` ở `in Houston` / `Houston fragt` hơi cứng hơn `Hiuston`).
- **Không nuốt chữ, lặp chữ, sót câu**: 25/25 (đọc trọn vẹn kịch bản, không nuốt chữ, lặp chữ hay sót câu).
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng**: 18/20 (âm sắc ổn định, truyền cảm; trừ nhẹ 2 điểm cho 3 chỗ hít hơi hơi rõ ở `ch03_3`, `ch08_3`, `ch09_5`).
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê**: 15/15 (cả 14 câu hỏi, các câu chốt ngắn, đoạn liệt kê và đoạn trích blog đều lên/xuống giọng tự nhiên kiểu tiếng Đức).

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
