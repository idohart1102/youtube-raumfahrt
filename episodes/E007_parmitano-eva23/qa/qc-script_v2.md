# Báo cáo chấm cổng kịch bản (`qc-script`) · E007 (`parmitano-eva23`)

**Vai:** Neon High (`qc-script`) · **Dữ liệu đã soát:** `script.de.md`, `facts.md`, `promise.md`, `brief.md`, `oton.yaml`, `qa/script_check.md`.

---

## 1. Bảng lỗi và đề xuất sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| `ch03` (`Minute 44`), câu 3: *„Der zweite Außenbordeinsatz beginnt, 13 Minuten früher als geplant.“* | Nhẹ | Nói trống „Der zweite Außenbordeinsatz“ dễ gây hiểu nhầm thoáng qua là chuyến đi bộ thứ hai của cả trạm ISS (thực chất là chuyến thứ hai của cặp Cassidy–Parmitano). | `Ihr zweiter Außenbordeinsatz beginnt, 13 Minuten früher als geplant.` |
| `ch03` (`Minute 44`), câu 5: *„Die beiden trennen sich und arbeiten in verschiedenen Richtungen.“* | Nhẹ | Cụm *in verschiedenen Richtungen arbeiten* hơi gượng (lai cách diễn đạt Anh/Việt); tiếng Đức tự nhiên dùng *an verschiedenen Stellen arbeiten* hoặc *bewegen sich in verschiedene Richtungen*. | `Die beiden trennen sich und arbeiten an verschiedenen Stellen der Station.` |
| `ch04` (`Terminate`), câu sau `[O-TON o06]`: *„Im Funk klingt das nach Abbruch.“* | Nhẹ | Câu dẫn khớp với phụ đề `oton.yaml` (`o06` dịch „EVA terminate“ thành „Wir brechen … ab“), nhưng người nghe hiểu tiếng Anh sẽ nghe rõ Kimbrough nói *terminate*, chưa phải *abort*. Nếu muốn chặt nghĩa hơn ở bước dựng, nên đồng bộ cả phụ đề `o06` (*beenden*) và lời dẫn. | `Im Funk klingt das nach sofortigem Abbruch.` *(nếu giữ `o06` hiện tại; hoặc đổi `o06` sang „Wir beenden die EVA für EV2.“)* |
| `ch06` (`Sechs Minuten`), câu 13: *„Um 13:35 Uhr öffnet sich die innere Luke.“* | Nhẹ | Tên chương là **Sechs Minuten** (ứng với khoảng tăng áp 13:29 → 13:35), nhưng lời đọc không nhắc thành tiếng cụm „sechs Minuten“, khiến người xem phải tự trừ giờ. | `Sechs Minuten später, um 13:35 Uhr, öffnet sich die innere Luke.` |
| `ch07` (`Eine Woche vorher`), câu 2: *„Die Antwort liegt sieben Tage zurück, beim 9. Juli.“* | Nhẹ | Giới từ *beim 9. Juli* hơi cứng trong tiếng Đức chuẩn (ngày tháng dùng *am*). | `Die Antwort liegt sieben Tage zurück, am 9. Juli.` |
| `ch08` (`Acht verstopfte Löcher`), câu 15: *„Silizium löste sich ins Wasser, wanderte in den Anzug und setzte sich in der Trommel ab.“* | Nhẹ | Lỗi cách ngữ pháp nhẹ: *sich lösen* đi với Dativ (*im Wasser*), không dùng Akkusativ (*ins Wasser*). | `Silizium löste sich im Wasser, wanderte in den Anzug und setzte sich in der Trommel ab.` |
| `ch09` (`Ein Schnorchel im Helm`), câu 17: *„Der Begriff der Normalisierung war bei der NASA schon aus früheren Katastrophen bekannt.“* | Nhẹ | Đúng sự thật lịch sử (Challenger/Columbia) và bám theo `brief.md` mục 5, nhưng chi tiết này chưa có dòng nguồn ghi lại trong `facts.md` (`F43`). Cần bổ sung 1 câu ghi chú vào `F43` (hoặc giữ nguyên vì không nêu tên/số liệu vượt nguồn). | *(Giữ nguyên câu tiếng Đức; bổ sung tham chiếu cầu nối Challenger/Columbia vào `facts.md` `F43` nếu cần đồng bộ hồ sơ.)* |

---

## 2. Thẩm định 7 hạng mục theo `docs/qc-checklist.md`

1. **Dữ kiện khớp `facts.md` (19/20):**
   - Toàn bộ mốc giờ (11:57, phút 38, phút 44 / 12:41, 13:00, 13:02, 13:05, 13:06, 13:08, 13:09, 13:26, 13:29, 13:35, 13:38; 57 phút; 24 phút; 1 giờ 32 phút), ngày tháng (28.05.2013, 09.07.2013, 16.07.2013 — đúng Thứ Ba, 20.12.2013, 26.02.2014, 07.10.2014, 15.01.2016, 21.07.2021, 23.03.2022, 10/2022), số liệu kỹ thuật (1,5 L ước lượng, 0,5–1 L, 222 trang, 49 khuyến nghị, 19.000 U/min, 8 lỗ 0,7 mm, dây 26 m, 28.000 km/h, 90 phút, 6 giờ 07 / 6 giờ 13 / 4 giờ 43 / 6 giờ 54), tuổi tác (Parmitano 36, Cassidy 43, Gerst 38, Maurer 52) và lời trích (`F15`, `F28`, `F35` đặt đúng trước lúc mở cửa trong & tháo mũ, `F48`) đều khớp chặt `facts.md`.
   - **Tuân thủ tuyệt đối danh sách `CHỜ KIỂM` và `KHÔNG DÙNG`:** không dùng giờ tới chốt gió (`F31`), không nêu tên tàu đưa FPS về (`F39`), không gán vai IV thứ hai (`F06`), không dùng CO2 cuối EVA-22 (`F13`), không dùng phần sau câu van an toàn (`F29`), không gán MIB quy lỗi lịch Nauka (`F44`), không dùng sức thấm HAP (`F45`), không dùng ~15 ml (`F46`), không dùng số bộ đồ Maurer (`F54`), không dùng „genau 1,5 Liter“, không bịa lời Hansen (`F43`), không dùng Col-CC theo dõi sinh hiệu (`F52`).
   - Dòng đơn nguồn (`F55` RWTH Aachen / KIT): diễn đạt chừng mực (*beteiligt*), không nói quá nguồn.
   - Trừ 1 điểm nhẹ do câu *„aus früheren Katastrophen bekannt“* ở `ch09` có trong `brief.md` nhưng chưa ghi trong `facts.md` `F43`.

2. **Lời hứa tiêu đề & mốc 75% (15/15):**
   - **Bù tiêu đề ngoại lệ** (thiếu tên người): „Luca Parmitano“ ở từ thứ 8–9 (~4 s, trong 30 s đầu); „Außenbordeinsatz/Außenbordeinsätze“ xuất hiện ở hook (~10 s) và lặp 5 lần nữa (`ch02`×2, `ch03`, `ch06`, `ch10`).
   - **Con số trên tiêu đề trong 60 s đầu:** *„Rund anderthalb Liter dringen an diesem Tag in seinen Anzug.“* ở từ thứ 48–50 (~22 s).
   - **Trả lời hứa trước mốc 75%** (tổng ~2.876 từ + 56 s O-Ton ≈ 23,1 phút):
     - **Lời hứa 2 (vì sao bộ đồ đã báo trước 1 tuần):** trả xong ở `ch07` (kết thúc ở từ 1.816 ≈ **64,6%**): *„Nach dem ersten Ausstieg… findet die Crew Wasser im Helm von Parmitano. Einen halben bis einen ganzen Liter. … Die Kommission nennt es eine Fehldiagnose. … Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende des ersten Ausstiegs, EVA-22, richtig untersucht worden wäre.“*
     - **Lời hứa 1 (vì sao ~1,5 lít nước tràn vào mũ):** trả nửa ở `ch03` (~28%: *„Die Spur führt weg vom Trinkbeutel, hin zum Kühlkreislauf.“*), trả trọn vẹn ở `ch08` (kết thúc ở từ 2.050 ≈ **72,4%**, trước mốc 75%): *„Es sitzt im Rucksack des Anzugs und heißt Fan-Pump-Separator, kurz FPS. … Im Labor finden die Ingenieure alle acht vollständig verstopft, mit einer Mischung aus Siliziumdioxid und Silikaten. … Die Spur führt zu einem Ionentauscher-Filter mit dem Kürzel ALCLR. … Der Fehler kam nicht aus dem All. Er kam aus einem Filter, vorbereitet auf der Erde.“*

3. **Cấu trúc (18/20):**
   - Mở giữa cảnh bằng hiện tại lịch sử (*Präsens*), thang câu hỏi 7 bậc mạch lạc, 2 kết thúc giả (`ch05`, `ch06`), 2 cặp cài–trả (*Trinkbeutel*, bàn tay Cassidy) đều khớp.
   - Chuyển dấu hiệu cảm biến CO2 phút 38 (`F18`) sang `ch09` tạo được cú nhấn rất tốt cho khái niệm *Normalisierung von Abweichungen* (*„eine Warnung, die zweimal da war“*) mà vẫn giữ `ch08` nằm trước 75%. Không bị lặp chương.
   - Trừ 2 điểm nhẹ: (a) tiêu đề `ch06` (*Sechs Minuten*) chưa được nhắc thành tiếng trong chương; (b) nửa sau `ch10` nối liên tiếp Nauka 2021 → Parmitano 2019 hơi mang nhịp tổng kết từng mục ngắn, dù đã có câu nối và câu kết blog kéo lại cảm xúc tốt.

4. **Đạo đức (10/10):**
   - Không có người chết, không có băng tử nạn; kể tôn trọng, tiết chế, không giật gân hóa nỗi sợ. Không dính yếu tố Quốc xã.

5. **Tiếng Đức tự nhiên, đọc thành tiếng (17/20):**
   - Nhịp câu tốt (trung bình 8,9 từ/câu, chỉ 4 câu ≥ 20 từ), giàu hình ảnh và so sánh đời thường dễ hình dung (*Salatschleuder*, *Netz aus Strohhalmen*, *Feueralarm und früher Feierabend*, *Faden durch die Dunkelheit, wie im Labyrinth*, *Warnleuchte im Auto*).
   - Trừ 3 điểm nhẹ cho 4 chỗ lỗi/gượng nhỏ liệt kê ở bảng trên (`in verschiedenen Richtungen arbeiten`, `beim 9. Juli`, `löste sich ins Wasser`, `Der zweite Außenbordeinsatz`).

6. **Điều mới so với video tiếng Đức cùng đề (10/10):**
   - Thể hiện đủ cả 5 mũi nhọn từ MIB 2014 & ICES 2015: cảnh báo EVA-22 + *Normalisierung von Abweichungen*, cơ chế FPS 19.000 U/min + 8 lỗ 0,7 mm tắc silicat từ bộ lọc ALCLR xử lý dưới mặt đất, phân biệt *Terminate* vs *Abort*, tăng áp tiêu chuẩn (*nominal repress*), và chuỗi hệ quả DACH xuyên suốt đến Gerst 2014 → Kopra 2016 (cùng EMU 3011) → Maurer 2022.

7. **Minh bạch AI (5/5):**
   - Không có bất kỳ câu hay từ nào báo giọng tổng hợp / ảnh AI trong toàn bộ kịch bản.

---

## 3. Chấm 6 tiêu chí kênh mẫu (`docs/review-brief.md`, áp từ E006)

| # | Tiêu chí | Điểm | Nhận xét |
|---|---|---:|---|
| 1 | Mở giữa cảnh, câu hỏi lớn rõ trong 60 giây đầu | **8/10** | Mở thẳng giữa sự cố trên quỹ đạo, tình thế và ẩn số (1,5 lít nước không từ túi uống) hiện rõ trong 60 s đầu; hai câu hỏi lớn chính thức đặt ở cuối `ch01` (~1:55, theo brief). |
| 2 | Thang câu hỏi và cú rẽ đều tay (không quá 2–3 phút không có điều mới) | **8,5/10** | Mạch `ch00`–`ch09` chuyển nhịp đều 1–2 phút/lượt; `ch10` hơi dồn ý hậu truyện ở đoạn Nauka/Beyond nhưng vẫn ngắn gọn. |
| 3 | Giọng điều tra quanh nhân chứng (tiếng gốc hoặc tài liệu gốc ở mỗi phần ba) | **8/10** | Phần ba 1: 5 đoạn O-Ton (`o01`–`o05`); Phần ba 2: `o06` + 2 trích blog ESA 2013 + câu Cassidy + trích MIB; Phần ba 3: phân tích phòng thí nghiệm ICES, báo cáo MIB 49 khuyến nghị, trích kết blog ESA 2013. |
| 4 | Một nhân vật làm sợi chỉ cảm xúc, được dừng lại kể | **9/10** | Luca Parmitano là trục cảm xúc xuyên suốt từ Köln → EVA-22 → bay mù → bóp găng Cassidy → trở lại 2019; bộ đồ EMU 3011 cũng đóng vai sợi chỉ vật thể xuyên suốt tới 2016. |
| 5 | Chạm khán giả DACH trong 3 phút đầu (chất liệu thật có nguồn) | **9,5/10** | EAC Köln-Porz / DLR / Alexander Gerst xuất hiện ở ~2:35 (trước mốc 3 phút), tiếp nối bằng bể Köln, Col-CC Oberpfaffenhofen và chuỗi Gerst 2014 / Maurer 2022 / RWTH Aachen & KIT. |
| 6 | Không kể liệt kê biên niên ở giữa tập | **8,5/10** | Giữa tập (`ch03`–`ch06`) dùng mốc giờ làm xương sống nhưng dẫn bằng xung đột, cảm giác vật lý, O-Ton và so sánh đời thường, không khô khan. |

*Tất cả 6 tiêu chí đều ≥ 8/10 (không phát sinh lỗi nhẹ < 6 hay lỗi nặng < 5).*

---

## 4. Đề xuất bổ sung cho `core/lexicon.yaml` (tránh Konrad đọc sai)

- **Ưu tiên cao (rất dễ đọc sai sang âm Đức hoặc đổi nghĩa):**
  - `Abort` (`ch04`) → cần ép đọc kiểu Anh (tránh TTS đọc „A-bort“, nghĩa cổ tiếng Đức là nhà vệ sinh).
  - `Terminate` (`ch04`) → đọc kiểu Anh (*Törmineit*).
  - `Capcom` (`ch04`) → *Käpkom*.
  - `Nauka` (`ch03`, `ch10`) → *Na-u-ka* (tách nguyên âm *a-u*, tránh đọc thành vần *au* như *Haus*).
  - `HAP` (`ch09`), `ALCLR` (`ch08`), `FPS` (`ch08`, `ch10`), `EVA-22` (`ch07`), `AMS-02` (`ch10`), `Sojus TMA-09M` (`ch02`), `Z1` (`ch04`), `RWTH`, `KIT` (`ch10`) → chốt cách đánh vần từng chữ cái và đọc số (`3011` thống nhất *dreitausendelf*).
- **Tên riêng ngoại quốc / cụm tiếng Anh cần kiểm thử giọng:**
  - Anh/Mỹ: `Chris Cassidy`, `Navy SEAL`, `The Shenanigans`, `Shane Kimbrough`, `David Korth`, `Quest`, `Fan-Pump-Separator`, `High Visibility Close Call`, `Rick Mastracchio`, `Michael Hopkins`, `Blue Dot`, `Reid Wiseman`, `Tim Kopra`, `Tim Peake`, `Cosmic Kiss`, `Raja Chari`, `Space Shuttle`, `Beyond`.
  - Ý / Pháp / Nga / Bỉ: `Luca Parmitano`, `Paternò`, `Volare`, `Hervé Stevenin`, `Pawel Winogradow`, `Fjodor Jurtschichin`, `Karen Nyberg`, `Frank De Winne`.

---

## 5. Tổng hợp điểm

| Mục | Điểm |
|---|---:|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 19 / 20 |
| Lời hứa của tiêu đề trả trước mốc 75%; con số tiêu đề trong 60 giây đầu | 15 / 15 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 18 / 20 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 / 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 17 / 20 |
| Điều mới so với video tiếng Đức cùng đề | 10 / 10 |
| Lời đọc không có câu nào báo AI | 5 / 5 |
| **Tổng cộng** | **94 / 100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
