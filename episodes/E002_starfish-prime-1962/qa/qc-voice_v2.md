Đã nghe trọn vẹn cả 8 file âm thanh ([ch00.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-voice_20261205-194705/ch00.mp3) đến [ch07.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-voice_20261205-194705/ch07.mp3)) và kiểm tra kỹ toàn bộ 34 vị trí trong danh sách nghi của `qa/voice_check.md` cũng như đoạn mới tạo `ch04_3`.

### 1. Bảng ghi nhận lỗi theo đoạn

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch01_4 | 0,2 s | Nhẹ | Tiếng hít hơi đầu đoạn hơi rõ trước câu *"Die Militärs haben eine Frage..."* (Quân đội có một câu hỏi...). Không gắt, không vỡ tiếng. | Không cần tạo lại; cắt gọn khoảng 0,2 s đầu đoạn khi trộn âm nếu muốn sạch hoàn toàn. |
| ch02_4 | 0,2 s | Nhẹ | Tiếng hít hơi đầu đoạn hơi rõ trước câu *"Die Rakete hat alles richtig gemacht."* (Tên lửa đã làm đúng mọi thứ.). | Không cần tạo lại; cắt gọn khoảng 0,2 s đầu đoạn khi trộn âm (sau `[O-TON o05]`). |
| ch04_3 | 16,5 s | Nhẹ | Tiếng lấy hơi giữa hai câu *"bis auf die Südhalbkugel."* (tới tận bán cầu Nam) và *"Auch im Süden..."* (Ở phía Nam cũng vậy...) nghe rõ hơn mặt bằng chung. | Không cần tạo lại; có thể hạ nhẹ âm lượng hơi thở khi trộn âm nếu cần. |
| ch06_6 | 0,2 s | Nhẹ | Tiếng hít hơi nhẹ ở đầu đoạn trước câu *"Zwischen Starfish Prime und Hawaii..."* (Giữa Starfish Prime và Hawaii...). | Không cần tạo lại; cắt gọn nhẹ đầu đoạn khi trộn âm. |

### 2. Kiểm chứng danh sách nghi & các tên riêng trọng yếu
- **Tất cả 34 mục nghi của máy (Whisper)**: đều là khác biệt chính tả/tách từ của Whisper, giọng Konrad đọc hoàn toàn đúng và tự nhiên:
  - *"Thor"* / *"Thor-Raketen"* (tên lửa Thor): đọc nhất quán kiểu Đức (`/toːɐ̯/`) ở `ch02_1`, `ch02_5`, `ch03_1`, `ch06_1`.
  - *"Kwajalein"* (`ch03_3`, 6,2 s): đọc rõ ràng, đúng theo từ điển (*Kwadschalin*).
  - *"Kauai"* (`ch03_4`): đọc đủ 3 âm tiết *Kau-a-i*, chuẩn.
  - *"Samuel und Ruth Neff"* (`ch04_1`): đọc chuẩn (*Sämjuel und Rut Neff*), tự nhiên.
  - *"TRAAC"* (`ch05_5`, 16,9 s) và *"Transit 4B"* (`ch05_5`): đọc đúng *Träck* và *Transit vier B* (`/beː/`), không bị lạc sang âm Anh hay lệch âm.
  - *"Schutzbrillen"* (kính bảo hộ, `ch06_3`, 7,1 s): đọc rõ âm cuối `-n` nối sang *"nicht"* (không), không bị nuốt thành số ít.
  - *"Longmire"* (`ch06_4`, 18,5 s), *"Urraca"* (`ch06_2`, 3,6 s), *"AT&T"* (`ch05_2`, 12,0 s), *"Van-Allen-Gürtel"* (vành đai Van Allen, `ch04_4`, 12,3 s), *"US-Militärs"* / *"US-Regierung"* / *"US-Bundesstaat"* / *"US-Senat"* / *"UN-Sicherheitsrat"* (quân đội / chính phủ / bang / Thượng viện Mỹ / Hội đồng Bảo an LHQ): đều chuẩn xác, rõ ràng.
  - Các tên địa danh/tổ chức khác (*Christchurch*, *Samoa*, *Tonga*, *Andover*, *Maine*, *Ariel 1*, *Oahu*, *Los Alamos*, *Karaganda*, *Astana*, *Almaty*, *Cape Canaveral*, *Telstar*, *Bluegill*, *Fishbowl*, *Kingfish*, *Dominic*): phát âm đúng và nhất quán toàn tập.
  - Mọi số đếm, ngày tháng, năm và giờ kiểu Đức (*8. Juli 1962*, *1,4 Megatonnen*, *21. Februar 1963*, *1967*, *2024*, *2026*, *neun Uhr Weltzeit* – 9 giờ giờ quốc tế...) đều đọc chính xác.
- **Đoạn vừa tạo (`ch04_3`)**: khớp 100% kịch bản, ngữ điệu câu hỏi mở đầu tự nhiên, âm sắc đồng đều với `ch04_2` và `ch04_4`, không có dấu hiệu lệch giọng.

### 3. Chấm điểm theo bảng kiểm (`docs/qc-checklist.md`)
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **40 / 40**
- Không nuốt chữ, lặp chữ, sót câu: **25 / 25**
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **18 / 20** (trừ nhẹ vì 4 vị trí lấy hơi đầu/giữa đoạn nghe hơi rõ)
- Ngữ điệu (câu hỏi, câu chốt, liệt kê): **15 / 15**

KẾT LUẬN: ĐẠT; ĐIỂM: 98; LỖI NẶNG: 0
