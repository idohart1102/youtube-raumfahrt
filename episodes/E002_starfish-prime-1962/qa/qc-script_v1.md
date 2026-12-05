# Báo cáo chấm cổng kịch bản (`qc-script`) — E002 Starfish Prime 1962

## 1. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch03: *„Der 9. Juli 1962, neun Uhr morgens Weltzeit. Auf Hawaii ist es noch der Abend davor. Auf Johnston startet die Thor. … Dreizehn Minuten und einundvierzig Sekunden nach dem Start, rund 400 Kilometer über dem Pazifik, zündet der Sprengkopf.“* | **Nặng** | **Sai mốc giờ sự kiện chính (mâu thuẫn F01, F04 và ch00):** 09:00:09 UTC (23:00:09 giờ Hawaii) là **giờ nổ** (F01), không phải giờ phóng; phóng trước đó 13 phút 41 giây (08:46 UTC / 22:46 giờ Hawaii, F04). Cách viết hiện tại đẩy giờ nổ thành 09:13:41 UTC và tự mâu thuẫn với mở đầu (*„Kurz vor elf Uhr … Von dort ist gerade eine Rakete gestartet.“* — gần 11 giờ đêm tên lửa vừa phóng). | `Der 9. Juli 1962, kurz vor neun Uhr morgens Weltzeit. Auf Hawaii ist es noch der Abend davor. Auf Johnston startet die Thor. … Dreizehn Minuten und einundvierzig Sekunden nach dem Start, um neun Uhr Weltzeit, rund 400 Kilometer über dem Pazifik, zündet der Sprengkopf.` |
| ch04: *„Nach einer Minute werden sie rötlich.“* và *„Die Messwerte bleiben über eine Stunde erhöht.“*; ch02: *„Anfang Juni 1962, kurz nach Mitternacht.“* | **Nặng** | **Con số/mốc thời gian cụ thể không có căn cứ trong `facts.md`:** F20 chỉ có 5–10 giây (tia trắng) và khoảng 12 phút (mắt thường), không có mốc *„nach einer Minute“* (sau 1 phút) hay *„über eine Stunde“* (hơn 1 giờ); F11 không có giờ *„kurz nach Mitternacht“* (ngay sau nửa đêm) cho Bluegill. Trực tiếp vi phạm quy tắc `facts.md` và chính cam kết ở ch00 (*„Und jede Zahl, die ihr hört, hat eine Quelle.“* — mọi con số đều có nguồn). | Bổ sung nguồn xác thực vào `facts.md` (F20, F11) hoặc lược bỏ 3 mốc giờ chưa có nguồn; ví dụ ch04: `Doch fünf bis zehn Sekunden nach der Explosion steigen weiße Strahlen am Himmel auf. Mit bloßem Auge ist das Leuchten etwa zwölf Minuten lang zu sehen.` và ch02: `Anfang Juni 1962, in der Nacht.` |
| ch04: *„Sie trifft Stromnetze, die fast 1.500 Kilometer entfernt sind.“* | Nhẹ | **Phóng đại nhẹ so với F15:** F15 lưu ý rõ chỉ hỏng khoảng 30 mạch đèn đường nối tiếp (~300 bóng), báo động trộm và 1 đường vi ba điện thoại (*„không phải mất điện toàn đảo“*). Dùng *„Stromnetze“* (các lưới điện, số nhiều) dễ gây hiểu nhầm là sập cả lưới điện. | `Sie trifft Stromleitungen und Funkverbindungen, die fast 1.500 Kilometer entfernt sind.` |
| ch02, ch03, ch04, ch06, ch07 (các chi tiết mô tả/kỹ thuật chưa có dòng trong `facts.md`) | Nhẹ | **Thiếu dòng nguồn tương ứng trong `facts.md`** (dù lịch sử có thể đúng, cần cập nhật `facts.md` để khớp kiểm toán): ch02 *„flaches Atoll, eine Landebahn, ein paar Baracken“* (đảo san hô phẳng, đường băng, doanh trại), *„Schiffe und Flugzeuge unterwegs“* (tàu và máy bay quanh đảo), *„beginnt zu zerbrechen“* (tên lửa bắt đầu vỡ trước lệnh phá hủy); ch03 *„Ringe, die vom Explosionsort nach außen rasen und dann stehen bleiben, wie eingefroren“* (các vòng sáng lan ra rồi đứng yên — không có ở F18); ch04 *„in Neuseeland, ist es neun Uhr abends“* (múi giờ NZST UTC+12 chưa ghi ở `facts.md`); ch06 *„Diesmal klemmt ein Ventil. Treibstoff läuft aus“* (kẹt van, rò nhiên liệu — không có ở F32), *„erfahren westliche Forscher erst nach dem Ende der Sowjetunion“* (không có ở F34); ch07 *„Am Abend des 26. Juli“*, *„Am Ende seiner Rede … chinesisches Sprichwort“* (không có ở F38–F39), *„Auch die Sowjetunion hat ihn unterschrieben. Russland ist bis heute Vertragspartei.“* (không có ở F40). | Bổ sung các dòng trích dẫn tương ứng vào `facts.md` (hoặc lược chi tiết thừa ở ch03/ch06 nếu không có nguồn gốc đối chiếu). |
| ch00: *„Dort, rund 1.450 Kilometer entfernt, liegt eine winzige Insel. Von dort ist gerade eine Rakete gestartet.“* | Nhẹ | **Lặp từ nhẹ** (*„Dort … Von dort …“* — ở đó / từ đó) ở hai câu liền nhau. | `Dort, rund 1.450 Kilometer entfernt, liegt eine winzige Insel. Gerade ist von ihr eine Rakete gestartet.` |
| ch01: *„Moskau akzeptiert nicht.“* | Nhẹ | **Hơi cụt kiểu dịch từ tiếng Anh** (*„Moscow does not accept“*), thiếu tân ngữ trong tiếng Đức tự nhiên. | `Moskau lehnt ab.` |
| ch02: *„Diesmal soll es der große Schuss werden: Starfish.“* | Nhẹ | *„der große Schuss“* (phát bắn lớn) hơi khẩu ngữ/sát nghĩa tiếng Anh *„big shot“*. | `Diesmal soll es der große Versuch werden: Starfish.` |
| ch03: Tiêu đề *„Mitternacht über Honolulu“* | Nhẹ | **Hơi lệch giờ:** 23:00 giờ Hawaii là gần 11 giờ đêm (ch00 đã ghi *„Kurz vor elf Uhr“*), chưa tới nửa đêm (*„Mitternacht“*). | `[KAPITEL: Kurz vor Mitternacht über Honolulu]` hoặc `[KAPITEL: Nachthimmel über Honolulu]` |
| ch03: *„Viele ihrer eigenen Messgeräte schlagen über den Anschlag hinaus.“* | Nhẹ | **Lệch ẩn dụ tiếng Đức:** Kim đồng hồ đo chỉ có thể đánh *„bis zum Anschlag“* (chạm chốt chặn), không thể vượt *qua* chốt chặn (*„über den Anschlag hinaus“*). | `Viele ihrer eigenen Messgeräte schlagen bis zum Anschlag aus.` (hoặc `gehen über den Messbereich hinaus.`) |
| ch04: *„…kommt eine Welle aus geladenen Teilchen an. Das zeigen neuseeländische Forscher noch im selben Jahr. Sie bringt die Luft dort zum Leuchten.“* | Nhẹ | **Vướng tham chiếu đại từ khi nghe:** *„Sie“* (nó, giống cái chỉ *„Welle“* — làn sóng) đặt ngay sau danh từ số nhiều *„Forscher“* (các nhà nghiên cứu), khiến người nghe khựng nhẹ cho tới khi nghe động từ số ít *„bringt“*. | `Und noch weiter südlich, über Christchurch, kommt eine Welle aus geladenen Teilchen an. Sie bringt die Luft dort zum Leuchten, wie neuseeländische Forscher noch im selben Jahr zeigen.` |
| ch05: *„Im November beginnt der Befehlskanal zu spinnen.“* | Nhẹ | *„zu spinnen“* (trở chứng/dở hơi) quá suồng sã so với giọng phim tài liệu nghiêm túc của toàn tập. | `Im November beginnt der Befehlskanal auszusetzen.` (hoặc `Störungen zu zeigen.`) |
| ch06: *„Der Sicherheitsoffizier schickt den Zerstörungsbefehl.“* | Nhẹ | **Kết hợp động từ chưa tự nhiên:** Tiếng Đức dùng *„sendet“* (phát tín hiệu lệnh) hoặc *„gibt/erteilt“* (ra lệnh), không dùng *„schickt“* (gửi đi như bưu phẩm). | `Der Sicherheitsoffizier sendet den Zerstörungsbefehl.` (hoặc `gibt den Befehl zur Zerstörung.`) |
| ch06: *„…und noch höher explodieren, über 1.000 Kilometer.“* | Nhẹ | Hơi rút gọn, nghe thoáng dễ tưởng bán kính nổ thay vì độ cao. | `…und noch höher explodieren, in über 1.000 Kilometern Höhe.` |
| ch07: *„Anfang November 1962 zünden die USA bei Johnston ihren letzten Atomtest in der Atmosphäre.“* | Nhẹ | **Lỗi kết hợp từ (kollokation):** Chỉ *„zünden“* (kích nổ) một quả bom (*Bombe/Sprengkopf*), còn *„Atomtest“* (vụ thử hạt nhân) phải đi với *„durchführen“* (tiến hành). | `Anfang November 1962 führen die USA bei Johnston ihren letzten Atomtest in der Atmosphäre durch.` |

---

## 2. Đánh giá từng tiêu chí

1. **Dữ kiện (`facts.md` & `oton.yaml`) — 12/20:**
   - Phần lớn số liệu, ngày tháng và hai đoạn tiếng gốc Kennedy (`o01`, `o02` trong `oton.yaml`) khớp sát `facts.md`.
   - Tuy nhiên có **1 lỗi nặng** về mốc giờ phóng/nổ ở ch03 (đặt 09:00 UTC làm giờ phóng thay vì giờ nổ) và **1 lỗi nặng** về các con số thời gian cụ thể chưa có căn cứ trong `facts.md` (ch04: *„nach einer Minute“*, *„über eine Stunde“*; ch02: *„kurz nach Mitternacht“*), cùng một số chi tiết mô tả chưa có dòng nguồn trong `facts.md` và từ *„Stromnetze“* hơi quá so với F15.
2. **Lời hứa tiêu đề (`promise.md`) — 14/15:**
   - **60 giây đầu:** Có đầy đủ mốc năm tiêu đề (*„Juli 1962“*), đương lượng (*„1,4 Megatonnen“*) và độ cao (*„rund 400 Kilometer hoch“*) trong ~40 giây đầu. (Trừ 1 điểm nhẹ vì `promise.md` ghi ngày `09/07/1962` trong 60 giây đầu, còn ch00 mới nêu *„ein Sonntagabend im Juli 1962“*, tới ch03 mới nêu ngày 9/7.)
   - **Trả lời hứa trước mốc 75%:** Đạt tốt.
     - Phần ánh sáng, EMP ở Hawaii/Kwajalein, cực quang New Zealand và vành đai bức xạ nhân tạo được trả ở ch03–ch04, chốt tại **mốc ~55–58%** bằng đoạn: *„Das ist die erste Antwort auf unsere Frage. Eine Atomexplosion im All reicht weit über den Explosionsort hinaus. Sie trifft Stromnetze, die fast 1.500 Kilometer entfernt sind. Sie bringt den Himmel bis auf die andere Seite der Erde zum Leuchten. Und sie hinterlässt etwas, das man nicht sieht. Etwas, das bleibt.“* (Đây là câu trả lời đầu tiên cho câu hỏi của chúng ta…).
     - Phần vệ tinh chết (Telstar 1 và ít nhất 6 vệ tinh) được trả ở ch05 tại **mốc ~69–71%**: *„In den Monaten nach Starfish Prime fallen mindestens sechs Satelliten aus. … Die Bombe unterscheidet nicht zwischen Freund und Feind. Sie trifft auch die Satelliten des Landes, das sie gezündet hat.“* (Quả bom không phân biệt bạn thù, đánh trúng cả vệ tinh của chính nước đã kích nổ nó.)
3. **Cấu trúc — 19/20:**
   - Mở thẳng vào cảnh sân thượng khách sạn Honolulu; thang câu hỏi 5 bậc rõ ràng; các cú rẽ mạch lạc; hai đường cài–trả (vệ tinh nhỏ ở Florida → Telstar ở ch05; ánh sáng không từ Mặt Trời ở ch03 → *„Lichtstrahl“* của Kennedy ở ch07) và cái kết *„Ein Zeuge aus dem Sommer 1962“* (một nhân chứng từ mùa hè 1962) rất ăn khớp tên kênh Raumzeugen. Không lặp chương, không kể một chuyện hai lần.
   - Trừ 1 điểm nhẹ cho tiêu đề ch03 (*„Mitternacht über Honolulu“* hơi lệch với 23:00) và nửa đầu ch06 dồn 4 sự kiện ngắn (Bluegill Prime, Urraca, Bluegill Triple Prime, Kingfish) hơi nhanh trước khi sang Liên Xô.
4. **Đạo đức — 10/10:**
   - Không có tình tiết phô bày thương vong (2 quân nhân tổn thương võng mạc ở Bluegill Triple Prime được kể ngắn gọn, tôn trọng). Không liên quan Quốc xã. Phần tin 2024–2026 giữ thái độ trung lập, nêu rõ *„laut Medienberichten“* (theo báo chí) và phản hồi bác bỏ của Moskva, không giật gân.
5. **Tiếng Đức tự nhiên & đọc thành tiếng — 17/20:**
   - Ngôn ngữ tự nhiên với khán giả DACH, nhịp câu gãy gọn dễ đọc thành tiếng (trung bình 8 chữ/câu, câu dài nhất 21 chữ ở ch07 ngắt dấu phẩy mượt). Ngữ pháp và giống danh từ đúng. Trừ 3 điểm cho 7 lỗi nhẹ về kết hợp từ, sắc thái và tham chiếu đại từ đã liệt kê trong bảng.
6. **Điều mới so với video tiếng Đức cùng đề (`brief.md`) — 10/10:**
   - Bao quát đầy đủ các lớp câu chuyện mà MythenWelt và KosmoWissen bỏ qua: hai lần thử hỏng + mảnh plutonium ở Johnston, cháy bệ Bluegill Prime + hủy Urraca + tổn thương võng mạc + lý thuyết EMP của Longmire, bi kịch Telstar 1, cặp vợ chồng Neff ở New Zealand, phép thử K-3 của Liên Xô trên đất liền Kazakhstan giữa khủng hoảng Cuba, nối thẳng tới Hiệp ước 1963 (có tiếng gốc Kennedy), Điều IV Hiệp ước Không gian 1967 và tin 2026; dùng hoàn toàn tư liệu thật thay ảnh AI.
7. **Câu nói rõ giọng tổng hợp và ảnh AI — 5/5:**
   - Đặt ở khoảng giây 77 (trong mốc 90 giây đầu), dẫn tự nhiên (*„Ein kurzer Hinweis, bevor wir zurückgehen.“* — Một lưu ý nhỏ trước khi ta quay ngược thời gian), nêu rõ giọng kể tổng hợp và toàn bộ hình từ lưu trữ lịch sử (khớp `brief.md` vì tập không dùng ảnh AI). *(Lưu ý cho bước dựng: nếu về sau có bổ sung ảnh AI, bắt buộc sửa lại câu „Alle Bilder stammen aus historischen Archiven“.)*

---

## 3. Đề xuất mục cho `core/lexicon.yaml` (phòng TTS Konrad đọc sai)

Các tên riêng, địa danh và viết tắt tiếng Anh/Nga/Thái Bình Dương trong kịch bản có rủi ro cao bị giọng Đức đọc sai hoặc đọc không nhất quán:

- **Rủi ro rất cao (bắt buộc thêm trước khi chạy TTS):**
  - `Starfish Prime` (dễ đọc *Prime* thành *Pri-me* thay vì *Preim*)
  - `Bluegill` (dễ đọc *Blü-gill* thay vì *Blu-gill*)
  - `AT&T` (ký tự `&` dễ bị đọc hỏng; cần chốt *Äi-Ti-änd-Ti* hoặc *Ah-Te-und-Te*)
  - `TRAAC` (viết tắt tiếng Anh, dễ đọc vấp hoặc đánh vần sai)
  - `Transit 4B` (dễ tách sai số/chữ; chốt *Transit vier Be*)
  - `Kwajalein` (dễ đọc kiểu Đức *Kwa-ja-lain* thay vì *Kwadschalein*)
  - `Maine` (rất dễ bị đọc thành *Mai-ne* thay vì *Mäin*)
  - `Conrad Longmire` (*Longmire* dễ bị đọc thành *Long-mi-re* thay vì *Long-meier*)
  - `Christchurch` (dễ bị Đức hóa *Christ-church* thay vì *Kreist-tschörtsch*)
- **Rủi ro vừa (nên kiểm và khóa nhất quán):**
  - `Fishbowl`, `Kingfish`, `Dominic`, `Johnston`, `Urraca`, `Telstar`, `Ariel 1`
  - `Kauai`, `Oahu`, `Hawaiis`, `Cape Canaveral`, `Andover`, `Los Alamos`
  - `Van-Allen-Gürtel` (tránh đọc *Fan-Allen*), `Samuel` (trong *Samuel und Ruth Neff*)
  - `Nowaja Semlja`, `Karaganda`, `Astana`, `Almaty`
  - `John F. Kennedy`, `US-Regierung`, `US-Senat`, `UN-Sicherheitsrat`, `live` (tránh đọc *li-we*)

---

## 4. Bảng tổng hợp điểm

| Mục (`docs/qc-checklist.md`) | Điểm | Tối đa |
|---|---:|---:|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 12 | 20 |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 14 | 15 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 19 | 20 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 17 | 20 |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 |
| Câu nói rõ giọng tổng hợp và ảnh AI tự nhiên | 5 | 5 |
| **Tổng** | **87** | **100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 87; LỖI NẶNG: 2
