# Gói phiên Opus: sua-kich-ban · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **21,666 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Máy A.9 | 356 |  |
| Phiếu Neon High (dòng lỗi) | 2,062 |  |
| Kịch bản | 7,600 |  |
| facts.md | 11,648 |  |

## Máy A.9
# Kiểm kịch bản bằng máy (A.9)

Kết luận: **ĐẠT** (0 lỗi chặn, 0 cảnh báo)

## Lỗi chặn

## Cảnh báo

## Số đo (để soát)
| Mục | Giá trị |
|---|---|
| Giống tập khác (5 chữ) | E001 0.0%, E002 0.0%, E003 0.0%, E004 0.0% |
| Tiếng gốc trong 6 phút đầu | 2 (mốc ước: 0.8, 5.3, 6.1, 6.9 phút) |
| Độ dài ước | 22.9 phút (2849 chữ, 130 chữ/phút) |
| Số câu | 320; trung bình 8.9 chữ; ≤5 chữ 22%; ≥20 chữ 4 |
| Câu hỏi | 15 (0.7/phút) |
| Từ rẽ + [RẼ] | 20 (0.9/phút) |
| Gọi ihr/euch | 3 |
| Chương | ch00 (mở đầu): 116 chữ, ch01 Wasser hat kein Unten: 168 chữ, ch02 Volare: 296 chữ, ch03 Minute 44: 305 chữ, ch04 Terminate: 195 chữ, ch05 Blindflug: 290 chữ, ch06 Sechs Minuten: 234 chữ, ch07 Eine Woche vorher: 197 chữ, ch08 Acht verstopfte Löcher: 234 chữ, ch09 Ein Schnorchel im Helm: 425 chữ, ch10 Wieder Wasser: 389 chữ |

Máy không kiểm: lặp chương, lời hứa trả trước 75%, tôn trọng người chết, phê phán khi dính Quốc xã, điều mới so với video cùng đề. Neon High chấm các mục này ở cổng kịch bản.


## Phiếu Neon High (dòng lỗi)
(trích 18 dòng từ qc-script_v1.md)
| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
| **Ch09** · `Sein Helm hat Polster und Schnorchel, und vor dem Ausstieg wird auf Feuchtigkeit am Nacken geprüft. Beides ist die Antwort auf das, was seinem Jahrgangskollegen passiert ist.` | **Nặng** | **Mã F (sai sự thật về quy trình):** `facts.md` F45 ghi đệm HAP dùng cho kiểm tra định kỳ *HAP check* (kiểm tra trong lúc đi bộ ngoài trạm), không phải „trước khi ra ngoài“ (`vor dem Ausstieg` — lúc đó bộ đồ đang khô, không phát hiện được rò nước). Ngoài ra câu sau dùng `Beides` („cả hai“) ngay sau khi liệt kê 3 yếu tố (đệm, ống thở, kiểm tra ẩm). | `Sein Helm hat Polster und Schnorchel, und wä
| **Ch02** · `In Köln steht auch ein Becken, in dem Arbeiten außerhalb der Station unter Wasser geübt werden. Dort bringt ihm Hervé Stevenin, der Chef der EVA-Ausbildung der ESA, die Grundlagen bei. Unter Wasser lernt Parmitano die Außenhaut der Station Abschnitt für Abschnitt kennen. Jeder Haltegriff hat seinen Platz. Jede Route führt irgendwann zurück zur Schleuse.` | **Nhẹ** | **Mã F (nói mạnh hơn nguồn F50) + thiếu nối mạch & viết tắt chưa giải nghĩa:** F50 chỉ ghi bể NBF Köln huấn luyện EVA nền tảng, sau đó mới sang bể NBL ở Houston (nơi có mô hình vỏ ngoài ISS đầy đủ và đường về chốt gió
| **Ch02** · `Als der Helm abkommt, ist sein Kopf nass.` | **Nhẹ** | Văn phong tiếng Đức: `abkommt` hơi khẩu ngữ/cứng tai so với giọng phim tài liệu. | `Als der Helm abgenommen wird, ist sein Kopf nass.` |
| **Ch03** · `Houston will wissen, ob er den Funk noch gut versteht.` (ngay trước `[O-TON o04]`) | **Nhẹ** | Lệch logic tiếng Đức với O-Ton kế tiếp: `o04` mở đầu bằng `„Nein, ich kann perfekt hören.“` („Không, tôi nghe rất rõ.“). Nếu câu dẫn hỏi xem anh „còn nghe rõ không“ mà anh trả lời „Không, tôi nghe rất rõ“ sẽ bị nghịch lý. | `Houston fragt, ob der Funk schon gestört ist.` |
| **Ch06** · `Wenn Cassidy fragt, hebt Parmitano den Daumen.` | **Nhẹ** | Lệch logic nhẹ với câu trước: ngay trước đó lời đọc khẳng định `kann Parmitano weder sprechen noch hören` (không thể nói cũng không thể nghe), nên viết `Wenn Cassidy fragt` dễ gây thắc mắc anh nghe câu hỏi bằng cách nào. | `Wenn Cassidy sich per Handzeichen vergewissert, hebt Parmitano den Daumen.` |
| **Ch07** · `Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende von EVA-22 richtig untersucht worden wäre.` | **Nhẹ** | Khó hiểu với khán giả phổ thông: cụm mã `EVA-22` chưa từng xuất hiện hay được gắn với chuyến đi ngày 9/7 ở các chương trước (Ch2 chỉ gọi là „erster Ausstieg“ / „Außenbordeinsatz“). | `Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende des ersten Ausstiegs, EVA-22, richtig untersucht worden wäre.` |
| **Ch08** · `Es sitzt im Rucksack des Anzugs und heißt Fan/Pump/Separator, kurz FPS.` | **Nhẹ** | Dấu gạch chéo `/` dễ làm TTS Konrad ngắt nhịp lỗi hoặc đọc vấp. | `Es sitzt im Rucksack des Anzugs und heißt Fan-Pump-Separator, kurz FPS.` |
| **Ch09** · `Der Begriff der Normalisierung tauchte schon in den Untersuchungen zu Challenger und Columbia auf.` | **Nhẹ** | **Mã F (thiếu nguồn trong `facts.md`):** Về lịch sử là đúng và `brief.md` có gợi ý câu nối này, nhưng trong `facts.md` chưa có dòng dữ kiện/nguồn nào nhắc tới Challenger và Columbia. Cần bổ sung 1 dòng nguồn (CAIB 2003 / MIB 2014) vào `facts.md`, hoặc lược tên 2 sự kiện nếu giữ nghiêm quy tắc chỉ dùng thực thể đã khai trong `facts.md`. | *(Bổ sung nguồn vào `facts.md`, hoặc sửa câu thành:)* `Der Begriff der Normalisierung war bei der NASA schon aus früheren Katastrophen
| **Ch10** · `Auch die Kabel von jenem Julitag mussten warten. Nauka, das russische Modul, für das Parmitano sie verlegen sollte, startete erst am 21. Juli 2021. Acht Jahre nach dem Einsatz.` | **Nhẹ** | Nhịp kết hơi nhảy đề tài: đang trả lời câu hỏi bậc 7 về bộ đồ 40 năm tuổi (Kopra 2016 → Maurer 2022) thì rẽ ngang sang Nauka 2021 rồi lại nhảy về Parmitano 2013/2019, tạo cảm giác liệt kê phụ lục cuối tập. | Chuyển câu nối gọn sang mạch Parmitano trước, hoặc đặt 2 câu về Nauka ngay sau Ch7/Ch8 khi khép lại ngày 16/7. |
- Kịch bản **tuân thủ tốt** toàn bộ danh sách chặn trong `facts.md`: không dùng giờ tới chốt gió (F31), tàu chở FPS về Trái Đất (F39), người IV thứ hai (F06), CO2 cuối EVA-22 (F13), phần sau câu van an toàn (F29), số thành viên MIB (F37), sức thấm HAP (F45), số bộ đồ Maurer (F54), lời Hansen (F43), MIB quy lỗi lịch Nauka (F44), mẹo lộn ngược (F28), bước dừng 5 psi (F32).
| 2. Thang câu hỏi và cú rẽ đều tay (không quá 2–3 phút thiếu điều mới) | **8,5/10** | 7 bậc câu hỏi rõ, 2 kết thúc giả (Ch05, Ch06), 2 cặp cài–trả (`Trinkbeutel`, găng tay Cassidy) chặt chẽ; chỉ hơi chùng nhẹ ở đoạn Nauka cuối Ch10. |
| 3. Giọng điều tra quanh nhân chứng (tiếng gốc hoặc tài liệu gốc ở mỗi phần ba) | **8,0/10** | Phần ba đầu: 5 O-Ton (`o01`–`o05`); phần ba giữa: `o06`, blog Parmitano, câu Cassidy, báo cáo MIB; phần ba cuối: kết quả phòng thí nghiệm ICES/MIB, 49 khuyến nghị, trích blog kết. (Trừ nhẹ vì 6 O-Ton âm thanh dồn hết trong 40% đầu). |
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | **15** | 1 lỗi nặng ở Ch09 (`vor dem Ausstieg` sai bản chất HAP check F45); 2 lỗi nhẹ mã F (bể Köln Ch02; Challenger/Columbia chưa có nguồn trong `facts.md`). |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | **18** | Rất chắc tay; trừ nhẹ nhịp nối bể Houston (Ch02→Ch05) và đoạn Nauka ở Ch10. |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | **16** | Nhìn chung rất tự nhiên, nhiều phép so sánh hay; trừ các lỗi nhẹ (lệch câu dẫn trước `o04`, `Wenn Cassidy fragt`, `EVA-22` chưa giới thiệu, `Beides`, `abkommt`, dấu `/`). |
| **Tổng** | **100** | **89** | Còn **1 lỗi nặng** (sửa rất nhanh ở Ch09) nên chưa ĐẠT vòng này. |
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 89; LỖI NẶNG: 1

## Kịch bản
# E007 Skript (Deutsch)
<!-- Phần trên dòng --- là ghi chú cho người làm (sổ tay A.11), máy không đọc. -->
- Mã tập: E007 · `parmitano-eva23` · bộ áo raumzeugen
- Tiêu đề duyệt: **An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser** (Sếp, 2026-12-08, qua MrBeast)
- Nhóm độ dài: 22-26 phút · ước ~2.760 từ lời đọc + 6 tiếng gốc (~56 s) ≈ 22,3 phút
- Số chương: 10 chương có tên + mở đầu (ch00, không thẻ chương)
- Kiểu cấu trúc (A.6): K2 Giải cứu (4 vấn đề nối tiếp: nước từ đâu → vì sao về một mình → mù và gần điếc thì về bằng cách nào → vì sao vào chốt gió vẫn chưa xong) lai mảnh K1 (lần ngược cảnh báo bị bỏ qua ở EVA-22).
- Thang câu hỏi (7 bậc): (1) Woher kommt das Wasser? Ch3 trả nửa, Ch8 trả hết · (2) Warum geht er allein zurück? Ch4 · (3) Wie findet er zurück, blind und fast taub? Ch5 · (4) Warum ist es in der Schleuse nicht vorbei? Ch6 · (5) War das das erste Mal? Ch7 · (6) Was steckte wirklich im Anzug? Ch8 · (7) Was hat die NASA daraus gemacht, und reicht das? Ch9-Ch10.
- Cài → trả: #1 Trinkbeutel (hook o01 + Ch3 hút cạn túi → Ch7: chính lời giải thích „túi nước“ sai của EVA-22) · #2 Cassidy bên cạnh ở lần ra ngoài đầu (Ch2) → bóp găng Cassidy trong chốt gió (Ch6).
- Điều mới: cảnh báo EVA-22 bị chẩn đoán sai, „Normalisierung von Abweichungen“ (MIB 2014); cơ chế FPS 19.000 U/min, 8 lỗ 0,7 mm tắc silicat từ bộ lọc ALCLR chuẩn bị dưới mặt đất (ICES 2015); Terminate khác Abort; tăng áp theo quy trình thường; hệ quả tới Gerst 2014, Kopra 2016, Maurer 2022.
- Lời hứa tiêu đề trả ở: „Luca Parmitano“ câu 1 (~0:02); „anderthalb Liter“ ~0:20; „Außenbordeinsatz/-einsätze“ trong hook và 4 lần sau (Ch2, Ch3, Ch6, Ch10). Câu hỏi trung tâm trước 75% (ước 16,7 phút, đếm theo 130 từ/phút): „không phải túi uống, là mạch làm mát“ Ch3 (~6:20); cảnh báo EVA-22 + câu MIB Ch7 (~13:00-14:10, ≈ 62%); FPS 19.000 U/min ~14:30, 8 lỗ 0,7 mm ~15:20, ALCLR ~16:00 (≈ 72%), câu lật „Der Fehler kam nicht aus dem All“ ~16:30 (≈ 74%). Xếp loại HVCC, MIB, cảm biến CO2 (F18) chuyển sang Ch9 cho kịp mốc.
- Lệch brief (có lý do): lệnh phiên đòi trả cơ chế FPS trước 75% → Ch8 nằm trước phần hệ quả; hệ quả tách 2 chương (Ch9, Ch10). Bỏ đoạn tổ ISS chạy thử bộ đồ (F40) cho kịp mốc 75%.
- Sa bàn bắt buộc trước 2:00: đoạn 2 của Ch1 (sức căng bề mặt trong mũ, ước 1:05-1:30). S2 đường về: Ch5 đoạn dây an toàn. S3 FPS: Ch8 đoạn 2-3.
- Tiếng gốc: o01 hook (~0:40), o03 Ch3 (~5:15) → 2 đoạn trong 6 phút đầu; o02, o04, o05 Ch3; o06 Ch4. Phụ đề o06 ghi „brechen … ab“: lời đọc ngay sau giải thích chữ thật là Terminate, không phải Abort.
- Lời trích đọc bằng giọng Konrad (không phải O-Ton): blog Parmitano (F28, F48), Cassidy „He looks miserable, but he's OK“ (F35, trước khi tháo mũ), câu MIB (F15).
- Không dùng dòng CHỜ KIỂM / KHÔNG DÙNG: không giờ tới chốt gió (F31), không tên tàu đưa FPS về (F39), không người IV thứ hai (F06), không MIB quy lỗi lịch Nauka (F44), không phần sau câu van an toàn (F29), không CO2 cuối EVA-22 (F13), không số thành viên MIB, không số sức thấm HAP, không số bộ đồ Maurer, không lời Hansen.
- Thí nghiệm (hiến pháp Điều 6): không.

---

Kaltes Wasser kriecht über den Hinterkopf von Luca Parmitano.
Er hängt außen an der Internationalen Raumstation ISS, mitten in einem Außenbordeinsatz.
Es ist der 16. Juli 2013.
Das Wasser läuft nicht ab.
Es klebt an seiner Haut, wandert über die Ohren und legt sich auf die Augen.

Rund anderthalb Liter dringen an diesem Tag in seinen Anzug.
So viel, wie in eine große Wasserflasche passt.
Dann geht über der Station die Sonne unter, und um ihn herum wird es schwarz.
Das Wasser schiebt sich über seine Nase.
Eine knappe halbe Stunde vorher klingt sein erster Funkspruch noch ruhig.

[O-TON o01]

Ein Astronaut, beinahe ertrunken, an der ISS.
[RẼ] Und Parmitano hat recht.
Das Wasser kommt nicht aus seinem Trinkbeutel.

[KAPITEL: Wasser hat kein Unten]

Auf der Erde wäre so ein Leck lästig, aber harmlos.
Das Wasser würde nach unten laufen, in den Kragen, in den Anzug.
Ein nasser Hals, mehr nicht.
[RẼ] In der Schwerelosigkeit gibt es dieses Unten nicht.

Dort hält sich Wasser an allem fest, was es berührt.
Die Kraft dahinter heißt Oberflächenspannung.
Es ist dieselbe Kraft, die einen Regentropfen an einer Fensterscheibe hängen lässt.
Im Helm legt sich das Wasser als Film auf die Haut.
Es kriecht vom Nacken über die Ohren nach vorn, über die Augen, bis vor Nase und Mund.
Die Stoffhaube unter dem Helm saugt sich voll, dann nimmt sie nichts mehr auf.

Und wegwischen?
Unmöglich.
Zwischen Gesicht und Hand liegt ein Visier.

Dieser Tag stellt also zwei Fragen.
Wie kann ein Mensch an der Raumstation in anderthalb Litern Wasser beinahe ertrinken?
Und warum hatte sein Anzug genau diesen Fehler eine Woche vorher schon angekündigt?
Die Antworten stehen in einem Untersuchungsbericht der NASA, 222 Seiten lang.
Sie beginnen bei einem Mann, der vor allem eines wollte: fliegen.

[KAPITEL: Volare]

Luca Parmitano ist an diesem Julitag 36 Jahre alt.
Er stammt aus Paternò auf Sizilien und ist Testpilot der italienischen Luftwaffe.
Im Mai 2009 wählt ihn die ESA zum Astronauten aus.
[RẼ] Seine Grundausbildung beginnt nicht in Houston, sondern in Köln.

Im Europäischen Astronautenzentrum in Köln-Porz, auf dem Gelände des DLR, trifft sich der neue Jahrgang.
Sechs Neulinge.
Sie nennen sich selbst „The Shenanigans“, frei übersetzt: die Unruhestifter.
Einer von ihnen ist Alexander Gerst.

In Köln steht auch ein Becken, in dem Arbeiten außerhalb der Station unter Wasser geübt werden.
Dort bringt ihm Hervé Stevenin, der Chef der EVA-Ausbildung der ESA, die Grundlagen bei.
Unter Wasser lernt Parmitano die Außenhaut der Station Abschnitt für Abschnitt kennen.
Jeder Haltegriff hat seinen Platz.
Jede Route führt irgendwann zurück zur Schleuse.
Dieses Wissen steckt am Ende nicht nur im Kopf, sondern in den Händen.

Am 28. Mai 2013 startet er mit Sojus TMA-09M von Baikonur zur ISS.
Seine Mission heißt Volare, italienisch für fliegen.
Ein Teil seiner Experimente läuft im europäischen Labor Columbus.
Gesteuert wird dieses Modul aus Bayern, vom Columbus-Kontrollzentrum des DLR in Oberpfaffenhofen bei München.

Sein Partner für die Arbeit draußen ist Chris Cassidy von der NASA, 43 Jahre alt.
Ein früherer Navy SEAL, der schon Außeneinsätze hinter sich hat.
Cassidy trägt den Anzug mit den roten Streifen, Parmitano den weißen ohne Streifen.
An Cassidys Seite wagt Parmitano seinen ersten Schritt ins Freie.

Am 9. Juli 2013 steigen die beiden aus.
Sechs Stunden und sieben Minuten bleiben sie draußen.
Luca Parmitano ist damit der erste Italiener, der einen Außenbordeinsatz unternimmt.
Es läuft gut.
Nur ganz am Ende, zurück in der Schleuse, fällt etwas auf.
Als der Helm abkommt, ist sein Kopf nass.

Eine Erklärung ist schnell gefunden.
Sieben Tage später steigt er wieder in denselben Anzug.
Seriennummer 3011.

[KAPITEL: Minute 44]

Dienstag, 16. Juli 2013.
Um 11:57 Uhr Weltzeit schalten Cassidy und Parmitano ihre Anzüge auf die eigenen Batterien.
Der zweite Außenbordeinsatz beginnt, 13 Minuten früher als geplant.
Gut sechs Stunden sind vorgesehen.
Die beiden trennen sich und arbeiten in verschiedenen Richtungen.
Parmitano verlegt Kabel, unter anderem für ein russisches Modul, das erst noch kommen soll: Nauka.

In Minute 44 kommt der Funkspruch, den ihr am Anfang gehört habt.
Wasser am Hinterkopf.
Nicht aus dem Trinkbeutel, glaubt Parmitano.
Und er sagt zu Cassidy einen Satz, der erst später sein ganzes Gewicht bekommt.

[O-TON o03]

Wie beim letzten Mal.
Er meint den 9. Juli, den nassen Kopf nach dem ersten Ausstieg.
[RẼ] Diesmal aber ist er noch draußen, und es hört nicht auf.

Cassidy arbeitet sich zu ihm hinüber und schaut durch das Visier.
Er sieht das Wasser.
Woher kommt es, wenn nicht aus dem Trinkbeutel?
Parmitano will den Verdacht ausschließen und saugt den Beutel leer.
Der fasst knapp einen Liter.
Jetzt ist er leer, und das Wasser am Hinterkopf wird trotzdem mehr.

[O-TON o02]

Es ist kein Schweiß.
Das Wasser fühlt sich kalt an.
Es schmeckt seltsam, anders als das Trinkwasser.
Um 13:00 Uhr spricht Parmitano den Gedanken selbst aus.
Könnte es seine Kühlunterwäsche sein?

Unter dem Anzug trägt jeder Astronaut ein enges Gewebe mit dünnen Schläuchen.
Man kann es sich vorstellen wie ein Netz aus Strohhalmen direkt auf der Haut.
Durch diese Schläuche fließt kaltes Wasser und führt die Körperwärme ab.
Kalt, fremder Geschmack: Die Spur führt weg vom Trinkbeutel, hin zum Kühlkreislauf.
Houston will wissen, ob er den Funk noch gut versteht.

[O-TON o04]

Um 13:02 Uhr meldet er, dass das Wasser weiter steigt.
Der Beutel ist leer.
Und das Wasser kriecht weiter nach vorn.

[O-TON o05]

Seit der ersten Meldung sind 24 Minuten vergangen.
Um 13:05 Uhr fällt in Houston eine Entscheidung.
Aber es ist nicht das Wort, das man erwarten würde.

[KAPITEL: Terminate]

Die Entscheidung trifft Flugdirektor David Korth.
Am Mikrofon sitzt der Astronaut Shane Kimbrough.
Er ist Capcom, die Stimme der Bodenkontrolle.

[O-TON o06]

Im Funk klingt das nach Abbruch.
[RẼ] Im Regelwerk der NASA ist es ein bestimmtes Wort: Terminate, nicht Abort.
Abort heißt: alles liegen lassen, beide sofort zurück in die Schleuse.
Terminate heißt: geordnet beenden.
Wie Feueralarm und früher Feierabend.
Beim einen rennt man sofort raus, beim anderen räumt man vorher noch das Werkzeug weg.

Warum geht Parmitano ausgerechnet jetzt allein zurück?
Genau deshalb.
Er soll vorausgehen, auf direktem Weg zur Schleuse.
Cassidy bleibt am Gitterträger Z1, räumt auf und kommt nach.

Um 13:06 Uhr macht sich Parmitano auf den Weg.
Er hangelt sich an den Haltegriffen entlang, Hand über Hand.
Eine Sicherungsleine verbindet ihn mit der Station.
Um 13:08 Uhr wird der Funk brüchig.
Das Wasser hat die Kopfhörer und das Mikrofon in seiner Stoffhaube erreicht.
Die Stimmen aus Houston kommen nur noch in Fetzen.

Dazu kommt etwas, das sich nicht verschieben lässt.
Die ISS rast mit rund 28.000 Kilometern pro Stunde um die Erde.
Eine Runde dauert etwa 90 Minuten, und ein großer Teil davon liegt im Erdschatten.
Um 13:09 Uhr geht die Sonne unter.

[KAPITEL: Blindflug]

Im Erdschatten wird es draußen schlagartig dunkel.
Auf dem Rückweg dreht sich Parmitano in eine Lage, in der er kopfüber an der Station hängt.
Wenige Wochen später beschreibt er diesen Moment in seinem Blog bei der ESA.

„Als ich mich kopfüber drehe, passieren zwei Dinge.
Die Sonne geht unter, und meine Sicht, durch das Wasser schon eingeschränkt, verschwindet völlig.
Schlimmer noch: Das Wasser bedeckt meine Nase.“
Er schüttelt den Kopf, um es wegzubewegen.
Es wird nur schlimmer, schreibt er.

Die Augen sind nutzlos.
Die Ohren fast taub.
Der Funk ist kaum noch da.
Dann schreibt er:
„Inzwischen ist der obere Teil des Helms voller Wasser.
Ich kann nicht einmal sicher sein, dass ich beim nächsten Atemzug Luft in meine Lunge ziehe und nicht Flüssigkeit.“

[PAUSE 1.2s]

Wie findet ein Mann zurück, der nichts sieht und kaum noch etwas hört?
Parmitano geht seine Möglichkeiten durch.
Neben seinem linken Ohr sitzt ein Sicherheitsventil.
Würde er es öffnen, könnte er mit einem kontrollierten Druckverlust Wasser aus dem Anzug lassen.
Er hebt sich diese Idee für den allerletzten Moment auf.

Stattdessen hält er sich an das, was er fühlen kann.
Seine Sicherungsleine ist an der Schleuse Quest verankert, rund 26 Meter lang, und rollt sich von selbst auf.
Der leichte Zug der Leine zeigt ihm die Richtung.
Ein Faden durch die Dunkelheit, wie im Labyrinth.
Den Rest erledigen seine Hände.
Sie kennen die Haltegriffe aus den Stunden unter Wasser, in Köln und später in Houston.

Stück für Stück tastet er sich vorwärts.
Er erreicht die Luftschleuse Quest.
Er zieht sich hinein und wartet auf Chris Cassidy.
Er ist in der Schleuse, in Sicherheit, so scheint es.
[RẼ] Doch der Helm muss noch eine ganze Weile auf seinem Kopf bleiben.
Warum ist es in der Schleuse nicht vorbei?

[KAPITEL: Sechs Minuten]

Um 13:26 Uhr ist Cassidy da.
Er schließt die Außenluke und verriegelt sie.
In der Schleuse herrscht noch Vakuum.
Den Helm abnehmen kann man erst, wenn die Kammer wieder voller Luft ist.
Vorher wäre es kein Rettungsmanöver, sondern das Ende.

Um 13:29 Uhr beginnt der Druckausgleich.
Mit diesem Moment endet der Außenbordeinsatz offiziell, nach einer Stunde und 32 Minuten.
Es ist das normale Verfahren, nicht die Notfallvariante.
Am Boden weiß niemand genau, wie hoch das Wasser steht.
Der Sprechfunk zu Parmitano ist praktisch tot.

In der engen Kammer kann Parmitano weder sprechen noch hören.
Er bleibt ruhig.
Er atmet flach, durch den Mund.
Dann tut er das Einzige, was ihm bleibt: Er drückt den Handschuh von Chris Cassidy.
Es ist derselbe Mann, an dessen Seite er eine Woche zuvor zum ersten Mal ausgestiegen ist.
Wenn Cassidy fragt, hebt Parmitano den Daumen.

Cassidy schaut durch das Visier und meldet nach Houston:
„Er sieht elend aus, aber es geht ihm gut.“
Um 13:35 Uhr öffnet sich die innere Luke.
Pawel Winogradow, Fjodor Jurtschichin und Karen Nyberg ziehen ihm die Handschuhe aus und lösen den Helm.
Um 13:38 Uhr ist der Helm ab.
Eine Kugel aus Wasser schwebt heraus, und sie fangen sie mit Handtüchern ein.
Seit seinem ersten Funkspruch sind 57 Minuten vergangen.

Ein Astronaut, gerettet.
Ein Anzug mit einem seltsamen Defekt.
Es sieht aus wie ein unglücklicher Einzelfall.
Dann blättern die Ermittler eine Woche zurück.

[KAPITEL: Eine Woche vorher]

War das wirklich das erste Mal?
Die Antwort liegt sieben Tage zurück, beim 9. Juli.
Nach dem ersten Ausstieg, als die Schleuse wieder unter Druck steht, findet die Crew Wasser im Helm von Parmitano.
Einen halben bis einen ganzen Liter.
Seine Stoffhaube ist durchnässt.
Damals lautet die Erklärung: der Trinkbeutel.
Parmitano hatte sich in der Schleuse vorgebeugt, Kinn oder Oberkörper hätten auf das Beißventil gedrückt.
Ein banales Leck.

Erinnert ihr euch an seinen ersten Funkspruch?
„Ich glaube nicht, dass es aus dem Trinkbeutel kommt.“
Am 16. Juli hat er genau diese alte Erklärung im Kopf, deshalb saugt er den Beutel leer.
Und der leere Beutel zeigt: Die Erklärung vom 9. Juli war falsch.
Die Kommission nennt es eine Fehldiagnose.

Nach dem 9. Juli gibt es keine offizielle Untersuchung der Anomalie.
Niemand analysiert das Wasser.
Der Trinkbeutel wird ersetzt.
Und derselbe Anzug, Nummer 3011, geht sieben Tage später wieder nach draußen.

[PAUSE 1.2s]

Im Untersuchungsbericht steht später ein nüchterner Satz.
Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende von EVA-22 richtig untersucht worden wäre.
[RẼ] Die Warnung war also da.
Sie lag eine Woche lang in einem Anzug, der als repariert galt.
Was steckte wirklich in diesem Anzug?

[KAPITEL: Acht verstopfte Löcher]

Das verdächtige Bauteil geht zurück zur Erde, ins Labor.
Es sitzt im Rucksack des Anzugs und heißt Fan/Pump/Separator, kurz FPS.
Eine einzige Welle dreht sich darin rund 19.000 Mal pro Minute.

Sie bläst Atemluft durch den Anzug.
Sie pumpt das Kühlwasser.
Und sie dreht eine Trommel, die Feuchtigkeit aus der Atemluft schleudert.
Man kann sich diese Trommel wie eine Salatschleuder vorstellen.
Das Wasser wird nach außen gedrückt und läuft durch kleine Löcher zurück in den Wasserkreislauf.

Acht solcher Löcher hat die Trommel.
Jedes misst 0,7 Millimeter, so dünn wie die Mine eines Druckbleistifts.
Im Labor finden die Ingenieure alle acht vollständig verstopft, mit einer Mischung aus Siliziumdioxid und Silikaten.
Das Wasser findet keinen Weg mehr zurück.
Es läuft über, in den Luftstrom.
Und der Luftstrom bläst es durch einen Kanal hinter dem Nacken direkt in den Helm.
Genau dort hat Parmitano es zuerst gespürt: am Hinterkopf.

Bleibt die Frage, woher das Silikat kommt.
Die Spur führt zu einem Ionentauscher-Filter mit dem Kürzel ALCLR.
Er reinigt das Wasser, mit dem die Anzüge in der Schleuse versorgt werden.
Bei seiner Vorbereitung am Boden war etwas schiefgelaufen.
Silizium löste sich ins Wasser, wanderte in den Anzug und setzte sich in der Trommel ab.

[PAUSE 1.2s]

Der Fehler kam nicht aus dem All.
Er kam aus einem Filter, vorbereitet auf der Erde.
Und er hatte sich eine Woche vorher schon gemeldet.
Was hat die NASA daraus gemacht?
Und reicht das?

[KAPITEL: Ein Schnorchel im Helm]

Die NASA stuft den Vorfall als „High Visibility Close Call“ ein, als besonders ernsten Beinahe-Unfall.
Routinemäßige Außeneinsätze auf amerikanischer Seite werden gestoppt.
Die Untersuchung leitet Chris Hansen, der Chefingenieur des ISS-Programms.
Am 20. Dezember 2013 unterschreibt seine Kommission den Bericht.
Veröffentlicht wird er am 26. Februar 2014.
Er enthält 49 Empfehlungen, zur Technik, aber auch zur Sicherheitskultur.

Einer der Befunde trägt einen sperrigen Namen: Normalisierung von Abweichungen.
Gemeint ist ein Muster, das sich leise einschleicht.
Etwas weicht vom Normalen ab, und nichts Schlimmes passiert.
Beim nächsten Mal gilt die Abweichung schon als normal.
Wie eine Warnleuchte im Auto, die seit Wochen brennt, bis sie niemand mehr bemerkt.

Nach dem 9. Juli nahm das Team die einfachste Erklärung, ohne sie gegenzuprüfen.
Dabei hatte in der Geschichte dieser Anzüge noch nie ein Trinkbeutel am Ende eines Einsatzes fast einen Liter verloren.
[RẼ] Und auch am 16. Juli gab es ein frühes Zeichen.
Nach 38 Minuten meldete die Telemetrie: Kohlendioxid-Sensor defekt.
Der optische Sensor galt als empfindlich gegen Feuchtigkeit, also ging es weiter.
Im Nachhinein war es das erste Zeichen, dass schon flüssiges Wasser durch die Belüftung des Anzugs wanderte.

Der Begriff der Normalisierung tauchte schon in den Untersuchungen zu Challenger und Columbia auf.
Diesmal steht er in einem Bericht über einen Mann, der überlebt hat.
Und über eine Warnung, die zweimal da war.

Die sichtbarste Folge passt in jeden Helm.
Zwei neue Teile.
Ein saugfähiges Polster am Hinterkopf, das HAP, nimmt Wasser auf, bevor es nach vorn kriecht, wie ein Schwamm im Nacken.
Dazu kommt ein Schnorchel: ein kurzer Schlauch vom Oberkörper des Anzugs bis vor den Mund.
Läuft der Helm voll, kann der Astronaut darüber Luft aus dem Rumpf des Anzugs atmen.
Wie ein Schnorchel beim Tauchen, nur dass die Luft nicht von oben kommt, sondern aus dem eigenen Anzug.
Zur Routine gehört seitdem eine Kontrolle des Polsters.

Zum ersten Mal sind die beiden Teile im Dezember 2013 draußen.
Rick Mastracchio und Michael Hopkins müssen eine Pumpe im Ammoniak-Kühlsystem der Station reparieren.
Es ist eine Ausnahme vom Stopp, mit Polster und Schnorchel im Helm.

Am 7. Oktober 2014 steigt ein Mann aus Parmitanos Kölner Jahrgang aus.
Alexander Gerst, 38 Jahre alt, Mission Blue Dot.
Fünf Jahre zuvor haben die beiden in Köln gemeinsam angefangen.
Zusammen mit Reid Wiseman bleibt er sechs Stunden und 13 Minuten draußen.
Er ist der erste ESA-Astronaut außen an der Station seit dem 16. Juli 2013.
Sein Helm hat Polster und Schnorchel, und vor dem Ausstieg wird auf Feuchtigkeit am Nacken geprüft.
Beides ist die Antwort auf das, was seinem Jahrgangskollegen passiert ist.

[KAPITEL: Wieder Wasser]

[RẼ] Ganz verschwunden ist das Wasser damit nicht.
Am 15. Januar 2016 ist Tim Kopra von der NASA draußen, zusammen mit Tim Peake von der ESA.
In Kopras Helm bildet sich eine kalte Wasserblase, etwa acht Zentimeter groß.
Das Polster ist feucht.
Houston beendet den Einsatz nach vier Stunden und 43 Minuten.
Kopras Anzug trägt die Nummer 3011.
Es ist derselbe Anzug wie 2013, mit einem ausgetauschten FPS.

Am 23. März 2022 trifft es einen Deutschen.
Matthias Maurer, 52 Jahre alt, ESA-Mission Cosmic Kiss, steigt mit Raja Chari aus.
Nach sechs Stunden und 54 Minuten ist der Einsatz vorbei.
Am Ende liegt ein Wasserfilm auf etwa der Hälfte der Innenseite seines Visiers.
Das Polster ist nass.
Maurer kommt sicher zurück.
Doch die NASA stoppt Außenbordeinsätze mit ihren Anzügen für rund sieben Monate.
Erst im Oktober 2022 gibt sie die Einsätze wieder frei.

Diese Anzüge stammen im Kern aus der Zeit des Space Shuttle.
Ihre Konstruktion ist über 40 Jahre alt.
Reicht das, was 2013 dazukam?
Bei Maurer hat das Polster Wasser aufgesaugt, und trotzdem lag ein Film auf dem Visier.
Der Schnorchel hält kein Wasser auf.
Er verschafft Luft, wenn es kommt, und Zeit, um zurück zur Schleuse zu finden.

Auch die Kabel von jenem Julitag mussten warten.
Nauka, das russische Modul, für das Parmitano sie verlegen sollte, startete erst am 21. Juli 2021.
Acht Jahre nach dem Einsatz.

Und Luca Parmitano?
Im November 2013 landet er wieder auf der Erde.
Er hört nicht auf.
2019 fliegt er ein zweites Mal, Mission Beyond.
Er wird der erste italienische Kommandant der ISS, nach Frank De Winne und Alexander Gerst der dritte Europäer in dieser Rolle.
Sechs Jahre nach dem Wasser im Helm geht er wieder hinaus.
Viermal, um den Teilchendetektor AMS-02 zu reparieren.
An diesem Instrument waren auch die RWTH Aachen und das KIT in Karlsruhe beteiligt.

[PAUSE 1.2s]

Zurück in den Juli 2013.
Ein Mann hängt im Dunkeln an einer Leine, Wasser vor der Nase, und tastet sich Griff um Griff zur Schleuse.
Wenige Wochen später, noch an Bord der Station, schreibt er alles auf.
Sein Text endet so:
„Der Weltraum ist eine raue, unwirtliche Grenze, und wir sind Entdecker, keine Kolonisten.
Das Können unserer Ingenieure und die Technik um uns herum lassen die Dinge einfach erscheinen, obwohl sie es nicht sind.
Vielleicht vergessen wir das manchmal.
Besser, wir vergessen es nicht.“


## facts.md
# facts.md · E007 · Luca Parmitano, EVA-23 (16.07.2013)
Opus 5.5 High · phiên brief (bước 3b) · 2026-12-08. Lọc từ `raw.md` (hai lượt nghiên cứu gộp, đánh mã lại ở đây; mã F trong file này **không** trùng mã nguồn trong `footage.yaml`).

Quy ước:
- Mỗi dòng: mã · dữ kiện · nguồn (tên, năm/bản) · URL. Lời trích tiếng Anh giữ nguyên văn như raw.md ghi.
- **CHỜ KIỂM**: raw.md chỉ có ở một lượt, hai lượt mâu thuẫn, hoặc em bổ sung ngoài raw.md. Phiên này không mở được web (WebFetch bị chặn) nên chưa đối chiếu được. Kịch bản **không** dùng con số/nguyên văn đó tới khi người chạy máy xác nhận và gỡ cờ.
- **KHÔNG DÙNG**: raw.md suy diễn quá nguồn hoặc sai; ghi lại để không ai đưa vào.
- Nguồn gốc viết tắt:
  - **MIB 2014** = NASA, *International Space Station (ISS) EVA Suit Water Intrusion High Visibility Close Call – Mishap Investigation Report*, chủ tịch Chris Hansen, công bố 26.02.2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
  - **ICES 2015** = Steele, Metselaar et al., *Failure Analysis Results and Corrective Actions Implemented for the Extravehicular Mobility Unit 3011 Water in the Helmet Mishap*, ICES-2015 (NTRS 20150003027) · https://ntrs.nasa.gov/citations/20150003027
  - **Blog 2013** = Luca Parmitano, „EVA 23: exploring the frontier“, blog ESA, 20.08.2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
  - **NASA TV 2013** = NASA Television, „Space Station Spacewalk Ended Early for Malfunction“, 16.07.2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction (bản YouTube NASA: https://www.youtube.com/watch?v=QJfTjoR_22g)

## A. Nhân sự và sứ mệnh
- **F01** · Luca (Salvo) Parmitano sinh 27.09.1976 tại Paternò (Sicilia, Ý); phi công thử nghiệm Không quân Ý (thiếu tá năm 2013); được chọn làm phi hành gia ESA tháng 5/2009 (raw ghi 20.05.2009). **Ngày 16.07.2013 anh 36 tuổi.** Trích: *"Born in Paternò, Italy, on 27 September 1976... selected as an ESA astronaut in May 2009."* · ESA, hồ sơ phi hành gia · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Astronauts/Luca_Parmitano
- **F02** · Parmitano phóng lên ISS ngày 28.05.2013 (20:31 UTC) trên Sojus TMA-09M từ Baikonur, cùng chỉ huy Sojus Fjodor Jurtschichin (Roscosmos) và Karen Nyberg (NASA). Sứ mệnh dài ngày **Volare** (tiếng Ý: „bay“; theo thỏa thuận ASI–NASA), Expedition 36/37; hạ cánh 11.11.2013. Trích: *"Soyuz TMA-09M launched on 28 May 2013..."* · ESA, trang sứ mệnh Volare · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Volare
- **F03** · Tổ Expedition 36 trên ISS tháng 7/2013 gồm 6 người: chỉ huy Pawel Winogradow, Alexander Missurkin, Fjodor Jurtschichin (Roscosmos), Chris Cassidy, Karen Nyberg (NASA), Luca Parmitano (ESA). · NASA, Expedition 36 · https://www.nasa.gov/mission/expedition-36/
- **F04** · Bạn đi bộ ngoài trạm của Parmitano ở cả EVA-22 và EVA-23 là Christopher „Chris“ Cassidy (NASA), cựu Navy SEAL, từng bay STS-127 (2009) và đã có kinh nghiệm EVA. Cassidy là **EV1** (bộ đồ sọc đỏ), Parmitano là **EV2** (bộ đồ trắng không sọc). Trích: *"EV1 (Chris Cassidy) and EV2 (Luca Parmitano)..."* · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F05** · (bổ sung ngoài raw.md, để làm thẻ nhân vật; fact-check v1 xác minh ĐÚNG cả 6 người) · Ngày sinh và tuổi ngày 16.07.2013: Chris Cassidy 04.01.1970 → 43; Karen Nyberg 07.10.1969 → 43; Shane Kimbrough 04.06.1967 → 46; Fjodor Jurtschichin 03.01.1959 → 54; Pawel Winogradow 31.08.1953 → 59; Alexander Missurkin 23.09.1977 → 35. · Hồ sơ phi hành gia NASA / Roscosmos; URL tạm để đối chiếu: https://en.wikipedia.org/wiki/Christopher_Cassidy · https://en.wikipedia.org/wiki/Karen_Nyberg · https://en.wikipedia.org/wiki/Shane_Kimbrough · https://en.wikipedia.org/wiki/Fyodor_Yurchikhin · https://en.wikipedia.org/wiki/Pavel_Vinogradov · https://en.wikipedia.org/wiki/Aleksandr_Misurkin (nên thay bằng trang hồ sơ NASA/Roscosmos khi có dịp; số liệu đã đối chiếu, xem `qa/fact-check_v1.md`).
- **F06** · Tổ mặt đất ở Trung tâm điều khiển Houston (MCC-H) ngày 16.07.2013: giám đốc bay EVA chính David Korth, sĩ quan EVA chính Karina Eversley, CAPCOM là phi hành gia NASA Shane Kimbrough. Hỗ trợ trong trạm (IV): Karen Nyberg, cùng Fjodor Jurtschichin (lượt 1) hoặc Pawel Winogradow/Jurtschichin (lượt 2). **Người IV thứ hai CHỜ KIỂM**; kịch bản chỉ nêu Nyberg ở vai IV. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## B. Bộ đồ và thiết bị
- **F07** · Parmitano mặc cùng một bộ đồ ở EVA-22 và EVA-23: **Extravehicular Mobility Unit số 3011 (EMU 3011)**, có ba lô sinh tồn PLSS (*Portable Life Support System*), nhà sản xuất Hamilton Sundstrand / UTC Aerospace Systems. Trích tên bài: *"Extravehicular Mobility Unit 3011 Water in the Helmet Mishap"* · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F08** · Trong thân áo cứng (HUT) có túi nước uống dùng một lần **DIDB** (*Disposable In-suit Drink Bag*), dung tích danh định **32 ounce Mỹ ≈ 946 ml (~0,95 Liter)**. Trên đầu đội mũ vải liên lạc **CCA** (*Communications Carrier Assembly*, gọi là „Snoopy cap“) có tai nghe và micro. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F09** · **LCVG** (*Liquid Cooling and Ventilation Garment*): đồ lót làm mát có mạng ống nhựa nhỏ chạy nước sát da. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## C. EVA-22, ngày 09.07.2013: lời cảnh báo bị bỏ qua
- **F10** · 09.07.2013, Cassidy (EV1) và Parmitano (EV2, EMU 3011) làm **US EVA-22**, từ **12:02 UTC** tới **18:09 UTC**, dài **6 Stunden 7 Minuten** (6 giờ 07 phút). Parmitano trở thành **người Ý đầu tiên đi bộ ngoài không gian**. · ESA News 09.07.2013 · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Volare/First_spacewalk_for_Luca_Parmitano (raw lượt 1 ghi URL khác: …/Volare/Luca_completes_first_spacewalk; một trong hai sẽ chết, kiểm khi dùng)
- **F11** · Sau khi tăng áp chốt gió Quest cuối EVA-22, tổ thấy khoảng **0,5 bis 1 Liter** (500–1.000 ml) nước trong mũ của EV2, mũ vải CCA ướt sũng. Trích: *"Following EVA 22 repressurization, approximately 0.5 to 1.0 liter of water was found in EV2's helmet."* · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F12** · Nước ở EVA-22 lộ ra rõ **ở cuối chuyến / trong chốt gió và lúc tháo mũ**, không phải giữa chuyến. **KHÔNG DÙNG** dị bản „Parmitano thấy nước trong lúc đi bộ ở EVA-22 rồi phớt lờ“ (raw mục 5.3 ghi là cách kể sai của video phổ thông). · MIB 2014 (theo raw mục 5.3) · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F13** · **CHỜ KIỂM (chỉ lượt 2)** · Cuối EVA-22 telemetry của EMU 3011 cũng báo „CO2 Sensor Bad“. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F14** · Sự cố nước EVA-22 bị **chẩn đoán sai** (*misdiagnosed*): tổ và kỹ sư mặt đất cho rằng túi nước uống DIDB rò, vì Parmitano cúi người trong chốt gió, cằm hoặc thân tì vào van cắn. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F15** · Vì tin là túi nước rò, mặt đất **không mở điều tra bất thường chính thức**, không phân tích mẫu nước, chỉ thay túi DIDB mới và cho **cùng bộ EMU 3011** ra ngoài lần nữa **7 ngày sau**. Trích: *"The MIB determined this mishap could have been prevented if the water intrusion at the end of EVA 22 had been properly investigated."* · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## D. EVA-23, ngày 16.07.2013: dòng thời gian (UTC = GMT; PET = thời gian từ lúc bắt đầu EVA)
- **F16** · US EVA-23 dự kiến **6 giờ 15 phút** (báo chí làm tròn 6,5 giờ; kịch bản nói „gut sechs Stunden geplant“). Việc: đi cáp điện/dữ liệu dự phòng (MBSU) ở giàn Z1, kéo cáp Ethernet chuẩn bị cho mô-đun Nga MLM Nauka, việc chuẩn bị ở giàn. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F17** · **11:57 UTC** (06:57 CDT Houston), sớm 13 phút so với lịch, hai người chuyển bộ đồ sang pin trong: EVA-23 chính thức bắt đầu (**PET 00:00**). Hai người tách ra làm việc ở hai hướng. Trích: *"11:57:00 GMT: EVA 23 started (PET=0:00)."* · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F18** · Khoảng **38 phút** sau khi bắt đầu (~**12:35 UTC**) telemetry EMU 3011 báo **„CO2 Sensor Bad“**. Mặt đất ghi nhận, cho làm tiếp vì cảm biến CO2 quang học vốn nhạy ẩm và hộp lọc CO2 (Metox) vẫn chạy. Về sau được hiểu là dấu hiệu đầu tiên nước lỏng đã vào mạch thông gió. · MIB 2014; ICES 2015 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F19** · **12:41 UTC** (**PET 00:44**), Parmitano báo lần đầu: sau đầu có nhiều nước, anh không nghĩ là từ túi nước. Trích (bảng mốc MIB theo raw): *"12:41:00 GMT: EV2 reported, 'I feel a lot of water on the back of my head, but I don't think it is from my bag.'"* · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf. **Nguyên văn phụ đề O-Ton phải lấy từ băng NASA TV 2013**, không lấy dòng này nếu băng nói khác.
- **F20** · Khoảng **12:42–12:54 UTC** (PET 00:45–00:57): Cassidy tới nhìn qua kính mũ, thấy nước; Parmitano **hút cạn túi nước uống** để loại trừ giả thuyết túi rò; nước vẫn tiếp tục đến từ phía sau gáy. · MIB 2014; Blog 2013 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F21** · Nước có **vị khác nước uống** (raw lượt 2: Cassidy/Parmitano nói *"funny taste"*; nước uống phía Mỹ ISS khử trùng bằng i-ốt) và Parmitano thấy nước **lạnh** hơn: dấu hiệu nước đến từ hệ làm mát. Mô tả cụ thể „vị nhựa/hóa chất“ là diễn giải của raw: **KHÔNG DÙNG**; kịch bản chỉ nói „schmeckte anders / seltsam“ (vị lạ). · MIB 2014; NASA TV 2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction
- **F22** · **13:00 UTC** (PET 01:03) Parmitano hỏi có phải đồ lót làm mát LCVG rò không. Trích: *"13:00:00 GMT: EV2 questioned LCVG as a possible leak source."* **13:02 UTC** (PET 01:05) anh báo nước tiếp tục tăng ở sau đầu dù túi uống đã cạn. · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F23** · **13:05 UTC** (**PET 01:08**, 24 phút sau báo cáo đầu tiên) Houston (giám đốc bay David Korth, qua CAPCOM Shane Kimbrough) ra lệnh **„Terminate“** EVA, không phải **„Abort“**. Trích bảng mốc: *"13:05:00 GMT: Ground IV called to Terminate the EVA."* (MIB 2014). Lời CAPCOM Shane Kimbrough nghe từ băng NASA TV 2013 (F01 6:03-6:14, `oton.yaml` o06): *"EVA terminate for EV2. So Luca, we'll have you head back to the airlock. Chris, we'll get a plan for you to clean things up here and then join him here in a minute."* Bản raw lượt 1 (*"Chris, after discussion, we want to terminate the EVA…"*) **KHÔNG DÙNG**: không khớp băng. Phụ đề Đức lấy theo o06. · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction
- **F24** · Khác biệt thủ tục: **Abort** = bỏ việc, cả hai về chốt gió ngay; **Terminate** = kết thúc có trật tự, ở đây **Parmitano về chốt gió trước, Cassidy ở lại thu dọn ở Z1** rồi về sau, nên hai người tách nhau. · MIB 2014 (theo raw lượt 2, Operational Findings) · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf. **KHÔNG DÙNG** câu „MIB phê bình Houston vì chỉ gọi Terminate“ (raw mục 4.2): chưa có nguyên văn.
- **F25** · **13:06 UTC** (PET 01:09) Parmitano bắt đầu về chốt gió. **13:08 UTC** (PET 01:11) liên lạc với anh bắt đầu chập chờn (nước làm ướt tai nghe/micro trong mũ vải). Trích: *"13:06:00 GMT: EV2 headed towards the airlock. 13:08:00 GMT: Intermittent comm with EV2 began."* · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F26** · **13:09 UTC** (**PET 01:12**) ISS vào bóng Trái Đất (đêm quỹ đạo). Trích: *"13:09:00 GMT: Start of night-pass (sunset)."* ISS bay một vòng khoảng 90 phút, mỗi vòng có khoảng 35–45 phút đêm; vận tốc khoảng 28.000 km/h. · MIB 2014, bảng mốc; số quỹ đạo theo raw · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F27** · Trong vi trọng lực (Schwerelosigkeit), nước không rơi xuống mà nhờ sức căng bề mặt (Oberflächenspannung) bám thành màng quanh đầu, tràn từ gáy qua tai lên mắt, phủ mũi; mũ vải không giữ thêm được. · MIB 2014; Blog 2013 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F28** · Parmitano viết về lúc mặt trời lặn: *"As I turn 'upside-down', two things happen: the sun sets, and my ability to see – already compromised by the water – completely vanishes, making my eyes useless; and worse than that, the water covers my nose – a really awful sensation that I make worse by my vain attempts to move the water by shaking my head."* và *"By now, the upper part of the helmet is full of water and I can't even be sure that the next time I breathe I will fill my lungs with air and not liquid."* · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. Ghi chú: „upside-down“ là tư thế của anh trên đường về; **KHÔNG DÙNG** cách hiểu của raw (F22/F23 lượt 2, mục 4.4) rằng đó là „mẹo lộn ngược để tìm túi khí“: nguyên văn không nói vậy.
- **F29** · Parmitano nghĩ tới việc mở **van an toàn cạnh tai trái** để xả bớt nước bằng giảm áp có kiểm soát, coi là phương án cuối cùng. Trích (raw chỉ có đoạn đầu): *"The only idea I can think of is to open the safety valve by my left ear: if I create controlled depressurisation, I…"* — **phần sau CHỜ KIỂM** trên blog. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. **KHÔNG DÙNG** chi tiết raw tự thêm („có thể đóng băng van“, „0,3 atm / 4,3 psi“).
- **F30** · Không thấy, gần như không nghe, Parmitano lần về theo **lực kéo của dây an toàn tự cuộn** (*retractable safety tether*, neo ở chốt gió Quest) và trí nhớ vị trí tay vịn từ huấn luyện. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. Dây dài **85 feet ≈ 26 m** (fact-check v1 xác minh ĐÚNG, nguồn NASA). **KHÔNG DÙNG** chữ „SAFER“ cho sợi dây (raw lượt 2 nhầm: SAFER là ba lô phản lực cứu hộ, không phải dây).
- **F31** · Parmitano về chốt gió trước, vào khoang Crew Lock, chờ Cassidy. Raw lượt 2 ghi tới nơi khoảng 13:15–13:18 UTC: **CHỜ KIỂM**. **13:26 UTC** (PET 01:29) Cassidy vào, đóng và khóa cửa ngoài. Trích: *"13:26:00 GMT: Airlock hatch closed and locked."* · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F32** · **13:29 UTC** (**PET 01:32**) bắt đầu **tăng áp theo quy trình tiêu chuẩn** (*nominal repressurization*), không phải tăng áp khẩn; mốc này là **kết thúc chính thức của EVA-23: 1 Stunde 32 Minuten** (1 giờ 32 phút). Trích: *"13:29:00 GMT: EVA 23 ended (nominal repress started)."* Lý do theo raw: mặt đất không biết nước đã ngập tới đâu vì mất liên lạc thoại. · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf. Chi tiết từng bước bên trong quy trình tăng áp: **KHÔNG DÙNG** (chưa xác minh). „Tăng áp khẩn chỉ dưới 1 phút“ và „quạt bơm thêm nước suốt 6 phút“: **KHÔNG DÙNG** (raw không dẫn nguyên văn).
- **F33** · Trong chốt gió, Parmitano không nói và không nghe được (nước ngập tai, micro), giữ bình tĩnh, thở nông bằng miệng, **bóp găng tay Cassidy** và giơ ngón cái (thumbs-up) khi được hỏi. · Blog 2013; MIB 2014 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F34** · **13:35 UTC** (PET 01:38) cửa trong mở; Pawel Winogradow, Fjodor Jurtschichin, Karen Nyberg tháo găng, khóa cổ mũ. **13:38 UTC** mũ được tháo; khối nước tròn bay lơ lửng, được thu bằng khăn. Trích: *"13:35:00 GMT: Crew lock hatch opened. 13:38:00 GMT: Helmet removed."* Từ báo cáo đầu tiên (12:41) tới lúc tháo mũ (13:38) là **57 Minuten**; từ lệnh Terminate (13:05) là **33 Minuten**; từ mốc kết thúc EVA (13:29) là **9 Minuten** (tính từ bảng mốc). · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F35** · Trong chốt gió, **trước khi tháo mũ**, Cassidy nhìn qua kính mũ của Parmitano rồi báo về Houston: *"He looks miserable, but he's OK."* **Không** gán câu này vào lúc sau khi tháo mũ (13:38). Câu không có trên băng tóm tắt F01 (đã nghe), nên kịch bản đọc dịch bằng giọng Konrad, không làm O-Ton. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## E. Lượng nước, nguyên nhân, điều tra MIB
- **F36** · Tổng nước làm mát tràn vào mạch thông gió EMU 3011 ở EVA-23: **khoảng 1,5 Liter** theo MIB 2014 và ICES 2015 (raw). Ước tính ban đầu của NASA ngày 16–18.07.2013: *"1 to 1.5 liters"*; phần thấm trực tiếp từ mũ/mặt/Snoopy cap khoảng 1,0–1,4 lít (raw lượt 2). Kịch bản nói **„rund anderthalb Liter“** hoặc **„bis zu 1,5 Liter“**, không nói „genau“. · MIB 2014; ICES 2015 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf · https://ntrs.nasa.gov/citations/20150003027
- **F37** · NASA xếp sự cố là **„High Visibility Close Call“** (theo NPR 8621.1B), dừng các EVA thường kỳ phía Mỹ, lập **Mishap Investigation Board (MIB)** do kỹ sư trưởng chương trình ISS **Christopher P. „Chris“ Hansen** làm chủ tịch (Ủy ban Điều tra Tai nạn độc lập). Số thành viên: **KHÔNG DÙNG**. · MIB 2014; NASA thông cáo 26.02.2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F38** · Cụm hỏng trong PLSS: **Fan/Pump/Separator (FPS), Item 123, S/N 006**. Một trục động cơ quay khoảng **19.000 U/min** (vòng/phút; raw lượt 2: ~18.500–19.000) làm cùng lúc 3 việc: quạt khí thở, bơm nước làm mát, quay trống tách nước ly tâm (tách hơi ẩm ngưng tụ khỏi dòng khí). · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F39** · FPS S/N 006 được đưa về Trái Đất để mổ xẻ (raw lượt 1: trên Sojus tháng 11/2013; lượt 2: Sojus và Dragon: **CHỜ KIỂM**, kịch bản chỉ nói „zurück zur Erde“). Kết quả: **cả 8 lỗ trên trống tách nước bị bít** bởi hỗn hợp silica và silicat. Trích: *"All 8 water separator drum holes were found completely blocked by a mixture of silica and silicates."* Đường kính mỗi lỗ **0,7 mm (0,028 inch)** (fact-check v1 xác minh ĐÚNG trong NTRS 20150003027). · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F40** · Lỗ trống bị bít nên nước không về được mạch nước mà tràn sang mạch thông gió, bị luồng khí thổi qua ống dẫn sau gáy vào mũ. Trước khi gửi linh kiện về, tổ ISS đã chạy thử bộ đồ trên trạm và quay video nước ra từ ống thông gió. · MIB 2014; ICES 2015 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf. Tốc độ „25–30 ml mỗi phút“: **KHÔNG DÙNG** (raw không có nguồn trực tiếp).
- **F41** · Nguyên nhân gốc phần cứng: cặn silicat bắt nguồn từ **bộ lọc trao đổi ion ALCLR** (*Airlock Cooling Loop Recovery Ion Filter Bed*; raw nêu lô S/N 1003) do sai sót **quy trình xử lý dưới mặt đất**, khiến silic hòa tan vào nước cấp cho bộ đồ rồi kết tủa ở trống quay. Phỏng đoán ban đầu 2013 (vi khuẩn, chất chống mờ, sợi vải) bị loại. · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F42** · Báo cáo MIB **222 Seiten**, ký nội bộ **20.12.2013**, công bố **26. Februar 2014**, gồm **49 Empfehlungen** (khuyến nghị) về phần cứng và văn hóa an toàn. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F43** · Nguyên nhân tổ chức: MIB chỉ ra **„normalization of deviance“** (bình thường hóa sai lệch): sau EVA-22, nhóm chấp nhận lời giải thích dễ nhất (túi nước rò) mà không kiểm chứng phản biện, dù lịch sử EMU chưa từng có túi DIDB nào rò gần 1 lít khi kết thúc EVA. Lời Chris Hansen tại họp báo 26.02.2014: raw chỉ có **ý** „could have been prevented“, **không có nguyên văn câu nói của Hansen** → kịch bản dẫn câu của báo cáo (F15), không đặt lời vào miệng Hansen. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F44** · EVA-22 và EVA-23 cách nhau **7 ngày**; một việc của EVA-23 là đi cáp chờ mô-đun Nauka, mô-đun này mãi tới **21.07.2021** mới phóng. Raw (lượt 2) gán cho MIB nhận định nhóm „vội giữ lịch Nauka“: **CHỜ KIỂM**; kịch bản chỉ được nói sự thật hai mốc (cáp cho Nauka năm 2013, Nauka phóng 2021), không nói MIB quy lỗi cho lịch Nauka. · MIB 2014 (theo raw); NASA · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## F. Hệ quả
- **F45** · NASA thêm 2 thiết bị vào mũ EMU: **HAP** (*Helmet Absorption Pad*, đệm thấm sau gáy; dùng kiểm tra định kỳ „HAP check“) và **ống thở khẩn** (*Helmet Breathing Snorkel*, ống dẫn khí từ thân áo lên gần miệng để thở khí trong thân áo khi mũ ngập). Lắp trước **US EVA-24 và EVA-25 tháng 12/2013** (Rick Mastracchio, Michael Hopkins sửa bơm amoniac làm mát ngoài trạm), ngoại lệ trong thời gian dừng EVA. Sức thấm của HAP (raw: „vài trăm ml“ / „800–900 ml“, mâu thuẫn): **KHÔNG DÙNG số**. · MIB 2014; ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F46** · (fact-check v1 xác minh ĐÚNG cả dòng) · 15.01.2016, **US EVA-35**: Tim Kopra (NASA, đi cùng Tim Peake của ESA) thấy bong bóng nước lạnh trong mũ (khoảng 3 inch ≈ 8 cm), HAP ẩm; Houston cho kết thúc sớm ở **4 Stunden 43 Minuten**. Bộ đồ của Kopra là **EMU 3011** (cùng bộ đồ của Parmitano năm 2013, sau khi thay FPS). Con số „~15 ml“: **KHÔNG DÙNG** (chưa rõ nguồn). · NASA Space Station Blog 15.01.2016 · https://www.nasa.gov/blogs/spacestation/2016/01/15/spacewalk-ends-early-after-water-bubble-forms-in-helmet/ (lượt 2 ghi URL khác: https://www.nasa.gov/missions/station/spacewalk-ends-early-after-water-bubble-forms-in-helmet/)
- **F47** · Parmitano không bỏ EVA: sứ mệnh thứ hai **Beyond** (Expedition 60/61, 2019–2020), **người Ý đầu tiên làm chỉ huy ISS** (người châu Âu thứ ba sau Frank De Winne và Alexander Gerst), thực hiện **4 Außenbordeinsätze** (4 lần đi bộ ngoài trạm) cuối 2019–đầu 2020 để sửa máy dò **AMS-02**. Số hiệu EVA (59, 60, 61, 64) không dùng. · ESA, trang sứ mệnh Beyond · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Beyond
- **F48** · Câu kết blog, nguyên văn (fact-check v1 xác minh ĐÚNG): *"Space is a harsh, inhospitable frontier and we are explorers, not colonisers. The skills of our engineers and the technology surrounding us make things appear simple when they are not, and perhaps we forget this sometimes. Better not to forget."* (có chữ „to“; không viết „Better not forget“). Kịch bản đọc dịch bằng giọng Konrad, ghi „schrieb er“. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F49** · Bài blog „EVA 23: exploring the frontier“ đăng ngày **20.08.2013**, Parmitano viết khi còn ở trên ISS. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/

## G. Góc DACH
- **F50** · **EAC (Europäisches Astronautenzentrum)** ở Köln-Porz, trong khuôn viên **DLR**, là cơ sở huấn luyện của Parmitano (raw lượt 2: từ 09/2009). Bể **NBF** (*Neutral Buoyancy Facility*) ở Köln; huấn luyện EVA nền tảng dưới trưởng huấn luyện EVA của ESA **Hervé Stevenin**, trước khi sang bể NBL ở Houston. Bể NBF sâu **10 m**, chứa **3,7 triệu lít** nước (fact-check v1 xác minh ĐÚNG). · ESA, trang EAC · https://www.esa.int/About_Us/EAC
- **F51** · Lớp phi hành gia ESA 2009 (6 người, tự gọi „The Shenanigans“) huấn luyện cơ bản tại EAC Köln, gồm Luca Parmitano và phi hành gia Đức **Alexander Gerst**. · ESA, trang EAC · https://www.esa.int/About_Us/EAC
- **F52** · **Columbus-Kontrollzentrum (Col-CC)** của DLR ở **Oberpfaffenhofen** gần München (Bayern) điều khiển mô-đun châu Âu **Columbus** trên ISS, trực trong suốt sứ mệnh Volare. · DLR · https://www.dlr.de/de/rb/standorte-und-einrichtungen/columbus-kontrollzentrum. **KHÔNG DÙNG** „EUROCOM/Col-CC/đội y sinh Köln theo dõi sinh hiệu Parmitano ngày 16.07“: hai lượt raw ghi khác nhau về chỗ đặt EUROCOM, không có nguồn trực tiếp.
- **F53** · **07.10.2014**, Alexander Gerst đi bộ ngoài trạm lần đầu (**US EVA-27**, **6 Stunden 13 Minuten**, cùng Reid Wiseman, sứ mệnh Blue Dot): phi hành gia ESA đầu tiên ra ngoài ISS sau EVA-23, bộ đồ đã có HAP, ống thở và kiểm tra ẩm sau gáy. Gerst sinh 03.05.1976 → 38 tuổi ngày đó (ngoài raw; fact-check v1 xác minh ĐÚNG). · ESA Blue Dot · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Blue_dot/First_spacewalk_for_Alexander_Gerst (lượt 1: …/Blue_dot/Alexander_Gerst_completes_first_spacewalk)
- **F54** · **23.03.2022**, Matthias Maurer (ESA, Đức, sứ mệnh Cosmic Kiss) làm **US EVA-80** (**6 Stunden 54 Minuten**, cùng Raja Chari). Cuối chuyến, màng nước phủ khoảng **50 Prozent** mặt trong kính mũ, HAP ướt; Maurer về an toàn. NASA dừng EVA bằng bộ đồ Mỹ khoảng **7 Monate** để rà soát (NASA thông báo nối lại 18.10.2022; raw lượt 1: chuyến EVA tiếp theo tháng 11/2022). Bộ EMU thiết kế từ thời tàu con thoi, hơn 40 năm. Số bộ đồ của Maurer (3015 hay 3026): mâu thuẫn, **KHÔNG DÙNG**. Maurer sinh 18.03.1970 → 52 tuổi (ngoài raw; fact-check v1 xác minh ĐÚNG). · NASA Space Station Blog 18.10.2022 · https://blogs.nasa.gov/spacestation/2022/10/18/nasa-resumes-spacewalks-following-spacesuit-review/ · ESA Cosmic Kiss · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Cosmic_Kiss
- **F55** · **AMS-02** (Alpha Magnetic Spectrometer) tích hợp tại CERN (Genève), có đóng góp của RWTH Aachen, KIT Karlsruhe và Đại học Genève (raw). Tùy chọn, một câu. · CERN · https://home.cern/science/experiments/ams

## H. Tư liệu hình (ràng buộc đúng sự kiện)
- **F56** · Ảnh NASA **ISS036-E-016552** (kính mũ Parmitano phản chiếu Cassidy và tấm pin) chụp ở **EVA-22, 09.07.2013**, không phải EVA-23 (raw mục 5.6; mã ảnh fact-check v1 xác minh ĐÚNG). Chỉ đặt ở đoạn kể EVA-22 hoặc lời không khẳng định là 16.07. · NASA, chuỗi ảnh ISS036-E · https://images.nasa.gov/
- **F57** · Băng NASA TV 2013 (archive.org, Public Domain NASA) có bình luận viên NASA TV Rob Navias xen sóng không-đất (Kimbrough, Cassidy, Parmitano), camera mũ và camera ngoài trạm. Mốc raw cũ (~00:35–01:45 …) **KHÔNG DÙNG**. 6 đoạn tiếng gốc đã nghe và kiểm người nói trên băng F01, khai ở `oton.yaml`:
  - **o01** 3:12–3:20 · Parmitano báo nước sau đầu, không nghĩ là từ túi nước (ứng mốc 12:41 UTC, F19)
  - **o02** 4:31–4:41 · Parmitano: không còn chỗ nào nước có thể tới, trừ mồ hôi; „How much can I sweat, though?“
  - **o03** 2:15–2:26 · Parmitano nói với Cassidy: lượng nước khoảng như lần trước lúc tháo mũ (EVA-22), cảm thấy ở sau đầu
  - **o04** 4:53–5:03 · Parmitano trả lời Houston: vẫn nghe rõ, nhưng đầu rất ướt và cảm giác nước đang tăng
  - **o05** 5:24–5:30 · Parmitano: „But where is it coming from then? It's too much.“, nước đã vào mắt
  - **o06** 6:03–6:14 · CAPCOM Shane Kimbrough ra lệnh terminate cho EV2 (ứng mốc 13:05 UTC, F23)
  - Băng là bản tóm tắt đã biên tập: thứ tự mốc trong băng không trùng thứ tự thời gian thực (o03 đứng trước o01). Câu Cassidy „He looks miserable…“ (F35) **không có** trên băng này. · NASA TV 2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction

## Chuỗi cho thẻ và chữ trên hình (dạng Đức; mỗi chuỗi dựa trên dòng F ghi kèm)
- „Luca Parmitano · ESA · 36 Jahre“ (F01) · „Chris Cassidy · NASA · 43 Jahre“ (F05) · „Shane Kimbrough · CAPCOM, Houston“ (F06) · „Chris Hansen · Leiter der Untersuchung“ (F37) · „Alexander Gerst · ESA“ (F51) · „Matthias Maurer · ESA“ (F54)
- „9. Juli 2013 · EVA-22“ (F10) · „16. Juli 2013 · ISS“ (F17) · „11:57 UTC“ (F17) · „12:35 UTC“ (F18) · „12:41 UTC“ (F19) · „13:05 UTC“ (F23) · „13:08 UTC“ (F25) · „13:09 UTC“ (F26) · „13:26 UTC“ (F31) · „13:29 UTC“ (F32) · „13:35 UTC“ (F34) · „13:38 UTC“ (F34) · „26. Februar 2014“ (F42) · „7. Oktober 2014 · EVA-27“ (F53) · „23. März 2022 · EVA-80“ (F54)
- „EMU 3011“ (F07) · „Trinkbeutel · 0,95 Liter“ (F08) · „Fan/Pump/Separator · 19.000 U/min“ (F38) · „8 Löcher“ (F39) · „rund 1,5 Liter“ (F36) · „0,5 bis 1 Liter“ (F11) · „1 Stunde 32 Minuten“ (F32) · „57 Minuten“ (F34) · „49 Empfehlungen“ (F42) · „7 Tage“ (F15) · „6 Stunden 7 Minuten“ (F10)

## Danh sách CHỜ KIỂM (người chạy máy đối chiếu nguồn, gỡ cờ rồi mới cho kịch bản dùng)
F06 (người IV thứ hai) · F10/F53 (URL thay thế) · F13 · F29 (phần sau câu van an toàn) · F31 (giờ tới chốt gió) · F39 (tàu đưa FPS về Trái Đất) · F44 (MIB và lịch Nauka)

Đã gỡ cờ ở lượt sửa 2 (fact-check v1 xác minh ĐÚNG): F05, F30, F39 (0,7 mm), F46, F48, F50, F53, F54, F56. Đã chốt theo băng F01: F23, F57. Đã sửa cho khớp: F17 (06:57 CDT), F32 (bỏ bước dừng kiểm rò), F35 (thời điểm câu Cassidy), F37 (bỏ số thành viên).

## Thực thể
Tên đúng như sẽ viết trong kịch bản Đức. Bảng cho người đọc; danh sách gạch đầu dòng bên dưới là bản máy đọc (`coverage.py`, `names.py` chỉ đọc dạng `- Tên | loại`).

| Tên trong kịch bản Đức | Loại |
|---|---|
| Luca Parmitano | người |
| Chris Cassidy | người |
| Karen Nyberg | người |
| Fjodor Jurtschichin | người |
| Pawel Winogradow | người |
| Alexander Missurkin | người |
| Shane Kimbrough | người |
| David Korth | người |
| Karina Eversley | người |
| Chris Hansen | người |
| Hervé Stevenin | người |
| Alexander Gerst | người |
| Matthias Maurer | người |
| Reid Wiseman | người |
| Raja Chari | người |
| Tim Kopra | người |
| Tim Peake | người |
| Rick Mastracchio | người |
| Michael Hopkins | người |
| Frank De Winne | người |
| Paternò | nơi |
| Sizilien | nơi |
| Baikonur | nơi |
| Houston | nơi |
| Köln | nơi |
| Köln-Porz | nơi |
| Oberpfaffenhofen | nơi |
| München | nơi |
| Genf | nơi |
| ISS | tàu |
| Quest | tàu |
| Columbus | tàu |
| Nauka | tàu |
| Z1 | tàu |
| Sojus TMA-09M | tàu |
| EMU 3011 | tàu |
| PLSS | tàu |
| Fan/Pump/Separator | tàu |
| Trinkbeutel | tàu |
| Snoopy Cap | tàu |
| LCVG | tàu |
| ALCLR | tàu |
| HAP | tàu |
| Schnorchel | tàu |
| AMS-02 | tàu |
| NBF | tàu |
| NASA | tổ-chức |
| ESA | tổ-chức |
| DLR | tổ-chức |
| EAC | tổ-chức |
| Roscosmos | tổ-chức |
| Col-CC | tổ-chức |
| MIB | tổ-chức |
| CERN | tổ-chức |
| RWTH Aachen | tổ-chức |
| KIT | tổ-chức |
| Volare | sứ-mệnh |
| Beyond | sứ-mệnh |
| Blue Dot | sứ-mệnh |
| Cosmic Kiss | sứ-mệnh |
| Expedition 36 | sứ-mệnh |
| EVA-22 | sứ-mệnh |
| EVA-23 | sứ-mệnh |
| EVA-27 | sứ-mệnh |
| EVA-35 | sứ-mệnh |
| EVA-80 | sứ-mệnh |

- Luca Parmitano | người
- Chris Cassidy | người
- Karen Nyberg | người
- Fjodor Jurtschichin | người
- Pawel Winogradow | người
- Alexander Missurkin | người
- Shane Kimbrough | người
- David Korth | người
- Karina Eversley | người
- Chris Hansen | người
- Hervé Stevenin | người
- Alexander Gerst | người
- Matthias Maurer | người
- Reid Wiseman | người
- Raja Chari | người
- Tim Kopra | người
- Tim Peake | người
- Rick Mastracchio | người
- Michael Hopkins | người
- Frank De Winne | người
- Paternò | nơi
- Sizilien | nơi
- Baikonur | nơi
- Houston | nơi
- Köln | nơi
- Köln-Porz | nơi
- Oberpfaffenhofen | nơi
- München | nơi
- Genf | nơi
- ISS | tàu
- Quest | tàu
- Columbus | tàu
- Nauka | tàu
- Z1 | tàu
- Sojus TMA-09M | tàu
- EMU 3011 | tàu
- PLSS | tàu
- Fan/Pump/Separator | tàu
- Trinkbeutel | tàu
- Snoopy Cap | tàu
- LCVG | tàu
- ALCLR | tàu
- HAP | tàu
- Schnorchel | tàu
- AMS-02 | tàu
- NBF | tàu
- NASA | tổ-chức
- ESA | tổ-chức
- DLR | tổ-chức
- EAC | tổ-chức
- Roscosmos | tổ-chức
- Col-CC | tổ-chức
- MIB | tổ-chức
- CERN | tổ-chức
- RWTH Aachen | tổ-chức
- KIT | tổ-chức
- Volare | sứ-mệnh
- Beyond | sứ-mệnh
- Blue Dot | sứ-mệnh
- Cosmic Kiss | sứ-mệnh
- Expedition 36 | sứ-mệnh
- EVA-22 | sứ-mệnh
- EVA-23 | sứ-mệnh
- EVA-27 | sứ-mệnh
- EVA-35 | sứ-mệnh
- EVA-80 | sứ-mệnh

