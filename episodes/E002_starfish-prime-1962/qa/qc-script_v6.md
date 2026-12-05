# Báo cáo chấm kịch bản (`qc-script`) — Tập E002 (Starfish Prime 1962)

Máy kiểm A.9 (`qa/script_check.md`) đã **ĐẠT** (0 lỗi chặn, 0 cảnh báo; 2.086 chữ, ước 17,0 phút). Dưới đây là đánh giá 7 hạng mục theo `docs/review-brief.md` và `docs/qc-checklist.md`.

---

## 1. Nhận xét theo 7 tiêu chí

1. **Dữ kiện (`facts.md`)**: Toàn bộ mốc thời gian, con số, tên riêng và 5 đoạn tiếng gốc (`o01`–`o05`) đều khớp với `facts.md` và `oton.yaml`, không có câu nào bịa hoặc sai sự thật. Chỉ có 4 chi tiết diễn đạt lệch nhẹ so với câu chữ ghi trong `facts.md` (ghi ở bảng lỗi bên dưới).
2. **Lời hứa (`promise.md`)**:
   - **Trong 60 giây đầu**: Có đủ năm trên tiêu đề (`8. Juli 1962` — ngày 8/7/1962, ở giây ~3), tên sứ mệnh qua tiếng gốc `o03` (`„Starfish Prime war bereit.“` — "Starfish Prime đã sẵn sàng", ở ~0:21), đương lượng `1,4 Megatonnen` (1,4 megaton, ~0:34) và độ cao `400 Kilometer` (400 km, ~0:48). Tuy nhiên, chỗ chuyển từ ngày 8/7 giờ Honolulu sang cụm `am nächsten Tag` (ngày hôm sau) dễ gây lấn cấn khi ch05 ghi `Dienstag, 10. Juli 1962` (Thứ Ba, 10/7/1962).
   - **Trả lời hứa trước mốc 75%**: Trả cụ thể và đủ cả 3 lớp kết quả (ánh sáng & xung điện từ ở Hawaii tại ch03 ~31–44%; vành đai bức xạ nhân tạo tại ch04 ~44–58%; vệ tinh chết tại ch05 ~58–71,1%). Các câu chốt trả lời hứa trực tiếp:
     - Cuối ch04 (~58%): `Das ist die erste Antwort auf unsere Frage. Eine Atomexplosion im All reicht weit über den Explosionsort hinaus. Sie trifft Stromleitungen und Funkverbindungen, die fast 1.500 Kilometer entfernt sind. Sie bringt den Himmel bis auf die andere Seite der Erde zum Leuchten. Und sie hinterlässt etwas, das man nicht sieht. Etwas, das bleibt.` ("Đó là câu trả lời đầu tiên cho câu hỏi của chúng ta. Một vụ nổ hạt nhân ngoài không gian vươn xa hơn nơi nổ rất nhiều. Nó đánh vào đường dây điện và liên lạc cách gần 1.500 km. Nó làm rực sáng bầu trời tận nửa kia Trái Đất. Và nó để lại thứ không nhìn thấy. Thứ ở lại lâu dài.")
     - Cuối ch05 (~71%): `In den Monaten nach Starfish Prime fallen mindestens sechs Satelliten aus. […] Die Bombe unterscheidet nicht zwischen Freund und Feind. Sie trifft auch die Satelliten des Landes, das sie gezündet hat.` ("Trong những tháng sau Starfish Prime, ít nhất 6 vệ tinh hỏng. […] Quả bom không phân biệt bạn hay thù. Nó đánh cả vào vệ tinh của chính nước đã kích nổ nó.")
   - **Nối về tin hôm nay**: Trả đầy đủ ở ch07 (Hiệp ước 1963, Điều IV Hiệp ước Không gian 1967, tin 2024–2026 và hơn 10.000 vệ tinh đang hoạt động).
3. **Cấu trúc**: Mở trực tiếp giữa cảnh tối 8/7 ở Honolulu rất hút; thang 5 câu hỏi đi đúng khung K3 trong `brief.md`; các cú rẽ sắc (nhất là đoạn vành đai bức xạ nhân tạo, Telstar và vụ thử K-3 của Liên Xô trên đất liền); 2 cặp cài trước–trả sau (vệ tinh phóng hôm sau → Telstar; ánh sáng không từ Mặt Trời → "tia sáng xuyên bóng tối" của Kennedy) nối rất mượt; không lặp chương, không kể một chuyện hai lần. Chỉ có một vết nhảy nhẹ ở ch06 khi đếm lượt thử Bluegill (từ lần 2 nhảy sang lần 4 mà chưa nhắc có lần 3 thất bại).
4. **Đạo đức**: Tôn trọng, không giật gân, không có cảnh chết chóc hay âm thanh tử nạn; so sánh Hiroshima khách quan theo đương lượng; không liên quan Quốc xã; tin 2024–2026 trình bày cân bằng (`laut Medienberichten` — theo báo chí; `Moskau bestreitet es` — Moskva bác bỏ).
5. **Tiếng Đức**: Tự nhiên với khán giả DACH, ngữ pháp và giống danh từ chuẩn, chia Konjunktiv I/II đúng chuẩn báo chí (`entwickle` — đang phát triển; `wolle` — muốn; `könnte` — có thể), câu ngắn gọn (trung bình 8 chữ/câu), đọc thành tiếng rất trôi chảy. Chỉ có 2 chỗ diễn đạt hơi sát nghĩa tiếng Anh/chưa thật sắc và một số tên riêng/viết tắt tiếng Anh, Hawaii, Marshall cần đưa vào `core/lexicon.yaml`.
6. **Điều mới (so với MythenWelt, KosmoWissen trong `brief.md`)**: Đạt đủ tất cả điểm mới đã đề ra — hai lần thử hỏng trước đó và mảnh plutonium trên đảo Johnston, bi kịch Telstar nối với hình ảnh Kennedy, nhân chứng Samuel và Ruth Neff ở New Zealand, phép thử K-3 trên Kazakhstan, mạch nối tới Hiệp ước 1963/1967 và tin 11/2026, dùng 5 đoạn tiếng gốc tư liệu thật.
7. **Minh bạch AI (luật từ E002)**: Toàn bộ lời đọc **không** có câu nào nhắc giọng tổng hợp hay ảnh AI. Đoạn lưu ý ở cuối phần mở đầu chỉ nói về phim lưu trữ của chính phủ Mỹ và nguồn số liệu — đúng luật.

---

## 2. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00: `Und am nächsten Tag soll in Florida ein kleiner Satellit starten.` ("Và ngày hôm sau ở Florida, một vệ tinh nhỏ sẽ phóng.") | Nhẹ | Mở đầu đặt mốc `8. Juli 1962` (8/7 giờ Hawaii), nên `am nächsten Tag` (ngày hôm sau) dễ khiến người nghe hiểu là ngày 9/7, trong khi ch05 nêu `Dienstag, 10. Juli 1962` (Thứ Ba 10/7, giờ Florida/UTC). Dù đúng theo đồng hồ (~24 giờ sau), mốc lịch dễ gây lấn cấn. | `Und knapp vierundzwanzig Stunden später soll in Florida ein kleiner Satellit starten.` ("Và chưa đầy 24 giờ sau ở Florida, một vệ tinh nhỏ sẽ phóng.") |
| ch00: `Ende November 2026 ist die Frage plötzlich wieder da.` ("Cuối tháng 11/2026, câu hỏi bỗng quay trở lại.") | Nhẹ | `facts.md` dòng F43 chỉ ghi `11/2026` (ngày 23/11/2026 nằm ở F44 — mục ghi chú chỉ dùng nội bộ). Nên thống nhất với ch07 (`Im November 2026` — "Tháng 11/2026") hoặc bổ sung ngày công bố vào F43. | `Im November 2026 ist die Frage plötzlich wieder da.` ("Tháng 11/2026, câu hỏi bỗng quay trở lại.") |
| ch03: `Am Ende ist der halbe Osthimmel dunkelrot.` ("Cuối cùng nửa bầu trời phía đông đỏ sẫm.") | Nhẹ | F18 chỉ ghi bầu trời phía đông đỏ rực, không nêu chi tiết "một nửa" (`halbe`) hay "đỏ sẫm" (`dunkelrot`). | `Am Ende leuchtet der Osthimmel tiefrot.` ("Cuối cùng bầu trời phía đông rực đỏ thẫm.") hoặc `Am Ende ist der Osthimmel rot gefärbt.` ("Cuối cùng bầu trời phía đông nhuốm đỏ.") |
| ch03: `Viele ihrer eigenen Messgeräte gehen über den Messbereich hinaus.` ("Nhiều máy đo của chính họ vượt ra ngoài thang đo.") | Nhẹ | Cách nói `gehen über den Messbereich hinaus` hơi dịch sát từ tiếng Anh ("went off scale"), chưa thật tự nhiên bằng cách nói tiếng Đức bản ngữ. | `Bei vielen ihrer eigenen Messgeräte reicht der Messbereich nicht aus.` ("Với nhiều máy đo của chính họ, thang đo không đủ rộng.") hoặc `Viele ihrer eigenen Messgeräte schlagen bis zum Anschlag aus.` ("Nhiều máy đo của chính họ vọt kịch kim.") |
| ch04: `Und noch weiter südlich, über Christchurch, kommt eine Welle aus geladenen Teilchen an.` ("Và xa hơn nữa về phía nam, trên Christchurch, một làn sóng hạt tích điện kéo đến.") | Nhẹ | F20 nêu rõ King và Cummack chứng minh đó là làn sóng **plasma trung hòa** (gồm ion và electron), đó là lý do nó vượt xa điểm liên hợp từ. Nói chung là "hạt tích điện" hơi làm mờ lý do chuyên gia từng tưởng Christchurch quá xa. | `Und noch weiter südlich, über Christchurch, trifft eine Plasmawelle aus Ionen und Elektronen auf die Atmosphäre.` ("Và xa hơn nữa về phía nam, trên Christchurch, một làn sóng plasma gồm ion và electron ập vào khí quyển.") |
| ch06: `Im Oktober gelingt Bluegill endlich, im vierten Anlauf.` ("Tháng 10, Bluegill cuối cùng cũng thành công, ở lần thử thứ tư.") | Nhẹ | Đứt mạch đếm với người nghe: trước đó kịch bản mới kể lần 1 (đầu tháng 6, ch02) và lần 2 (cháy bệ cuối tháng 7, ch06), rồi nhảy thẳng sang `im vierten Anlauf` (lần thứ tư) mà không nhắc có lần 3 thất bại. | `Im Oktober gelingt Bluegill endlich – nach einem weiteren Fehlschlag, im vierten Anlauf.` ("Tháng 10, Bluegill cuối cùng cũng thành công – sau thêm một lần hỏng nữa, ở lần thử thứ tư.") *(hoặc lược cụm `im vierten Anlauf` nếu không muốn mở thêm chi tiết lần 3)* |
| ch06: `Viel kleiner als Starfish Prime.` ("Nhỏ hơn nhiều so với Starfish Prime.") | Nhẹ | So sánh đương lượng nổ (300 kiloton vs 1,4 megaton) nên dùng `schwächer` (yếu hơn) thay vì `kleiner` (nhỏ hơn về kích thước). | `Deutlich schwächer als Starfish Prime.` ("Yếu hơn rõ rệt so với Starfish Prime.") |
| ch06: `Wie groß die Schäden waren, erfahren westliche Forscher erst nach dem Ende der Sowjetunion.` ("Thiệt hại lớn đến đâu, giới nghiên cứu phương Tây chỉ biết sau khi Liên Xô tan rã.") | Nhẹ | F34 ghi cụ thể là "giới khoa học Mỹ" (`amerikanische Forscher`), nên bám sát nguồn hơn thay vì mở rộng thành `westliche Forscher` (giới nghiên cứu phương Tây). | `Wie groß die Schäden waren, erfahren amerikanische Forscher erst nach dem Ende der Sowjetunion.` ("Thiệt hại lớn đến đâu, giới khoa học Mỹ chỉ biết sau khi Liên Xô tan rã.") |

*(Lưu ý phụ về nhịp nối ch04→ch05: cuối ch04 dùng `Das ist die erste Antwort auf unsere Frage.` — "Đó là câu trả lời đầu tiên cho câu hỏi của chúng ta", nhưng ch05 không gọi tiếp "câu trả lời thứ hai". Không sai, nếu đổi thành `Das ist der erste Teil der Antwort.` — "Đó là phần đầu của câu trả lời" thì mạch nối sang Telstar ở ch05 càng chặt hơn.)*

---

## 3. Đề xuất mục cho `core/lexicon.yaml` (trước bước tạo giọng)

Các từ tiếng Anh, Hawaii, Marshall, Tây Ban Nha và chữ viết tắt dưới đây có nguy cơ bị giọng Đức `Konrad` (`eleven_multilingual_v2`) đọc lệch sang kiểu Đức hoặc đọc vấp:

- **Nguy cơ cao (nên thêm trước khi chạy TTS)**:
  - `Kwajalein` (ch03 — đảo san hô Kwajalein, dễ đọc sai âm `j`/`ei`)
  - `Kauai` (ch03 — đảo Kauai, Hawaii)
  - `Oahu` (ch06 — đảo Oahu, Hawaii)
  - `Christchurch` (ch04 — thành phố Christchurch, New Zealand; dễ bị Đức hóa thành "Krist-chürch")
  - `Maine` (ch05 — bang Maine, Mỹ; rất dễ bị đọc thành tiếng Đức "Mai-ne" thay vì /meɪn/)
  - `AT&T` (ch05 — ký tự `&` dễ gây đọc lẫn Anh–Đức)
  - `TRAAC` và `Transit 4B` (ch05 — tên viết tắt vệ tinh và chữ–số `4B`)
  - `Conrad Longmire` (ch06 — họ `Longmire` dễ bị Đức hóa thành "Long-mi-re")
  - `Bluegill` (ch02, ch06 — dễ đọc sai nguyên âm tiếng Anh)
  - `Johnston` (ch02, ch03, ch06, ch07 — dễ bị đọc âm đầu `J` kiểu Đức thay vì /dʒ/)
  - `Van-Allen-Gürtel` (ch04 — `Van` dễ bị đọc kiểu Đức là "Fan")
- **Nên kiểm thêm ở bước `giong` (và đưa vào `lexicon.yaml` nếu lệch)**:
  - `Starfish Prime`, `Fishbowl`, `Kingfish`, `Dominic`, `Telstar`, `Cape Canaveral`, `Andover`, `Urraca`, `Samuel` (trong `Samuel und Ruth Neff`), `Hiroshima`, `Thor`, `Ariel 1`, các từ ghép `US-` / `UN-` (`US-Militärs`, `US-Regierung`, `US-Bundesstaat`, `US-Senat`, `UN-Sicherheitsrat`) và số có dấu chấm hàng nghìn (`1.450`, `2.600`, `1.500`, `3.600`, `1.000`).

---

## 4. Bảng điểm (`docs/qc-checklist.md` — mục Kịch bản)

| Mục | Điểm tối đa | Điểm đạt |
|---|---:|---:|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 18 |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 14 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 18 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 18 |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 | 5 |
| **Tổng** | **100** | **93** |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
