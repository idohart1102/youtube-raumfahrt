# Báo cáo cổng kịch bản (`qc-script`) — E006 (Gemini 6A & 7)

## 1. Bảng lỗi phát hiện

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Ch01: „Ein Radar der Air Force verfolgt danach etwas, das wie rund fünf Teile aussieht.“ | Nhẹ | Cụm „wie rund fünf Teile“ nghe hơi gượng kiểu dịch từ tiếng Anh; trong tiếng Đức „rund“ đi với số nhỏ („fünf“) kém tự nhiên hơn „etwa“. | „Ein Radar der Air Force verfolgt danach etwas, das wie etwa fünf Trümmerteile aussieht.“ |
| Ch04: „Auch ohne den Stecker hätte die Kappe das System auslösen lassen. Nur etwa eine Sekunde später. Nach der späteren Auswertung noch bevor die Rakete die Rampe hätte verlassen dürfen.“ | Nhẹ | (1) „auslösen lassen“ hơi rườm rà; (2) „die Rampe hätte verlassen dürfen“ mang nghĩa „được phép rời bệ“ thay vì cơ chế nhả bệ như ghi chú F39 („freigegeben worden wäre“). | „Auch ohne den Stecker hätte die Kappe die Abschaltung ausgelöst. Nur etwa eine Sekunde später. Nach der späteren Auswertung noch bevor die Rakete von der Rampe freigegeben worden wäre.“ |
| Ch05: „Er kommt bis auf wenige Zentimeter heran, erinnert er sich, und das mit vollem Vertrauen.“ | Nhẹ | Mã **F68/F50** (nguồn đơn `[AGLE98]`): Schirra nói „within inches“ (vài inch), còn ngay câu sau kịch bản ghi „Zeitweise sind es nur rund 30 Zentimeter“. Dịch thành „wenige Zentimeter“ (nghe như 2–5 cm) hơi mạnh hơn nguồn và hơi lệch nhịp với con số 30 cm ở câu kế tiếp. | „Er kommt ihr bis auf wenige Handbreit heran, erinnert er sich, und das mit vollem Vertrauen.“ (hoặc „bis auf Armlänge heran…“) |
| Ch06: „Das Smithsonian-Museum zählt Mundharmonika und Glöckchen zu den ersten Musikinstrumenten, die im All gespielt wurden.“ | Nhẹ | Mã **F56**: Theo `facts.md`, Smithsonian gọi đây là „first musical interlude from space“, còn cụm „first musical instruments played in outer space“ là của `[NASA-S76]`. Gán trực tiếp vế „erste Musikinstrumente“ cho riêng Smithsonian hơi lệch nguồn nhẹ. | „Mundharmonika und Glöckchen gelten als die ersten Musikinstrumente, die im All gespielt wurden. 1967 schenken die beiden sie dem Smithsonian-Museum.“ |

*Ghi chú dữ kiện nguồn đơn*: Các dòng một nguồn khác được dùng trong kịch bản (F12 Wendt, F17 136 t, F22 Schirra, F23 Al Bean, F24/F28/F40 Stafford 1997, F27/F43/F48 Schirra, F33 họp báo, F37 gương soi, F63 Wendt Apollo 7, F65 Wendt Berlin/1949) đều được gán nguồn/người nói đúng mức, không nói mạnh hơn `facts.md` và không để lọt mục nào từ danh sách **KHÔNG DÙNG**. Các phép tính ngày trong tuần và khoảng thời gian (25/10 Thứ Hai, 4/12 Thứ Bảy, 12/12 Chủ Nhật, „fast acht Tagen“, „knapp sieben Wochen“, „gut anderthalb Stunden“, „knapp drei Tagen“, „knapp zwei Tage“) đều khớp chính xác.

## 2. Kiểm tra lời hứa (`promise.md`)
- **Trong 60 giây đầu**: „136 Tonnen Treibstoff“ (~7 giây), „Gemini 6: Wally Schirra und Tom Stafford“ (~10 giây), „Eins Komma zwei Sekunden“ (~28 giây), vòng chữ D và „Zieht er?“ (~49 giây). Câu hỏi tiêu đề („Warum hätte ein einziger Zug an diesem Ring die NASA das erste Treffen im All kosten können?“) rơi vào khoảng chữ thứ 137 (~63–64 giây tính cả `[PAUSE 1.2s]` ở tốc độ 130 chữ/phút — sát mốc 60 giây; có thể giữ nguyên hoặc rút nhẹ vài chữ nếu muốn gọn dưới 60 giây khi đọc thực tế).
- **Trả lời hứa trước mốc 75%**: Được trả lời cụ thể ở **chương 3 („Eins Komma zwei Sekunden“, khoảng mốc 38%–43% kịch bản)** bằng khối ba ý „Erstens / Zweitens / Drittens“, chốt ở các câu:
  - *„Nach dem Ausstieg per Schleudersitz wäre die Kapsel unbrauchbar gewesen. Gemini 7 aber hat an diesem Sonntag nur noch sechs Tage im Orbit. Mit einer unbrauchbaren Kapsel wäre in dieser Zeit wohl kein Start mehr möglich gewesen. Ein Zug am Ring, und das erste Treffen im All hätte wohl nicht stattgefunden.“*
- **Các vế phụ trong `promise.md`**: Thứ tự lỗi kép (phích cắm trước ở ch03, nắp nhựa Baltimore sau ở ch04 ~47%–64%) đúng thứ tự; phân biệt hội ngộ có điều khiển với Vostok 3/4 (1962) ở ch05; lời hứa được nhắc lại đúng nhịp ở cuối ch05; không phóng đại kiểu „suýt mất mạng“.

## 3. Đánh giá 6 tiêu chí kênh mẫu (luồng v4, áp từ E006)

| # | Tiêu chí | Điểm | Nhận xét |
|---|---|---:|---|
| 1 | Mở giữa cảnh, câu hỏi lớn rõ trong 60 giây đầu | 9/10 | Mở thẳng trên bệ LC-19 lúc 9:54, hình ảnh đồng hồ chạy trong khi tên lửa đứng yên sắc nét; câu hỏi lớn nằm ngay cuối mở đầu (~63 giây). |
| 2 | Thang câu hỏi và cú rẽ đều tay (không quá 2–3 phút thiếu móc mới) | 9/10 | 4 bậc câu hỏi nối mượt, kết thúc giả ở ch03 („Nur ein Stecker“), cú rẽ lỗi kép + gỡ huyền thoại ở ch04, cú chuyển bất ngờ sang „vật thể quỹ đạo cực“ ở cuối ch05. |
| 3 | Giọng điều tra quanh nhân chứng (tiếng gốc/tài liệu gốc ở mỗi phần ba) | 8/10 | Phần ba 1 có `o01` (~3,4 phút) + sử liệu NASA; phần ba 2 có trích dẫn radio Schirra, phỏng vấn Stafford 1997, đồ thị lực đẩy và báo cáo hội nghị 1966 (nhưng không có băng `[O-TON]` thật); phần ba 3 có `o02` (~13,9 phút), biên bản GT06 và `o03` (~17,2 phút). |
| 4 | Một nhân vật làm sợi chỉ cảm xúc, được dừng lại kể | 8/10 | Wally Schirra là trục chính xuyên suốt từ bệ phóng tới hội ngộ 30 cm và Apollo 7, song hành với tuyến phụ Guenter Wendt mở–đóng cửa khoang. (Gợi ý tùy chọn: có thể thêm 1 câu về F67 — Schirra là cựu binh Mercury còn Stafford mới bay lần đầu — để làm đậm hơn bản lĩnh của Schirra.) |
| 5 | Chạm khán giả DACH trong 3 phút đầu (khi có chất liệu thật) | 9/10 | Guenter Wendt người Berlin xuất hiện ngay đầu ch01 (~1:20–1:40), tiếp nối tự nhiên bằng VW Käfer (ch02) và Hohner Trossingen (ch06). |
| 6 | Không kể liệt kê biên niên ở giữa tập | 8/10 | Ch03–ch05 dẫn theo logic điều tra và căng thẳng rất tốt; nửa sau ch06 (từ lúc Gemini 6A hạ cánh tới Gemini 7 về) hơi dồn thông tin nhưng câu nối gọn, không bị liệt kê rời rạc. |

*(Không tiêu chí nào dưới 6/10 → 0 lỗi từ mục kênh mẫu.)*

## 4. Đạo đức & Minh bạch AI
- **Đạo đức**: Tập không có người chết trong sự kiện chính; nhắc Apollo 1 đúng một câu ngắn ở ch03 rất chừng mực và tôn trọng. Không nhắc quá khứ Luftwaffe của Guenter Wendt (đúng thỏa thuận trong `brief.md` và `facts.md` F65), không vi phạm luật cứng 6.
- **Minh bạch AI**: Không có bất kỳ câu chữ nào trong lời đọc nhắc tới AI, giọng tổng hợp hay ảnh AI.

## 5. Đề xuất bổ sung cho `core/lexicon.yaml` (TTS Konrad)
Ngoài danh sách đã ghi ở đầu `script.de.md` (`Pad Leader`, `Liftoff`, `Little Lady`, `Spirit of ’76`, `BEAT ARMY`, `Aerojet`, `Roughing It`, `Drums along the Mohawk` — lưu ý `Carnarvon` không xuất hiện trong lời đọc), cần kiểm tra/thêm trước khi chạy giọng:
- **Tên riêng & tàu/số La Mã**: `Titan II` (tránh đọc „ih-ih“), `Gemini` / `Gemini 6A`, `Mercury`, `Wally Schirra` (nhất quán âm Anh), `Tom Stafford`, `Frank Borman`, `Jim Lovell`, `Al Bean`, `Chris Kraft`, `McDonnell`, `USS Wasp`, `Skylab`, `VW` (Fau-Weh).
- **Cụm tiếng Anh / địa danh**: `Cape Kennedy`, `Air Force`, `No joy`, `China Lake`, `Baltimore`, `West Point`, `Army`, `Jingle Bells`, `Smithsonian`, `Mark Twain`, `Crew`, `Go`, `Rendezvous`, `2.000`.

## 6. Bảng điểm (`docs/qc-checklist.md` — Kịch bản)

| Mục | Tối đa | Điểm |
|---|---:|---:|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 18 |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 14 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 19 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 18 |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 | 5 |
| **Tổng** | **100** | **94** |

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
