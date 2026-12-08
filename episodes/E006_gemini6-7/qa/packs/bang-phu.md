# Gói phiên Opus: bang-phu · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **19,342 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 232 |  |
| Kịch bản | 6,907 |  |
| Danh mục cảnh tóm tắt theo nguồn | 1,729 |  |
| Tư liệu tóm tắt | 1,629 |  |
| Ứng viên hình mở | 874 |  |
| Bảng phủ hiện tại | 7,599 |  |
| Thực thể (facts.md) | 372 |  |

## Đề đã duyệt
- topic: Gemini 6A và 7 (12-16/12/1965): động cơ Titan II tắt trên bệ sau đánh lửa, Wally Schirra không kéo ghế phóng; nắp nhựa bỏ quên; 3 ngày sau gặp Gemini 7 cách 30 cm; Borman và Lovell 14 ngày trong khoang
- angle: Tắt máy trên bệ 1,2 giây, quyết định không kéo ghế phóng, nắp nhựa bỏ quên và cuộc gặp 30 cm trên quỹ đạo
- length_group: 15-20
- skin: raumzeugen
- title_approved: Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet
- title_approved_by: Sếp, 2026-12-08, duyệt trực tiếp PA3 (vidIQ 81, ngoại lệ ngoài bảng K & không tên sứ mệnh; đưa Gemini 6 vào thumbnail/mô tả/thẻ)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Kịch bản
# E006 Skript (Deutsch)
<!-- Phần trên dòng --- là ghi chú cho người làm (sổ tay A.11), máy không đọc. -->
- Opus 5.5 High, phiên `viet-kich-ban` lượt 1 (2026-12-08). Mọi số, ngày, lời trích trỏ về `facts.md` (mã F..); lời trích tiếng Anh dịch sang tiếng Đức, luôn gắn tên người nói (trừ F53: không gắn tên).
- Kiểu cấu trúc (A.6): K1 mở giữa biến cố rồi lùi lại (E005 K2). Biến cố ở hook (giây đầu), kể đầy đủ ở chương 3 (~38-50%), lật ở chương 4 (lỗi kép), đỉnh cảm xúc ở chương 5 (30 cm).
- Tiêu đề (Sếp duyệt 2026-12-08): „Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet“. „Gemini 6“ + Schirra + Stafford trong ~15 giây đầu; „eins Komma zwei Sekunden“ ở ~35 giây; vòng D + câu hỏi „Zieht er?“ ở ~55 giây; Gemini 7 và câu hỏi tiêu đề ở ~1:10; trả lời ở chương 3 (~42%, khối „Erstens / Zweitens / Drittens“).
- Thang câu hỏi:
  1. (hook) Schirra có kéo vòng D khi đồng hồ nói „Start“ mà cơ thể nói „đứng yên“ không, và vì sao một cú kéo có thể làm NASA mất cuộc gặp đầu tiên? → trả lời ở chương 3.
  2. (ch1-2) Làm sao một tàu có người lái thành „mục tiêu“, và có kịp phóng từ cùng một bệ trong lúc Gemini 7 còn bay không?
  3. (ch3-4) Có thật chỉ vì một phích cắm? → lật: lỗi kép, nắp nhựa từ Baltimore.
  4. (ch5-6) Lên được rồi thì hai tàu sát nhau tới đâu, và người ta làm gì ở khoảng cách đó?
- Cài trước → trả sau:
  - #1 Đồng hồ buồng lái chạy dù tên lửa đứng yên (hook) → trả ở ch3 (vì sao luật đòi kéo) và ch4 (chính phích cắm tạo ra tình huống ghế phóng) → kết (ch7).
  - #2 Wendt, người Berlin, đội của ông đóng khoang (ch1) → „Wendt schließt die Luken… wird sie wieder öffnen“ (cuối ch2) → Wendt mở cửa lúc 11:33 (ch3) → Schirra đòi Wendt cho Apollo 7 (ch7).
  - #3 Chữ „Liftoff“ đúng ngày 4/12 (o01, ch2) → ngày 12/12 Al Bean không hô (ch3).
- Kết thúc giả: 1 rõ (cuối ch3, „Nur ein Stecker“), 1 ngắt nhẹ (cuối ch4).
- Gỡ huyền thoại: „phích cắm đã cứu mạng“ (Stafford 1997, F40) đặt cạnh trình tự NASA (F39); kể cả hai, kỹ thuật theo NASA.
- Điều mới so với video tiếng Đức: lỗi kép (phích cắm + nắp nhựa Baltimore, gương soi); Al Bean không hô „Liftoff“; nguy cơ cháy khoang oxy nguyên chất theo Stafford (ghế chỉ thử ở China Lake với nitơ); chính phích cắm tạo ra tình huống ghế phóng; 30 cm.
- Góc DACH: Guenter Wendt, Berlin (ch1 ~2:00, ch2, ch3, ch7; không nhắc quá khứ chiến tranh); VW Käfer (lời ví của Borman, ch2); Hohner „Little Lady“, hãng ở Trossingen (ch6).
- Tiếng gốc: o01 (~4,0 phút, ch2, đếm ngược Gemini 7), o02 (~14,6 phút, ch5, Lovell), o03 (~17,9 phút, ch6, kỷ lục). Mỗi phần ba có một đoạn; thêm biên bản gỡ băng GT06 và phỏng vấn 1997 làm nhân chứng ở ch3-ch5.
- Minh họa / sa bàn cần cho bảng phủ: (a) hook ~0:20-0:45: Titan II trên bệ, phích cắm đuôi, dòng thời gian 0 → 1,2 s, đồng hồ buồng lái chạy, động cơ tắt (sa bàn có chiều sâu trước 2:00); (b) hook ~0:45-0:55 + ch3: vòng D và ghế phóng chỉ sơ đồ (dựa I14/I15), không cảnh ghế bắn ra như thật; (c) ch4: máy sinh khí động cơ số 2, nắp nhựa ở cổng chất oxy hóa, gương soi dưới đáy thùng; (d) ch5: quỹ đạo rượt đuổi đường trong/đường ngoài, rund 2.000 km → rund 400 km (radar) → knapp 40 m → 30 cm.
- Từ điển phát âm cần xem: „Pad Leader“, „Liftoff“, „Little Lady“, „Spirit of ’76“, „BEAT ARMY“, „Carnarvon“, „Aerojet“, „Roughing It“, „Drums along the Mohawk“.
- Không câu báo AI. Không chữ nguồn trên hình. Không cảnh cháy Apollo 1.
- Thí nghiệm (hiến pháp Điều 6): không.

---
Sonntag, 12. Dezember 1965.
Cape Kennedy, Florida, Startrampe 19.
Dort steht eine Titan II mit hundertsechsunddreißig Tonnen Treibstoff.
Ganz oben sitzen zwei Männer in einer Kapsel namens Gemini 6.
Wally Schirra, der Kommandant.
Tom Stafford, sein Pilot.
Um neun Uhr vierundfünfzig zünden die Triebwerke.

Unten am Heck der Rakete steckt ein Stecker.
Er verbindet die Rakete mit der Rampe.
Hebt die Rakete ab, reißt sie ihn heraus.
Erst dann soll im Cockpit eine Uhr anlaufen.
Die Uhr bedeutet: Wir fliegen.

Doch an diesem Morgen fällt der Stecker zu früh.
Eins Komma zwei Sekunden nach der Zündung.
Die Rakete hat nicht abgehoben.
Die Uhr im Cockpit läuft trotzdem.
Und fast im selben Moment verstummen die Triebwerke.

Im Cockpit gibt es einen Griff, einen Ring in der Form eines D.
Ein Zug daran, und beide Schleudersitze feuern.
Nach den Regeln muss Schirra jetzt ziehen.
Die Uhr sagt: Start.
Sein Körper sagt etwas anderes.
Zieht er?

[PAUSE 1.2s]

Über den beiden, im Orbit, kreist seit acht Tagen Gemini 7.
An Bord: Frank Borman und Jim Lovell.
Gemini 6 soll sie einholen.
Es wäre das erste Treffen zweier bemannter Raumschiffe im All.
Warum hätte ein einziger Zug an diesem Ring die NASA genau dieses Treffen kosten können?
Um das zu verstehen, gehen wir knapp sieben Wochen zurück.
Zu einem Ziel, das vom Himmel verschwindet.

[KAPITEL: Ein Ziel verschwindet]

Montag, 25. Oktober 1965.
Auch damals sitzen Schirra und Stafford auf Rampe 19 in ihrer Kapsel.
Hineingeholfen hat ihnen ein Team, das jede Mercury- und jede Gemini-Kapsel auf der Rampe verschließt.
Sein Chef kommt aus Berlin.
Guenter Wendt, 42 Jahre alt, seit 1949 in den USA.
Er ist der Pad Leader.

Gemini 6 soll im Orbit an ein unbemanntes Ziel heranfliegen und andocken: die Agena.
Sie startet zuerst, um zehn Uhr, von einer anderen Rampe, auf einer Atlas-Rakete.
[RẼ] Die Agena trennt sich sauber.
Dann, gut sechs Minuten nach dem Start, bricht jeder Kontakt ab.
Ein Radar der Air Force verfolgt danach etwas, das wie rund fünf Teile aussieht.
Die Agena ist zerbrochen.

Knapp eine Stunde später kommt die Meldung einer Bodenstation in Australien, in Fliegersprache: „No joy.“
Kein Kontakt.
Der Countdown für Gemini 6 wird abgebrochen.
Schirra und Stafford steigen aus, ohne geflogen zu sein.

Noch am selben Tag haben zwei Manager des Kapselherstellers McDonnell eine Idee.
Wenn das Ziel fehlt, nehmt doch ein anderes.
Gemini 7 soll ohnehin bald starten, für einen Rekordflug von fast zwei Wochen.
Warum nicht Gemini 6 hinterherschicken, während Gemini 7 oben kreist?
Ein bemanntes Raumschiff als Ziel für ein zweites.

Viele halten das zuerst für zu gewagt.
[RẼ] Doch am 28. Oktober gibt das Weiße Haus in Texas den Plan bekannt.
Aus Gemini 6 wird Gemini 6A.
Die beiden Flüge bekommen einen Spitznamen: „Spirit of ’76“.
Eine Sieben und eine Sechs.

Der Haken: Beide Kapseln müssen von derselben Rampe starten.
Erst Gemini 7.
Dann, nur Tage später, Gemini 6A.

[KAPITEL: Zwei Wochen im Käfer]

Samstag, 4. Dezember 1965, am Nachmittag.
Rampe 19.
Frank Borman, 37, Kommandant.
Jim Lovell, 37, Pilot.
Vor ihnen liegen fast vierzehn Tage in einer Kapsel.
So klingt der Start in der Startkontrolle.

[O-TON o01]

[PAUSE 0.8s]

Liftoff.
Diesmal stimmt das Wort.
Acht Tage später wird es am Cape niemand aussprechen.

Wie eng es in Gemini 7 ist, beschreibt Borman später mit einem sehr deutschen Vergleich.
Die Kapsel sei kleiner gewesen als der Vordersitz eines VW Käfer.
Zwei erwachsene Männer.
Zwei Wochen.
Auf dem Raum einer Vorderbank.

Sie tragen neue, leichte Druckanzüge mit einer Haube statt eines Helms.
Nach rund 45 Stunden darf Lovell seinen als Erster ausziehen.
Nach langem Streit am Boden später auch Borman.

Unten beginnt derweil das zweite Rennen.
Schon am 5. Dezember steht dort die nächste Titan II.
Darauf kommt die Kapsel von Gemini 6A.

Guenter Wendt bekommt den Zeitplan für die Rampe.
Neun Tage, eng getaktet, vom Start der einen Kapsel bis zum Start der anderen.
Seine erste Reaktion, so überliefert es die offizielle NASA-Geschichte des Gemini-Programms: „Oh Mann, ihr seid verrückt!“

[RẼ] Doch die Teams sind schneller als geplant.
Am 9. Dezember wird der Start um einen Tag vorgezogen.
Neuer Termin: Sonntag, der 12. Dezember.
Am Morgen dieses Sonntags schließt Wendt die Luken über Schirra und Stafford.
Noch am selben Vormittag wird er sie wieder öffnen.

[KAPITEL: Eins Komma zwei Sekunden]

Neun Uhr vierundfünfzig.
Die beiden Triebwerke der ersten Stufe zünden.
In den Brennkammern baut sich Druck auf.
Eins Komma zwei Sekunden später fällt der Stecker am Heck heraus.
Für die Elektronik an Bord heißt das: Wir sind in der Luft.
Die Uhr im Cockpit springt an.

Doch die Rakete steht.
Ein Überwachungssystem bemerkt, dass etwas nicht stimmt.
Sekundenbruchteile später schaltet es die Triebwerke ab.
Es wird still auf Rampe 19.

Im Funk ist Schirras Stimme zu hören, ohne jede Aufregung.
„Der Treibstoffdruck sinkt.“
Mehr sagt er nicht.

Im Kontrollraum am Cape sitzt Al Bean, selbst Astronaut, vor einem Bildschirm.
Er sieht das untere Ende der Rakete.
Nach Staffords Erinnerung ist er der Einzige, der „Liftoff“ rufen darf.
An diesem Morgen ruft er nichts.
Er hat keine Bewegung gesehen.

Oben in der Kapsel haben Schirra und Stafford auch keine gespürt.
Stafford sagt später, sie hätten es im Hosenboden gemerkt: Wir sind nicht abgehoben.
[RẼ] Nur, die Uhr läuft.
Und nach den Regeln muss Schirra dann ziehen.
Denn eine Rakete, die auch nur ein paar Zentimeter hoch ist und dann ihre Triebwerke verliert, fällt zurück auf die Rampe.
Mit hundertsechsunddreißig Tonnen Treibstoff.

„Wenn wir wirklich abgehoben hätten und zurück auf die Rampe gesackt wären, dann gab es keine Wahl“, sagt Schirra später.
„Dann heißt es: Tod oder Schleudersitz.“

[PAUSE 1.0s]

Was also hätte ein Zug am Ring bedeutet?

Erstens für die beiden Männer.
Um weit genug von der Rakete wegzukommen, braucht ein Schleudersitz mehr als das Zwanzigfache der Erdbeschleunigung.
Selbst ein gut vorbereiteter Astronaut kann sich dabei schwer verletzen.
Stafford rechnet für sich bestenfalls mit Rückenschmerzen über Monate.

Zweitens die Luft in der Kapsel.
Sie ist reiner Sauerstoff.
Seit anderthalb Stunden sitzen die beiden darin.
Getestet wurden die Sitze nach Staffords Worten nie unter diesen Bedingungen.
Es gab Versuche in China Lake.
[RẼ] Aber dort war die Kapsel mit Stickstoff gefüllt.
Was die Bodenmannschaft im Ernstfall gesehen hätte, beschreibt Stafford 1997 so: „zwei römische Lichter“.
Was reiner Sauerstoff in einer Kapsel anrichten kann, wird die NASA bei Apollo 1 auf tragische Weise erfahren.

Drittens die Mission.
Nach dem Ausstieg per Schleudersitz wäre die Kapsel unbrauchbar gewesen.
Gemini 7 aber hat an diesem Sonntag nur noch sechs Tage im Orbit.
Mit einer unbrauchbaren Kapsel wäre in dieser Zeit wohl kein Start mehr möglich gewesen.
Ein Zug am Ring, und das erste Treffen im All hätte wohl nicht stattgefunden.

Schirra zieht nicht.
Anfang 1966 wird eine NASA-Konferenz festhalten: Die Crew hat richtig erkannt, dass ein Notausstieg nicht nötig war.

Als sich der Rauch verzogen hat, kehren Guenter Wendt und sein Team zur Kapsel zurück.
Sie warten, bis die Crew die Zündladungen der Sitze gesichert hat.
Dann öffnet Wendt die Luken, die er am Morgen geschlossen hat, und hilft den beiden heraus.
Um elf Uhr dreiunddreißig, gut anderthalb Stunden nach dem Abschalten, steigen Schirra und Stafford aus.

Vor der Presse heißt es: Ein Stecker hat sich zu früh gelöst.
In vier Tagen soll der nächste Versuch kommen.

Nur ein Stecker.
Das glauben zunächst alle.
[RẼ] Bis jemand die Kurven der Schubmessung genauer ansieht.

[KAPITEL: Der Deckel aus Baltimore]

Auf dem Papier sieht man, wie beide Triebwerke nach der Zündung Druck aufbauen.
[RẼ] Doch bei einem fällt der Schub wieder ab.
Und zwar bevor das System den Befehl zum Abschalten gibt.
Irgendetwas stimmt mit Triebwerk Nummer zwei nicht.

Ab sieben Uhr abends nehmen Ingenieure der Triebwerksfirma Aerojet das Triebwerk auseinander.
Die ganze Nacht.
Sie finden nichts.

Am nächsten Morgen, gegen neun Uhr, kommt ein Ingenieur hereingerannt.
Er hat es gefunden.
Eine Staubschutzkappe aus Kunststoff.

Sie steckt im Gasgenerator des Triebwerks.
Dieses Bauteil treibt die Pumpen an, die den Treibstoff in die Brennkammer drücken.
Die Kappe sitzt genau dort, wo der Oxidator in den Generator strömen soll.
Wie ein Daumen auf einem Gartenschlauch.
Es kommt zu wenig durch.
Das Triebwerk erreicht nie seinen vollen Schub.

Wie kommt eine Plastikkappe in eine Rakete?
Die Spur führt nach Baltimore, ins Werk der Firma Martin.
Monate zuvor wurde dort der Gasgenerator zur Reinigung ausgebaut.
Ein Arbeiter entfernt ein Rückschlagventil und setzt zum Schutz gegen Staub eine Kappe auf die Öffnung.
Beim Zusammenbau vergisst er sie.

Das Ventil sitzt oben auf dem Triebwerk, direkt unter dem Treibstofftank.
Gearbeitet wird dort mit einem Spiegel.
Und mit den Händen, nach Gefühl.

[PAUSE 1.0s]

Zwei Fehler also, die nichts miteinander zu tun haben.
Ein lockerer Stecker am Heck.
Und eine vergessene Kappe aus Baltimore.

Stafford ist sich später sicher, was das bedeutet.
„Wir hatten an diesem Morgen einen doppelten Fehler“, sagt er 1997.
Der Stecker sei einfach herausgefallen.
„Und das hat uns wirklich das Leben gerettet.“

Wenn ihr also lest, ein Stecker habe den beiden das Leben gerettet: Ganz so einfach ist es nicht.
[RẼ] Die NASA-Unterlagen lesen sich nüchterner.
Auch ohne den Stecker hätte die Kappe das System auslösen lassen.
Nur etwa eine Sekunde später.
Nach der späteren Auswertung noch bevor die Rakete die Rampe hätte verlassen dürfen.
Auf einer Konferenz 1966 heißt es: Die automatische Abschaltung hat den Start verhindert.

Der Stecker hat also nicht den Start gestoppt.
Er hat die Uhr im Cockpit anlaufen lassen.
Für diese Uhr hat er aus einer stehenden Rakete eine fliegende gemacht.
Und damit genau die Lage geschaffen, in der Schirra hätte ziehen müssen.

Ab jetzt bekommen die Gemini-Raketen einen festeren Stecker, gesichert mit einem Draht.
Der Gasgenerator wird noch am 13. Dezember gereinigt und wieder eingebaut, unbeschädigt.
Statt 96 Stunden plant das Team bis zum nächsten Start nur noch 72.

Gemini 7 kreist noch.
Der nächste Versuch: in knapp drei Tagen.

[KAPITEL: Dreißig Zentimeter]

Mittwoch, 15. Dezember 1965.
Acht Uhr siebenunddreißig.
Schirra meldet sich knapp: „Zum dritten Mal: Go.“
Diesmal hebt die Titan II ab.

Im Orbit liegt Gemini 6A rund 2.000 Kilometer hinter Gemini 7.
Um aufzuholen, fliegt Schirra eine niedrigere Bahn.
Wer weiter unten kreist, ist schneller.
Wie auf der Innenbahn im Stadion: Der Weg ist kürzer, man rückt auf.

Nach gut drei Stunden erfasst das Radar von Gemini 6A das Ziel.
Aus rund 400 Kilometern.
Nach gut fünf Stunden sieht Schirra vor sich einen hellen Punkt.
Ein Stern oder Gemini 7?
Stafford tippt auf Sirius.
Es ist Gemini 7, die Kapsel spiegelt die Sonne, aus rund hundert Kilometern.

Gegen halb drei Uhr nachmittags Florida-Zeit ist es geschafft.
Die beiden Kapseln stehen knapp 40 Meter voneinander entfernt.
Still.
Keine Bewegung mehr zwischen ihnen.

Im Kontrollzentrum in Houston werden kleine Fahnen geschwenkt.
Die Chefs, unter ihnen Chris Kraft, zünden sich Zigarren an.
Ein Rendezvous, sagt Schirra, ist erst vorbei, wenn beide stillstehen, ganz still, ohne jede Bewegung zueinander.
„Das ist Rendezvous!“

Genau das unterscheidet diesen Tag von 1962.
Damals fliegen die sowjetischen Kapseln Wostok 3 und Wostok 4 etwa fünf Kilometer aneinander vorbei.
[RẼ] Aber auf verschiedenen Bahnen, ohne anhalten zu können.
Gemini 6A dagegen kann sein Ziel einholen, abbremsen und bleiben.

Mehr als drei Erdumrundungen lang bleiben die Kapseln zusammen.
Gut fünf Stunden.
Mal 90 Meter auseinander, mal Nase an Nase.
Manchmal fasst zwanzig Minuten lang niemand die Steuerung an.
Jim Lovell in Gemini 7 beschreibt nach unten, was er sieht.

[O-TON o02]

Und es geht noch enger.

Schirra fliegt Kreise um Gemini 7.
Er kommt bis auf wenige Zentimeter heran, erinnert er sich, und das mit vollem Vertrauen.
Zeitweise sind es nur rund 30 Zentimeter zwischen zwei Raumschiffen.

Borman funkt hinüber: „Bei euch hängt jede Menge Zeug rund ums Heck.“
Zwei Minuten später entdeckt Schirra auch an Gemini 7 einen Draht.
Borman antwortet: „Genau da hängt bei euch auch einer.“
Hinter beiden Kapseln flattern meterlange Drähte.

Dann taucht im Fenster von Gemini 6A ein Schild auf.
Darauf steht: BEAT ARMY.
Schlagt die Army.
Gemeint ist Borman, als Einziger der vier ein Absolvent der Heeresakademie West Point.
Die anderen drei kommen von der Marineakademie.

[PAUSE 1.0s]

Dreißig Zentimeter zwischen zwei Raumschiffen.
Drei Tage vorher hing dieses Treffen an einem Ring im Cockpit.
Und an der Entscheidung eines Mannes, nicht daran zu ziehen.

Am Abend trennen sich die beiden Kapseln für die Nacht.
Und am nächsten Morgen meldet Gemini 6 ein unbekanntes Flugobjekt.

[KAPITEL: Ein Objekt auf Polbahn]

Donnerstag, 16. Dezember.
Kurz vor Weihnachten.
Aus Gemini 6 kommt eine seltsame Meldung.
„Wir haben ein Objekt, sieht aus wie ein Satellit, von Nord nach Süd, wahrscheinlich auf einer polaren Bahn.“
„Sieht aus, als würde er bald wieder eintreten.“
„Lasst mich mal versuchen, das Ding einzufangen.“

[RẼ] Dann, statt einer Positionsmeldung: Musik.
„Jingle Bells.“
Schirra spielt auf einer winzigen Mundharmonika.
Stafford schüttelt dazu kleine Glöckchen.

Die Glöckchen hatte ihm eine Mitarbeiterin am Cape bei einer Übung aus Spaß an die Schuhe gebunden.
Die Mundharmonika hat Schirra wenige Tage vor dem Flug geschenkt bekommen.
Ein Modell namens „Little Lady“.
Von der Firma Hohner.
Gegründet 1857 in Trossingen, im heutigen Baden-Württemberg.

„Wally hatte die Idee“, erzählt Stafford Jahrzehnte später.
„Wir haben zwei-, dreimal geübt, aber den Leuten am Boden haben wir natürlich nichts gesagt.“
Das Smithsonian-Museum zählt Mundharmonika und Glöckchen zu den ersten Musikinstrumenten, die im All gespielt wurden.

Noch am selben Vormittag ist Gemini 6A zurück.
Um zehn Uhr achtundzwanzig landet die Kapsel im westlichen Atlantik.
Nach gut 25 Stunden und 16 Erdumrundungen.
Die Crew bleibt in der Kapsel, als ein Kran sie an Bord des Flugzeugträgers USS Wasp hebt.
Zum ersten Mal wird die Bergung eines bemannten Raumschiffs live per Satellit übertragen.

Für Gemini 7 bleiben noch knapp zwei Tage.
Zwei Steuerdüsen spucken nur noch unverbrannten Treibstoff.
Die Brennstoffzellen schwächeln, zwei Abschnitte werden abgeschaltet.
Die übrigen vier reichen bis zur Landung.

Borman liest Mark Twain, „Roughing It“.
Lovell liest „Drums along the Mohawk“.
Unterwegs haben die beiden aus Houston eine Durchsage gehört, auf die sie stolz sein können.

[O-TON o03]

Am 18. Dezember um neun Uhr fünf landet auch Gemini 7 im Atlantik.
Nach 206 Erdumrundungen.
Nach 330 Stunden und 35 Minuten auf dem Raum eines Käfer-Vordersitzes.
Kein Mensch bleibt länger im All, bis 1970 die sowjetische Sojus 9 fliegt.
In den USA hält der Rekord bis zu den Skylab-Flügen 1973.

[KAPITEL: Drei Jahre später]

Drei Jahre später, im Dezember 1968, sitzen Frank Borman und Jim Lovell wieder zusammen in einer Kapsel.
Diesmal fliegen sie um den Mond.
Apollo 8.

Wally Schirra führt im Oktober 1968 Apollo 7, den ersten bemannten Apollo-Flug.
Er bleibt der einzige Astronaut, der mit Mercury, Gemini und Apollo geflogen ist.
Und er setzt durch, dass auf der Rampe wieder ein bestimmter Mann die Luke schließt.
Guenter Wendt aus Berlin.

Tom Stafford führt 1969 Apollo 10, die Generalprobe für die Mondlandung.

Am Anfang des ersten Treffens im All steht also ein Moment, in dem nichts passiert.
Ein Sonntagmorgen auf Rampe 19.
Eine Uhr, die läuft.
Eine Rakete, die steht.
Und ein Kommandant, der seinem Gefühl mehr traut als der Uhr.

[PAUSE 1.2s]

Drei Tage später schweben zwei Raumschiffe dreißig Zentimeter voneinander entfernt.
Jedes Andocken im All beginnt mit genau diesem Schritt.
Zwei Fahrzeuge finden sich.
Und stehen still.


## Danh mục cảnh tóm tắt theo nguồn
F01 0:00: Tháp phóng có đèn sáng trên nền trời cam, tiê (1965); Thân tàu trắng đen và cụm ống lộ ra, nhìn từ ; Thân tàu trắng đen ở giữa khung, hai bên là g
F01 1:00: Một đốm dạng vòng xuất hiện rồi dịch sang phả; Chiếc dù xòe dần, các múi tỏa rõ trên nền sán; Mảng tròn sáng có vân tỏa tia, rồi một vật bầ
F01 2:00: Khoang nổi trong phao cam, rồi người bám vào ; Cận cảnh người nắm móc cáp, rồi đám đông tụ t; Hai người mặc đồ xanh đậm đi cạnh nhau giữa n
F01 3:00: Hai người mặc đồ phi hành gia cúi và vịn cạnh; Người mặc đồ phi hành gia cúi về cửa khoang g; Người mặc đồ phi hành gia quay lưng và vịn kh
F01 4:00: Người mặc đồ phi hành gia trắng, tay đưa ra r; Người mặc đồ phi hành gia, kính mũ tối, cầm d; Người mặc đồ phi hành gia xoay dụng cụ có tha
F01 5:00: Phi hành gia đồ trắng cạnh vòng ống cong và t; Phi hành gia đồ trắng co người sát vòng ống; Phi hành gia xoay người cạnh vòng ống và mép 
F01 6:00: Chân phi hành gia trôi xuống mép dưới, thiết ; Mũ kính sẫm và vai phi hành gia hiện dần cạnh; Phi hành gia mặc bộ đồ trắng tiến lên giữa kh
F01 7:00: Mảng mây trắng dịch chậm qua bề mặt xanh của ; Dải mây trắng và vùng xanh đậm dần hiện ở đáy; Hai người mặc bộ đồ bay sáng màu đứng giữa nh
F01 8:00: Nhân viên đeo tai nghe ngồi trước dãy bàn điề; Nhiều nhân viên đeo tai nghe làm việc trước c; Cận tay thao tác trên bảng điều khiển có ô hi
F01 9:00: Xe trắng có logo tròn bị cắt mép, người đội m (1965); Người mặc bộ đồ trắng đeo dây đai bước khỏi x; Người mặc bộ đồ trắng đi lên lối có lan can c
F01 10:00: Một vật thể tối hiện lên trước rìa Trái Đất, ; Bóng vật thể tối dịch trên nền rìa xanh sáng ; Vật thể tối lướt qua rìa xanh của Trái Đất, s
F01 11:00: Đoàn xe chở khối hình trụ lớn rẽ qua đường, ô; Nhân viên áo trắng cúi vào hai cửa khoang mở; Nhân viên đội mũ trắng và đeo tai nghe đưa ta
F01 12:00: Vật hình nón có đáy kim loại và dây lủng lẳng; Đáy tròn có gân tỏa tâm của vật hình nón xoay; Đáy tròn của tàu vũ trụ, phủ lá kim loại phản
F01 13:00: Vật thuôn tối có chóp sáng, dịch lên trên dải; Tàu vũ trụ với khoang trắng và dây cong lộ ở ; Thân tàu đen có gân, cửa sổ viền sáng và một 
F01 14:00: Người đội mũ trắng trong cửa khoang, người áo; Người đầu trọc mặc bộ đồ trắng cúi nhìn vào k; Người mặc bộ đồ trắng vịn mép cửa và bước ra 
F01 15:00: Toàn cảnh khoang tàu vũ trụ trên giá đỡ cam, ; Người mặc bộ đồ phi hành gia cúi bước qua cửa; Hai người mặc đồ phi hành gia được nhóm người
F02 28:00: Khoang hình nón ốp đen bạc giữa giàn thao tác; Kỹ thuật viên mặc đồ trắng thao tác ở cửa kho; Khoang mở lộ khung và thiết bị bên trong, có 
F02 29:00: Khoang tàu đen nằm nghiêng trên đệm vàng. Một; Tên lửa dựng cạnh tháp đỏ, khói dày cuộn ra t; Tên lửa rời bệ, để lại đám khói lớn
F02 30:00: Người đeo huân chương ở giữa bắt tay người tó; Biển cổ vũ viết tay được giơ trước đám đông.; Nhóm đàn ông mặc áo khoác, có cảnh sát đứng x
F02 31:00: Tường cong, dãy đèn trần và sàn tối; Giàn khung kim loại xuất hiện ở tiền cảnh; Người mặc bộ đồ phi hành gia cầm thiết bị, cạ
F02 32:00: Dãy người ngồi trước bàn điều khiển, một ngườ; Nhân viên đeo tai nghe, người tiền cảnh vươn ; Phi hành gia mặc đồ trắng dần hiện ra cạnh th
F02 33:00: Người đeo huy chương mỉm cười rồi cúi nhìn tấ; Những người mặc vest đổi vị trí và bắt tay, t; Dãy công trình phủ ánh đèn cam cạnh một tháp 
F02 34:00: Nhóm người đi từ lối có hàng rào trắng tới ô ; Trời cam và dải mây sẫm phản chiếu trên mặt n; Dải mây sẫm dưới nền trời cam, bóng mây in tr
F02 35:00: Các kỹ thuật viên đổi tư thế và chuyền tay gi; Nhiều kỹ thuật viên chụm quanh cửa khoang có ; Phần chóp tên lửa và các dây nối giữa giàn th
F02 36:00: Nhóm người ngước nhìn trời, có người giơ tay ; Nhóm người mặc đồ hè ngước nhìn trời, vài ngư; Rìa xanh Trái Đất lướt qua, một khoang hình n
F02 37:00: Thân tàu có nhiều gân, ô bầu dục và một đoạn ; Khoang tàu hình nón nằm chéo khung, cạnh cụm ; Khoang tàu và đoạn thân sáng màu có hai lỗ tr
F02 38:00: Khoang tàu và phao cam nhấp nhô trên sóng, có; Người mặc bộ đồ phi hành bước xuống từ cửa tr; Hai người mặc đồ phi hành đi cạnh nhau giữa n
F02 39:00: Hai người mặc đồ trắng cử động tay trong hai ; Vật thể hình trụ trôi xuống trong khung hình,; Một nhóm người đi về phía máy quay giữa hai h
F02 40:00: Tên lửa bay lên, luồng lửa sáng phủ phần lớn ; Thiết bị hình trụ màu bạc có cần dài nhô ngan; Thiết bị hình trụ có hai phần thuôn dần trôi 
F04 0:00: Thẻ tiêu đề trên nền tối, có hình kim loại và; Ô hình mở rộng, lộ người dẫn áo đen trước kho; Người dẫn áo đen nói và đưa tay trước khoang 
F04 1:00: Qua khung tròn, vùng sáng vàng dịch chuyển, đ; Trái Đất và cận mặt người trong mũ phi hành g; Tên lửa nhỏ trong khung, có vệt phụt sáng
F04 2:00: Tên lửa rời bệ giữa luồng lửa và khói; Người đàn ông áo đen nói trước máy quay; Vỏ khoang tàu màu cam sẫm với cửa sổ viền đỏ
F04 3:00: Thẻ tiêu đề nền xanh với dấu hỏi lớn và quầng

## Tư liệu tóm tắt
| Mã | Tên | Năm | Loại | Giấy phép |
|---|---|---|---|---|
| F01 | Project Gemini Mission Review NASA 1965 | 1965 | video | Public Domain (NASA, US Government work) |
| F02 | HD 049 Mercury Gemini Apollo Resource Reel 1 (Silent) | 1965 | video | Public Domain (NASA, US Government work) |
| F03 | Small Steps Giant Strides (NARA) | 1973 | video | CC0 1.0 Public Domain (NARA / FedFlix) |
| F04 | NASA Destination Tomorrow DT9 Project Gemini | 2004 | video | Public Domain (NASA, US Government work) |
| A01 | Project Gemini Highlights (NASA Audio) | 1965 | audio | Public Domain Mark 1.0 (NASA JSC) |
| I01 | Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I02 | Gemini 7 seen from Gemini 6A during rendezvous | 1965 | image | Public Domain (NASA, US Government work) |
| I03 | Gemini 7 close-up from Gemini 6A over Earth | 1965 | image | Public Domain (NASA, US Government work) |
| I04 | Gemini 7 in orbit photographed from Gemini 6A | 1965 | image | Public Domain (NASA, US Government work) |
| I05 | Thomas Stafford inside Gemini 6A spacecraft preflight | 1965 | image | Public Domain (NASA, US Government work) |
| I06 | Gemini 6 blockhouse activity at Cape Kennedy | 1965 | image | Public Domain (NASA, US Government work) |
| I07 | Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I08 | Mission Control Center Houston during Gemini 7 (Chris Kraft) | 1965 | image | Public Domain (NASA, US Government work) |
| I09 | Gemini 7 prime crew Frank Borman and Jim Lovell portrait | 1965 | image | Public Domain (NASA, US Government work) |
| I10 | Frank Borman preflight physical Gemini 7 | 1965 | image | Public Domain (NASA, US Government work) |
| I11 | Gemini 6 recovery USS Wasp Spirit of 76 sign (16 Dec 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I12 | Technicians assist Gemini 7 prime crew in systems checks | 1965 | image | Public Domain (NASA, US Government work) |
| I13 | Gemini 6 Beat Army sign held in window during rendezvous | 1965 | image | Public Domain (NASA, US Government work) |
| I14 | NASA technical diagram: Use of Gemini ejection seats | 1964 | doc | Public Domain (NASA, US Government work) |
| I15 | NASA technical diagram: Gemini ejection sequence of events | 1964 | doc | Public Domain (NASA, US Government work) |
| I16 | Pad Leader Guenter Wendt portrait (NASA) | 1965 | image | Public Domain (NASA, US Government work) |
| I17 | Astronaut Walter M. Wally Schirra suited portrait | 1962 | image | Public Domain (NASA, US Government work) |
| I18 | Astronaut Thomas P. Stafford portrait | 1966 | image | Public Domain (NASA, US Government work) |
| I19 | Gemini 7 prime and backup crew (Borman, Lovell, White, Colli | 1965 | image | Public Domain (NASA, US Government work) |
| I20 | Astronaut Frank Borman portrait | 1964 | image | Public Domain (NASA, US Government work) |
| I21 | Astronaut James A. Lovell Jr. portrait | 1970 | image | Public Domain (NASA, US Government work) |
| I22 | Wally Schirra prelaunch activity Gemini 6 (12 Dec 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I23 | Atlas-Agena liftoff for Gemini 6 target (25 Oct 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I24 | Atlas-Agena on Launch Complex 14 for Gemini 6 (25 Oct 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I25 | Thomas Stafford and Wally Schirra suiting up (22 Oct 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I26 | Gemini 6 prime crew Schirra and Stafford press conference (1 | 1965 | image | Public Domain (NASA, US Government work) |
| I27 | Gemini 6A seen from Gemini 7 in orbit (15 Dec 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I28 | Gemini 6 prime crew insertion on LC-19 (25 Oct 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I29 | Gemini 6 crew walking down ramp after 25 Oct 1965 scrub | 1965 | image | Public Domain (NASA, US Government work) |
| I30 | Earth and sky seen from Gemini 6A on 16 Dec 1965 | 1965 | image | Public Domain (NASA, US Government work) |
| I31 | Wally Schirra inside Gemini spacecraft simulator cockpit (19 | 1965 | image | Public Domain (NASA, US Government work) |
| I32 | Apollo 7 Prime Crew with Commander Wally Schirra (1968) | 1968 | image | Public Domain (NASA, US Government work) |
| I33 | Mission Control Center Houston during Gemini 6 (1965) | 1965 | image | Public Domain (NASA, US Government work) |

## Ứng viên hình mở
# Ứng viên hình mở: cảnh mở là hình ấn tượng nhất, có tính hook nhất; chuyển cảnh đầu trong giây 5-8 (Sếp chốt 2026-12-06). Opus lập ở bước kịch bản (B3), 8-12 ứng viên:
# cảnh danh mục có điểm "dep" cao, ảnh tĩnh, hoặc khung minh họa. GPT 6.2 sol xếp hạng: gpt_review.py hook <mã> → qa/hook_rank.json.
# Tiêu chí: nét, bố cục mạnh, sức gợi đúng chuyện, không chữ phim gốc, không cảnh tử nạn (luật cứng 5).
# Opus 5.5 High, phiên bang-phu lượt 1 (2026-12-08). Lời 5 giây đầu: „Sonntag, 12. Dezember 1965. Cape Kennedy, Florida, Startrampe 19.“
# Mốc lấy từ qa/shots.md và đã chụp khung kiểm tay. Ảnh tĩnh: in 0. Ứng viên quỹ đạo (H07-H10) là cảnh của chương 5 (15/12),
# ghi rõ trong note để người xếp hạng cân độ khớp với lời mở.
candidates:
  - {id: H01, src: I01, in: 0, dur: 6, note: "Ảnh NASA S65-59967: Titan II của Gemini 6 đứng trên bệ 19 sau khi tắt máy, khói cam cuộn quanh tháp, đúng sáng 12/12/1965; chính khoảnh khắc của tiêu đề, đúng lời mở"}
  - {id: H02, src: F01, in: 694.0, dur: 5.6, note: "Titan II của Gemini 6A trắng sáng cạnh tháp bệ 19, khói bắt đầu bốc ở chân bệ (cùng tên lửa GLV-6, cùng bệ; quay lần phóng 15/12)"}
  - {id: H03, src: F01, in: 682.7, dur: 6, note: "Phi hành gia Gemini 6A đồ bạc nằm trong khoang chật, đội bệ áo trắng cúi sát, rồi cận mặt sau kính mũ; gợi 'hai người ngồi trên đỉnh tên lửa'"}
  - {id: H04, src: I07, in: 0, dur: 6, note: "Ảnh NASA ngày 12/12/1965: phi hành gia Gemini 6 đồ áp suất, kéo ống thở, bước trên sàn lưới giàn phóng bệ 19"}
  - {id: H05, src: I05, in: 0, dur: 6, note: "Stafford đội mũ trong buồng lái Gemini 6A, ngửa nhìn lên cửa khoang viền đỏ; cận, chật, căng"}
  - {id: H06, src: F02, in: 2082.9, dur: 7, note: "Đội bệ McDonnell (người của Guenter Wendt) áp tay đóng cửa khoang Gemini có ô kính; chữ MCDONNELL trên áo"}
  - {id: H07, src: F01, in: 745.3, dur: 7, note: "Gemini 7 lơ lửng trên nền Trái Đất xanh, đáy phủ lá kim loại, dây lủng lẳng sau đuôi; quay từ Gemini 6A (cảnh chương 5, không phải sáng 12/12)"}
  - {id: H08, src: F01, in: 810.8, dur: 7, note: "Gemini 7 trắng đen trôi trên biển mây, nhìn từ Gemini 6A (cảnh chương 5, không phải sáng 12/12)"}
  - {id: H09, src: F02, in: 2209.8, dur: 6.9, note: "Cận Gemini 7 trên nền đen, vành kim loại sáng, chữ UNITED STATES trên thân tàu (cảnh chương 5)"}
  - {id: H10, src: I03, in: 0, dur: 6, note: "Ảnh NASA S65-63189: Gemini 7 sát mũi Gemini 6A, mép tàu 6A ở góc dưới; khoảng cách 'dăm chục cm' (cảnh chương 5)"}


## Bảng phủ hiện tại
# Bảng phủ tư liệu theo đoạn lời (E006)
Tư liệu: `F05 7:15-7:45; F01 1:02-1:10` hoặc `I02`. Loại: đúng / đứng thay / thiếu. Cách điền: đầu file `core/scripts/coverage.py`.

| Đoạn | Lời (đầu đoạn) | Tư liệu | Loại | Ghi chú |
|---|---|---|---|---|
| ch00_1 | Sonntag, 12. Dezember 1965. Cape Kennedy, Florida, Startrampe 19. Dort… | I01; I22; I07 | đúng | Mở bằng hình hạng 1 H01 (qa/hook_rank.json): I01 = S65-59967 tắt máy trên bệ 19, 12/12/1965. I22 = S65-61912 (12/12/1965): Schirra tới phòng trắng đỉnh bệ 19, Guenter Wendt bắt tay (thẻ nhân vật Schirra, cắt cận). I07 = S65-61916 (12/12/1965): Schirra đi trước, Stafford theo sau ra bệ 19 (thẻ nhân vật Stafford). Lượt 2: bỏ ảnh tập thể Mercury Seven, I05 và F01 11:17-11:28 (đều 15/12) |
| ch00_2 | Unten am Heck der Rakete steckt ein Stecker. Er verbindet die Rakete m… | c: sa bàn chiều sâu Titan II trên bệ 19, phích cắm đuôi nối bệ, rời ra thì đồng hồ buồng lái chạy | minh họa | Sa bàn có chiều sâu trước 2:00 (0:20-0:37, ~12-15 s). Thân Titan II cắt từ ảnh thật (I01 hoặc ảnh NASA khác, ghi nguồn), nền 9router, phích cắm 9router có ảnh/bản vẽ tham chiếu; camera hạ dọc thân xuống đuôi. Dữ kiện F17, F19. illus_reason: không có ảnh/phim phích cắm đuôi |
| ch00_3 | Doch an diesem Morgen fällt der Stecker zu früh. Eins Komma zwei Sekun… | I01 | đúng | I01 chính khoảnh khắc tắt máy 12/12. Dòng thời gian 0 → 1,2 s và đồng hồ chạy là lớp chồng nhỏ của sa bàn ch00_2 (F19, F20), không tách cảnh riêng dài. Lượt 2: bỏ I06 (blockhouse 15/12) |
| ch00_4 | Im Cockpit gibt es einen Griff, einen Ring in der Form eines D. Ein Zu… | I15; I14; I22 | đúng | Tài liệu NASA gốc về ghế phóng Gemini (I15 chuỗi phóng ghế khỏi bệ, I14 hình cắt ghế) có chuyển động camera; vòng D khoanh nhẹ bằng Remotion, không cảnh ghế bắn ra như thật; lời giữ thể giả định. I22 cận Schirra sáng 12/12 ở câu „Zieht er?“ (lượt 2: thay ảnh tập thể Mercury Seven) |
| ch00_5 | Über den beiden, im Orbit, kreist seit acht Tagen Gemini 7. An Bord: F… | F01 13:16-13:30; I09; F02 36:16-36:33; I04 | đúng | Gemini 7 trên quỹ đạo (phim và ảnh chụp từ Gemini 6A, cùng sứ mệnh đôi); I09 Borman và Lovell (thẻ nhân vật lần đầu ở ch02_1, ở đây chưa đặt). Câu chuyển „sieben Wochen zurück“ trên I04 |
| ch01_1 | Montag, 25. Oktober 1965. Auch damals sitzen Schirra und Stafford auf … | I25; I16 | đúng | I25 = S65-56151 (10/1965, NASA ghi 22/10): Stafford và Schirra mặc đồ ở Cape trong đợt chuẩn bị phóng Gemini 6 tháng 10, cùng giai đoạn với lần thử 25/10; I16 chân dung Wendt (thẻ nhân vật: Guenter Wendt · Pad Leader, 42, F65). Lượt 2: bỏ I05 và F02 34:42-35:12 (đều đợt 15/12) |
| ch01_2 | Gemini 6 soll im Orbit an ein unbemanntes Ziel heranfliegen und andock… | I24; I23 | đúng | Lượt 2: có ảnh thật đúng ngày, thôi minh họa cả đoạn. I24 = S65-57967: Atlas-Agena trên bệ 14 sáng 25/10/1965 (câu „die Agena … von einer anderen Rampe, auf einer Atlas-Rakete“); I23 = S65-56161: Atlas-Agena rời bệ 14 lúc 10:00 EST 25/10/1965. Phần Agena tách, mất tín hiệu ~6 phút, radar thấy ~5 mảnh chỉ là lớp chồng nhỏ cách a (đường bay, đồng hồ T+375 s, chấm 5 mảnh) trên I23 (F05, F06), không tách cảnh minh họa riêng |
| ch01_3 | Knapp eine Stunde später kommt die Meldung einer Bodenstation in Austr… | a: bản đồ Carnarvon (Tây Úc) → Cape Kennedy, dòng chữ „No joy“, đồng hồ đếm ngược Gemini 6 dừng ở bệ 19 | minh họa | F07. Cách a (Remotion): bản đồ, đường vô tuyến Carnarvon → Cape, đồng hồ đếm ngược dừng; nền 9router (lớp bg). illus_reason: không có ảnh/phim trạm Carnarvon, lần hủy đếm ngược và tổ bay rời khoang ngày 25/10 trong kho hợp pháp (lượt 2: bỏ I06, I05 đợt 15/12 và F01 9:50-10:05 cảnh Polaris của Gemini 7). Đoạn ~12 s, giữa hai đoạn ảnh thật (ch01_2, ch01_4) |
| ch01_4 | Noch am selben Tag haben zwei Manager des Kapselherstellers McDonnell … | I12; I19; I09 | đúng | I12 kỹ thuật viên McDonnell cùng tổ chính Gemini 7 kiểm hệ thống; I19 tổ chính và dự bị Gemini 7; I09 Borman và Lovell với mô hình Gemini. Burke và Yardley (F08) không có ảnh: không thẻ nhân vật |
| ch01_5 | Viele halten das zuerst für zu gewagt. Doch am 28. Oktober gibt das We… | a: dòng thời gian 25/10 → 28/10/1965, Gemini 6 → Gemini 6A, 7 + 6 = „Spirit of ’76“ | minh họa | F08, F09, F10. Cách a (Remotion), chữ ≤ 8 từ; không dựng cảnh họp báo Nhà Trắng. illus_reason: không có phim/ảnh họp báo 28/10 |
| ch01_6 | Der Haken: Beide Kapseln müssen von derselben Rampe starten. Erst Gemi… | F01 9:16-9:27; I01 | đúng | Bệ 19 và giàn đỏ (F01 trước lần phóng Gemini 7), I01 cùng bệ 19 ngày 12/12 |
| ch02_1 | Samstag, 4. Dezember 1965, am Nachmittag. Rampe 19. Frank Borman, 37, … | F01 8:52-8:56; F01 9:07-9:20; I09 | đúng | Tổ Gemini 7 ra bệ 4/12/1965 (cắt bỏ 8:56.8-9:07.6 vì thẻ chữ GEMINI VII của phim gốc). Thẻ mốc: 4. Dezember 1965 · Rampe 19. Thẻ nhân vật Borman, 37 / Lovell, 37 (F66) |
| ch02_2 | Liftoff. Diesmal stimmt das Wort. Acht Tage später wird es am Cape nie… | F01 9:31-9:41 | đúng | Gemini 7 rời bệ 19 (sau o01; hình cho o01: F01 9:20-9:31 giàn + F02 37:24-37:33) |
| ch02_3 | Wie eng es in Gemini 7 ist, beschreibt Borman später mit einem sehr de… | I12; I19 | đúng | Tổ Gemini 7 trong khoang lúc kiểm hệ thống: cho thấy độ chật. Không dựng hình VW Käfer (lời ví, F14) |
| ch02_4 | Sie tragen neue, leichte Druckanzüge mit einer Haube statt eines Helms… | F01 8:52-8:56; I09 | đúng | Bộ đồ G5C có mũ trùm (F13) thấy rõ ở F01 8:52 (tổ Gemini 7 ra bệ 4/12); I09 chân dung tổ Gemini 7 (lời không gọi quần áo bay trong ảnh là G5C). Lượt 2: bỏ cảnh Armstrong và Scott (Gemini VIII) |
| ch02_5 | Unten beginnt derweil das zweite Rennen. Schon am 5. Dezember steht do… | F01 11:02-11:12 | đúng | Đoàn xe chở tầng Titan II (đoạn Gemini 6A của phim), cắt trước khung đề ngày 15/12. Có xe VW Käfer ở tiền cảnh: không nhắc trong lời. Thẻ tàu: Titan II · 136 Tonnen Treibstoff (F17) đặt ở ch00_1 hoặc đây, chỉ 1 lần. Lượt 2: bỏ F01 11:34-11:39 (khói lần phóng 15/12) |
| ch02_6 | Guenter Wendt bekommt den Zeitplan für die Rampe. Neun Tage, eng getak… | I16 | đúng | Chân dung Wendt, máy đẩy chậm (lời trích F12 gắn tên Wendt; không gán ảnh cho lúc nhận lịch). Thanh dòng thời gian chương nhấn „9 Tage“. Lượt 2: bỏ F02 34:33-34:42 và F02 35:12-35:20 (đội bệ 15/12, không nhận ra Wendt) |
| ch02_7 | Doch die Teams sind schneller als geplant. Am 9. Dezember wird der Sta… | I07; I22 | đúng | Hai ảnh NASA sáng 12/12/1965: I07 tổ bay ra bệ 19, I22 Wendt đón Schirra ở phòng trắng đỉnh bệ ngay trước khi vào khoang (câu „schließt Wendt die Luken“). Thẻ mốc: 12. Dezember 1965. Lượt 2: bỏ F01 11:17-11:24 và F02 34:18-34:26 |
| ch03_1 | Neun Uhr vierundfünfzig. Die beiden Triebwerke der ersten Stufe zünden… | I01 | đúng | Thẻ mốc: 9:54 Uhr · Rampe 19 (F18). I01 đẩy chậm vào đuôi tên lửa; lớp chồng dòng thời gian 1,2 s lặp lại từ sa bàn ch00_2 (F19), ngắn. Lượt 2: bỏ I06 và F01 11:24-11:28 (đều 15/12) |
| ch03_2 | Doch die Rakete steht. Ein Überwachungssystem bemerkt, dass etwas nich… | I01 | đúng | I01 chính Titan II đứng trên bệ 19 sau khi tắt máy 12/12 (khung khác ch03_1: toàn cảnh tháp, khói tan dần). Lượt 2: bỏ F01 11:34-11:39 (khói dẫn sang lần cất cánh 15/12) |
| ch03_3 | Im Funk ist Schirras Stimme zu hören, ohne jede Aufregung. „Der Treibs… | I22 | đúng | I22 cận Schirra sáng 12/12/1965 (đỉnh bệ 19). Lời trích F22 hiện như phụ đề lời kể, không phải tiếng gốc; không khẳng định ảnh chụp lúc ông nói. Lượt 2: bỏ ảnh tập thể Mercury Seven và F01 11:24-11:28 |
| ch03_4 | Im Kontrollraum am Cape sitzt Al Bean, selbst Astronaut, vor einem Bil… | b: ảnh I01 cắt phần đuôi Titan II đặt trong khung màn hình TV đen trắng thập niên 1960 (asset 9router), nhiễu quét nhẹ | minh họa | F23, F24. Cách b: ảnh thật I01 (12/12, đuôi tên lửa trên bệ 19) cắt khung + khung màn hình 9router có ảnh tham chiếu bàn điều khiển Gemini; không vẽ người, không khẳng định là Al Bean. illus_reason: không có ảnh/phim Al Bean và phòng điều khiển sáng 12/12 trong kho (I06, F01 11:50 đều đợt 15/12) |
| ch03_5 | Oben in der Kapsel haben Schirra und Stafford auch keine gespürt. Staf… | I18; I15 | đúng | I18 chân dung Stafford ở câu „Stafford sagt später“; I15 đồ thị phóng ghế khỏi bệ (tài liệu gốc) ở câu „muss Schirra dann ziehen“, lời giữ thể giả định. Không vẽ cảnh tên lửa rơi lại bệ (chưa từng xảy ra). Lượt 2: bỏ I05 và F01 11:19-11:28 (đều 15/12) |
| ch03_6 | „Wenn wir wirklich abgehoben hätten und zurück auf die Rampe gesackt w… | I22; I14 | đúng | Lời trích F27 gắn tên Schirra, thể giả định: I22 Schirra 12/12 (cắt khác ch03_3), I14 hình cắt ghế. Lượt 2: thay ảnh tập thể Mercury Seven |
| ch03_7 | Was also hätte ein Zug am Ring bedeutet?… | I14 | đúng | Tài liệu ghế phóng Gemini, camera đẩy vào vòng D |
| ch03_8 | Erstens für die beiden Männer. Um weit genug von der Rakete wegzukomme… | I15; I18 | đúng | Erstens: I15 (đồ thị 1,1 s → dù, tài liệu NASA), I18 Stafford. Con số „mehr als das Zwanzigfache“ theo F26; nếu đặt thẻ số thì trích F26 |
| ch03_9 | Zweitens die Luft in der Kapsel. Sie ist reiner Sauerstoff. Seit ander… | a: sơ đồ khoang Gemini: 100 % O₂ (tàu thật) đặt cạnh khoang thử ghế ở China Lake (California) đầy N₂, chấm bản đồ China Lake | minh họa | F28. Cách a (Remotion): hai sơ đồ khoang, nhãn O₂ / N₂, chấm bản đồ; không cảnh lửa, không hình Apollo 1 (luật cứng 5), câu „zwei römische Lichter“ chỉ là lời trích. illus_reason: không có ảnh/phim thử ghế ở China Lake trong kho; GPT lượt 1 phán SAI cả I05, I14, I18 vì câu khẳng định China Lake. Đoạn ~34 s: xen 3-4 s ảnh thật I18 (Stafford) ở câu trích 1997 để khối minh họa liền dưới 30 s |
| ch03_10 | Drittens die Mission. Nach dem Ausstieg per Schleudersitz wäre die Kap… | F01 13:30-13:40; I04; I01 | đúng | Drittens: Gemini 7 còn trên quỹ đạo (F30, F60); I01 khoang trên bệ. Thanh dòng thời gian chương có thể nhấn „noch sechs Tage“ |
| ch03_11 | Schirra zieht nicht. Anfang 1966 wird eine NASA-Konferenz festhalten: … | I22; I01 | đúng | Schirra không kéo: I22 Schirra 12/12; câu hội nghị 1966 trên I01 (không dựng cảnh hội nghị). Lượt 2: thay ảnh tập thể Mercury Seven |
| ch03_12 | Als sich der Rauch verzogen hat, kehren Guenter Wendt und sein Team zu… | I01; I16 | đúng | „Als sich der Rauch verzogen hat“: I01 bệ 19 sáng 12/12 sau tắt máy; I16 chân dung Wendt (lời không gán ảnh cho lúc mở cửa). Thẻ mốc: 11:33 Uhr (F31). Lượt 2: bỏ F01 11:17-11:24 (15/12) và I07 (ra bệ trước giờ phóng, ngược diễn biến) |
| ch03_13 | Vor der Presse heißt es: Ein Stecker hat sich zu früh gelöst. In vier … | I01 | đúng | Lời họp báo (F33) trên ảnh bệ sau tắt máy 12/12 (khung toàn cảnh, khác ch03_12). Lượt 2: bỏ I06 (blockhouse 15/12) |
| ch03_14 | Nur ein Stecker. Das glauben zunächst alle. Bis jemand die Kurven der … | I01 | đúng | Kết thúc giả #1: giữ I01 tĩnh, đẩy chậm; câu cuối chuyển sang đường đo lực đẩy (ch04_1) |
| ch04_1 | Auf dem Papier sieht man, wie beide Triebwerke nach der Zündung Druck … | F02 33:26-33:44 | đứng thay | Cụm hai động cơ tầng 1 Titan II trong giàn đỏ ban đêm (Gemini, không rõ tên lửa nào); lời không gán ngày. Chồng đồ thị lực đẩy cách a (F34, F38): hai đường lên, một đường tụt trước lệnh tắt |
| ch04_2 | Ab sieben Uhr abends nehmen Ingenieure der Triebwerksfirma Aerojet das… | c: cụm động cơ LR87 tách từng món dưới đèn đêm | minh họa | Asset 9router có bản vẽ/ảnh động cơ Titan II tham chiếu, qua soi „đúng chi tiết“; Remotion tách lớp chậm. F35. illus_reason: không có ảnh Aerojet tháo máy đêm 12/12 |
| ch04_3 | Am nächsten Morgen, gegen neun Uhr, kommt ein Ingenieur hereingerannt.… | c: nắp chống bụi bằng nhựa hiện dưới đèn bàn làm việc, máy đẩy chậm | minh họa | F35, F36. Cách c: asset 9router có ảnh tham chiếu nắp chống bụi đúng loại, không mặt người; Remotion đẩy chậm và chiếu sáng dần. illus_reason: không có ảnh nắp nhựa và kỹ sư Aerojet sáng 13/12 (F01 8:18-8:22 lượt 1 SAI). Khối liền ch04_2 + ch04_3 ≈ 15 s; ch04_4 mở bằng 2-3 s F02 33:39-33:44 (cụm động cơ thật) để khối minh họa liền dưới 30 s |
| ch04_4 | Sie steckt im Gasgenerator des Triebwerks. Dieses Bauteil treibt die P… | c: sa bàn chiều sâu máy sinh khí, nắp nhựa ở cổng chất oxy hóa, dòng chảy bị chặn | minh họa | F36, F38. Hình cắt máy sinh khí (asset 9router có bản vẽ tham chiếu), Remotion chạy dòng chảy và ví „ngón tay trên vòi nước“ bằng mũi tên, không vẽ tay người. Chèn 2-3 s F02 33:39-33:44 (cụm động cơ thật) giữa đoạn để khối minh họa liền dưới 30 s |
| ch04_5 | Wie kommt eine Plastikkappe in eine Rakete? Die Spur führt nach Baltim… | a: bản đồ Baltimore (nhà máy Martin) → Cape Kennedy, mốc „Monate zuvor“ | minh họa | F37. Cách a (Remotion) bản đồ + c (van một chiều, nắp nhựa 9router có tham chiếu). illus_reason: không có ảnh nhà máy Martin Baltimore hợp pháp trong kho. Dựng xen F01 11:02-11:12 (tầng Titan II do Martin làm) ≤ 4 s để cắt khối. Lượt 2: F01 11:02-11:12 đã dùng ở ch02_5, đổi chỗ xen thành F02 33:26-33:32 (Titan II trong giàn, ≤ 4 s) ở câu đầu „Wie kommt eine Plastikkappe in eine Rakete?“ |
| ch04_6 | Das Ventil sitzt oben auf dem Triebwerk, direkt unter dem Treibstoffta… | c: van trên đỉnh động cơ dưới thùng nhiên liệu, gương soi | minh họa | F37. Asset 9router có tham chiếu bản vẽ Titan II; gương và tay đèn pin, không mặt người |
| ch04_7 | Zwei Fehler also, die nichts miteinander zu tun haben. Ein lockerer St… | a: ghép đôi hai asset sa bàn đã dựng (phích cắm đuôi ch00_2, nắp nhựa ch04_4), nhãn „Rampe 19“ / „Baltimore“ | minh họa | F37, F38. Cách a (Remotion) dùng lại asset của tập, không asset mới. illus_reason: không có ảnh chính chiếc nắp hay xưởng Martin ở Baltimore (I01, F02 33:39-33:44 lượt 1 SAI). Khối ch04_6 + ch04_7 ≈ 15 s; ch04_5 có xen F01 ≤ 4 s, ch04_8 là ảnh thật. Mở bằng 2-3 s I01 cận đuôi tên lửa (ảnh thật, câu „lockerer Stecker am Heck“) để khối minh họa ch04_5 → ch04_7 dưới 30 s |
| ch04_8 | Stafford ist sich später sicher, was das bedeutet. „Wir hatten an dies… | I18; I07 | đúng | Lời trích F40 gắn tên Stafford, năm 1997: I18 chân dung, I07 Stafford theo Schirra ra bệ 19 sáng 12/12 („an diesem Morgen“). Lượt 2: thay I05 (15/12) |
| ch04_9 | Wenn ihr also lest, ein Stecker habe den beiden das Leben gerettet: Ga… | a: dòng thời gian so sánh: phích cắm tắt máy ~1,2 s / nắp nhựa tắt máy ~1 s sau / mốc rời bệ | minh họa | F39, F20. Gỡ huyền thoại: hai vạch thời gian song song, chữ ≤ 8 từ. Xen I01 ở câu „Konferenz 1966“ để khối minh họa liền < 30 s |
| ch04_10 | Der Stecker hat also nicht den Start gestoppt. Er hat die Uhr im Cockp… | I01; I22; I15 | đúng | Phích cắm làm đồng hồ chạy → tình huống ghế phóng: I01 bệ 19 sáng 12/12, I22 Schirra 12/12, tài liệu ghế (I15), lời thể giả định. Lượt 2: thay F01 11:24-11:28 (15/12) |
| ch04_11 | Ab jetzt bekommen die Gemini-Raketen einen festeren Stecker, gesichert… | F01 11:34-11:39; F02 35:20-35:32 | đúng | Titan II GLV-6 lại trên bệ 19 (F41, F42). F02 35:20-35:32: tên lửa cạnh giàn đỏ, bãi cỏ tiền cảnh (đoạn Gemini 6A của phim). Thẻ: 96 → 72 Stunden không cần (lời đã nói) |
| ch04_12 | Gemini 7 kreist noch. Der nächste Versuch: in knapp drei Tagen.… | F02 36:56-37:10 | đúng | Gemini 7 trên quỹ đạo; ngắt nhẹ cuối chương |
| ch05_1 | Mittwoch, 15. Dezember 1965. Acht Uhr siebenunddreißig. Schirra meldet… | F01 11:39-11:50; F02 35:40-35:55 | đúng | Gemini 6A rời bệ 15/12/1965. Thẻ mốc: 15. Dezember 1965 · 8:37 Uhr (F43) |
| ch05_2 | Im Orbit liegt Gemini 6A rund 2.000 Kilometer hinter Gemini 7. Um aufz… | a: sa bàn quỹ đạo rượt đuổi, đường trong thấp hơn nhanh hơn, ~2.000 km | minh họa | F44. Cách a (Remotion) quỹ đạo đường trong/đường ngoài + nền 9router Trái Đất (lớp bg). illus_reason: rượt đuổi trên quỹ đạo không quay được |
| ch05_3 | Nach gut drei Stunden erfasst das Radar von Gemini 6A das Ziel. Aus ru… | F01 12:02-12:18; F02 36:16-36:27; I02 | đúng | Điểm sáng Gemini 7 lớn dần (F01 12:02), tiếp cận trên nền Trái Đất (F02), I02 chụp từ Gemini 6A. Số 400 km / 100 km: thanh khoảng cách nhỏ cách a (F45, F46), không tách đoạn |
| ch05_4 | Gegen halb drei Uhr nachmittags Florida-Zeit ist es geschafft. Die bei… | I02; F01 13:16-13:30 | đúng | Hai tàu đứng yên ~40 m (F47). Thẻ mốc: 14:33 Uhr · Orbit (tùy, chỉ 1 lần) |
| ch05_5 | Im Kontrollzentrum in Houston werden kleine Fahnen geschwenkt. Die Che… | I08; F01 12:46-12:54 | đúng | I08 Trung tâm điều khiển Houston thời Gemini 7 (có Chris Kraft; lời không gán ảnh cho lúc vẫy cờ): thẻ nhân vật Chris Kraft chỉ khi nhận ra người trong ảnh theo chú thích NASA. F01 12:46-12:54: Gemini 7 trong cuộc gặp 15/12 ở câu „Das ist Rendezvous!“. Lời trích F48 gắn tên Schirra. Lượt 2: thay ảnh tập thể Mercury Seven |
| ch05_6 | Genau das unterscheidet diesen Tag von 1962. Damals fliegen die sowjet… | a: hai mặt phẳng quỹ đạo Wostok 3 / Wostok 4 cách ~5 km so với Gemini 6A giữ vị trí | minh họa | F49. Cách a (Remotion), sơ đồ, không ảnh tàu Vostok giả; chữ ≤ 8 từ. illus_reason: không có tư liệu Vostok 3/4 hợp pháp trong kho |
| ch05_7 | Mehr als drei Erdumrundungen lang bleiben die Kapseln zusammen. Gut fü… | F02 36:33-36:56; F01 13:40-13:55; I04 | đúng | Giữ vị trí hơn ba vòng (F50); hình Gemini 7 khác mốc với ch05_3/ch05_4 |
| ch05_8 | Und es geht noch enger.… | F01 12:18-12:25 | đúng | Câu ngắn: Gemini 7 hiện lớn dần |
| ch05_9 | Schirra fliegt Kreise um Gemini 7. Er kommt bis auf wenige Zentimeter … | I03; F01 12:25-12:38 | đúng | Sát mũi ~30 cm (F50, F68). Thẻ tàu: Gemini 6A ↔ Gemini 7 · 30 cm |
| ch05_10 | Borman funkt hinüber: „Bei euch hängt jede Menge Zeug rund ums Heck.“ … | F01 12:38-12:46; I04 | đúng | Dây lủng lẳng sau đuôi Gemini 7 thấy rõ ở F01 12:38-12:46; lời trích F51 gắn tên Borman, Schirra |
| ch05_11 | Dann taucht im Fenster von Gemini 6A ein Schild auf. Darauf steht: BEA… | I13; I20 | đúng | I13 tấm BEAT ARMY ở cửa sổ (chữ thật trong ảnh, không lặp bằng thẻ); I20 Borman. Không thẻ chữ giải thích West Point (lời đã nói) |
| ch05_12 | Dreißig Zentimeter zwischen zwei Raumschiffen. Drei Tage vorher hing d… | I03; I01 | đúng | Đối chiếu 30 cm và bệ 19: I03 rồi hồi I01 (cài trước → trả sau) |
| ch05_13 | Am Abend trennen sich die beiden Kapseln für die Nacht. Und am nächste… | F02 37:45-37:58 | đúng | Tàu trong vùng tối quỹ đạo, viền sáng |
| ch06_1 | Donnerstag, 16. Dezember. Kurz vor Weihnachten. Aus Gemini 6 kommt ein… | I27 | đúng | Thẻ mốc: 16. Dezember 1965. I27 = S65-64040: Gemini 6A trên quỹ đạo nhìn từ Gemini 7 (chuyến bay 15-16/12 của chính tàu đang phát lời); không có chấm sáng nào để gán cho „vật thể“ trong lời đùa (F53). Lượt 2: bỏ F02 37:33-37:45 (chấm sáng) và F01 9:50-10:05 (Polaris) |
| ch06_2 | Dann, statt einer Positionsmeldung: Musik. „Jingle Bells.“ Schirra spi… | c: kèn harmonica Hohner „Little Lady“ và chuông nhỏ trôi trong khoang | minh họa | F54, F55. Asset 9router có ảnh tham chiếu hiện vật Smithsonian; không mặt người AI. illus_reason: không có ảnh hiện vật hợp pháp trong kho |
| ch06_3 | Die Glöckchen hatte ihm eine Mitarbeiterin am Cape bei einer Übung aus… | a: bản đồ Trossingen (Baden-Württemberg), Hohner 1857, cùng asset kèn ch06_2 | minh họa | F55, F56. Cách a (Remotion) bản đồ Đức + asset kèn. Khối ch06_2 + ch06_3 ≈ 28,6 s: dưới trần 30 s, không nối thêm minh họa |
| ch06_4 | „Wally hatte die Idee“, erzählt Stafford Jahrzehnte später. „Wir haben… | I18; I05 | đúng | Lời trích Stafford; Smithsonian chỉ nhắc |
| ch06_5 | Noch am selben Vormittag ist Gemini 6A zurück. Um zehn Uhr achtundzwan… | F01 14:14-14:58; I11 | đúng | Gemini 6A được cẩu lên USS Wasp, tổ bay ra khỏi khoang, bắt tay sĩ quan (F01); I11 biển Spirit of 76 / Schirra Stafford. Thẻ mốc: 10:28 Uhr · Westatlantik (F57); thẻ tàu USS Wasp. Lượt 2: bỏ F02 38:19-38:31 (bờ cảng, dấu GT7/6) |
| ch06_6 | Für Gemini 7 bleiben noch knapp zwei Tage. Zwei Steuerdüsen spucken nu… | F02 37:10-37:24; I04 | đúng | Gemini 7 bay tiếp (F59) |
| ch06_7 | Borman liest Mark Twain, „Roughing It“. Lovell liest „Drums along the … | I20; I12 | đúng | Borman (I20), rồi I12 tổ Gemini 7 trong khoang lúc kiểm hệ thống (cho thấy chỗ ngồi đọc sách, lời không gán ảnh cho lúc đọc). Sau đó o03: hình F02 37:52-37:58 + F01 9:45-9:50. Lượt 2: thay I21 (Lovell 1970, đồ Apollo 13) |
| ch06_8 | Am 18. Dezember um neun Uhr fünf landet auch Gemini 7 im Atlantik. Nac… | F01 15:12-15:44; F02 37:58-38:19 | đúng | Gemini 7 hạ cánh và tổ bay râu ria lên USS Wasp 18/12 (F60). Thẻ mốc: 18. Dezember 1965; thẻ tàu Gemini 7 · 330 Stunden (F60) |
| ch07_1 | Drei Jahre später, im Dezember 1968, sitzen Frank Borman und Jim Lovel… | I20 | đúng | Borman (I20, chân dung NASA 1964), máy đẩy chậm vào mặt; lời không gán mô hình tên lửa trong ảnh cho Apollo 8, không dùng hình Apollo 8 giả (F62). Lượt 2: bỏ I09 (mô hình Gemini dễ nhầm Apollo 8) và I21 (Lovell đồ Apollo 13, 1970) |
| ch07_2 | Wally Schirra führt im Oktober 1968 Apollo 7, den ersten bemannten Apo… | I22; I16 | đúng | I22 = S65-61912: Wendt đón Schirra ở phòng trắng bệ 19 năm 1965 (hồi tưởng cho câu Schirra đòi Wendt đóng cửa khoang; lời không gán ảnh cho Apollo 7), I16 chân dung Wendt (F63). Lượt 2: thay ảnh tập thể Mercury Seven |
| ch07_3 | Tom Stafford führt 1969 Apollo 10, die Generalprobe für die Mondlandun… | I18 | đúng | Stafford (F64) |
| ch07_4 | Am Anfang des ersten Treffens im All steht also ein Moment, in dem nic… | I01; I07 | đúng | Hồi bệ 19 sáng 12/12: cài trước → trả sau |
| ch07_5 | Drei Tage später schweben zwei Raumschiffe dreißig Zentimeter voneinan… | I03; F02 37:17-37:24 | đúng | Cảnh cuối: Gemini 7 sát mũi, giữ tĩnh tới hết câu „Und stehen still.“ |


## Thực thể (facts.md)
## Thực thể
- Gemini 6 | tàu
- Gemini 6A | tàu
- Gemini 7 | tàu
- Titan II | tàu
- Agena | tàu
- Atlas | tàu
- Vostok 3 | tàu
- Vostok 4 | tàu
- Apollo 7 | tàu
- Apollo 8 | tàu
- Apollo 10 | tàu
- Soyuz 9 | tàu
- USS Wasp | tàu
- Wally Schirra | người
- Tom Stafford | người
- Thomas Stafford | người
- Frank Borman | người
- Jim Lovell | người
- Guenter Wendt | người
- Walter Burke | người
- John Yardley | người
- Al Bean | người
- Kenneth Hecht | người
- Charles Mathews | người
- Michael Kapp | người
- Lyndon B. Johnson | người
- Bill Moyers | người
- Elliot See | người
- Cape Kennedy | nơi
- Startrampe 19 | nơi
- Startrampe 14 | nơi
- Florida | nơi
- Baltimore | nơi
- Berlin | nơi
- Trossingen | nơi
- Baden-Württemberg | nơi
- Texas | nơi
- Houston | nơi
- Hawaii | nơi
- Carnarvon | nơi
- Atlantik | nơi
- China Lake | nơi
- West Point | nơi
- NASA | tổ chức
- McDonnell | tổ chức
- Martin | tổ chức
- Aerojet | tổ chức
- Hohner | tổ chức
- Smithsonian | tổ chức
- US Navy | tổ chức
- Spirit of '76 | sự kiện
- Apollo 1 | sự kiện
