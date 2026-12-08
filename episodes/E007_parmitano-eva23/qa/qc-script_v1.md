# Báo cáo chấm cổng kịch bản (`qc-script`) — E007 · `parmitano-eva23`

## 1. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| **Ch09** · `Sein Helm hat Polster und Schnorchel, und vor dem Ausstieg wird auf Feuchtigkeit am Nacken geprüft. Beides ist die Antwort auf das, was seinem Jahrgangskollegen passiert ist.` | **Nặng** | **Mã F (sai sự thật về quy trình):** `facts.md` F45 ghi đệm HAP dùng cho kiểm tra định kỳ *HAP check* (kiểm tra trong lúc đi bộ ngoài trạm), không phải „trước khi ra ngoài“ (`vor dem Ausstieg` — lúc đó bộ đồ đang khô, không phát hiện được rò nước). Ngoài ra câu sau dùng `Beides` („cả hai“) ngay sau khi liệt kê 3 yếu tố (đệm, ống thở, kiểm tra ẩm). | `Sein Helm hat Polster und Schnorchel, und während des Einsatzes wird regelmäßig auf Feuchtigkeit am Nacken geprüft. All das ist die Antwort auf das, was seinem Jahrgangskollegen passiert ist.` |
| **Ch02** · `In Köln steht auch ein Becken, in dem Arbeiten außerhalb der Station unter Wasser geübt werden. Dort bringt ihm Hervé Stevenin, der Chef der EVA-Ausbildung der ESA, die Grundlagen bei. Unter Wasser lernt Parmitano die Außenhaut der Station Abschnitt für Abschnitt kennen. Jeder Haltegriff hat seinen Platz. Jede Route führt irgendwann zurück zur Schleuse.` | **Nhẹ** | **Mã F (nói mạnh hơn nguồn F50) + thiếu nối mạch & viết tắt chưa giải nghĩa:** F50 chỉ ghi bể NBF Köln huấn luyện EVA nền tảng, sau đó mới sang bể NBL ở Houston (nơi có mô hình vỏ ngoài ISS đầy đủ và đường về chốt gió Quest). Đoạn này dễ khiến người nghe hiểu toàn bộ bài tập tay vịn/đường về chốt gió diễn ra ở Köln, đồng thời khiến câu Ch5 (`in Köln und später in Houston`) nhắc lại Houston khi Ch2 chưa giới thiệu bể Houston. Chữ viết tắt `EVA` cũng chưa được giải nghĩa. | `In Köln steht auch ein Becken, in dem Arbeiten außerhalb der Station unter Wasser geübt werden. Dort bringt ihm Hervé Stevenin, der Chef der ESA-Ausbildung für Außenbordeinsätze, die Grundlagen bei. Später trainiert Parmitano im großen Tauchbecken der NASA in Houston weiter. Unter Wasser lernt er die Außenhaut der Station Abschnitt für Abschnitt kennen.` |
| **Ch02** · `Als der Helm abkommt, ist sein Kopf nass.` | **Nhẹ** | Văn phong tiếng Đức: `abkommt` hơi khẩu ngữ/cứng tai so với giọng phim tài liệu. | `Als der Helm abgenommen wird, ist sein Kopf nass.` |
| **Ch03** · `Houston will wissen, ob er den Funk noch gut versteht.` (ngay trước `[O-TON o04]`) | **Nhẹ** | Lệch logic tiếng Đức với O-Ton kế tiếp: `o04` mở đầu bằng `„Nein, ich kann perfekt hören.“` („Không, tôi nghe rất rõ.“). Nếu câu dẫn hỏi xem anh „còn nghe rõ không“ mà anh trả lời „Không, tôi nghe rất rõ“ sẽ bị nghịch lý. | `Houston fragt, ob der Funk schon gestört ist.` |
| **Ch06** · `Wenn Cassidy fragt, hebt Parmitano den Daumen.` | **Nhẹ** | Lệch logic nhẹ với câu trước: ngay trước đó lời đọc khẳng định `kann Parmitano weder sprechen noch hören` (không thể nói cũng không thể nghe), nên viết `Wenn Cassidy fragt` dễ gây thắc mắc anh nghe câu hỏi bằng cách nào. | `Wenn Cassidy sich per Handzeichen vergewissert, hebt Parmitano den Daumen.` |
| **Ch07** · `Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende von EVA-22 richtig untersucht worden wäre.` | **Nhẹ** | Khó hiểu với khán giả phổ thông: cụm mã `EVA-22` chưa từng xuất hiện hay được gắn với chuyến đi ngày 9/7 ở các chương trước (Ch2 chỉ gọi là „erster Ausstieg“ / „Außenbordeinsatz“). | `Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende des ersten Ausstiegs, EVA-22, richtig untersucht worden wäre.` |
| **Ch08** · `Es sitzt im Rucksack des Anzugs und heißt Fan/Pump/Separator, kurz FPS.` | **Nhẹ** | Dấu gạch chéo `/` dễ làm TTS Konrad ngắt nhịp lỗi hoặc đọc vấp. | `Es sitzt im Rucksack des Anzugs und heißt Fan-Pump-Separator, kurz FPS.` |
| **Ch09** · `Der Begriff der Normalisierung tauchte schon in den Untersuchungen zu Challenger und Columbia auf.` | **Nhẹ** | **Mã F (thiếu nguồn trong `facts.md`):** Về lịch sử là đúng và `brief.md` có gợi ý câu nối này, nhưng trong `facts.md` chưa có dòng dữ kiện/nguồn nào nhắc tới Challenger và Columbia. Cần bổ sung 1 dòng nguồn (CAIB 2003 / MIB 2014) vào `facts.md`, hoặc lược tên 2 sự kiện nếu giữ nghiêm quy tắc chỉ dùng thực thể đã khai trong `facts.md`. | *(Bổ sung nguồn vào `facts.md`, hoặc sửa câu thành:)* `Der Begriff der Normalisierung war bei der NASA schon aus früheren Katastrophen bekannt.` |
| **Ch10** · `Auch die Kabel von jenem Julitag mussten warten. Nauka, das russische Modul, für das Parmitano sie verlegen sollte, startete erst am 21. Juli 2021. Acht Jahre nach dem Einsatz.` | **Nhẹ** | Nhịp kết hơi nhảy đề tài: đang trả lời câu hỏi bậc 7 về bộ đồ 40 năm tuổi (Kopra 2016 → Maurer 2022) thì rẽ ngang sang Nauka 2021 rồi lại nhảy về Parmitano 2013/2019, tạo cảm giác liệt kê phụ lục cuối tập. | Chuyển câu nối gọn sang mạch Parmitano trước, hoặc đặt 2 câu về Nauka ngay sau Ch7/Ch8 khi khép lại ngày 16/7. |

---

## 2. Kiểm tra các tiêu chí bắt buộc

### Lời hứa (`promise.md`) và mốc 75%
- **Con số tiêu đề trong 60 giây đầu:** ĐẠT — `„Rund anderthalb Liter dringen an diesem Tag in seinen Anzug.“` nằm ở Ch00 (~giây 20). Không dùng „genau“, chỉ dùng „beinahe ertrunken“.
- **Bù tiêu đề ngoại lệ thiếu tên người:** ĐẠT — `Luca Parmitano` ở câu 1 (~giây 2); `Außenbordeinsatz`/`Außenbordeinsätze` xuất hiện ở Ch00 (~giây 6) và lặp 4 lần sau (Ch02, Ch03, Ch06, Ch10; đạt mức ≥ 3).
- **Trả lời hứa trước mốc 75%:** ĐẠT (tổng 2.849 từ + ~56 s O-Ton ≈ 22,9 phút; mốc 75% ≈ phút 17,2 / khoảng từ thứ 2.135):
  - **Cảnh báo EVA-22 (Ch07, ~60–64,7%):** `„Nach dem ersten Ausstieg, als die Schleuse wieder unter Druck steht, findet die Crew Wasser im Helm von Parmitano. Einen halben bis einen ganzen Liter. … Die Kommission nennt es eine Fehldiagnose. … Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende von EVA-22 richtig untersucht worden wäre.“`
  - **Cơ chế nước tràn vào mũ (Ch03 trả nửa đầu ở ~30%; Ch08 trả trọn ở ~65–72,6%):** `„Im Labor finden die Ingenieure alle acht vollständig verstopft, mit einer Mischung aus Siliziumdioxid und Silikaten. … Die Spur führt zu einem Ionentauscher-Filter mit dem Kürzel ALCLR. … Der Fehler kam nicht aus dem All. Er kam aus einem Filter, vorbereitet auf der Erde.“`

### Dữ kiện `CHỜ KIỂM` / `KHÔNG DÙNG`
- Kịch bản **tuân thủ tốt** toàn bộ danh sách chặn trong `facts.md`: không dùng giờ tới chốt gió (F31), tàu chở FPS về Trái Đất (F39), người IV thứ hai (F06), CO2 cuối EVA-22 (F13), phần sau câu van an toàn (F29), số thành viên MIB (F37), sức thấm HAP (F45), số bộ đồ Maurer (F54), lời Hansen (F43), MIB quy lỗi lịch Nauka (F44), mẹo lộn ngược (F28), bước dừng 5 psi (F32).

### Đạo đức & Minh bạch AI
- **Đạo đức:** Không có người chết, không dính Quốc xã; kể điềm tĩnh, tôn trọng, không giả O-Ton cho văn bản blog Parmitano hay câu Cassidy.
- **Minh bạch AI:** ĐẠT — lời đọc không có bất kỳ câu hay chữ nào nhắc tới giọng tổng hợp hay ảnh AI.

### 6 tiêu chí kênh mẫu (`docs/review-brief.md`)
| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| 1. Mở giữa cảnh, câu hỏi lớn rõ trong 60 giây đầu | **8,5/10** | Mở trực tiếp trong cảnh nước tràn mũ, số 1,5 lít (~20 s), O-Ton `o01` (~40 s), hàm ý câu hỏi lớn rõ trước 60 s; hai câu hỏi tường minh chốt ở cuối Ch01. |
| 2. Thang câu hỏi và cú rẽ đều tay (không quá 2–3 phút thiếu điều mới) | **8,5/10** | 7 bậc câu hỏi rõ, 2 kết thúc giả (Ch05, Ch06), 2 cặp cài–trả (`Trinkbeutel`, găng tay Cassidy) chặt chẽ; chỉ hơi chùng nhẹ ở đoạn Nauka cuối Ch10. |
| 3. Giọng điều tra quanh nhân chứng (tiếng gốc hoặc tài liệu gốc ở mỗi phần ba) | **8,0/10** | Phần ba đầu: 5 O-Ton (`o01`–`o05`); phần ba giữa: `o06`, blog Parmitano, câu Cassidy, báo cáo MIB; phần ba cuối: kết quả phòng thí nghiệm ICES/MIB, 49 khuyến nghị, trích blog kết. (Trừ nhẹ vì 6 O-Ton âm thanh dồn hết trong 40% đầu). |
| 4. Một nhân vật làm sợi chỉ cảm xúc, được dừng lại kể | **9,0/10** | Luca Parmitano xuyên suốt từ ước mơ bay (*Volare*), huấn luyện Köln, đối mặt bóng tối, trở lại năm 2019 đến câu kết triết lý. |
| 5. Chạm khán giả DACH trong 3 phút đầu (có chất liệu thật) | **9,0/10** | Ch02 (~2:00–3:00) đưa EAC Köln-Porz/DLR, khóa *The Shenanigans* cùng Alexander Gerst, bể NBF Köln, Col-CC Oberpfaffenhofen; nối mạch nhân quả thật sang Gerst 2014 và Maurer 2022. |
| 6. Không kể liệt kê biên niên ở giữa tập | **8,5/10** | Giữa tập (Ch03–Ch08) đẩy căng thẳng theo chuỗi nhân quả tốt; chỉ phần kết Ch10 hơi rẽ sang điểm tin phụ (Nauka, RWTH/KIT). |

*(Không tiêu chí nào dưới 6/10.)*

---

## 3. Đề xuất bổ sung cho [lexicon.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/core/lexicon.yaml) (TTS Konrad)

*(Đã đối chiếu [lexicon.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/core/lexicon.yaml): `ISS`, `ESA`, `Houston` đã có sẵn; danh sách dưới là các mục mới cần thêm và nghe thử.)*

- **Viết tắt dễ bị đọc liền/Đức hóa:**
  - `DLR`: `De-El-Er`
  - `EVA-22`: `E-Vau-A zweiundzwanzig` *(hoặc `I-Wi-Äi` nếu chốt đọc kiểu Anh; tránh để máy đọc thành tên người „Efa“)*
  - `TMA-09M`: `Te-Em-A Null-Neun-Em`
  - `Z1`: `Zett-Eins`
  - `FPS`: `Ef-Pe-Es`
  - `ALCLR`: `A-El-Ze-El-Er`
  - `HAP`: `Ha-A-Pe`
  - `AMS-02`: `A-Em-Es Null-Zwei`
  - `RWTH`: `Er-We-Te-Ha`
  - `KIT`: `Ka-I-Te`
- **Từ/cụm tiếng Anh dễ bị Đức hóa:**
  - `Abort`: `Äbort` *(rất quan trọng: tránh phát âm kiểu Đức „Ab-ort“ = nhà vệ sinh)*
  - `Terminate`: `Törminejt`
  - `Capcom`: `Käpkom`
  - `Navy SEAL`: `Näiwi Siel`
  - `The Shenanigans`: `Dö Schenänigäns`
  - `Quest`: `Kwest`
  - `Fan-Pump-Separator`: `Fän Pamp Sepärejtor`
  - `High Visibility Close Call`: `Hai Wisibiliti Klohs Kohl`
  - `Blue Dot`: `Bluh Dott`
  - `Cosmic Kiss`: `Kosmik Kiss`
  - `Space Shuttle`: `Spejs Schattel`
  - `Beyond`: `Bi-jond`
- **Tên riêng Ý / Pháp / Anh / Nga / Ấn cần nghe thử hoặc thêm sẵn:**
  - `Paternò`: `Paternó`
  - `Volare`: `Wolahre`
  - `Hervé Stevenin`: `Erweh Stewenäng`
  - `Shane Kimbrough`: `Schejn Kimbroh`
  - `Karen Nyberg`: `Kären Naiberg`
  - `Rick Mastracchio`: `Rik Mastrahkio`
  - `Michael Hopkins`: `Maikel Hopkins`
  - `Reid Wiseman`: `Ried Waismän`
  - `Tim Peake`: `Tim Piek`
  - `Raja Chari`: `Radscha Tschari`
  - `Nauka`: `Na-uhka` *(nghe thử thêm `Pawel Winogradow`, `Fjodor Jurtschichin`, `Chris Cassidy`, và số hiệu `3011` để chốt đọc nhất quán).*

---

## 4. Bảng chấm điểm (`docs/qc-checklist.md`)

| Mục | Tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | **15** | 1 lỗi nặng ở Ch09 (`vor dem Ausstieg` sai bản chất HAP check F45); 2 lỗi nhẹ mã F (bể Köln Ch02; Challenger/Columbia chưa có nguồn trong `facts.md`). |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | **15** | Đạt trọn vẹn: 1,5 L ở ~20 s; đủ tên người & cụm sự kiện bù tiêu đề; trả đủ 2 câu hỏi ở Ch07 (~64%) và Ch08 (~72,6%). |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | **18** | Rất chắc tay; trừ nhẹ nhịp nối bể Houston (Ch02→Ch05) và đoạn Nauka ở Ch10. |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | **10** | Sạch, điềm tĩnh, tôn trọng. |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | **16** | Nhìn chung rất tự nhiên, nhiều phép so sánh hay; trừ các lỗi nhẹ (lệch câu dẫn trước `o04`, `Wenn Cassidy fragt`, `EVA-22` chưa giới thiệu, `Beides`, `abkommt`, dấu `/`). |
| Điều mới so với video tiếng Đức cùng đề | 10 | **10** | Bám sâu MIB 2014 + ICES 2015 và móc DACH thực chất. |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 | **5** | Sạch hoàn toàn. |
| **Tổng** | **100** | **89** | Còn **1 lỗi nặng** (sửa rất nhanh ở Ch09) nên chưa ĐẠT vòng này. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 89; LỖI NẶNG: 1
