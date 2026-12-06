# Báo cáo kiểm kịch bản tiếng Đức (`qc-script`) — E005

## 1. Bảng lỗi và đề xuất sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch06 (`Das Geröllfeld`): `Am Ende setzt er Eagle rund 60 Meter dahinter ab.` | Nhẹ | Nhảy trước kết cục hạ cánh ngay giữa cảnh đang bay vượt hố; câu tiếp theo lại lùi về lúc Eagle vẫn đang lơ lửng (`Eagle sinkt kaum noch`), làm giảm nhẹ độ căng trước ch07. | Ở ch06 đổi thành: `Er sucht dahinter nach einem freien Platz.` và dời chi tiết 60 m sang ch07: `Rund 60 Meter hinter dem kleinen Krater hat Armstrong einen Platz gefunden.` |
| ch07 (`Sechzig Sekunden`): `Das Triebwerk geht aus.` | Nhẹ | Sắc thái chưa sát `F61` ("Armstrong tắt động cơ ngay sau"): `geht aus` (tự tắt) dễ gây hiểu nhầm động cơ tắt vì cạn nhiên liệu. | `Armstrong schaltet das Triebwerk ab.` |
| ch07 (`Sechzig Sekunden`): `Zwölf Meter.` (ngay trước `[O-TON o06]`) | Nhẹ | Trùng chữ trực tiếp với phần mở đầu phụ đề của `o06` (`„Zwölf Meter, knapp ein Meter pro Sekunde runter…“` — "Mười hai mét, xuống gần một mét mỗi giây…"). | Bỏ câu `Zwölf Meter.` trước `[O-TON o06]`, nối thẳng: `Aldrin liest weiter die Zahlen. Und dann sagt Aldrin etwas, das es in keiner Simulation so gab.` |
| ch06 (`Das Geröllfeld`): `Er nimmt die Steuerung halb in die Hand.` | Nhẹ | Diễn đạt hơi gượng tai trong tiếng Đức: thành ngữ `in die Hand nehmen` (tự nắm quyền kiểm soát) ít đi kèm `halb` (một nửa). | `Er übernimmt die Steuerung teilweise selbst.` (hoặc `Er schaltet auf halbmanuelle Steuerung um.`) |
| ch04 (`Zwölfhundertzwei`): `So hat es das Software-Team am MIT unter Margaret Hamilton gebaut.` và ch10 (`Stop, Wait, Go`): `deren Team die Software gebaut hat` | Nhẹ | Với phần mềm (`Software`), tiếng Đức tự nhiên dùng `entwickelt` (phát triển) hoặc `programmiert` (lập trình) thay vì `gebaut` (xây dựng/chế tạo, vốn hợp với phần cứng ở ch08). | ch04: `So hat es das Software-Team am MIT unter Margaret Hamilton programmiert.` / ch10: `deren Team die Software entwickelt hat` |
| ch03 (`Die falsche Entscheidung`): `Zwölfhundertzwei oder zwölfhunderteins, so genau weiß Koos es später nicht mehr.` | Nhẹ | Không nhất quán viết hoa danh từ chỉ mã báo động (`Zwölfhundertzwei` viết hoa nhưng `zwölfhunderteins` viết thường, khác với ch05 viết hoa `Zwölfhunderteins`). | `Zwölfhundertzwei oder Zwölfhunderteins, so genau weiß Koos es später nicht mehr.` |
| ch08 (`Der Schalter`): `Die dreißig Sekunden, die Duke ansagt, zählen bis zu jener Grenze, ab der Armstrong noch zwanzig Sekunden zum Landen hätte.` | Nhẹ | Câu dài (20 chữ) có hai mệnh đề quan hệ nối tiếp (`die…`, `ab der…`), hơi nặng khi khán giả chỉ nghe bằng tai. | `Die dreißig Sekunden, die Duke ansagt, meinen nicht das Ende des Tanks. Sie zählen bis zu der Grenze, ab der Armstrong noch zwanzig Sekunden zum Landen hätte.` |
| ch09 (`Der Nebenraum`): `„Ehrlich gesagt hat Jack, der diese Dinge auswendig kannte, schon ‚Das ist okay‘ gesagt, bevor ich mich überhaupt erinnern konnte, zu welcher Gruppe der Alarm gehört.“` | Nhẹ | Câu trích 31 chữ kèm mệnh đề chen giữa `hat Jack … gesagt`, dễ gây hụt hơi hoặc nghe rối khi TTS đọc. | `„Ehrlich gesagt kannte Jack diese Dinge auswendig. Er hat schon ‚Das ist okay‘ gesagt, bevor ich mich überhaupt erinnern konnte, zu welcher Gruppe der Alarm gehört.“` |
| ch02 (`Abstieg`): `Er merkt: Sie sind zu früh dran.` | Nhẹ | Đúng ngữ pháp tiếng Đức (`Sie` = "họ", viết hoa sau dấu hai chấm), **không phải** lỗi xưng "Sie" như máy cảnh báo trong `qa/script_check.md`, nhưng đổi sang mệnh đề phụ sẽ tự nhiên và hết hẳn cảnh báo máy. | `Er merkt, dass sie zu früh dran sind.` |

*Ghi chú dữ kiện rất nhỏ (không phải sai sự thật)*: chi tiết phi hành gia đứng trong tàu đổ bộ (`stehen darin` ở ch00, `stehen` ở ch02) và danh xưng `Astronaut` (phi hành gia) cho Charlie Duke ở ch01 đều đúng lịch sử, nhưng chưa có dòng tương ứng trong `facts.md`; nên bổ sung ngắn vào `facts.md` để sổ dữ kiện khép kín 100%.

---

## 2. Thẩm định 7 hạng mục theo `docs/qc-checklist.md`

1. **Dữ kiện khớp `facts.md` (19/20)**: Mọi con số, ngày tháng, tên riêng, quy đổi đơn vị (`2.900 ft ≈ 880 m` → `Fast 900 Meter`, `3.000 ft ≈ 900 m`, `58 ft/s ≈ 64 km/h`, `770 pound ≈ 350 kg`, `6,6 km` → `rund sechseinhalb Kilometer`, `27 Sekunden`, `45 Sekunden`, `13 Prozent`, `6400`, `165 Meter`, `60 Meter`, `150 Schlägen`, `400.000`) và lời trích tiếng Đức cũng như toàn bộ 10 đoạn `[O-TON o01–o10]` đều khớp chính xác với `facts.md` và `oton.yaml`. Không có câu nào sai sự thật hay thiếu căn cứ. (Trừ 1 điểm cho sắc thái `Das Triebwerk geht aus` và 2 chi tiết lịch sử nhỏ chưa ghi dòng trong `facts.md`.)
2. **Lời hứa tiêu đề & con số trong 60 giây đầu (15/15)**:
   - Tiêu đề đã duyệt: `Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte` ("Apollo 11: chàng trai 26 tuổi đã nói 'Go' dù có báo động").
   - Con số tiêu đề trong 60 giây đầu: `Apollo 11` ở giây ~5; `Er ist 26 Jahre alt.` ("Anh 26 tuổi") ở khoảng chữ thứ 95 (~giây 45–50 kể cả `o01` và khoảng lặng).
   - **Câu trả lời hứa trước mốc 75%**:
     - Phần "ai quyết Go trong vài giây & vì sao": trả rõ ở **ch04 (~45% thời lượng)** qua `Bales sagt: Go. Kranz gibt es weiter an Duke. Und Duke funkt zum Mond.` + `[O-TON o02]` ("Bales nói: Go. Kranz chuyển cho Duke. Và Duke phát lên Mặt Trăng") và củng cố ở **ch05 (~53%)** với `Same type!`.
     - Phần "vì sao bước chân đầu tiên suýt không có" (5 báo động → bãi đá West Crater → 60/30 giây nhiên liệu → chạm đất): khép trọn ở **ch07 (~73% thời lượng)** với `[O-TON o07]` (`Contact Light`) và `[O-TON o08]` (`The Eagle has landed`).
3. **Cấu trúc (18/20)**: Mở giữa cảnh rất sắc (`Zwölfhundertzwei` + `[O-TON o01]`), thang câu hỏi đều và có cú rẽ rõ cuối mỗi chương (kể cả sau khi đáp vẫn rẽ sang lệnh `Stay for T1` và sự cố đóng băng ống nhiên liệu), không lặp chương. Trừ 2 điểm cho câu nhảy kết cục ở ch06 và lặp nhẹ `Zwölf Meter` trước `o06`.
4. **Đạo đức (10/10)**: Tập không có người tử nạn; phần nhắc Jack Garman và Margaret Hamilton qua đời ở tuổi già (ch10) ngắn gọn, trang trọng; không dính yếu tố Quốc xã; không quy lỗi sai cho Armstrong (xử lý khách quan qua Paul Fjeld ở ch08).
5. **Tiếng Đức tự nhiên & đọc thành tiếng (17/20)**: Giọng văn tài liệu tiếng Đức rất tự nhiên, câu ngắn gọn (trung bình 7,8 chữ/câu), chia thì và dùng *Konjunktiv I* chuẩn (`er habe … hallen hören`, `Eagle sei … gelandet`, `Das sei …`), xưng `ihr/euch` đúng chuẩn. Trừ 3 điểm cho các lỗi diễn đạt và câu dài ở bảng mục 1.
6. **Điều mới so với video tiếng Đức cùng đề (10/10)**: Đủ toàn bộ điểm mới trong `brief.md` — buổi mô phỏng cuối cùng + lời Richard Koos "hai dấu hiệu" (2023), kênh thoại phòng sau & cuộn băng Lynn Dunseith, nguyên nhân 800 Hz lệch pha biết từ LM-1 chiếm 13% năng lực máy, gỡ huyền thoại nhiên liệu ~45 giây và gỡ huyền thoại buổi mô phỏng, ống nhiên liệu đóng băng sau khi đáp, bài phát biểu "Stop / Wait / Go" của Nixon, góc DACH (`21:17` tối Chủ nhật) và móc thời sự Margaret Hamilton (30/09/2026).
7. **Minh bạch AI (5/5)**: Rà toàn văn lời đọc — không có bất kỳ câu hay từ nào nhắc đến AI, giọng tổng hợp hay ảnh AI.

*Ghi chú tham khảo 6 tiêu chí kênh mẫu (áp bắt buộc từ E006)*: Mở giữa cảnh 9/10; Thang câu hỏi & cú rẽ 9/10; Nhân chứng/tiếng gốc ở cả 3 phần ba 9/10; Nhân vật sợi chỉ cảm xúc (Steve Bales + Jack Garman) 9/10; Chạm khán giả DACH trong 3 phút đầu 8/10; Không liệt kê biên niên 9/10.

---

## 3. Đề xuất mục cho `core/lexicon.yaml` (tránh TTS Konrad đọc sai)

- **Cực kỳ dễ đọc sai kiểu Đức (ưu tiên cao)**:
  - `MIT` → đánh vần tiếng Anh/Đức rõ (`Em-Ei-Ti` hoặc `Em-I-Te`), **tránh bị đọc thành giới từ tiếng Đức `mit`** ("với").
  - `Steve Bales` → `Bales` phát âm tiếng Anh `/beɪlz/` (tránh đọc "Ba-les").
  - `GUIDO` → đọc theo cách gọi NASA `/ˈɡaɪdoʊ/` ("Gai-do"), tránh đọc kiểu Ý/Đức "Gui-do" hoặc "Gi-do".
  - `Gene Kranz` → `Gene` phát âm `/dʒiːn/` (tránh đọc thành "Ge-ne" — danh từ "gen" trong tiếng Đức).
  - `Michael Collins` → `Michael` phát âm tiếng Anh `/ˈmaɪkəl/` (tránh đọc "Mi-cha-el").
  - `Charlie Duke` → `Duke` phát âm tiếng Anh `/djuːk/` hoặc `/duːk/` (tránh đọc "Du-ke").
  - `Lynn Dunseith` → `Dunseith` phát âm `/ˈdʌnsiːθ/` (tránh đọc "Dun-sait").
  - `Ottumwa` → `/əˈtʌmwə/`, `Iowa` → `/ˈaɪəwə/`.
  - `Paul Fjeld` → `Fjeld` phát âm `/fjɛld/`.
  - `Richard Koos` → `Richard` phát âm tiếng Anh `/ˈrɪtʃərd/`, `Koos` phát âm `/kuːs/` ("Kuhs").
- **Từ tiếng Anh & số/giờ cần kiểm khi chạy cổng giọng**:
  - `Eagle` (`/ˈiːɡəl/`), `Buzz Aldrin` (`/bʌz ˈɔːldrɪn/`), `Jack Garman` (`/dʒæk ˈɡɑːrmən/`), `Margaret Hamilton` (`/ˈmɑːrɡərɪt ˈhæmɪltən/`), `Capcom` (`/ˈkæpkɒm/`), `Guidance Officer`, `the Trench`, `Same type`, `West Crater`, `Kennedy Space Center`.
  - Mốc giờ và số lớn: `20:17 Uhr`, `21:17 Uhr`, `400.000`, `6400` (kiểm tra để Konrad đọc đúng chuẩn số/giờ tiếng Đức theo lỗi vặt #11).

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
