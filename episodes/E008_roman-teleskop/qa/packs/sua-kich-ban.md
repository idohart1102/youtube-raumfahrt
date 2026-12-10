# Gói phiên Opus: sua-kich-ban · E008
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **19,969 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Máy A.9 | 363 |  |
| Phiếu Neon High (dòng lỗi) | 2,318 |  |
| Kịch bản | 7,721 |  |
| facts.md | 9,567 |  |

## Máy A.9
# Kiểm kịch bản bằng máy (A.9)

Kết luận: **ĐẠT** (0 lỗi chặn, 0 cảnh báo)

## Lỗi chặn

## Cảnh báo

## Số đo (để soát)
| Mục | Giá trị |
|---|---|
| Giống tập khác (5 chữ) | E003 0.1%, E001 0.0%, E002 0.0%, E004 0.0% |
| Tiếng gốc trong 6 phút đầu | 2 (mốc ước: 1.0, 3.5, 7.9, 12.1 phút) |
| Độ dài ước | 23.3 phút (2799 chữ, 130 chữ/phút) |
| Số câu | 346; trung bình 8.1 chữ; ≤5 chữ 26%; ≥20 chữ 4 |
| Câu hỏi | 11 (0.5/phút) |
| Từ rẽ + [RẼ] | 23 (1.0/phút) |
| Gọi ihr/euch | 5 |
| Chương | ch00 (mở đầu): 165 chữ, ch01 Zwei Spiegel im Reinraum: 330 chữ, ch02 Die Bedingung: 371 chữ, ch03 Hubbles Zwilling?: 284 chữ, ch04 Die Mutter von Hubble: 249 chữ, ch05 Auf der Streichliste: 308 chữ, ch06 7:26 Uhr, Startrampe 39A: 260 chữ, ch07 Ein Loch ins Sternenlicht: 324 chữ, ch08 Sieben Bilder: 252 chữ, ch09 Der zweite Spiegel: 256 chữ |

Máy không kiểm: lặp chương, lời hứa trả trước 75%, tôn trọng người chết, phê phán khi dính Quốc xã, điều mới so với video cùng đề. Neon High chấm các mục này ở cổng kịch bản.


## Phiếu Neon High (dòng lỗi)
(trích 28 dòng từ qc-script_v1.md)
- **Điểm cần chỉnh (đều mức Nhẹ)**:
- Lưu ý nhẹ: câu hỏi tường minh `Doch warum verschenkt ein Geheimdienst so etwas überhaupt?` đặt sau `[O-TON o01]` nên rơi vào khoảng giây 77 (hơi quá mốc 60 giây).
- **Hai điểm trùng/lỏng cấu trúc (Nhẹ)**:
- **Chấm 6 tiêu chí kênh mẫu** (dưới 6 = nhẹ, dưới 5 = nặng):
5. *Chạm khán giả Đức/Áo/Thụy Sĩ trong 3 phút đầu khi đề có chất liệu thật*: **5/10 (Lỗi nhẹ)** — tập có chất liệu DACH rất chắc (MPIA Heidelberg, Schwetzingen, Krause, ESA ở ch07 + giờ Đức ở ch06), nhưng **3 phút đầu (ch00–ch01) chưa nhá một câu nào về sự tham gia của Đức/Heidelberg**.
- Vài chỗ gượng nhỏ khi đọc to đã liệt kê ở bảng lỗi bên dưới.
- **Đề xuất kiểm tra / bổ sung vào `core/lexicon.yaml`** (tránh Konrad TTS Đức hóa hoặc đọc sai):
| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
| ch00: `Alles unbenutzt, gelagert in einem Reinraum.` | Nhẹ | **Mã F08**: `facts.md` F08 ghi không có nguồn khẳng định "chưa dùng/chưa bay", chỉ nên nói nằm trong kho, chưa có nhiệm vụ. | `Eingelagert in einem Reinraum, ohne Aufgabe.` |
| ch00 (vị trí câu hỏi lớn + thiếu móc DACH 3 phút đầu) | Nhẹ | Câu hỏi lớn `Doch warum verschenkt...` rơi vào ~77 s (sau `o01`, quá mốc 60 s); 3 phút đầu chưa chạm khán giả DACH dù có phần cứng Heidelberg/Schwetzingen thật (tiêu chí kênh mẫu #5 = 5/10). | Đưa câu hỏi lớn lên trước `o01` hoặc chèn 1 câu móc ngắn trong ch00/ch01: `Bis heute steckt darin sogar Technik aus Heidelberg. Doch warum verschenkt ein Geheimdienst so etwas überhaupt?` |
| ch01: `Und es ist nicht ein Teleskop. Es sind zwei. [PAUSE 1.0s] Dazu kommen ein dritter Hauptspiegel...` | Nhẹ | Lặp lại thông tin đã nói đủ ở ch00 nhưng dựng như cú hé lộ bất ngờ, làm hụt nhịp. (Nếu muốn giữ cú hé lộ ở ch01 thì bỏ chi tiết "zwei + drittes Gerät" ở ch00 và chỉ nói "Spiegel-Hardware", hoặc chỉnh ch01 thành câu nối tiếp). | `In diesem Reinraum stehen gleich zwei komplette Optiken — plus ein dritter Hauptspiegel und Teile für ein drittes Gerät.` |
| ch01: `Eine Sprecherin der NRO verrät immerhin das Alter.` | Nhẹ | Động từ `verrät` mang hơi hướng giật tít (cùng gốc từ kênh tránh ở tiêu đề). | `Eine Sprecherin der NRO nennt immerhin das Alter.` |
| ch01: `Jackie Townsend leitet zuletzt das Roman-Projekt.` | Nhẹ | `leitet zuletzt` (thì hiện tại đi với `zuletzt`) nghe sượng trong tiếng Đức. | `Jackie Townsend leitet das Roman-Projekt bis zum Start.` |
| ch02: `Die erste: eine spätere Generation der KH-11-Satelliten, genannt Block III.` | Nhẹ | **Mã F15** + **TTS**: F15 chỉ ghi dòng `KH-11 Block III`, không nói "spätere Generation"; số La Mã `III` dễ khiến TTS đọc sai. | `Die erste: die Baureihe KH-11 Block drei.` |
| ch02: `Laut der Planetary Society zahlt nach der Übergabe die NASA für diese Lagerung, rund 100.000 Dollar im Jahr.` | Nhẹ | Trật tự vế câu hơi gãy khi đọc thành tiếng. | `Laut der Planetary Society zahlt die NASA nach der Übergabe rund 100.000 Dollar im Jahr allein für diese Lagerung.` |
| ch04: `Noch 2017, mit über 90 Jahren, gibt sie der NASA in Goddard ein langes Interview.` | Nhẹ | **Mã F39**: nguồn chỉ ghi có video phỏng vấn năm 2017, không nêu "dài" (`langes`). | `Noch 2017, mit über 90 Jahren, gibt sie der NASA in Goddard ein Interview.` |
| ch05: `Bei Roman fehlt das Teleskop im Vorschlag für 2021.` | Nhẹ | Lặp chủ thể ("Ở Roman thì chiếc kính vắng mặt"). | `Im Haushaltsvorschlag für 2021 fehlt Roman komplett.` |
| ch05: `Die Zeitschrift nennt Roman ein sehnlich erwartetes Observatorium.` | Nhẹ | `sehnlich erwartet` hơi cứng kiểu dịch sát `eagerly awaited` (tiếng Đức tự nhiên hơn là `sehnlichst erwartet` hoặc `mit Spannung erwartet`). | `Die Zeitschrift nennt Roman ein mit Spannung erwartetes Observatorium.` |
| ch06: `Drei Raketenstufen nebeneinander, zusammen 27 Triebwerke.` và `Die seitlichen Booster trennen sich. Dann arbeitet die Oberstufe allein weiter.` | Nhẹ | **Mã F52/F72**: thiếu chuẩn kỹ thuật (`Erststufen` mới là tầng một đặt cạnh nhau; đoạn sau nhảy cóc qua tầng giữa `Mittelstufe`). | `Drei Erststufen nebeneinander, zusammen 27 Triebwerke.` / `Die seitlichen Booster trennen sich, später folgt die Mittelstufe, bis die Oberstufe allein weiterarbeitet.` |
| ch07: `Unterstützt wird der Bau von der Firma von Hoerner & Sulger aus Schwetzingen.` | Nhẹ | **TTS**: ký tự `&` có thể làm giọng đọc khựng hoặc đọc sai. | `Unterstützt wird der Bau von der Firma von Hoerner und Sulger aus Schwetzingen.` |
| ch07: `Das ist ungefähr so, als würde man einen Zentimeter aus rund 50 Kilometern Entfernung sehen.` | Nhẹ | Ví von góc nghiêng (`kippen`) bằng `sehen` chưa thật sát hình ảnh vật lý; nói thành độ lệch/bề rộng sẽ dễ hình dung hơn. | `Das entspricht etwa der Breite eines Zentimeters aus rund 50 Kilometern Entfernung.` |
| ch08: 4 đoạn liên tiếp `Es gibt den Orionnebel... Es gibt den Galaxienhaufen... Es gibt Fornax A... Und es gibt das Bild von Beta Carinae...` và `hat ein Ergebnis.` | Nhẹ | Liệt kê đủ cả 7 ảnh bằng cấu trúc `Es gibt...` lặp lại (trái `brief.md` "chọn 3-4 ảnh"), làm phẳng nhịp cuối tập; `hat ein Ergebnis` hơi nhạt. | Gộp gọn 3 ảnh phụ (Orion, Abell 3128, Fornax A) thành 1–2 câu chuyển, giữ tiêu điểm ở Carina, Große Magellansche Wolke, Beta Carinae (`Der erste Test des Koronagraphen zeigt Wirkung.`) và tâm Ngân Hà. |
| ch09: `Laut Scientific American hat die NASA die übrigen Teleskope später nicht übernommen.` | Nhẹ | **Mã F17c**: dùng số nhiều `die übrigen Teleskope` ngay sau mạch kể "der zweite Spiegel" (số ít) và ch02 "NASA đã nhận quà" dễ gây rối nếu không làm rõ ý. | `Laut Scientific American hat die NASA später auf die übrige Hardware verzichtet — also auf das zweite Teleskop und die Teile für das dritte.` |
| ch09: `Dass auch ein Spiegel von 2,4 Metern scheitern kann, zeigt Hubble.` | Nhẹ | `scheitern kann` hơi mạnh vì Hubble không thất bại hẳn mà suýt hỏng rồi được sửa; ghép với câu sau (`Wie knapp das war`) thì `beinahe scheitern` chuẩn nghĩa hơn. | `Dass auch ein Spiegel von 2,4 Metern beinahe scheitern kann, zeigt Hubble.` |
*(Ghi chú bổ sung cho `facts.md`: thêm link nguồn NASA cho F72 về điểm L2 và Webb ở bước sửa nhanh nếu cần.)*
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 18 | Rất sạch, không sai sự thật; trừ 2 điểm cho các chi tiết hơi vượt/thiếu chính xác nhẹ (F08, F15, F39, F52/F72). |
| **Tổng** | **100** | **89** | **0 lỗi nặng** (khuyến nghị gọt nhanh các lỗi nhẹ ở bảng trên trước khi tạo giọng, đặc biệt `Block drei`, `&` và bổ sung `lexicon.yaml`). |
KẾT LUẬN: ĐẠT; ĐIỂM: 89; LỖI NẶNG: 0

## Kịch bản
# E008 Skript (Deutsch)
<!-- Phần trên dòng --- là ghi chú cho người làm (sổ tay A.11), máy không đọc. -->
- Kiểu cấu trúc (A.6): K3 Câu hỏi lớn (E006, E007 là chuyện suýt hỏng, gần K2). Mở ở hiện tại (AGU San Francisco 07/12/2026), quay về 01/2011, đi xuôi tới 2026, khép ở bộ ảnh đầu và chiếc gương thứ hai.
- Thang câu hỏi (7 bậc):
  1. Bức ảnh 300 triệu sao được chụp bằng gương của ai? (hook: NRO; thứ được tặng là hai thân kính gương 2,4 m, không máy dò, không điện tử, cộng gương và linh kiện cho chiếc thứ ba; F01, F03, F04)
  2. Thứ nằm trong phòng sạch ở Rochester thật ra là gì? (ch01, F04-F07, F16)
  3. Vì sao một cơ quan tình báo đem cho, và đòi gì? (ch02: "không còn cần", giới phân tích đoán, tiền cất giữ, điều kiện không nhìn xuống Trái Đất; F09-F12, F15)
  4. Gương do thám làm được gì mà Hubble không làm? (ch03: trường nhìn 100 lần, không nét hơn; F18-F23)
  5. Vì sao mang tên Nancy Grace Roman, và vì sao suýt không bay? (ch04-ch05; F35-F38, F40-F43, F46)
  6. Lên tới nơi rồi, có làm được việc khó nhất là che ánh sao không? (ch06-ch07; F25-F33, F48-F50, F63)
  7. Chiếc thứ hai đâu? (ch09; F14, F17c, o04)
- Cài trước → trả sau:
  - #1 "Es sind zwei." (ch01, F03) → ch09: nơi của chiếc thứ hai không được công bố (F17, câu an toàn), không nói NRO đã lấy lại, không nói NASA còn giữ.
  - #2 "Nur eines ist ausgeschlossen: der direkte Blick zurück auf die Erde." (ch02, F09) → kết ch09: gương nhìn mọi hướng, trừ quê nhà.
- Điều mới của tập: chưa có video tiếng Đức nào ghép chuyện NRO với bộ ảnh đầu 07/12/2026; gỡ huyền thoại "mạnh gấp 100 lần Hubble" (chỉ là diện tích bầu trời mỗi lần chụp); góc DACH: PAM của MPIA Heidelberg và von Hoerner & Sulger (Schwetzingen) trong coronagraph; câu hỏi chiếc gương thứ hai kể trung thực (o04, SciAm).
- Lời hứa của tiêu đề (promise.md) được trả ở: 60 giây đầu (NRO là ai; thứ được tặng không phải kính hoàn chỉnh mà hai thân kính 2,4 m chưa dùng, không máy dò/điện tử, cộng phần cho chiếc thứ ba); "warum" ở ch02 (khoảng 15-25%), nhắc lại ở ch05 trước 75%; kết phóng 30/08/2026 (ch06) và 7 ảnh 07/12/2026 (ch08).
- Tiếng gốc: 8 đoạn (o01 hook ~1:00, o03 ch01 ~3:30, o05 ch03, o02 ch05, o08 ch06, o06 ch07, o07 ch08 lúc ảnh tâm Ngân Hà, o04 ch09); trong 6 phút đầu: o01, o03. Người nói ghi ở facts F70.
- Câu không số, dựa tên tư liệu / kiến thức chung (chuẩn bị phóng, Falcon Heavy 3 thân, L2 và Webb): facts F72; người chấm hỏi thì thêm link.
- Mời đăng ký: 1 câu ở ch06 ngay sau khi tàu tách khỏi tên lửa (điểm giải tỏa sau ch05). Câu hỏi tranh luận: ch09. Câu cuối: cầu nối sang E003 (gương Hubble), không lời chào.
- "Chưa từng bay": F08 chưa có nguồn đúng chữ → lời đọc nói "unbenutzt, gelagert in einem Reinraum" thay cho "nie geflogen".
- Không đếm lần suýt hủy tự đặt: chỉ "zum vierten Mal" quy cho Scientific American 2025 (F41). Không khẳng định KH-11 hay FIA (F15, "Analysten vermuten"). Câu "shoot it through the head" (F44) không dùng (giữ tông không sốc).
- So sánh đời thường: vật kính không có máy ảnh (ch01), lỗ khóa và cửa sổ (ch03), bàn tay che mặt trời (ch07), 1 cm nhìn từ khoảng 50 km (ch07, F28a tự tính).
- Không ảnh AI. Không câu báo AI. Không chữ nguồn trên hình.
- Thí nghiệm (hiến pháp Điều 6): không

---
Montag, 7. Dezember 2026, San Francisco.
Auf einer großen Leinwand erscheint das Zentrum der Milchstraße.
Ein einziges Bild.
Mehr als zehn Milliarden Pixel.
Rund 300 Millionen Sterne.
Es ist eines der ersten Bilder des Nancy-Grace-Roman-Weltraumteleskops.

Der Spiegel, der dieses Licht gesammelt hat, war nie für Sterne gedacht.
Er stammt aus dem Besitz des National Reconnaissance Office, kurz NRO.
Das ist der Geheimdienst, der die Spionagesatelliten der USA betreibt.

[PAUSE 1.0s]

Wichtig ist, was die NRO genau hergegeben hat.
Kein fertiges Teleskop.
Sondern zwei Teleskopkörper mit je einem Hauptspiegel von 2,4 Metern.
Dazu einen dritten Hauptspiegel und Teile für ein drittes Gerät.
Alles unbenutzt, gelagert in einem Reinraum.
Ohne Detektoren, ohne Elektronik, ohne Sternsensoren.
Den Rest muss die NASA selbst bauen.

Auf der Bühne in San Francisco erzählt NASA-Chef Jared Isaacman, wie alles angefangen hat.
[O-TON o01]
Eine Chance, sagt er.
Doch warum verschenkt ein Geheimdienst so etwas überhaupt?
Und was verlangt er dafür?
Um das zu verstehen, müssen wir fünfzehn Jahre zurück.
Zu einem Angebot, mit dem alles beginnt.

[KAPITEL: Zwei Spiegel im Reinraum]

Januar 2011.
Die NRO meldet sich bei der NASA.
Sie habe Teleskop-Hardware, die sie nicht mehr braucht.
Die NASA könne sie haben.

Wieso hat ein Geheimdienst überhaupt übrige Teleskope?
Weil Spionagesatelliten im Kern Teleskope sind.
Nur zeigen sie nicht ins All, sondern auf die Erde.
Und wer solche Satelliten baut, hat manchmal mehr Teile, als am Ende fliegen.

Die Hardware steht in Rochester im Bundesstaat New York.
Bei der Firma ITT Exelis, in einem Reinraum.
Eine Sprecherin der Firma bestätigt später nur knapp, dass man die Hardware in einem der eigenen Gebäude in Rochester lagert.
Mehr sagt auch sie nicht.

Eine Sprecherin der NRO verrät immerhin das Alter.
Gebaut wurde die Hardware Ende der Neunzigerjahre und Anfang der Zweitausender.
Seitdem wartet sie.

Und es ist nicht ein Teleskop.
Es sind zwei.

[PAUSE 1.0s]

Dazu kommen ein dritter Hauptspiegel und weitere Teile für ein drittes Gerät.

Was genau steht da also im Reinraum?
Die Planetary Society zählt es später nüchtern auf.
Teleskopkörper.
Spiegel.
Und ein Radiator, der Wärme abführt.
Die kleineren Fangspiegel lassen sich sogar bewegen und nachjustieren.

[RẼ]
Was fehlt, ist alles, womit ein Teleskop tatsächlich ein Bild macht.
Keine Sternsensoren, um sich am Himmel auszurichten.
Keine Filter.
Keine Detektoren.
Die Elektronik und die Bildsensoren hat man ausgebaut.

Man kann es sich wie ein teures Kameraobjektiv vorstellen.
Erstklassige Optik.
Aber ohne Kamera dahinter.
Damit macht man kein einziges Foto.

Wie wertvoll die Teile trotzdem sind, sieht man erst Jahre später.
Jackie Townsend leitet zuletzt das Roman-Projekt.
Im Juli 2026, kurz vor dem Start, blickt sie auf diese Hardware zurück.
[O-TON o03]
Für Ingenieure ist das viel wert.
Diese Arbeit muss die NASA nicht noch einmal machen.

Woher solche Spiegel kommen, sagt die NRO nicht.
Bekannt ist nur eines.
Die großen Spionagesatelliten der Serie KH-11 tragen ebenfalls Spiegel von 2,4 Metern.
Genau so groß ist auch der Spiegel von Hubble.
Ob die Teile in Rochester zu diesen Satelliten gehören, ist offiziell nie bestätigt worden.

Klar ist dagegen, dass die NRO ihr Angebot nicht ohne Bedingung macht.

[KAPITEL: Die Bedingung]

Im August 2011 sagt die NASA zu.
Öffentlich wird das Geschenk erst am 4. Juni 2012.
Und mit ihm eine Bedingung.

Die NASA darf mit der Hardware Wissenschaft machen.
Nur eines ist ausgeschlossen: der direkte Blick zurück auf die Erde.
Spiegel aus dem Bestand eines Spionagedienstes.
Und ausgerechnet nach unten dürfen sie nicht mehr schauen.

Bleibt die Frage aus dem Titel.
Warum gibt ein Geheimdienst so etwas überhaupt her?

Eine Behörde, die über ihre Satelliten fast nie spricht, macht ein Geschenk öffentlich.
Das allein ist schon ungewöhnlich.

Die offizielle Antwort ist kurz.
Die Hardware wird für Aufgaben der Aufklärung nicht mehr gebraucht.
Mehr erklärt die NRO öffentlich nicht.
Alles Weitere sind Vermutungen von außen.

Analysten vermuten zwei mögliche Herkünfte.
Die erste: eine spätere Generation der KH-11-Satelliten, genannt Block III.
Die zweite: ein Programm namens Future Imagery Architecture.
In den Neunzigerjahren startet die NRO dieses Projekt für neue Spionagesatelliten.
Es wird später abgebrochen.
Beweise für eine der beiden Varianten gibt es nicht.

Ein Grund lässt sich aber leicht nachvollziehen.
Ungenutzte Hardware kostet Geld.
Ein Reinraum kostet, jedes Jahr.
Laut der Planetary Society zahlt nach der Übergabe die NASA für diese Lagerung, rund 100.000 Dollar im Jahr.
Was die NRO selbst vorher bezahlt hat, sagt sie nicht.
Wer etwas nicht mehr braucht, aber jedes Jahr dafür zahlt, gibt es irgendwann ab.

[RẼ]
Allerdings weiß auch die NASA im Juni 2012 noch gar nicht, wofür sie die Spiegel nutzen soll.
Eine Mission dafür gibt es zu diesem Zeitpunkt nicht.
Die NASA hat ein Geschenk angenommen, bevor sie weiß, was sie damit macht.

Für die NASA klingt das Angebot trotzdem gut.
Sie plant damals ein Teleskop namens WFIRST.
Das steht für ein Weitfeld-Teleskop, das den Himmel im Infrarot durchmustern soll.
Ein Verantwortlicher der NASA-Astrophysik sagt damals der New York Times, was die Spiegel sparen könnten.
Bis zu 250 Millionen Dollar.
Das Budget liegt bei rund 1,5 Milliarden.

[RẼ]
Doch ein Geschenk ohne Kamera ist noch kein Teleskop.
Die NASA muss die Instrumente bauen, das Raumschiff, die Solarzellen, die Steuerung.
Gespart wird beim Spiegel, nicht beim Rest.

Und dann ist da noch eine Frage, die bis heute im Netz kursiert.
Wenn der Spiegel genau so groß ist wie bei Hubble, baut die NASA dann einfach ein zweites Hubble?

[KAPITEL: Hubbles Zwilling?]

Auf den ersten Blick sieht es so aus.
Der Hauptspiegel ist 2,4 Meter groß.
Genau wie bei Hubble.

In manchen Videos heißt es deshalb, Roman sei hundertmal stärker als Hubble.
Das stimmt so nicht.
Roman sieht nicht schärfer.
Nicht weiter.
Und nicht stärker.

Roman beobachtet vor allem im nahen Infrarot.
Das ist Licht knapp jenseits von Rot, das unser Auge nicht mehr sieht.
In diesem Bereich ist die Auflösung sehr ähnlich wie bei Hubble.
Einzelne Sterne erscheinen also nicht feiner.
Der Unterschied liegt woanders.
Julie McEnery ist leitende Wissenschaftlerin des Projekts.
Am Tag vor dem Start erklärt sie, worum es eigentlich geht.
[O-TON o05]

Das ist der Kern.
Nicht mehr Schärfe, sondern mehr Fläche.
Die Kamera von Roman erfasst ein Feld von 0,8 mal 0,4 Grad.
Das ist etwas mehr als die Fläche des Vollmonds.
In einer einzigen Aufnahme.

Warum ist das so wichtig?
Viele Fragen der Astronomie lassen sich nicht an einem einzelnen Objekt beantworten.
Man braucht Millionen Galaxien, Millionen Sterne, verteilt über große Teile des Himmels.
Mit einem kleinen Bildfeld dauert so eine Durchmusterung Jahrzehnte.

Ein Bild hilft.
Hubble schaut durch ein Schlüsselloch.
Roman schaut durch ein Fenster.
Die Schärfe ist dieselbe.
Aber Roman sieht das ganze Zimmer.

Dafür sorgt vor allem die Kamera, die die NASA hinter den Spiegel setzt.
18 Detektoren der Firma Teledyne.
Zusammen rund 300 Megapixel.

Und noch etwas unterscheidet die beiden Zwillinge.
Der Hauptspiegel von Hubble wiegt 828 Kilogramm.
Der von Roman nur 186.
Mehr als viermal leichter.

Ein Teleskop, das in einem Zug riesige Flächen des Himmels abfotografiert, ist genau das, was die Astronomie sich für WFIRST wünscht.
Nur der Name WFIRST bleibt nicht.
Das Teleskop bekommt den Namen einer Frau, die man die Mutter von Hubble nennt.

[KAPITEL: Die Mutter von Hubble]

Nancy Grace Roman kommt am 16. Mai 1925 in Nashville zur Welt.
1949 promoviert sie an der Universität Chicago in Astronomie.

1959 geht sie zur NASA.
Die Behörde ist da gerade sechs Monate alt.
Roman wird die erste Leiterin der Astronomie bei der NASA.
Und die erste Frau in der Führungsebene der Behörde.

Später nennt man sie bei der NASA die Mutter von Hubble.
Noch 2017, mit über 90 Jahren, gibt sie der NASA in Goddard ein langes Interview.
Die Aufnahmen liegen bis heute im Archiv der Behörde.

Nancy Grace Roman stirbt 2018.
Zwei Jahre später, am 20. Mai 2020, entscheidet die NASA.
WFIRST bekommt einen neuen Namen.
Ab jetzt heißt es Nancy Grace Roman Space Telescope.
Der alte Name beschrieb, was das Teleskop tun soll.
Der neue erzählt, woher die Idee dahinter kommt.

NASA-Chef ist damals Jim Bridenstine.
Er begründet die Wahl in der Mitteilung der Behörde.
Wegen ihrer Führung und ihrer Weitsicht sei die NASA in der Astrophysik zum Pionier geworden.
Und ihm falle kein besserer Name ein für das Teleskop, das Hubble und Webb nachfolgen soll.

[PAUSE 1.0s]

Ein Spiegel aus dem Bestand eines Geheimdienstes.
Ein Teleskop mit dem Namen der Mutter von Hubble.
Es klingt wie der richtige Schluss einer Geschichte.

[RẼ]
Doch in derselben Mitteilung steht ein nüchterner Satz.
Im Haushaltsentwurf für das Jahr 2021 kommt das Teleskop nicht vor.
Bezahlt ist es nur bis September 2020.
Am selben Tag bekommt das Teleskop also einen Namen.
Und eine ungewisse Zukunft.

Der Name allein schützt das Teleskop nicht.

[KAPITEL: Auf der Streichliste]

Wie kommt ein Teleskop überhaupt auf eine Streichliste?
Jedes Jahr schlägt das Weiße Haus einen Haushalt vor.
Das letzte Wort über das Geld hat der Kongress.
Bei Roman fehlt das Teleskop im Vorschlag für 2021.
Der Kongress hält das Programm trotzdem am Leben.

Für die Ingenieure heißt das: weiterbauen, ohne zu wissen, ob das Ergebnis je startet.
Und sie haben viel zu tun.
Denn der Spionagespiegel war für ein anderes Leben gebaut.
Julie McEnery beschreibt im Juli 2026, wie viel Arbeit im Umbau steckte.
[O-TON o02]

Das Geschenk spart also Geld.
Aber es baut sich nicht von selbst.

Jahr für Jahr wächst das Teleskop zusammen.
Spiegel, Kamera, Gehäuse, Solarzellen.
Im Frühjahr 2025 ist es fast fertig.

[RẼ]
Dann, im April 2025, taucht ein Dokument auf.
Ein durchgesickerter Entwurf für den Haushaltsvorschlag des Präsidenten für 2026.
Darin steht: Roman soll gestrichen werden.

Zu diesem Zeitpunkt wartet das Teleskop nur noch auf die letzte Integration und die Tests.
Es könnte schon im Herbst 2026 starten.
Zugesagt war der Mai 2027.
Ein Observatorium für rund 3,5 Milliarden Dollar.
Fast fertig.
Und auf der Streichliste.

Laut Scientific American ist es das vierte Mal, dass das Weiße Haus das Geld für Roman streichen will.
Bei den früheren Versuchen hat jedes Mal der Kongress das Programm gerettet.
Die Zeitschrift nennt Roman ein sehnlich erwartetes Observatorium.
Und nun steht es kurz vor dem Ziel wieder zur Debatte.

Was würde eine Streichung jetzt bedeuten?
Ein fertiges Teleskop, das nicht startet.
Hardware, die in einer Halle wartet, ohne Aufgabe.
Genau dort hatten seine Spiegel schon einmal gestanden.
In Rochester, im Reinraum, viele Jahre lang.

[PAUSE 1.5s]

Hier schließt sich ein Kreis zur Titelfrage.
Die NRO hat ihre Spiegel hergegeben, weil sie sie nicht mehr brauchte.
Jetzt soll das fertige Teleskop selbst wegfallen.

Doch diesmal geht es anders aus.
Roman bleibt im Plan.
Ende August 2026 steht es in Florida auf der Startrampe.

[KAPITEL: 7:26 Uhr, Startrampe 39A]

Sonntag, 30. August 2026.
Kennedy Space Center, Florida.
Startrampe 39A.

In den Wochen davor wird das Teleskop in Florida ein letztes Mal geprüft.
Die Solarzellen werden gereinigt, eine Gedenktafel angebracht.
Dann verschwindet Roman in der Nutzlastverkleidung und fährt zur Rampe.

Auf der Rampe steht eine Falcon Heavy von SpaceX.
Drei Raketenstufen nebeneinander, zusammen 27 Triebwerke.
An der Spitze, unter der Verkleidung, sitzt Roman.
Es ist 7:26 Uhr Ortszeit.
In Deutschland ist es 13:26 Uhr.

Der NASA-Kommentar zählt die letzten Sekunden herunter.
[O-TON o08]

Die Rakete steigt über den Atlantik.
Die seitlichen Booster trennen sich.
Dann arbeitet die Oberstufe allein weiter.

31 Minuten nach dem Start trennt sich Roman von der Rakete.

[PAUSE 1.5s]

Fünfzehn Jahre nach dem Angebot der NRO ist der Spiegel im All.
Julie McEnery sagt an diesem Tag, man habe das Universum noch nie mit solchen Augen sehen können.
Jared Isaacman nennt Roman genau die Art Erfolgsgeschichte, die er sich überall bei der NASA wünscht.
Ein Teleskop, das mehrfach gestrichen werden sollte, als Vorbild.

Wenn euch solche Geschichten interessieren: Abonniert Raumzeugen.

Vor Roman liegen jetzt rund drei Monate für Reise und Inbetriebnahme.
Das Ziel ist der Lagrange-Punkt L2.
Rund 1,6 Millionen Kilometer von der Erde entfernt, auf der sonnenabgewandten Seite.
Dort bleiben Sonne, Erde und Mond immer auf derselben Seite des Teleskops.
Das hält die Instrumente kalt und ruhig.
Ein Ort, den auch das Webb-Teleskop nutzt.
Fünf Jahre lang soll Roman von dort aus den Himmel durchmustern.

[RẼ]
Aber ein Teleskop im All beweist noch nichts.
Zuerst muss es zeigen, dass es auch die schwierigste Aufgabe an Bord schafft.
Einen Stern auszublenden.

[KAPITEL: Ein Loch ins Sternenlicht]

Roman hat ein zweites Instrument an Bord.
Den Koronagraphen, kurz CGI.
Er ist ein Technik-Test.
Er soll das Licht eines Sterns so stark abdecken, dass Planeten daneben sichtbar werden.

Man kennt das im Kleinen.
Wer gegen die Sonne schaut, hält die Hand davor.
Erst dann sieht man das Flugzeug direkt daneben.
Beim CGI ist die Hand eine winzige Maske im Inneren des Teleskops.
Und der Unterschied in der Helligkeit ist unvorstellbar groß.

Shawn Domagal-Goldman arbeitet in der Astrophysik der NASA.
In San Francisco beschreibt er, wie genau diese Hand sein muss.
[O-TON o06]

Damit das klappt, darf sich im Inneren fast nichts bewegen.
Und hier kommt Heidelberg ins Spiel.

Das Max-Planck-Institut für Astronomie in Heidelberg ist direkter Partner von NASA und JPL beim CGI.
Den Spiegel hat Heidelberg nicht gebaut.
Wohl aber kleine Mechanismen, die im Koronagraphen Masken, Spiegel und Filter halten und ausrichten.
Sie heißen Precision Alignment Mechanisms, kurz PAM.

Das Institut entwirft und baut sechs Flugmodelle.
Dazu sechs weitere Modelle für Tests am Boden.
Eines davon muss beweisen, dass die Mechanik auch nach langer Zeit noch funktioniert.
Oliver Krause leitet das Projekt.
Unterstützt wird der Bau von der Firma von Hoerner & Sulger aus Schwetzingen.

Die Anforderung ist extrem.
Während einer Beobachtung von acht Stunden dürfen die Teile um höchstens 40 Millibogensekunden kippen.
Das ist ungefähr so, als würde man einen Zentimeter aus rund 50 Kilometern Entfernung sehen.

Für Oliver Krause ist das CGI das anspruchsvollste optische Beobachtungsinstrument, das je für die Forschung im All eingesetzt wurde.

Auch Europa fliegt mit.
Die ESA liefert Sternsensoren, Batterien und den Detektor des Koronagraphen.
Er ist empfindlich genug, um einzelne Lichtteilchen zu zählen.
Und eine Antenne der ESA in New Norcia, Australien, hilft beim Empfang der Daten.

Für den ersten Test wählt das Team einen hellen Stern: Beta Carinae.
Seine Helligkeit beschleunigt das Ausblenden.
Und um ihn ist kein Planet bekannt, der den allerersten Versuch durcheinanderbringen könnte.

Ob es funktioniert hat, zeigt die NASA am 7. Dezember.

[KAPITEL: Sieben Bilder]

San Francisco, Jahrestagung der American Geophysical Union.
99 Tage nach dem Start.
Die NASA zeigt sieben Bilder von Roman.

Eines davon zeigt den Carina-Nebel.
Für dieses Mosaik braucht Roman neun Stunden.
Frühere Teleskope hätten für eine so große Fläche in ähnlicher Schärfe mehr als einen Monat gebraucht.

Ein anderes Bild zeigt die Große Magellansche Wolke.
Rund 28 Stunden Belichtung.
Alle acht Filter.
2,5 Terabyte Daten.
Für ein einziges Motiv.

Es gibt den Orionnebel, aus acht Sichtfeldern zusammengesetzt, aufgenommen in zehn Stunden.
Es gibt den Galaxienhaufen Abell 3128.
Mehrere hundert Galaxien, rund 800 Millionen Lichtjahre entfernt.
Es ist das einzige der sieben Bilder, zu dem Roman auch Spektren liefert.
Also das Licht jeder Quelle, zerlegt in seine Farben.

Es gibt Fornax A, zwei Galaxien in etwa 65 Millionen Lichtjahren Entfernung.
Und es gibt das Bild von Beta Carinae.
Der Stern ist ausgeblendet.
Der erste Test des Koronagraphen hat ein Ergebnis.

Dann kommt das größte Bild des Tages.
Bei der Präsentation wird es angekündigt.
[O-TON o07]

Das ist das Bild vom Anfang.
Rund 300 Millionen Sterne aus dem Zentrum der Milchstraße.
Aufgenommen mit einem Spiegel, der jahrelang in einem Lager stand.

NASA-Chef Jared Isaacman sagt, das Team habe etwas Außergewöhnliches gebaut.
Diese Bilder seien der erste Beweis dafür, was es kann.
Nicky Fox leitet die Wissenschaftsabteilung der NASA.
Für sie erinnern die Bilder daran, dass die größten Reisen der Menschheit mit einem einfachen Wunsch beginnen: das Universum zu verstehen.

[PAUSE 1.0s]

Eine Frage beantwortet an diesem Tag allerdings niemand auf der Bühne.
Wo ist eigentlich der zweite Spiegel?

[KAPITEL: Der zweite Spiegel]

Erinnern wir uns an Rochester.
Es waren zwei.
Einer arbeitet jetzt als Roman am Punkt L2.

Für den zweiten gab es früh eine Idee.
Die NASA schlägt vor, ihn zum Mars zu schicken.
Von dort aus könnte er die Oberfläche etwa viermal schärfer fotografieren als die Kamera HiRISE der Sonde Mars Reconnaissance Orbiter.
Ein Spionagespiegel, der einen anderen Planeten beobachtet.
Die Idee hat etwas für sich.
Nach unten schauen kann so ein Spiegel ja.
Nur eben nicht auf die Erde.

[RẼ]
Bei einer Pressekonferenz im Juli 2026 kommt die Frage nach dem zweiten Spiegel noch einmal auf.
Shawn Domagal-Goldman antwortet knapp.
[O-TON o04]

Keine Pläne also.
Zumindest keine bekannten.
Laut Scientific American hat die NASA die übrigen Teleskope später nicht übernommen.
Eines davon hatte einen kleinen Fehler im Spiegel.
Wo das zweite Teleskop heute ist, ist öffentlich nicht bekannt.

Vielleicht steht es noch in einem Reinraum.
Vielleicht nicht.
Die NRO sagt dazu nichts.

Zwei Spiegel, ein Lager, ein Geheimdienst.
Von einem der beiden kennen wir jetzt die ganze Geschichte.
Vom anderen nur den Anfang.
Und dieser Anfang ist derselbe: gebaut für einen Auftrag, der nie öffentlich wurde, dann aussortiert.

Deshalb die Frage an euch.
Was hättet ihr mit dem zweiten Spiegel gemacht: zum Mars schicken, ein zweites Roman bauen oder im Lager lassen?

[PAUSE 1.5s]

Der erste Spiegel hat seine Antwort gefunden.
Er stammt von einer Behörde, die nach unten schaut.
Jetzt schaut er in jede Richtung.
Nur nicht nach Hause.

Dass auch ein Spiegel von 2,4 Metern scheitern kann, zeigt Hubble.
Wie knapp das war, seht ihr in diesem Video.


## facts.md
# Dữ kiện E008 · roman-teleskop
Opus (phiên `brief`, bước 3b), 2026-12-10. Mọi con số, ngày, lời trích trong kịch bản phải có mã ở đây.
Quy ước: "đã đọc" = phiên này đọc trang gốc; "một nguồn" = chỉ một nguồn; "chưa đọc gốc" = chỉ thấy qua trang khác hoặc đoạn tóm tắt; **KHÔNG DÙNG** = không đưa vào lời đọc.
Raw.md có nhiều chỗ sai so với nguồn gốc: xem mục "Đính chính raw.md" cuối file.

## A. Thứ được tặng và cuộc bàn giao (2011-2012)
- **F01** · 01/2011: NRO (National Reconnaissance Office) cho NASA biết họ có hai hệ quang học kính thiên văn "không còn cần" và có thể tặng. · Wikipedia, mục "Space telescopes and reconnaissance" (đã đọc): "In January 2011 the NRO revealed to NASA that these two unneeded telescope optical systems existed", https://en.wikipedia.org/wiki/Nancy_Grace_Roman_Space_Telescope · một nguồn đã đọc cho tháng 01/2011.
- **F02** · 08/2011 NASA nhận lời; 04/06/2012 công bố. · Wikipedia (đã đọc): "NASA accepted the offer in August 2011 and announced the donation on June 4, 2012." · Ngày 04/06/2012 có thêm Space.com 2012 (chỉ thấy đoạn trích qua máy tìm: "NASA officials announced today (June 4)"), https://www.space.com/16000-spy-satellites-space-telescopes-nasa.html (403, chưa đọc gốc). Không tìm được thông cáo riêng của NASA ngày 04/06/2012. Lời đọc không nói gọn "tặng năm 2012".
- **F03** · Kèm theo hai kính còn một gương chính và phụ tùng cho chiếc thứ ba. · Wikipedia (đã đọc): "...along with a primary mirror and other parts for a third."
- **F04** · Phần cứng là thân/khung quang học có gương, không có khí cụ, không có máy dò; thiếu cảm biến sao, bánh lọc… · Planetary Society (Jason Davis, 07/06/2012, đã đọc): "What they do have, however, are bodies, mirrors and a payload radiator."; "they lack star trackers, prism wheels, filters and the other components required for an operational space telescope"; "the telescopes don't currently have detectors at all", https://www.planetary.org/articles/nasa-gets-two-hand-me-down · Wikipedia (đã đọc): "the charge-coupled devices (CCDs) and electronics were removed." · Không phải kính thiên văn hoàn chỉnh: phải nói rõ trong 60 giây đầu.
- **F05** · Gương thứ cấp có cơ cấu chỉnh được. · Planetary Society 07/06/2012 (đã đọc): "the telescopes have actuated, or movable, secondary mirrors." · một nguồn.
- **F06** · Chế tạo cuối thập niên 1990 - đầu 2000. · NBC News/SpaceNews (Warren Ferster, 08/06/2012, đã đọc): "DeSio did say the hardware was built in the late 1990s and early 2000s", https://www.nbcnews.com/id/47743440 · Planetary Society 07/06/2012 (đã đọc): "manufactured in the late 1990s and early 2000s".
- **F07** · Năm 2012 phần cứng nằm trong phòng sạch của ITT Exelis ở Rochester, New York. · Planetary Society 07/06/2012 (đã đọc): "the telescopes are currently sitting quietly in a clean room at ITT Exelis in Rochester, New York" (theo Paul Hertz) · NBC/SpaceNews 08/06/2012 (đã đọc): "ITT Exelis has stored the hardware in one of our Rochester facilities." (Irene Lockwood, người phát ngôn ITT Exelis).
- **F08** · "Chưa từng bay": không nguồn nào đã đọc dùng đúng chữ này. Chỉ được nói: phần cứng nằm trong kho, chưa có nhiệm vụ (NBC 08/06/2012: "NASA has yet to identify a science mission that would use the telescopes"). Muốn nói "nie im All" thì phải tìm thêm nguồn ở bước sửa kịch bản.
- **F09** · Điều kiện của NRO: không dùng để quan sát trực tiếp Trái Đất. · Wikipedia (đã đọc): "(except direct earth observation which was a use excluded by the NRO offer)." · một nguồn. Lời đọc: "Nur eines ist ausgeschlossen: der Blick zurück auf die Erde." Không nói "điều kiện duy nhất" (nguồn không nói "duy nhất").
- **F10** · Lý do NRO đem cho: phần cứng "không còn cần" cho nhiệm vụ tình báo. · Wikipedia (đã đọc, xem F01: "unneeded"); câu của Loretta DeSio (người phát ngôn NRO) "This hardware was deemed no longer needed for intelligence missions" chỉ thấy qua đoạn trích máy tìm của Space.com 2012 (chưa đọc gốc) → lời đọc diễn ý "nicht mehr gebraucht", không trích nguyên văn.
- **F11** · Chi phí cất giữ: NASA phải trả khoảng 100.000 USD/năm cho phòng sạch (Planetary Society 07/06/2012, đã đọc, không ghi người nói). NBC/SpaceNews 08/06/2012 (đã đọc): NRO không nói họ trả bao nhiêu; "nguồn trong ngành" ước "could equal or exceed $1 million per year". · **Mâu thuẫn nguồn**: nếu dùng, chỉ nói "Allein die Lagerung kostet Geld, jedes Jahr" hoặc nêu con số NASA 100.000 USD kèm "laut Planetary Society". Không dùng con số 1 triệu.
- **F12** · Phần cứng có thể giúp WFIRST bớt tới 250 triệu USD trên ngân sách 1,5 tỷ USD (Michael Moore, quyền phó giám đốc vật lý thiên văn NASA, theo NYT, dẫn lại ở Planetary Society 07/06/2012, đã đọc). · một nguồn, gián tiếp.
- **F13** · Năm 2012, một đại diện NRO gặp John Grunsfeld (cựu phi hành gia sửa Hubble, khi đó đứng đầu khoa học NASA) trong một phòng bảo mật ở Washington để đề nghị. · Chỉ thấy qua đoạn tóm tắt máy tìm (nguồn có thể là Scientific American 18/08/2026); chưa đọc gốc. **KHÔNG DÙNG** cảnh "phòng bảo mật" khi chưa đọc nguyên văn. Năm của cuộc gặp mâu thuẫn với F01 (01/2011).
- **F14** · Ý tưởng cho kính thứ hai: NASA từng gợi ý gửi lên Sao Hỏa, chụp bề mặt nét hơn khoảng 4 lần HiRISE của Mars Reconnaissance Orbiter. · Wikipedia (đã đọc): "NASA also suggested that the telescope could be sent to Mars" + so sánh HiRISE khoảng 4 lần. · một nguồn.

## B. Gốc chương trình do thám
- **F15** · NRO không công bố tên chương trình gốc. Giới phân tích cho là thuộc dòng KH-11 Block III hoặc chương trình Future Imagery Architecture đã bị hủy. · Wikipedia (đã đọc): "believed by space analysts to be part of either the KH-11 Block III series" / "the canceled Future Imagery Architecture program". · Scientific American (Jonathan O'Callaghan, 18/08/2026, đã đọc) nhắc FIA: "In the 1990s the NRO launched a spy satellite project called Future Imagery Architecture", https://www.scientificamerican.com/article/how-nasa-turned-a-spy-satellite-into-the-nancy-grace-roman-space-telescope/ · Lời đọc: "Analysten vermuten…", không khẳng định một chương trình.
- **F16** · Vệ tinh do thám KH-11 KENNEN của NRO có gương 2,4 m. · Wikipedia (đã đọc): "2.4-meter KH-11 KENNEN spy satellites". · một nguồn.

## C. Chiếc kính thứ hai (điểm kiểm chéo 3): MÂU THUẪN, CHƯA GIẢI
- **F17a** · Wikipedia (đã đọc): "In 2026," John M. Grunsfeld nói "the NRO had asked NASA to return the second telescope, and that NASA had complied." và "The NRO did not provide the location of the telescope." Chú thích số 61 dẫn Kenneth Chang, NYT, 29/08/2026 (tên bài và URL chỉ thấy qua tóm tắt; raw.md và Wikipedia ghi hai URL khác nhau). Wikipedia gọi Grunsfeld là "deputy director of the Space Telescope Science Institute at the time of the donation", trong khi nguồn khác gọi ông là người đứng đầu khoa học NASA năm 2012: chức danh cũng mâu thuẫn.
- **F17b** · **Bài NYT 29/08/2026: KHÔNG đọc được** (nytimes.com bị chặn với công cụ của phiên này). Không khẳng định nội dung bài NYT.
- **F17c** · Scientific American 18/08/2026 (đã đọc): "The fate of the extra telescopes, and whether they are still in Rochester, is unknown." và "NASA later declined to take the other telescopes, one of which had a slight fault in its mirror."
- **F17d** · Space.com (Chelsea Gohd, 26/08/2026 theo raw.md): "NASA still has the second telescope…" · trang trả 403, **chưa đọc gốc**.
- **Cách dùng an toàn**: điểm chung của mọi nguồn đã đọc là nơi của chiếc thứ hai hiện không được công bố (Wikipedia "did not provide the location", SciAm "unknown"). Lời đọc chỉ được: „Wo das zweite Teleskop heute ist, ist öffentlich nicht bekannt.“ Được thêm, có quy cho nguồn: „Ein Bericht vom August 2026 sagt sogar, die NRO habe es zurückverlangt.“ chỉ khi bước sửa kịch bản đọc được NYT; chưa đọc thì bỏ câu này. Không nói "NASA vẫn giữ", không nói "NASA đã trả".

## D. Quang học: cùng gương với Hubble, trường nhìn rộng hơn (điểm kiểm chéo 6)
- **F18** · Gương chính 2,4 m, tiêu cự 19 m, f/7,9. · Wikipedia, hộp thông tin (đã đọc). Hubble cũng gương 2,4 m (NASA Hubble vs. Roman, đã đọc).
- **F19** · Trường nhìn: WFI có tầm nhìn rộng gấp 100 lần (Hubble). · NASA "Hubble vs. Roman" (cập nhật 16/11/2026, đã đọc): "a view that is 100 times larger"; "it sees 100 times the area of sky in each observation", https://science.nasa.gov/mission/hubble/observatory/hubble-vs-roman/ · Planetary Society 07/12/2026: "100 times more of the sky in a single shot". · **Chỉ là diện tích bầu trời mỗi lần chụp**; cấm nói nét hơn, nhìn xa hơn, mạnh hơn 100 lần. Chữ "mindestens" chưa thấy ở trang đã đọc: không dùng.
- **F20** · Độ phân giải tương đương Hubble ở hồng ngoại gần. · NASA Hubble vs. Roman (đã đọc): "Roman's Wide Field Instrument will give us Hubble's sensitivity and resolution (0.1 arcsec/pixel) at near-infrared wavelengths"; "has a similar resolution to Hubble's Advanced Camera for Surveys".
- **F21** · Trường nhìn WFI 0,8 × 0,4 độ (so với ACS của Hubble 0,056 × 0,056 độ). · NASA Hubble vs. Roman (đã đọc). Wikipedia ghi "0.28 square degree". So sánh đời thường dùng được: diện tích lớn hơn đĩa Trăng tròn một chút (Trăng ≈ 0,2 độ vuông, suy từ đường kính ~0,5°; ghi rõ là suy).
- **F22** · Gương chính Roman 186 kg, Hubble 828 kg: "more than four times lighter". · NASA Hubble vs. Roman (đã đọc).
- **F23** · Máy ảnh WFI: 18 cảm biến H4RG-10 của Teledyne. · Wikipedia (đã đọc). Số megapixel mâu thuẫn: NASA Hubble vs. Roman ghi "288-megapixel", thông cáo phóng ghi "300-megapixel" → lời đọc nói "rund 300 Megapixel" hoặc tránh con số.
- **F24** · Cấu trúc ba gương (TMA), so sánh f/24 / 57,6 m của Hubble: chỉ có trong raw.md, **chưa đọc gốc**. KHÔNG DÙNG con số Hubble f/24 khi chưa kiểm. Lý giải "thiết kế để nhìn rộng xuống mặt đất" là suy luận của raw, không có nguồn đã đọc: lời đọc không khẳng định nhân quả.

## E. Khí cụ Coronagraph và Heidelberg (điểm kiểm chéo 8)
- **F25** · Khí cụ thứ hai: Coronagraph Instrument (CGI), trình diễn công nghệ che ánh sao để chụp hành tinh quanh sao khác. · NASA First Images (đã đọc, ảnh Beta Carinae); MPG 26/08/2026 (đã đọc).
- **F26** · MPIA (Max-Planck-Institut für Astronomie, Heidelberg) là đối tác trực tiếp của NASA và JPL trong dự án CGI. · MPG thông cáo 26/08/2026 (đã đọc): "is a direct partner of NASA and JPL in the CGI project", https://www.mpg.de/26940719/photos-of-distant-exoplanets-taken-with-the-roman-space-telescope-and-max-planck-technology ; bản Đức: https://www.mpg.de/26937929/fotos-ferner-exoplaneten-mit-roman-weltraumteleskop-und-technik-von-max-planck-institut-fuer-astronomie · **Không nói "đối tác Đức duy nhất"** (không nguồn).
- **F27** · MPIA thiết kế và chế tạo 6 mẫu bay + 6 mẫu kỹ thuật của Precision Alignment Mechanisms (PAM) (12 phiên bản, trong đó có một mẫu thử tuổi thọ). · MPIA 17/07/2024 (đã đọc): "MPIA designed and manufactured six flight models and a further six engineering models of the Precision Alignment Mechanisms (PAM)", https://www.mpia.de/mpia-news/2024-roman-cgi-en · MPG 26/08/2026 (đã đọc): "six flight models".
- **F28** · PAM giữ và chỉnh các phần tử quang học của CGI (mặt nạ, gương, bộ lọc) khi quan sát; độ nghiêng không quá 40 mili giây cung trong 8 giờ (1 độ = 3,6 triệu mili giây cung). · MPIA 17/07/2024 và MPG 26/08/2026 (đã đọc). So sánh đời thường nếu dùng phải tính lại và ghi ở đây trước.
- **F28a** · So sánh đời thường cho F28 (tự tính, phiên `viet-kich-ban` 2026-12-10): 40 mili giây cung = 40 / 3.600.000 độ ≈ 1,11 × 10⁻⁵ độ ≈ 1,94 × 10⁻⁷ rad; 1 cm / 1,94 × 10⁻⁷ ≈ 51,6 km → lời đọc: „ungefähr so, als würde man einen Zentimeter aus rund 50 Kilometern Entfernung sehen“.
- **F29** · Oliver Krause (trưởng nhóm Thiên văn hồng ngoại không gian, MPIA) dẫn dắt, là quản lý dự án PAM. · MPIA 2024 (đã đọc): "led by Oliver Krause"; MPG 2026: "Oliver Krause (PAM project manager)".
- **F30** · Công ty von Hoerner & Sulger ở Schwetzingen hỗ trợ chế tạo. · MPG 26/08/2026 (đã đọc): „Die Firma von Hoerner & Sulger aus Schwetzingen hat den Bau unterstützt.“ · MPIA 2024 (đã đọc): "from the neighbouring town of Schwetzingen".
- **F31** · Lời Krause (MPG 26/08/2026, đã đọc, bản Đức): „Das CGI an Bord des Weltraumteleskops Roman ist das anspruchsvollste optische Beobachtungsinstrument …“ (câu còn tiếp, ý "… từng dùng cho nghiên cứu trong vũ trụ"; bản Anh: "the most sophisticated optical observation instrument … ever used for research in space"). · Trước khi đưa nguyên văn vào kịch bản, chép đủ câu Đức từ trang MPG vào đây. **Câu trong raw.md („technisch anspruchsvollste Gerät …“) sai chữ: KHÔNG DÙNG.**
- **F32** · DLR: các trang MPIA/MPG đã đọc không nhắc DLR. Không nói "DLR tài trợ/chế tạo".
- **F33** · ESA góp cảm biến định hướng sao (star trackers), pin, và máy dò cho coronagraph; ăng-ten 35 m ở New Norcia (Úc) hỗ trợ tải dữ liệu. Máy dò của ESA "đủ nhạy để đếm từng photon". · ESA 08/12/2026 (đã đọc), https://www.esa.int/articles/about-us/directorates/science/first-images-from-roman-space-telescope-unveiled · Loại máy dò (EMCCD) không có ở trang này: không nói tên loại.
- **F34** · Đức, Áo, Thụy Sĩ là thành viên ESA. · kiến thức chung, chưa dẫn nguồn trang; nếu dùng thì thêm link danh sách thành viên ESA.

## F. Nancy Grace Roman và tên kính
- **F35** · Sinh 16/05/1925 ở Nashville; tiến sĩ thiên văn Đại học Chicago 1949; vào NASA 1959, sáu tháng sau khi NASA thành lập; mất năm 2018. · NASA thông cáo 20-054, 20/05/2020 (đã đọc), https://www.nasa.gov/news-release/nasa-telescope-named-for-mother-of-hubble-nancy-grace-roman/ · NASA image article 31/03/2017 (đã đọc): "received her PhD in astronomy from the University of Chicago in 1949 and joined NASA in 1959". · Ngày mất 25/12/2018 trong raw chưa kiểm: lời đọc chỉ nói "2018".
- **F36** · Trưởng ban thiên văn đầu tiên của NASA; nữ lãnh đạo (executive) đầu tiên của NASA. · NASA 20/05/2020 (đã đọc): "NASA's first chief astronomer" / "first Chief of Astronomy" · Wikipedia (đã đọc): "NASA's first female executive and first Chief of Astronomy".
- **F37** · Được gọi là "Mother of Hubble". · NASA 20/05/2020 (tên thông cáo: "NASA Telescope Named for 'Mother of Hubble' Nancy Grace Roman", đã đọc); NASA SVS 12634 (đã đọc): "the Mother of Hubble".
- **F38** · 20/05/2020: NASA đổi tên WFIRST thành Nancy Grace Roman Space Telescope. Lời Jim Bridenstine (Administrator NASA): "It is because of Nancy Grace Roman's leadership and vision that NASA became a pioneer in astrophysics …" và "I can think of no better name for WFIRST, which will be the successor to NASA's Hubble and Webb Telescopes." · NASA 20/05/2020 (đã đọc).
- **F39** · Tiếng gốc Nancy Grace Roman: NASA SVS 12634 "Nancy Grace Roman, The Mother of Hubble - Media Resources" có video phỏng vấn ngày 31/03/2017 (Goddard) và 26/08/2014 (STScI), không có bản chép lời. · đã đọc, https://svs.gsfc.nasa.gov/12634 · Câu trích nào lấy từ băng này phải nghe và chép ở bước `tu-lieu`, ghi vào đây trước khi viết.
- **KHÔNG DÙNG (chưa kiểm được)**: "Astronomers badly wanted a large telescope above the atmosphere" (không có bản chép ở SVS); "It was like learning to swim by jumping into deep water" (trang AIP không tải được); "What lady would take mathematics instead of Latin?" (không có ở trang NASA đã đọc); "My jaw dropped" của David Spergel (không tìm thấy ở trang nào đã đọc).

## G. Ngân sách: các lần suýt bị cắt (điểm kiểm chéo 5)
- **F40** · Tháng 04/2025, bản nháp bị rò rỉ của đề xuất ngân sách 2026 của Tổng thống đề nghị hủy Roman, trong khi kính "chỉ còn chờ tích hợp và thử nghiệm cuối" và có thể phóng sớm từ mùa thu 2026, trước mốc cam kết 05/2027. · Scientific American (Nadia Drake, 18/04/2025, đã đọc): "a leaked draft of the president's 2026 budget request" "calls for canceling Roman"; "It only awaits final integration and testing"; "could launch as early as the fall of 2026, well ahead of its May 2027 target", https://www.scientificamerican.com/article/nasas-next-major-space-telescope-is-ready-to-launch-trump-wants-to-kill-it/
- **F41** · Cùng bài: đây là lần thứ tư Nhà Trắng tìm cách xóa ngân sách Roman; các lần trước Quốc hội đều giữ chương trình. · Scientific American 18/04/2025 (đã đọc): "the fourth"; "in each previous instance Congress kept the program alive". · Lời đọc được nói "zum vierten Mal" kèm mốc 2025; không tự kê năm tài khóa nào khác ngoài F42-F43.
- **F42** · FY2019: Quốc hội cấp 312 triệu USD cho WFIRST, bác đề xuất giảm của Tổng thống. · Wikipedia (chỉ đọc qua tóm tắt, chưa đọc nguyên văn): "US$312 million for Roman, rejecting the President's reduced Budget Request". · một nguồn, cần đọc nguyên văn nếu dùng con số.
- **F43** · FY2021: WFIRST không có trong đề xuất ngân sách 2021; ngân sách hợp nhất FY2020 vẫn cấp tiền tới 09/2020. · NASA 20/05/2020 (đã đọc): WFIRST "is not included in the Fiscal Year 2021 budget request"; "Fiscal Year 2020 Consolidated Appropriations Act funds the WFIRST program through September 2020."
- **F44** · Câu "shoot it through the head": "You take that program and shoot it through the head." · Scientific American 18/04/2025 (đã đọc): nói bởi **một cựu quan chức chính phủ giấu tên** (sợ bị trả đũa). Lời đọc phải nói "ein ehemaliger Regierungsbeamter, der anonym bleiben wollte", không gán cho nhà khoa học.
- **F45** · Mâu thuẫn FY2026: Wikipedia (qua tóm tắt) ghi bản ngân sách sửa ngày 31/05/2025 không còn hủy Roman; raw.md ghi đề xuất FY2026 vẫn đòi xóa. → Lời đọc chỉ nói về **bản nháp rò rỉ tháng 4/2025** (F40). Không nói "Quốc hội cứu năm 2025" khi chưa có nguồn đã đọc.
- **F46** · Giá: Scientific American 18/04/2025 gọi là "the eagerly awaited $3.5-billion observatory". Wikipedia (tóm tắt) ghi trần chi phí 3,934 tỷ USD (03/2020). Con số 4,3 tỷ trong raw chưa kiểm: **KHÔNG DÙNG**. Lời đọc: "rund 3,5 Milliarden Dollar" (nguồn SciAm). Tỷ USD → "Milliarden Dollar".
- **F47** · Phóng bằng Falcon Heavy, hợp đồng công bố 19/07/2022, khoảng 255 triệu USD. · Wikipedia (qua tóm tắt, chưa đọc nguyên văn). · một nguồn.

## H. Phóng (điểm kiểm chéo 7)
- **F48** · 30/08/2026, 7:26 sáng EDT (Chủ nhật), Falcon Heavy, bệ Launch Complex 39A, Trung tâm Vũ trụ Kennedy, Florida. Giờ Đức: 13:26 (MESZ). · NASA thông cáo 26-071, 30/08/2026 (đã đọc), https://www.nasa.gov/news-release/nasas-dark-universe-seeking-nancy-grace-roman-space-telescope-launches/ ; MPG 26/08/2026 bản Đức "um 13:26"; Wikipedia: 11:26:04 UTC.
- **F49** · Tàu tách khỏi tên lửa 31 phút sau phóng. · NASA 30/08/2026 (đã đọc): "separating from the observatory 31 minutes into the flight".
- **F50** · Đích: điểm Lagrange L2 Mặt Trời - Trái Đất, khoảng 1 triệu dặm (≈ 1,6 triệu km, quy đổi) từ Trái Đất; hành trình và chạy thử khoảng 3 tháng. · NASA 30/08/2026 (đã đọc): "about one million miles from Earth"; "a three-month, million-mile journey"; "three-month commissioning period". · Lời đọc: "rund 1,6 Millionen Kilometer". Ngày tới L2 (10/2026 trong raw) chưa kiểm: không dùng.
- **F51** · Sứ mệnh chính 5 năm. · NASA blog 30/08/2026 (đã đọc): "the five-year mission". · một nguồn. "Nhiên liệu đủ 10 năm" trong raw: chưa kiểm, không dùng.
- **F52** · Falcon Heavy 27 động cơ Merlin, hơn 5 triệu pound lực đẩy. · NASA blog 30/08/2026 (đã đọc). Lời đọc đổi sang hệ mét nếu dùng (≈ 22.000 kN, quy đổi; kiểm lại trước khi dùng).
- **F53** · Lời phóng: Jared Isaacman (Administrator NASA): "Roman is exactly the kind of success story we want to see across NASA"; Julie McEnery (nhà khoa học cấp cao dự án, Goddard): "We've never been able to view the universe with eyes like Roman's before". · NASA 30/08/2026 (đã đọc).
- **F54** · Mốc tách tầng đẩy phụ T+2:24: **không có ở trang NASA đã đọc** (blog chỉ ghi tầng đẩy tách rồi tắt máy "khoảng hai phút sau"). KHÔNG DÙNG con số 2:24.

## I. Bộ ảnh đầu tiên 07/12/2026 (điểm kiểm chéo 7)
- **F55** · Thứ Hai 07/12/2026, NASA công bố 7 ảnh đầu tiên tại hội nghị thường niên AGU ở San Francisco. · NASA thông cáo 26-101 (đã đọc): "Seven new views…"; "unveiled Monday at the American Geophysical Union Annual Meeting in San Francisco", https://www.nasa.gov/news-release/nasa-releases-first-images-from-nancy-grace-roman-space-telescope/ ; trang https://science.nasa.gov/mission/roman-space-telescope/first-images/ (đã đọc): "seven images".
- **F56** · Ảnh lớn nhất hơn 10 tỷ điểm ảnh. · NASA 07/12/2026 (đã đọc): "the largest of which contains more than 10 billion pixels"; trang First Images: "10 gigapixels".
- **F57** · Ảnh tâm Ngân Hà: 300 triệu sao, ghép 28 trường nhìn. · NASA 07/12/2026 + trang First Images (đã đọc). Planetary Society (Asa Stahl, 07/12/2026) ghi "20" trường nhìn: lệch, ưu tiên NASA (28).
- **F58** · Tinh vân Carina: khảm nhỏ trong 9 giờ; kính trước đây cần hơn một tháng để phủ vùng rộng như vậy ở độ phân giải tương tự; ảnh "billion-pixel" (Planetary: 1,3 tỷ). · NASA (đã đọc).
- **F59** · Đám mây Magellan Lớn: khoảng 28 giờ, cả 8 bộ lọc, 2,5 terabyte dữ liệu. · NASA (đã đọc).
- **F60** · Tinh vân Orion: ghép 8 trường nhìn, chụp trong 10 giờ. · NASA (đã đọc). Planetary ghi 11 giờ: ưu tiên NASA.
- **F61** · Cụm thiên hà Abell 3128: vài trăm thành viên, cách khoảng 800 triệu năm ánh sáng; ảnh duy nhất có kèm quang phổ. · NASA (đã đọc).
- **F62** · Fornax A: hai thiên hà cách khoảng 65 triệu năm ánh sáng. · NASA (đã đọc). Tên NGC 1316/1317 và "vỏ sao" trong raw chưa kiểm.
- **F63** · Beta Carinae (coronagraph): chọn vì sáng, giúp tăng tốc việc xóa ánh sao, và không có hành tinh đã biết làm rối phép thử đầu tiên. · NASA (đã đọc): "because its brightness speeds up the process of removing starlight"; "it has no known planets to complicate this first test".
- **F64** · Lời Isaacman (Administrator NASA) 07/12/2026: "The Roman team built something extraordinary, and these initial images are the first proof of what it can do". Lời Nicky Fox (associate administrator, Science Mission Directorate): "Roman's images remind us that humanity's greatest journeys begin with a simple desire to understand our universe" (raw có thêm "and our place in it": chưa thấy ở bản đã đọc, chỉ dùng tới "universe"). · NASA 07/12/2026 (đã đọc).
- **F65** · Từ phóng tới công bố ảnh: 99 ngày (30/08 → 07/12/2026, tính tay).
- **F66** · Hoạt động khoa học chính thức dự kiến bắt đầu đầu năm 2027: chỉ thấy qua tóm tắt máy tìm, chưa rõ nguồn. KHÔNG DÙNG khi chưa kiểm.
- **F67** · Roman và Euclid (ESA) phối hợp; Euclid điều khiển từ ESOC Darmstadt: chưa đọc nguồn phiên này (Planetary 07/12/2026 không nhắc Euclid). KHÔNG DÙNG khi chưa thêm nguồn ESA.
- **F68** · 1,37 TB/ngày, 20 PB, dữ liệu mở ngay: chỉ có trong raw, chưa kiểm. KHÔNG DÙNG khi chưa kiểm.

## J. Bối cảnh WFIRST
- **F69** · WFIRST (Wide-Field Infrared Survey Telescope) là tên cũ; Astro2010 xếp ưu tiên số 1; thiết kế ban đầu gương nhỏ hơn (1,3-1,5 m trong raw). · Chỉ Wikipedia qua raw, **chưa đọc nguyên văn**. Tên cũ WFIRST có nguồn NASA 20/05/2020 (F38). Phần "ưu tiên số 1" và cỡ gương cũ phải kiểm trước khi dùng.

## K. Người nói trong tiếng gốc (theo `oton.yaml`, đã kiểm người nói ở bước `tu-lieu`)
- **F70** · Jackie Townsend, quản lý dự án Roman, L-30 Briefing GSFC 29/07/2026 (o03). Shawn Domagal-Goldman, NASA Astrophysics, L-30 Briefing 29/07/2026 trả lời câu hỏi về chiếc gương thứ hai: "no current plans that NASA has that I'm aware of" (o04) và AGU 07/12/2026 (o06). Julie McEnery, Science Briefing KSC 29/08/2026 (o05) và L-30 Briefing 29/07/2026 (o02). Jared Isaacman, AGU 07/12/2026 (o01). · `oton.yaml` speaker_checked.
- **F71** · Michael Moore là "acting deputy director of astrophysics" của NASA năm 2012 (F12). Lời đọc (bang-phu lượt 2, 2026-12-10, bỏ tên vì không có hình hợp lệ của ông): „Ein Verantwortlicher der NASA-Astrophysik sagt damals der New York Times“.

- **F72** · Chi tiết chuẩn bị phóng không có số trong lời đọc (lau pin mặt trời, gắn tấm bảng tưởng niệm, đóng vào chụp mũi, chở ra bệ): theo tên tư liệu NASA trong `footage.yaml` (F09 Encapsulation 21/08/2026, F13/F22 Plaque Install 27/07/2026, F56/F57 Solar Array Cleaning 07/2026, F07/F08 Transport PHSF to LC-39A). Falcon Heavy gồm ba thân tầng một đặt cạnh nhau (kiến thức chung, khớp F52: 27 động cơ = 3 × 9). L2: Mặt Trời, Trái Đất, Mặt Trăng luôn ở cùng một phía, giữ khí cụ lạnh và ổn định; Webb cũng ở L2 (kiến thức chung, chưa dẫn trang; bước sửa kịch bản thêm link NASA nếu người chấm hỏi).

## Đính chính raw.md (không dùng bản raw ở các điểm này)
| Raw ghi | Nguồn đã đọc | Xử lý |
|---|---|---|
| MPIA "đối tác trực tiếp duy nhất của Đức" | MPG: "a direct partner of NASA and JPL in the CGI project" | bỏ "duy nhất" |
| Krause: „technisch anspruchsvollste Gerät …“ | MPG: „das anspruchsvollste optische Beobachtungsinstrument …“ | dùng bản MPG (F31) |
| Tách tầng đẩy phụ T+2:24, trích NASA | không có ở trang NASA đã đọc | bỏ |
| Chi phí vòng đời 4,3 tỷ USD | SciAm 2025: 3,5 tỷ; Wikipedia: trần 3,934 tỷ (2020) | dùng 3,5 tỷ (F46) |
| "shoot it through the head" của "quan chức/nhà khoa học cấp cao" | cựu quan chức chính phủ giấu tên | F44 |
| "điều kiện duy nhất" của NRO | Wikipedia chỉ nói quan sát Trái Đất bị loại trừ | F09 |
| L2 "1,5 triệu km" | NASA: "about one million miles" ≈ 1,6 triệu km | F50 |
| Quốc hội khôi phục FY2026 | chưa có nguồn đã đọc; Wikipedia (tóm tắt) nói bản sửa 31/05/2025 bỏ việc hủy | F45 |
| Các câu trích Spergel, Roman (AIP, SVS), "What lady…" | không xác minh được | KHÔNG DÙNG |
| f/24 Hubble, TMA, ESA "EMCCD", Euclid/ESOC, 1,37 TB/ngày, 10 năm nhiên liệu, tới L2 tháng 10/2026 | chưa đọc nguồn | KHÔNG DÙNG khi chưa kiểm |

## Thực thể
<!-- bang-phu 2026-12-10: thêm "- " đầu dòng để coverage.py đọc được; tên viết đúng như trong lời Đức (bỏ phần ngoặc giải thích). -->
- Nancy Grace Roman | người
- Nancy Grace Roman Space Telescope | tàu/kính
- Roman-Weltraumteleskop | tàu/kính (cách gọi trong lời đọc)
- WFIRST | tên cũ của kính
- Hubble | kính
- National Reconnaissance Office | tổ chức
- NRO | tổ chức (viết tắt trong lời đọc)
- NASA | tổ chức
- Goddard | nơi
- JPL | tổ chức
- ITT Exelis | công ty
- Rochester | nơi
- KH-11 | chương trình vệ tinh (chỉ ở dạng "Analysten vermuten")
- Future Imagery Architecture | chương trình (chỉ ở dạng "Analysten vermuten")
- CGI | khí cụ (Koronagraph)
- Precision Alignment Mechanisms | thiết bị
- Max-Planck-Institut für Astronomie | tổ chức
- Heidelberg | nơi
- von Hoerner & Sulger | công ty
- Schwetzingen | nơi
- Oliver Krause | người
- ESA | tổ chức
- New Norcia | nơi
- Falcon Heavy | tên lửa
- SpaceX | công ty
- Startrampe 39A | nơi
- Kennedy Space Center | nơi
- L2 | nơi (Lagrange-Punkt)
- American Geophysical Union | tổ chức
- San Francisco | nơi
- Jim Bridenstine | người
- Jared Isaacman | người
- Nicky Fox | người
- Julie McEnery | người
- Jackie Townsend | người
- Shawn Domagal-Goldman | người
- Michael Moore | người
- Planetary Society | tổ chức
- Carina-Nebel | thiên thể
- Große Magellansche Wolke | thiên thể
- Orionnebel | thiên thể
- Abell 3128 | thiên thể
- Fornax A | thiên thể
- Beta Carinae | thiên thể
- Milchstraße | thiên thể
- HiRISE | khí cụ
- Mars Reconnaissance Orbiter | tàu
- Scientific American | báo

