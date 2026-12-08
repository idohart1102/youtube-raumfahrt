# Gói phiên Opus: bang-phu · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **13,149 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 188 |  |
| Kịch bản | 7,600 |  |
| Danh mục cảnh tóm tắt theo nguồn | 898 |  |
| Tư liệu tóm tắt | 1,129 |  |
| Ứng viên hình mở | 176 |  |
| Bảng phủ hiện tại | 2,103 |  |
| Thực thể (facts.md) | 1,055 |  |

## Đề đã duyệt
- topic: Luca Parmitano – EVA-23 am 16. Juli 2013: Wasser im Raumanzug an der ISS
- angle: Echtzeit-Notfall im Weltall: 1,5 Liter Kühlwasser im Helm bei Schwerelosigkeit, Blindflug im Schatten der Erde und die übersehene Warnung von EVA-22 (NASA MIB 2014)
- length_group: 22-26
- skin: raumzeugen
- title_approved: An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser
- title_approved_by: Sếp, 2026-12-08, qua MrBeast (ngoại lệ ngoài bảng K1-K10, tiền lệ E003/E006)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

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


## Danh mục cảnh tóm tắt theo nguồn
F01 0:00: Phi hành gia mặc đồ bảo hộ trắng làm việc bên; Phi hành gia mặc đồ bảo hộ trắng di chuyển bê; phi hành gia mặc đồ bảo hộ trắng thao tác bên
F01 1:00: phi hành gia mặc đồ bảo hộ trắng di chuyển dọ; phi hành gia mặc đồ bảo hộ trắng bám trên cấu; thân mô-đun tàu vũ trụ với dây cáp, thiết bị 
F01 2:00: phi hành gia mặc đồ bảo hộ, mũ và dây cáp thi; phi hành gia mặc đồ bảo hộ thao tác với thiết; phi hành gia mặc đồ bảo hộ thao tác với dây c
F01 3:00: phi hành gia mặc đồ bảo hộ và cụm dây cáp, th; cụm ống dẫn, dây cáp và cơ cấu kim loại; ống dẫn màu trắng, dây cáp và tay áo phi hành
F01 4:00: tay đeo găng phi hành gia thao tác với đầu nố; cận cảnh bàn tay đeo găng phi hành gia thao t; cánh tay phi hành gia đưa lên bề mặt trắng củ
F01 5:00: găng tay và cánh tay phi hành gia mặc đồ trắn; bề mặt thân tàu vũ trụ với kết cấu kim loại v; các nhân viên ngồi và đứng làm việc bên dãy b
F01 6:00: nhân viên làm việc bên dãy bàn điều khiển, mộ; nhân viên trao đổi tại bàn điều khiển, một ng; người áo hồng và người tóc vàng lơ lửng không
F01 7:00: phi hành gia áo xanh che tiền cảnh, phía sau ; nhóm phi hành gia lơ lửng thao tác với bộ đồ ; nữ phi hành gia tóc bay và đồng đội kiểm tra 
F01 8:00: phi hành gia áo xanh kéo gần bộ phận bộ đồ vũ; cận tay phi hành gia cầm bộ phận đồ vũ trụ tr; nhóm phi hành gia thao tác với bộ đồ vũ trụ t
F03 0:00: Cánh tay rô-bốt và cấu trúc trạm vũ trụ ngoài; Đôi tay đeo găng của phi hành gia đang thao t
F03 1:00: Phi hành gia đeo găng tay thao tác trên thiết; Cánh tay rô-bốt và cấu trúc trạm vũ trụ trong; Cánh tay và bàn tay đeo găng của phi hành gia
F04 0:00: Đồ họa tiêu đề mở đầu chương trình của NASA; Thiết bị và bộ đồ du hành vũ trụ bên trong kh
F04 1:00: tàu vũ trụ 3D bay về phía hành tinh xanh
F04 2:00: người đàn ông dùng laptop cạnh màn hình thuyế; nhiều người ngồi làm việc với laptop quanh bà; người đàn ông ngồi nhìn hai màn hình lớn
F04 3:00: tên lửa thon dài bay thẳng đứng lên bầu trời; nhóm người ngồi quanh bàn điều khiển theo dõi; thân tên lửa hình trụ dài màu đen và nhóm kỹ 
F04 4:00: phi hành gia cầm dây trong khoang tàu vũ trụ; phi hành gia trong khoang tàu vũ trụ có ánh s; phi hành gia trong khoang tàu vũ trụ
F05 0:00: Người đàn ông mặc áo polo đen đang trả lời ph
F05 2:00: Người đàn ông mặc áo polo đen trả lời phỏng v
F05 4:00: Người đàn ông mặc áo polo đen trả lời phỏng v
F05 5:00: Phụ nữ tóc vàng mặc áo polo đen đang trả lời 
F05 6:00: Nữ nhân vật mặc áo đen trả lời phỏng vấn
F09 0:00: Người đàn ông trọc đầu mặc áo đen trả lời phỏ

## Tư liệu tóm tắt
| Mã | Tên | Năm | Loại | Giấy phép |
|---|---|---|---|---|
| F01 | Space Station Spacewalk Ended Early for Malfunction (EVA-23) | 2013 | video | Public Domain (NASA) |
| F03 | Grab Bag of Tasks Performed During ISS Spacewalk (EVA-22) | 2013 | video | Public Domain (NASA) |
| F04 | A Leaky Spacewalk on This Week @NASA | 2013 | video | Public Domain (NASA) |
| F05 | Expedition 36 Crew Profile | 2013 | video | Public Domain (NASA) |
| F09 | Expedition 36 Flight Engineer Luca Parmitano | 2013 | video | Public Domain (NASA) |
| F10 | Spacewalk and Suit Testing in the Neutral Buoyancy Lab | 2013 | video | Public Domain (NASA) |
| F02 | NASA Managers Brief Media on Spacewalk Leak (July 16, 2013) | 2013 | video | Public Domain (NASA) |
| F06 | Luca Parmitano Discusses First Spacewalk EVA-22 (July 12, 20 | 2013 | video | Public Domain (NASA) |
| F11 | Expedition 36/37 Soyuz TMA-09M Moves to Launch Pad (May 2013 | 2013 | video | Public Domain (NASA) |
| F12 | ISS Astronauts Discuss EVA-23 with Media (July 25, 2013) | 2013 | video | Public Domain (NASA) |
| I01 | ISS036-E-020862: EVA-23 Spacewalk July 16 2013 | 2013 | image | Public Domain (NASA) |
| I02 | ISS036-E-019558: EVA-23 Camera 1 July 16 2013 | 2013 | image | Public Domain (NASA) |
| I03 | ISS036-E-019555: EVA-23 Camera 1 July 16 2013 | 2013 | image | Public Domain (NASA) |
| I04 | ISS036-E-019660: EVA-23 Camera 2 July 16 2013 | 2013 | image | Public Domain (NASA) |
| I05 | ISS036-E-016625: EVA-22 Parmitano July 9 2013 | 2013 | image | Public Domain (NASA) |
| I06 | ISS036-E-016781: EVA-22 Cassidy July 9 2013 | 2013 | image | Public Domain (NASA) |
| I07 | ISS036-E-016704: Luca Parmitano EVA-22 Spacewalk Selfie July | 2013 | image | Public Domain (NASA) |
| I08 | ISS036-E-038552: Quest Airlock with Malfunctioning EMU 3011 | 2013 | image | Public Domain (NASA) |
| I09 | ISS036-E-038556: Quest Airlock EMU 3011 Inspection | 2013 | image | Public Domain (NASA) |
| I10 | ISS036-E-027931: Chris Cassidy Working EMU Loop Scrub | 2013 | image | Public Domain (NASA) |
| I11 | ISS036-E-014852: Luca Parmitano at Work in Quest Airlock | 2013 | image | Public Domain (NASA) |
| I12 | ISS036-E-017843: Karen Nyberg in Quest Airlock | 2013 | image | Public Domain (NASA) |
| I13 | ISS036-E-005771: Luca Parmitano in ISS Cupola | 2013 | image | Public Domain (NASA) |
| I14 | JSC2013-E-007948: Luca Parmitano Official Portrait in EMU | 2013 | image | Public Domain (NASA) |
| I15 | JSC2013-E-013362: Chris Cassidy Official Portrait | 2013 | image | Public Domain (NASA) |
| I16 | JSC2012-E-238484: Karen Nyberg Official Portrait | 2012 | image | Public Domain (NASA) |
| I17 | JSC2013-E-013363: Pavel Vinogradov Official Portrait | 2013 | image | Public Domain (NASA) |
| D01 | NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion | 2014 | doc | Public Domain (NASA) |
| D02 | NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA | 2014 | doc | Public Domain (NASA) |
| D03 | NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life | 2014 | doc | Public Domain (NASA) |
| D04 | NASA MIB 2014 Page 62: EMU 3011 Fan Pump Separator Inspectio | 2014 | doc | Public Domain (NASA) |

## Ứng viên hình mở
# Ứng viên hình mở: cảnh mở là hình ấn tượng nhất, có tính hook nhất; chuyển cảnh đầu trong giây 5-8 (Sếp chốt 2026-12-06). Opus lập ở bước kịch bản (B3), 8-12 ứng viên:
# cảnh danh mục có điểm "dep" cao, ảnh tĩnh, hoặc khung minh họa. GPT 6.2 sol xếp hạng: gpt_review.py hook <mã> → qa/hook_rank.json.
# Tiêu chí: nét, bố cục mạnh, sức gợi đúng chuyện, không chữ phim gốc, không cảnh tử nạn (luật cứng 5).
candidates:
  # - {id: h1, src: F05, in: 255.0, dur: 4, note: "Thor rời bệ ban đêm"}


## Bảng phủ hiện tại
# Bảng phủ tư liệu theo đoạn lời (E007)
Tư liệu: `F05 7:15-7:45; F01 1:02-1:10` hoặc `I02`. Loại: đúng / đứng thay / thiếu. Cách điền: đầu file `core/scripts/coverage.py`.

| Đoạn | Lời (đầu đoạn) | Tư liệu | Loại | Ghi chú |
|---|---|---|---|---|
| ch00_1 | Kaltes Wasser kriecht über den Hinterkopf von Luca Parmitano. Er hängt… |  |  |  |
| ch00_2 | Rund anderthalb Liter dringen an diesem Tag in seinen Anzug. So viel, … |  |  |  |
| ch00_3 | Ein Astronaut, beinahe ertrunken, an der ISS. Und Parmitano hat recht.… |  |  |  |
| ch01_1 | Auf der Erde wäre so ein Leck lästig, aber harmlos. Das Wasser würde n… |  |  |  |
| ch01_2 | Dort hält sich Wasser an allem fest, was es berührt. Die Kraft dahinte… |  |  |  |
| ch01_3 | Und wegwischen? Unmöglich. Zwischen Gesicht und Hand liegt ein Visier.… |  |  |  |
| ch01_4 | Dieser Tag stellt also zwei Fragen. Wie kann ein Mensch an der Raumsta… |  |  |  |
| ch02_1 | Luca Parmitano ist an diesem Julitag 36 Jahre alt. Er stammt aus Pater… |  |  |  |
| ch02_2 | Im Europäischen Astronautenzentrum in Köln-Porz, auf dem Gelände des D… |  |  |  |
| ch02_3 | In Köln steht auch ein Becken, in dem Arbeiten außerhalb der Station u… |  |  |  |
| ch02_4 | Am 28. Mai 2013 startet er mit Sojus TMA-09M von Baikonur zur ISS. Sei… |  |  |  |
| ch02_5 | Sein Partner für die Arbeit draußen ist Chris Cassidy von der NASA, 43… |  |  |  |
| ch02_6 | Am 9. Juli 2013 steigen die beiden aus. Sechs Stunden und sieben Minut… |  |  |  |
| ch02_7 | Eine Erklärung ist schnell gefunden. Sieben Tage später steigt er wied… |  |  |  |
| ch03_1 | Dienstag, 16. Juli 2013. Um 11:57 Uhr Weltzeit schalten Cassidy und Pa… |  |  |  |
| ch03_2 | In Minute 44 kommt der Funkspruch, den ihr am Anfang gehört habt. Wass… |  |  |  |
| ch03_3 | Wie beim letzten Mal. Er meint den 9. Juli, den nassen Kopf nach dem e… |  |  |  |
| ch03_4 | Cassidy arbeitet sich zu ihm hinüber und schaut durch das Visier. Er s… |  |  |  |
| ch03_5 | Es ist kein Schweiß. Das Wasser fühlt sich kalt an. Es schmeckt seltsa… |  |  |  |
| ch03_6 | Unter dem Anzug trägt jeder Astronaut ein enges Gewebe mit dünnen Schl… |  |  |  |
| ch03_7 | Um 13:02 Uhr meldet er, dass das Wasser weiter steigt. Der Beutel ist … |  |  |  |
| ch03_8 | Seit der ersten Meldung sind 24 Minuten vergangen. Um 13:05 Uhr fällt … |  |  |  |
| ch04_1 | Die Entscheidung trifft Flugdirektor David Korth. Am Mikrofon sitzt de… |  |  |  |
| ch04_2 | Im Funk klingt das nach Abbruch. Im Regelwerk der NASA ist es ein best… |  |  |  |
| ch04_3 | Warum geht Parmitano ausgerechnet jetzt allein zurück? Genau deshalb. … |  |  |  |
| ch04_4 | Um 13:06 Uhr macht sich Parmitano auf den Weg. Er hangelt sich an den … |  |  |  |
| ch04_5 | Dazu kommt etwas, das sich nicht verschieben lässt. Die ISS rast mit r… |  |  |  |
| ch05_1 | Im Erdschatten wird es draußen schlagartig dunkel. Auf dem Rückweg dre… |  |  |  |
| ch05_2 | „Als ich mich kopfüber drehe, passieren zwei Dinge. Die Sonne geht unt… |  |  |  |
| ch05_3 | Die Augen sind nutzlos. Die Ohren fast taub. Der Funk ist kaum noch da… |  |  |  |
| ch05_4 | Wie findet ein Mann zurück, der nichts sieht und kaum noch etwas hört?… |  |  |  |
| ch05_5 | Stattdessen hält er sich an das, was er fühlen kann. Seine Sicherungsl… |  |  |  |
| ch05_6 | Stück für Stück tastet er sich vorwärts. Er erreicht die Luftschleuse … |  |  |  |
| ch06_1 | Um 13:26 Uhr ist Cassidy da. Er schließt die Außenluke und verriegelt … |  |  |  |
| ch06_2 | Um 13:29 Uhr beginnt der Druckausgleich. Mit diesem Moment endet der A… |  |  |  |
| ch06_3 | In der engen Kammer kann Parmitano weder sprechen noch hören. Er bleib… |  |  |  |
| ch06_4 | Cassidy schaut durch das Visier und meldet nach Houston: „Er sieht ele… |  |  |  |
| ch06_5 | Ein Astronaut, gerettet. Ein Anzug mit einem seltsamen Defekt. Es sieh… |  |  |  |
| ch07_1 | War das wirklich das erste Mal? Die Antwort liegt sieben Tage zurück, … |  |  |  |
| ch07_2 | Erinnert ihr euch an seinen ersten Funkspruch? „Ich glaube nicht, dass… |  |  |  |
| ch07_3 | Nach dem 9. Juli gibt es keine offizielle Untersuchung der Anomalie. N… |  |  |  |
| ch07_4 | Im Untersuchungsbericht steht später ein nüchterner Satz. Der Vorfall … |  |  |  |
| ch08_1 | Das verdächtige Bauteil geht zurück zur Erde, ins Labor. Es sitzt im R… |  |  |  |
| ch08_2 | Sie bläst Atemluft durch den Anzug. Sie pumpt das Kühlwasser. Und sie … |  |  |  |
| ch08_3 | Acht solcher Löcher hat die Trommel. Jedes misst 0,7 Millimeter, so dü… |  |  |  |
| ch08_4 | Bleibt die Frage, woher das Silikat kommt. Die Spur führt zu einem Ion… |  |  |  |
| ch08_5 | Der Fehler kam nicht aus dem All. Er kam aus einem Filter, vorbereitet… |  |  |  |
| ch09_1 | Die NASA stuft den Vorfall als „High Visibility Close Call“ ein, als b… |  |  |  |
| ch09_2 | Einer der Befunde trägt einen sperrigen Namen: Normalisierung von Abwe… |  |  |  |
| ch09_3 | Nach dem 9. Juli nahm das Team die einfachste Erklärung, ohne sie gege… |  |  |  |
| ch09_4 | Der Begriff der Normalisierung tauchte schon in den Untersuchungen zu … |  |  |  |
| ch09_5 | Die sichtbarste Folge passt in jeden Helm. Zwei neue Teile. Ein saugfä… |  |  |  |
| ch09_6 | Zum ersten Mal sind die beiden Teile im Dezember 2013 draußen. Rick Ma… |  |  |  |
| ch09_7 | Am 7. Oktober 2014 steigt ein Mann aus Parmitanos Kölner Jahrgang aus.… |  |  |  |
| ch10_1 | Ganz verschwunden ist das Wasser damit nicht. Am 15. Januar 2016 ist T… |  |  |  |
| ch10_2 | Am 23. März 2022 trifft es einen Deutschen. Matthias Maurer, 52 Jahre … |  |  |  |
| ch10_3 | Diese Anzüge stammen im Kern aus der Zeit des Space Shuttle. Ihre Kons… |  |  |  |
| ch10_4 | Auch die Kabel von jenem Julitag mussten warten. Nauka, das russische … |  |  |  |
| ch10_5 | Und Luca Parmitano? Im November 2013 landet er wieder auf der Erde. Er… |  |  |  |
| ch10_6 | Zurück in den Juli 2013. Ein Mann hängt im Dunkeln an einer Leine, Was… |  |  |  |


## Thực thể (facts.md)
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
