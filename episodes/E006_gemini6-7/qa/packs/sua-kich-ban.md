# Gói phiên Opus: sua-kich-ban · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **23,647 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Máy A.9 | 340 |  |
| Phiếu Neon High (dòng lỗi) | 2,305 |  |
| Kịch bản | 6,907 |  |
| facts.md | 14,095 |  |

## Máy A.9
# Kiểm kịch bản bằng máy (A.9)

Kết luận: **ĐẠT** (0 lỗi chặn, 0 cảnh báo)

## Lỗi chặn

## Cảnh báo

## Số đo (để soát)
| Mục | Giá trị |
|---|---|
| Giống tập khác (5 chữ) | E001 0.0%, E002 0.0%, E003 0.0%, E004 0.0% |
| Tiếng gốc trong 6 phút đầu | 1 (mốc ước: 3.9, 14.4, 17.7 phút) |
| Độ dài ước | 19.3 phút (2448 chữ, 130 chữ/phút) |
| Số câu | 300; trung bình 8.2 chữ; ≤5 chữ 30%; ≥20 chữ 2 |
| Câu hỏi | 6 (0.3/phút) |
| Từ rẽ + [RẼ] | 20 (1.0/phút) |
| Gọi ihr/euch | 4 |
| Chương | ch00 (mở đầu): 218 chữ, ch01 Ein Ziel verschwindet: 254 chữ, ch02 Zwei Wochen im Käfer: 216 chữ, ch03 Eins Komma zwei Sekunden: 503 chữ, ch04 Der Deckel aus Baltimore: 399 chữ, ch05 Dreißig Zentimeter: 405 chữ, ch06 Ein Objekt auf Polbahn: 308 chữ, ch07 Drei Jahre später: 145 chữ |

Máy không kiểm: lặp chương, lời hứa trả trước 75%, tôn trọng người chết, phê phán khi dính Quốc xã, điều mới so với video cùng đề. Neon High chấm các mục này ở cổng kịch bản.


## Phiếu Neon High (dòng lỗi)
(trích 19 dòng từ qc-script_v1.md)
| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
| ch04: `Der Stecker hat also nicht den Start gestoppt.` | **Nặng** | **Sai sự thật & tự mâu thuẫn** (mã F20, F39): thực tế phích cắm tuột *đã* kích hoạt lệnh tắt máy ngăn cất cánh (F39: „lần tắt thực tế do phích cắm“); câu này cũng mâu thuẫn trực tiếp với câu ngay trên đó (`Auch ohne den Stecker hätte die Kappe das System auslösen lassen. Nur etwa eine Sekunde später.`). Điều phích cắm *không* làm là trở thành yếu tố duy nhất cứu mạng họ. | `Der Stecker hat die beiden also nicht allein vor einem Fehlstart bewahrt. Vor allem hat er die Uhr im Cockpit anlaufen lassen.` |
| Hook (toàn đoạn mở đầu, 218 chữ ≈ ~1:40 ở 130 chữ/phút): `Zieht er?` (~1:11) và `Warum hätte ein einziger Zug an diesem Ring die NASA genau dieses Treffen kosten können?` (~1:33) | Nhẹ | **Câu hỏi lớn trễ quá mốc 60 giây đầu** (tiêu chí kênh mẫu #1: 5/10; `brief.md` mục 3 đặt hook 0:00–0:50). Đoạn giải thích phích cắm và dẫn sang Gemini 7 hơi dài, đẩy câu hỏi tiêu đề sang phút thứ hai. | Rút gọn khoảng 45–55 chữ ở đoạn 2–3 và đoạn 5 (giữ tên `Gemini 6`, Schirra, Stafford trong 30 s đầu và `136 Tonnen`, `eins Komma zwei Sekunden` trong 45 s đầu) để câu hỏi `Warum hätte ein einziger Zug…` rơi 
| Hook: `Über den beiden, im Orbit, kreist seit acht Tagen Gemini 7.` | Nhẹ | **Làm tròn thời gian hơi quá** (mã F11, F18): từ 14:30 ngày 4/12 tới 9:54 ngày 12/12 là 7 ngày 19 giờ 24 phút, chưa đủ tròn 8 ngày. | `Über den beiden, im Orbit, kreist seit fast acht Tagen Gemini 7.` |
| ch01: `Viele halten das zuerst für zu gewagt.` | Nhẹ | **Thiếu dòng căn cứ rõ trong `facts.md`** (mã F08, F09): ý này có trong `brief.md` nhưng bảng dữ kiện `facts.md` chưa ghi dòng nguồn cho phản ứng hoài nghi ban đầu. | Nếu giữ câu này cần bổ sung dòng nguồn vào `facts.md` (từ SP-4203 tr. 269–272), hoặc viết gọn bám sát F08–F09: `Drei Tage später, am 28. Oktober, gibt das Weiße Haus in Texas den Plan bekannt.` |
| ch02: `Die Kapsel sei kleiner gewesen als der Vordersitz eines VW Käfer. […] Auf dem Raum einer Vorderbank.` và ch06: `Nach 330 Stunden und 35 Minuten auf dem Raum eines Käfer-Vordersitzes.` | Nhẹ | **Dịch sát tiếng Anh + sai chi tiết xe + dùng lời ví như số đo** (mã F14): „front seat of a Volkswagen Bug“ là hàng ghế trước (2 ghế rời: `die Vordersitze`), không phải một ghế (`der Vordersitz`) và VW Käfer không có băng ghế liền (`Vorderbank`). Ngoài ra, câu ở ch06 nhắc lại `auf dem Raum eines Käfer-Vordersitzes` như kích thước thật, lệch lưu ý F14 („chỉ là lời ví của Borman, không phải số đo“)
| ch02: `Schon am 5. Dezember steht dort die nächste Titan II.` | Nhẹ | **Đại từ `dort` mơ hồ** (tiếng Đức): câu trước đang nói về Borman/Lovell và `am Boden`, còn `Rampe 19` ở tận đầu chương. | `Schon am 5. Dezember steht auf Rampe 19 die nächste Titan II.` |
| ch02: `Guenter Wendt bekommt den Zeitplan für die Rampe.` (đặt sau mốc 5/12) | Nhẹ | **Dễ hiểu nhầm trình tự thời gian** (mã F12, F15): đặt ở thì hiện tại sau câu ngày 5/12 khiến người nghe tưởng Wendt mới nhận lịch sau khi dựng Titan II, thực tế ông xem lịch trước khi Gemini 7 phóng (SP-4203 tr. 275). | `Schon zuvor hat Guenter Wendt den Zeitplan für die Rampe bekommen.` |
| ch03: `„Der Treibstoffdruck sinkt.“ Mehr sagt er nicht.` | Nhẹ | **Nói mạnh hơn dòng 1 nguồn** (mã F22, sổ lỗi 88): F22 chỉ có 1 nguồn [SP4203] ghi câu trích này, không xác nhận rằng Schirra hoàn toàn không nói thêm gì khác. | `„Der Treibstoffdruck sinkt.“ Kein Zittern, keine Hektik.` (hoặc bỏ câu `Mehr sagt er nicht.`) |
| ch03: `„Wenn wir wirklich abgehoben hätten und zurück auf die Rampe gesackt wären, dann gab es keine Wahl“, sagt Schirra später.` | Nhẹ | **Lệch thức động từ tiếng Đức**: mệnh đề `Wenn` dùng Konjunktiv II (`abgehoben hätten… gesackt wären`) nên mệnh đề chính cần dùng Konjunktiv II thay vì Indikativ Präteritum `gab es`. | `„Wenn wir wirklich abgehoben hätten und zurück auf die Rampe gesackt wären, dann gäbe es keine Wahl“, sagt Schirra später.` |
| ch03: `„zwei römische Lichter“` | Nhẹ | **Chính tả/ngữ nghĩa tiếng Đức**: loại pháo hoa *Römisches Licht* theo Duden viết hoa `Römische Lichter` để tránh hiểu nhầm sang „ngọn đèn La Mã“. | `„zwei Römische Lichter“` |
| ch05: `Gegen halb drei Uhr nachmittags Florida-Zeit ist es geschafft.` | Nhẹ | **Sai cách nói giờ tiếng Đức**: `halb drei` không đi kèm từ `Uhr`. | `Gegen halb drei nachmittags Florida-Zeit ist es geschafft.` |
| ch05: `Damals fliegen die sowjetischen Kapseln Wostok 3 und Wostok 4 etwa fünf Kilometer aneinander vorbei.` | Nhẹ | **Diễn đạt tiếng Đức thiếu tự nhiên**: `fünf Kilometer aneinander vorbei` dễ hiểu thành bay trượt quá nhau 5 km thay vì lướt qua ở khoảng cách 5 km. | `Damals fliegen die sowjetischen Kapseln Wostok 3 und Wostok 4 in etwa fünf Kilometern Abstand aneinander vorbei.` |
| ch06: `[KAPITEL: Ein Objekt auf Polbahn]` | Nhẹ | **Sai thuật ngữ tiếng Đức**: `Polbahn` là thuật ngữ động học; quỹ đạo cực trong vũ trụ gọi là `Polarbahn` (hoặc `polare Bahn`, khớp với chính câu lời đọc bên dưới `auf einer polaren Bahn`). | `[KAPITEL: Ein Objekt auf Polarbahn]` |
- **Dữ kiện & kiểm dòng 1 nguồn (sổ lỗi 88)**: Không lọt bất kỳ chi tiết nào từ mục `KHÔNG DÙNG` trong `facts.md` (không 1,24 s / 1,5 s / 3,2 s / 240 m / hoãn hàng tháng / 110 m / Bochum / Raisting / gốc Thụy Sĩ / „So do you.“ / tên người nói đoạn UFO). Các dòng 1 nguồn (F07, F12, F23, F24, F27, F28, F37, F40, F43, F48, F63, F68) đều được gắn tên người nói hoặc nguồn cẩn thận; chỉ có 1 lỗi nặng sai nhân quả ở ch04 (`Der Stecker hat also nicht den Start gestoppt.`, F20/F39) và vài chỗ chỉnh nhẹ đã nêu trong bảng.
- **Cấu trúc**: Mở giữa cảnh (K1), 4 bậc câu hỏi rõ, cài–trả mượt (đồng hồ buồng lái, Guenter Wendt đóng/mở cửa khoang, tiếng hô „Liftoff“ ngày 4/12 đối lập ngày 12/12), kết thúc giả cuối ch03 và cú lật lỗi kép ở ch04 tốt, không lặp chương. Chỉ cần rút gọn hook ~45–55 chữ để câu hỏi lớn nằm gọn trong 60 giây đầu.
- **Điều mới so với video tiếng Đức**: Đạt đầy đủ theo `brief.md` (lỗi kép phích cắm + nắp nhựa Baltimore lắp bằng gương soi, gỡ huyền thoại „phích cắm cứu mạng“ bằng đối chiếu Stafford 1997 vs tài liệu NASA, thử nghiệm ghế phóng bằng nitơ ở China Lake, chi tiết Al Bean không hô „Liftoff“, góc DACH có nguồn).
| 1 | Mở giữa cảnh, câu hỏi lớn rõ trong 60 giây đầu | **5/10** *(nhẹ)* | Mở giữa cảnh rất tốt, tên tàu/người/1,2 s vào sớm, nhưng hook dài 218 chữ đẩy câu hỏi lớn sang ~1:25–1:33. |
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 83; LỖI NẶNG: 1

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


## facts.md
# facts.md: E006 Gemini 6A & 7 (tháng 10-12/1965)
Opus 5.5 High, phiên `brief` lượt 1 (2026-12-08); **lượt 2 (2026-12-08)**: sửa lỗi nặng F59 (Neon Medium), xử lý 30 dòng nghi (Neon Medium + GPT 6.2 sol), thêm nguồn chính thức thứ hai. Mọi con số, ngày, lời trích trong `script.de.md` phải có dòng ở đây. Giờ: giờ Florida (EST) khi nói về phóng/hội ngộ; UTC ghi riêng.
Đối chiếu ngày 2026-12-08 (lượt 2, đọc trực tiếp toàn văn): [SP4203] (PDF NASA), [SP4002], [MR-6A], [SP121-RDV] + [SP121], [GT06] (PDF NASA hiện hành), [OH-STAF] (PDF NASA hiện hành), [NASA-6], [NASA-7], [NASA-S76], [NASA-DUAL], [NASM-JB], [AGLE98], [ASTRO], [WP-6A]. Mọi URL dưới đây đã mở được (HTTP 200) ngày 2026-12-08; link JSC `historycollection.jsc.nasa.gov` cũ nay chuyển về trang chung nên đã thay bằng PDF trên nasa.gov. Dòng không đối chiếu được ghi ở mục **KHÔNG DÙNG**.

## Nguồn
- [SP4203] Barton C. Hacker & James M. Grimwood, *On the Shoulders of Titans: A History of Project Gemini*, NASA SP-4203, 1977; bản PDF chính thức NASA History (link cũ history.nasa.gov/SP-4203 chuyển hướng về đây): https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; NTRS: https://ntrs.nasa.gov/citations/19780012208 . Chương 12 „Spirit of 76“, tr. 266-296 (số trang in); phụ lục „Flight Data Summary“ tr. in ở PDF trang 547.
- [SP4002] James M. Grimwood, Barton C. Hacker, Peter J. Vorzimmer, *Project Gemini Technology and Operations: A Chronology*, NASA SP-4002, 1969, phần III(A) (niên biểu 1965, mỗi mục dẫn Mission Report GT-VIA / GT-VII): https://www.nasa.gov/history/SP-4002/p3a.htm ; PDF: https://www.nasa.gov/wp-content/uploads/2024/09/sp-4002.pdf
- [MR-6A] NASA MSC, *Gemini Program Mission Report: Gemini VI-A* (phần phóng Atlas-Agena 25/10/1965), MSC-G-R-65-5 (NASA TM-X-61012), tháng 10/1965; bản quét tài liệu NASA: https://tothemoon.im-ldi.com/download_document?file_name=gemini_6A_mission_report.pdf&project=GEMINI (mục 1.0 tr. 1-1; 5.4; 9.0)
- [SP121] *Gemini Midprogram Conference Including Experiment Results*, NASA SP-121, 23-25/02/1966: https://ntrs.nasa.gov/citations/19660020336 ; [SP121-RDV] Thomas P. Stafford, Walter M. Schirra, Dean F. Grimm, „Rendezvous of Gemini VII and Gemini VI-A“, trong SP-121 (tr. 283-296): https://ntrs.nasa.gov/citations/19660020364
- [GLVDEV] Walter D. Smith, „Gemini Launch Vehicle Development“, trong SP-121, NTRS 19660020347: https://ntrs.nasa.gov/citations/19660020347
- [GT06] NASA, *Gemini VI Voice Communications (Air-to-Ground, Ground-to-Air and On-Board Transcription)* (GT06_TEC), bản PDF NASA hiện hành: https://www.nasa.gov/wp-content/uploads/2026/01/gt06-tec.pdf . Ký hiệu người nói: C6 = chỉ huy Gemini VI (Schirra), P6 = phi công (Stafford), C7/P7 = Borman/Lovell, CC = CAPCOM/trạm mặt đất. Trang ghi theo số trang in (PDF = số in + 1).
- [OH-STAF] Thomas P. Stafford, NASA JSC Oral History Project, phỏng vấn William Vantine và Michelle Kelly, Houston, 15/10/1997; bản PDF NASA hiện hành (tr. 12-5 đến 12-8): https://www.nasa.gov/wp-content/uploads/2025/08/staffordtp-10-15-97.pdf
- [NASA-6] NASA, Gemini VI mission page: https://www.nasa.gov/mission/gemini-vi/
- [NASA-7] NASA, Gemini VII mission page: https://www.nasa.gov/mission/gemini-vii/
- [NASA-S76] NASA History, „55 Years Ago: The Spirit of 76 – The First Rendezvous in Space“ (08/12/2020): https://www.nasa.gov/history/55-years-ago-the-spirit-of-76-the-first-rendezvous-in-space/
- [NASA-DUAL] NASA, „Dual Gemini Flights Achieved Crucial Spaceflight Milestones“ (loạt 50 năm Gemini, 2015): https://www.nasa.gov/missions/gemini/dual-gemini-flights-achieved-crucial-spaceflight-milestones/
- [NASM-JB] Smithsonian National Air and Space Museum, „Tom Stafford's Jingle Bells and Wally Schirra's Harmonica“: https://airandspace.si.edu/stories/editorial/tom-staffords-jingle-bells-and-wally-schirras-harmonica
- [AGLE98] D. C. Agle, „Flying the Gusmobile“, *Air & Space*, 09/1998; bản lưu: https://web.archive.org/web/20191020192204/https://www.airspacemag.com/flight-today/flying-the-gusmobile-218187/?all
- [AX-6] Astronautix, „Gemini 6“ (chép lại đoạn SP-4203 + niên biểu; không phải nguồn độc lập cho đoạn chép): https://web.archive.org/web/2016/http://www.astronautix.com/g/gemini6.html
- [WP-6A] Wikipedia „Gemini 6A“ (bản đọc 2026-12-08; dẫn Martin „Launch Vehicle No. 6 Flight Evaluation“ qua một bản sao Scribd không truy cập được, GT06_TEC, [OH-STAF]): https://en.wikipedia.org/wiki/Gemini_6A
- [WP-7] Wikipedia „Gemini 7“ (dẫn [SP4203]): https://en.wikipedia.org/wiki/Gemini_7
- [WP-WENDT] Wikipedia „Günter Wendt“: https://en.wikipedia.org/wiki/G%C3%BCnter_Wendt
- [WP-BIO] Wikipedia tiểu sử: https://en.wikipedia.org/wiki/Wally_Schirra ; https://en.wikipedia.org/wiki/Thomas_P._Stafford ; https://en.wikipedia.org/wiki/Frank_Borman ; https://en.wikipedia.org/wiki/Jim_Lovell (ngày sinh, học viện, sứ mệnh sau)
- [WP-HOHNER] Wikipedia „Hohner“: https://en.wikipedia.org/wiki/Hohner
- [ASTRO] Astronomy.com, „The ultimate in social distancing: NASA's Gemini 7 mission“ (trích Borman: „smaller than the front seat of a Volkswagen Bug“): https://www.astronomy.com/space-exploration/the-ultimate-in-social-distancing-nasas-gemini-7-mission/ ; [DREW] Drew Ex Machina, „Gemini 7: Two Weeks in the Front Seat of a Volkswagen“, 26/03/2020: https://drewexmachina.com/2020/03/26/gemini-7-two-weeks-in-the-front-seat-of-a-volkswagen
- [NASA-S65-64040] NASA ảnh S65-64040 (tấm „Beat Army“ chụp từ Gemini 7): https://www.nasa.gov/image-detail/amf-s65-64040/

## Dữ kiện
| Mã | Dữ kiện | Nguồn | Ghi chú / cách dùng |
|---|---|---|---|
| F01 | Tên: sứ mệnh ban đầu là Gemini VI; sau khi mất Agena đổi thành Gemini VI-A (Gemini 6A). Radio vẫn gọi „Gemini VI“ (bản gỡ băng: „Gemini VII, this is Gemini VI“) | [MR-6A] tr. 1-1; [SP4203] ch. 12; [GT06] tr. 116; [WP-6A] | Lời Đức: „Gemini 6“ trong 30 s đầu; „6A“ chỉ khi giải thích đổi tên |
| F02 | Mục tiêu ban đầu của Gemini VI: hội ngộ và ghép nối với tầng mục tiêu Agena (GATV 5002) | [SP4203] tr. 266-267; [SP4002] 25/10/1965; [WP-6A] | |
| F03 | Ngày phóng gốc: 25/10/1965 | [SP4203] tr. 267; [MR-6A] tr. 1-1; [WP-6A] | |
| F04 | 15 phút trước khi Atlas-Agena cất cánh, Schirra và Stafford đã vào khoang trên bệ 19 | [SP4203] tr. 267; [NASA-S76] (hai người ngồi trong khoang ở bệ 19 khi Atlas-Agena cất cánh) | Mốc „15 phút“ chỉ ở SP-4203 |
| F05 | 10 giờ sáng 25/10/1965 (10:00:04 EST, 15:00:04 UTC), Atlas-Agena cất cánh từ bệ 14 | [SP4203] tr. 267; [SP4002] 25/10; [MR-6A] tr. 4-1 (15:00:04,490 GMT) | Lời: „um 10 Uhr“. Báo cáo sứ mệnh tr. 1-1 in „9:00:04 a.m.e.s.t.“, lệch với GMT của chính nó → theo 15:00 GMT = 10:00 EST |
| F06 | Agena tách khỏi Atlas bình thường; động cơ chính khởi động rồi tắt sau chưa đầy 1 giây; khoảng 375 giây sau phóng (hơn 6 phút) mất mọi tín hiệu. Radar Không quân theo dõi được thứ dường như là khoảng năm mảnh | [MR-6A] tr. 1-1, 5-1, 9-1; [SP4002] 25/10; [SP4203] tr. 268-269 (năm mảnh; đại tá Allen „nghĩ là Agena có lẽ đã nổ“) | **Hai cách mô tả**: trang NASA hiện hành, [NASA-S76], [NASM-JB] gọi là „nổ“; báo cáo sứ mệnh [MR-6A]: „không có dấu hiệu nổ lớn của động cơ“, dữ liệu cho thấy vỡ đường ống/đứt dây, tàu „vỡ“. Lời theo báo cáo: „zerbrochen“, „auf dem Radar rund fünf Teile“; không nói „explodiert“ như chắc chắn |
| F07 | NASA hủy đếm ngược Gemini VI lúc 10:54 EST, khoảng 54 phút sau phóng Agena, khi trạm Carnarvon (Úc) không bắt được mục tiêu; người phát ngôn Paul Haney thuật lại báo cáo của Carnarvon: „No joy – No joy“ | [SP4002] 25/10 (10:54); [MR-6A] tr. 1-1, 9-1 (khoảng 54 phút); [SP4203] tr. 268 („after 50 minutes“, lời Haney) | Nguồn lệch 50/54 phút → lời: „knapp eine Stunde später“. „No joy“ chỉ có ở SP-4203 (gắn Haney/Carnarvon) |
| F08 | Ý tưởng dùng Gemini 7 làm mục tiêu đến từ hai lãnh đạo McDonnell Walter Burke và John Yardley, ngay ngày 25/10 | [SP4203] tr. 269-272; [SP4002] 28/10 („spurred by suggestions from Walter F. Burke and John F. Yardley of McDonnell“); [NASA-DUAL] | |
| F09 | Thứ Năm 28/10/1965, Nhà Trắng công bố kế hoạch Gemini VII/VI-A; thư ký báo chí Bill Moyers (William D. Moyers) trả lời báo chí. Nơi họp báo: „Texas White House“ ([SP4203]); biên bản „News Conference #176-A at the White House (Austin, Texas)“ ([SP4002]) | [SP4203] tr. 273-274; [SP4002] 28/10 | Người công bố là **Moyers**, không phải Johnson. Lời: „Am 28. Oktober gibt das Weiße Haus in Texas den Plan bekannt“; không nói „auf Johnsons Ranch“ |
| F10 | Biệt danh nhiệm vụ kép: „Spirit of '76“ (7 và 6) | [SP4203] tên chương 12; [NASA-S76]; [WP-6A] | |
| F11 | Gemini 7 cất cánh 4/12/1965, 14:30:03 EST (19:30:03,702 UTC) từ bệ 19, Cape Kennedy; Frank Borman chỉ huy, Jim Lovell phi công | [NASA-7]; [SP4203] phụ lục (2:30:03.702 p.m. e.s.t.); [WP-7] | Giờ đã bỏ phần lẻ giây; lời chỉ cần „am Nachmittag des 4. Dezember“ hoặc „14:30 Uhr“ |
| F12 | Trưởng bệ McDonnell Guenter Wendt khi xem lịch „S/C #6 Pad Schedule“ (9 ngày dồn dập sau phóng Gemini 7) phản ứng đầu tiên: „Oh, man, you are crazy!“ | [SP4203] tr. 275 (cũng chép ở [AX-6]) | Một nguồn cho lời trích; gắn tên Wendt, ghi „so erinnert sich…“ không cần |
| F13 | Gemini 7 thử bộ đồ áp suất nhẹ G5C (mũ trùm khóa kéo thay mũ cứng). Khoảng giờ thứ 45, Lovell được cởi đồ trước; sau tranh luận, ban lãnh đạo cho cả hai cởi đồ (Bộ chỉ huy NASA cho phép ngày 12/12) | [SP4203] tr. 281-282; [SP4002] 4/12 (45 giờ); [NASA-7]; [NASA-S76] | Không dùng số cân nặng bộ đồ (raw, chưa đối chiếu) |
| F14 | Lời ví: Borman nói khoang tàu nhỏ hơn ghế trước của một chiếc Volkswagen „Bug“ (Käfer): „It was smaller than the front seat of a Volkswagen Bug.“ | [ASTRO]; [DREW] (tiêu đề bài); [NASA-S76] (khoang „thường được tả“ rộng bằng ghế trước VW Beetle, không gắn tên) | Chỉ là **lời ví của Borman**, không phải số đo. Không dùng số thể tích khoang (raw: 55 ft³, chưa nguồn) |
| F15 | Sau khi Gemini 7 rời bệ, bệ 19 hư hại ít; đội Martin dựng tên lửa GLV-6 và lắp tàu lên trong một ngày. GLV-6 dựng lại ngày 5/12 | [SP4203] tr. 282; [GLVDEV]; [SP4002] 4/12 („within 24 hours“); [NASA-S76] | |
| F16 | Kế hoạch phóng Gemini 6A ngày thứ 9 sau Gemini 7 (13/12); ngày 9/12 quyết phóng sớm một ngày → 12/12 (8 ngày sau 4/12) | [SP4203] tr. 283; [SP4002] 4/12 („initially scheduled for December 13, was rescheduled for December 12“); [SP121] (phóng „ngày thứ 8 hoặc 9“) | |
| F17 | Titan II của Gemini 6A mang 136 tấn (150 tấn Mỹ) chất đẩy (nhiên liệu cộng chất oxy hóa, „propellants“) trong vỏ kim loại mỏng | [SP4203] tr. 283 | 136 t là **tổng chất đẩy**. Lời: „136 Tonnen Treibstoff“ hiểu theo nghĩa rộng; nếu cần chính xác: „136 Tonnen Treibstoff und Oxidator“. Thẻ tàu „Titan II · 136 t Treibstoff“ được |
| F18 | Chủ nhật 12/12/1965, đúng 9:54 sáng EST, động cơ Titan II đánh lửa | [SP4203] tr. 283; [SP4002] 12/12; [WP-6A] | |
| F19 | **Ở giây 1,2 sau đánh lửa**, một phích cắm điện ở đuôi (tail plug, „electrical umbilical connector“) tuột khỏi đáy tên lửa, kích hoạt bộ lập trình trên tàu: đồng hồ trong buồng lái bắt đầu chạy, dù đáng lẽ chỉ chạy khi tên lửa đã cất cánh | [SP4203] tr. 283 („At 1.2 seconds, an electrical tail plug dropped…“); [SP4002] 12/12 („electrical umbilical connector separated prematurely“); [NASA-S76]; [NASA-DUAL] | **1,2 s là mốc phích cắm rơi** (SP-4203). bài NASA 2020 lại viết động cơ „shut off after just 1.2 seconds“ → lời không gắn 1,2 s với lúc tắt máy. „1,24 s“: xem KHÔNG DÙNG |
| F20 | Hệ thống tự động tắt động cơ ngay sau đó: [SP4002] „Master Operations Control Set“ tắt tên lửa „khoảng một giây sau đánh lửa“; [SP4203]: hệ thống phát hiện hỏng hóc (malfunction detection system) nhận ra sai và dừng động cơ | [SP4002] 12/12; [NASA-6] („one second after engine ignition“); [SP4203] tr. 283; [NASA-DUAL] và [WP-6A] („1.5 seconds“) | **Nguồn lệch về số giây** (khoảng 1 s / 1,2 s / 1,5 s; không rõ đo lệnh tắt hay lúc lực đẩy mất hẳn). Lời: „nach rund einer Sekunde“ hoặc „Sekundenbruchteile später verstummen die Triebwerke“. Không dùng „1,5“, không viết „nach 1,2 Sekunden schalten die Triebwerke ab“ |
| F21 | Kenneth Hecht, trưởng văn phòng thoát hiểm-hạ cánh-thu hồi Gemini, ngạc nhiên vì tổ bay không phóng ghế, „như lẽ ra phải làm nếu tuân thủ nghiêm luật mặt đất“; nếu tên lửa đã nhấc lên dù vài centimet, tắt máy sẽ làm nó rơi lại bệ, không lối thoát. Cả Schirra lẫn Stafford không cảm thấy chuyển động. Hội nghị NASA 1966: tổ bay „chẩn đoán đúng là không cần thoát hiểm“ | [SP4203] tr. 283; [SP121] (bài huấn luyện tổ bay); [OH-STAF] tr. 12-5 | |
| F22 | Lời Schirra lúc đó, giọng không chút cảm xúc: „Fuel pressure is lowering.“ | [SP4203] tr. 283 | Một nguồn; lời trích dùng được, gắn tên Schirra |
| F23 | Theo Stafford: người duy nhất được hô "liftoff" là một phi hành gia nhìn đáy tên lửa trên màn hình; hôm đó là Al Bean, và ông không hô. Al Bean là CAPCOM ở Cape hôm đó | [OH-STAF] tr. 12-5; [NASA-DUAL] (Bean làm CAPCOM ngày 12/12); [WP-6A] (Cape CAPCOM) | Chi tiết „không hô“ là lời kể của Stafford (1997): viết „Stafford erinnert sich…“ |
| F24 | Stafford 1997: „we could tell in the seat of our pants we hadn't lifted off at all, but also we had a dead man's curve of at least a second“ – tức **cả chuỗi** (kéo vòng chữ D, phản xạ, chuỗi pháo hoa ghế phóng) mất ít nhất khoảng 1 giây; phản xạ riêng của ông đo được khoảng 0,38 giây | [OH-STAF] tr. 12-6 | Câu "seat of our pants" là của **Stafford**, không phải Schirra. Không viết „1 giây phản xạ cộng thêm thời gian ghế“ |
| F25 | Vì đồng hồ cất cánh đã chạy, theo luật (mission rules / ground rules) chỉ huy Schirra lẽ ra phải kéo ngay vòng chữ D để kích hoạt ghế phóng; Schirra là người sẽ kéo vòng | [NASA-DUAL] („Mission rules dictated that he should immediately pull a D-shaped ring“); [SP4203] tr. 283 (Hecht: „as they should have if ground rules had been strictly followed“; „Schirra… would have been the one to pull the "D-ring"“); [WP-6A] | Văn bản luật gốc ngày 12/12 chưa tra được → lời: „Nach den Regeln hätte Schirra…“, không trích „luật ghi rằng…“. **Không nói vị trí vòng** (nguồn lệch: „giữa hai đầu gối“ [WP-6A] / „trên bảng điều khiển giữa“ [NASA-DUAL]); không nói tay ông "đặt trên vòng" |
| F26 | Phóng ghế từ bệ cần gia tốc hơn 20 g để ném ghế đủ xa khỏi tên lửa; ngay cả phi hành gia đã chuẩn bị tinh thần cũng có thể bị thương nặng; Stafford nghĩ tốt nhất ông cũng đau lưng hàng tháng | [SP4203] tr. 285; [NASA-DUAL] („blasting the astronauts safely away“); [WP-6A] | Lời: „mehr als das Zwanzigfache der Erdbeschleunigung“. Khoảng cách „800 ft / 240 m“: xem KHÔNG DÙNG |
| F27 | Schirra: „If that booster was about to blow … if we really had a liftoff and settled back on the pad, there was no choice. It's … death or the ejection seat.“ | [SP4203] tr. 285 | Một nguồn; lời trích dùng được, gắn tên Schirra |
| F28 | Stafford 1997: „So it turns out what we would have seen, had we had to do that, would have been two Roman candles going out, because we were 15 or 16 psi, pure oxygen, soaking in that for an hour and a half… NASA never tested it under the conditions… They did have some tests at China Lake… but what they did is fill it full of nitrogen.“ | [OH-STAF] tr. 12-6 (bản gỡ băng NASA); [WP-6A] (trích lại) | Nguyên văn theo **phỏng vấn 1997** (không phải hồi ký 2002); dùng „15 oder 16 psi“. Luôn gắn tên Stafford. Apollo 1 chỉ nhắc 1 câu, không hình cháy |
| F29 | Nếu phóng ghế, khoang tàu sẽ hỏng („would have ruined the spacecraft“) và tính mạng phi hành gia bị đe dọa | [NASM-JB]; [WP-6A] („ruin the spacecraft and delay the mission for months“, câu không dẫn nguồn riêng) | **Hạ câu chữ**: khoang hỏng có 2 nguồn; „hoãn hàng tháng“ chỉ có Wikipedia không dẫn nguồn → không nói „Monate“. Lời: „das Raumschiff wäre unbrauchbar gewesen“; không nói „zerstört“ |
| F30 | Sau vụ tắt máy, Seamans nói với Webb: Gemini 7 còn 6 ngày trên quỹ đạo, hy vọng đủ để tìm lỗi và phóng Gemini 6A | [SP4203] tr. 284; phép tính từ F60 (12/12 → 18/12) | Ghép F29 + F30 + F60 = lý do tiêu đề: khoang hỏng → không còn tàu 6 nào lên kịp trước khi Gemini 7 hạ cánh 18/12. Đây là **suy luận** từ các dữ kiện; lời kể dùng giả định „hätte… wohl“ |
| F31 | Khi khói tan, tháp dựng được nâng lên lại (thủ tục khẩn cấp làm chậm tới 11:28 EST); Guenter Wendt và đội McDonnell quay về phòng trắng, kiểm áp suất khoang, chờ tổ bay khóa an toàn pháo ghế phóng, rồi Wendt mở cửa và đỡ hai người ra; tổ bay ra khỏi khoang lúc 11:33 EST | [SP4203] tr. 283-284; [SP4002] 12/12 (11:28, 11:33) | Giờ đóng cửa khoang sáng 12/12 **không có nguồn** → không nói „zwei Stunden später“. Lời được: „Erst um 11:33 Uhr, gut anderthalb Stunden nach dem Abschalten, steigen die beiden aus“ |
| F32 | Tổng thống Johnson "rất phiền lòng" vì thất bại (qua cuộc gọi của Webb) | [SP4203] tr. 284 | Một nguồn; tùy chọn |
| F33 | Lúc đầu mọi người (kể cả báo chí) tin chỉ là phích cắm tuột; Merritt Preston họp báo; dự kiến phóng lại sau 4 ngày | [SP4203] tr. 284 | Một nguồn; kết thúc giả #1 |
| F34 | Đường đo lực đẩy cho thấy lực đẩy một động cơ đã sụt **trước** khi lệnh tắt được phát. Stafford: buồng đốt cả hai tăng áp, rồi một cái tụt | [SP4203] tr. 284; [SP4002] 12/12 („decaying thrust in one first stage engine subassembly before shutdown had been commanded“); [OH-STAF] tr. 12-7; [WP-6A] | |
| F35 | Từ 7 giờ tối 12/12, kỹ sư Aerojet ở Cape tháo động cơ từng món suốt đêm, không thấy gì | [SP4203] tr. 284; [WP-6A] | |
| F36 | Khoảng 9 giờ sáng 13/12, khi Charles Mathews ghé, một kỹ sư chạy vào báo đã tìm ra: một **nắp chắn bụi bằng nhựa** bỏ quên ở cổng nạp chất oxy hóa của máy sinh khí (gas generator) thuộc cụm động cơ bị sụt lực đẩy | [SP4203] tr. 284-285 (mốc 9 giờ, Mathews); [SP4002] 12/12 („protective dust cap… in the gas generator oxidizer injector inlet port“); [WP-6A] (động cơ số 2) | Vị trí nắp theo [SP4002]/[SP4203]; Stafford 1997 nhớ là "đường nhiên liệu" → không theo. Không nói "rạng sáng" (nguồn: 9 giờ sáng). Không nói giá "2 xu" (không nguồn) |
| F37 | Nhiều tháng trước, ở nhà máy Martin tại **Baltimore**, máy sinh khí được tháo ra làm sạch; khi tháo van một chiều ở cổng oxy hóa, thợ đậy nắp nhựa để chắn bụi, rồi quên khi lắp lại. Van nằm trên đỉnh động cơ, ngay dưới thùng nhiên liệu, không nhìn thấy được; mọi việc phải làm bằng gương soi và bằng tay | [SP4203] tr. 285; [NASA-S76] (Titan II lắp ráp ở Baltimore) | Chi tiết gương soi chỉ ở SP-4203. Chi tiết hình mạnh cho minh họa |
| F38 | Một cụm động cơ tầng 1 tăng lực đẩy bình thường; cụm kia (động cơ số 2, nơi có nắp nhựa) bị sụt lực đẩy và không lên được mức bay | [SP4002] 12/12; [SP4203] tr. 284; [OH-STAF] tr. 12-7; [WP-6A] (dẫn báo cáo Martin) | **Hạ câu chữ**: „gần 100% lực đẩy“ là diễn giải của Wikipedia, không có số đo trong nguồn đọc được → không nói phần trăm. Lời: „Ein Triebwerk baut normal Schub auf, das andere nicht“ |
| F39 | Nắp nhựa sẽ khiến hệ thống tắt máy chậm hơn chừng 1 giây so với lần tắt thực tế do phích cắm ([SP4002]: „would have caused shutdown about 1 second later“), tức khoảng giây 2,2 ([WP-6A] dẫn báo cáo Martin: T+2,2 s). Theo [WP-6A], tên lửa chỉ được nhả bệ ở T+3,2 s → kể cả không có phích cắm, tên lửa vẫn chưa rời bệ. Hội nghị NASA 1966: khả năng tắt tự động „đã ngăn cất cánh“ ở Gemini VI-A | [SP4002] 12/12; [SP121] („the automatic-shutdown capability was used successfully to prevent lift-off“); [WP-6A] (2,2 s; 3,2 s) | Mốc nhả bệ **3,2 s chỉ có ở Wikipedia** (báo cáo Martin gốc chỉ có bản sao Scribd, không mở được) → lời không đọc „3,2 Sekunden“ như số chắc; dùng „noch bevor die Rakete freigegeben worden wäre – so die spätere Auswertung“. raw.md 3,3-3,4 s: không dùng. **Không nói** nắp nhựa sẽ làm tên lửa rơi sập (trái nguồn) |
| F40 | Stafford 1997: „We launched and we had double failure that morning… it turns out they just kind of rattled and fell out, and that really saved our lives“ | [OH-STAF] tr. 12-7 | **Quan điểm hồi tưởng** của Stafford; lệch với F39 ([SP4002], [SP121]). „We launched“ là cách nói của ông, tên lửa không rời bệ. Lời: gắn tên Stafford, kể cạnh F39, trình tự kỹ thuật theo F39 |
| F41 | Hồ sơ cho thấy phích cắm đã lắp đúng; thử nghiệm cho thấy một số phích cắm lỏng hơn, tuột dễ hơn. Loại khó rút hơn, thêm dây an toàn, thành chuẩn cho Gemini | [SP4203] tr. 284; [WP-6A] | |
| F42 | Máy sinh khí được làm sạch và lắp lại ngày 13/12, không hư hại; kế hoạch chuẩn bị lại 96 giờ được rút còn 72 giờ → phóng 15/12. Thực tế từ lúc tắt máy (12/12, 9:54) tới lúc cất cánh (15/12, 8:37) khoảng 70 giờ 43 phút | [SP4203] tr. 285; [SP4002] 12/12, 15/12 (giờ) | 96 và 72 giờ là **mốc kế hoạch**. Lời: „in knapp drei Tagen“ |
| F43 | 15/12/1965, 8:37 sáng EST (8:37:26), Gemini 6A cất cánh; Schirra: „for the third time, go“ | [SP4203] tr. 286; [SP4002] 15/12; [NASA-6] (8:37:26); [GT06] tr. 1 (lift-off 13:37:26 GMT) | Lời trích chỉ ở SP-4203. Lần thứ ba = 25/10, 12/12, 15/12 |
| F44 | Vào quỹ đạo 161 × 259 km; lúc vào quỹ đạo chậm sau Gemini 7 khoảng 1.992 km ([SP4203]) / khoảng 1.900 km ([NASA-6]); quỹ đạo thấp hơn nên bay nhanh hơn, đuổi dần | [SP4203] tr. 286; [NASA-6]; [WP-6A] | Hai trị số chính thức → lời: „rund 2.000 Kilometer“ (mốc: lúc vào quỹ đạo, không phải lúc rời bệ) |
| F45 | Sau khoảng 3 giờ, radar bắt được Gemini 7: lần khóa đầu ở 246 dặm (~396 km) ([SP4002], [NASA-6]); khóa ổn định ở 434 km ([SP4203]) / 270 dặm (~435 km) ([NASA-S76], [NASA-DUAL]). Mốc 3 giờ 15 phút: [SP4203] là lúc CAPCOM báo sắp bắt được tín hiệu; [NASA-DUAL] là lúc radar tiếp xúc lần đầu | [SP4002] 15/12; [NASA-6]; [SP4203] tr. 286-287; [NASA-S76]; [NASA-DUAL] | Các trị số 396-435 km → lời: „nach gut drei Stunden erfasst das Radar Gemini 7 – aus rund 400 Kilometern“. Không nói „434“ hay „3:15“ như mốc chắc |
| F46 | Khoảng 5 giờ 4-5 phút sau phóng: Schirra báo thấy một điểm sáng phía trước, „có thể là một ngôi sao, có thể là VII“; Stafford: „It's either Sirius or VII.“ Đó là Gemini 7, phản chiếu nắng từ khoảng 100 km ([SP4203]) | [GT06] tr. 53 (C6 05:04:50 „I have a lighted target at about 12 o'clock. It may be a star and it may be VII“; P6 05:05:11 „It's either Sirius or VII“); [SP4203] tr. 287 (Schirra: „My gosh, there is a real bright star out there. That must be Sirius.“); [NASA-S76] | **Hai bản lời**: câu „My gosh… That must be Sirius“ có ở [SP4203] và [NASA-S76] nhưng **không có** trong bản gỡ băng [GT06]. Tiếng gốc (O-Ton) phải theo GT06 (người nói C6/P6 như trên). Lời kể: „Schirra sieht einen hellen Punkt – ein Stern? Stafford tippt auf Sirius. Es ist Gemini 7.“ |
| F47 | Hai tàu dừng cách nhau 120 ft (~37 m), không còn chuyển động tương đối: hội ngộ có người lái đầu tiên; khoảng 2:33 chiều EST, 15/12/1965 (19:33 UTC) (P6 lúc GET 05:56:51: „We have 120 feet steady“). Phòng điều khiển vẫy cờ nhỏ, Kraft và Gilruth châm xì gà | [GT06] tr. 76; [SP121-RDV] („at a distance of 120 feet“); [SP4002] 15/12 („about 120 feet“); [SP4203] tr. 287 („approximately 120 feet [40 meters]“); [NASA-6] (2:33 EST); [NASA-S76] (130 ft; xì gà) | Trang NASA hiện hành ghi „110 meters“ (lệch hẳn mọi nguồn khác, có lẽ lỗi đổi đơn vị) → không dùng. Lời: „knapp 40 Meter“ hoặc „rund 37 Meter“ |
| F48 | Schirra: „I don't think rendezvous is over until you are stopped—completely stopped—with no relative motion between the two vehicles, at a range of approximately 120 feet. That's rendezvous!“ | [SP4203] tr. 288 | Một nguồn; lời trích dùng được, gắn tên Schirra |
| F49 | Vostok 3 bay cách Vostok 4 khoảng 5 km (12/8/1962), nhưng ở hai mặt phẳng quỹ đạo khác nhau và không thể cơ động để dừng lại | [SP4203] tr. 287; [NASA-DUAL] („no closer than several miles“); [WP-6A] | |
| F50 | Bay giữ vị trí (stationkeeping) hơn ba vòng quanh Trái Đất, hai tàu giữ cự ly từ 1 ft (0,30 m) đến khoảng 300 ft (90 m); có lúc mũi đối mũi; có lúc 20 phút không ai chạm cần lái. Thời lượng: 5 giờ 19 phút qua ba vòng rưỡi ([NASA-6], [NASA-7]) | [SP4203] tr. 288; [SP4002] 15/12 („three and a half orbits at distances from 1 to 300 feet“); [NASA-6]; [NASA-7]; [NASM-JB] (sát tới 0,3 m; „khoảng năm giờ“) | Thời lượng lệch ([WP-6A] 270 phút; [NASA-DUAL] „five and a half hours“) → lời: „gut fünf Stunden“, „mehr als drei Erdumrundungen“. Khoảng cách gần nhất: „rund 30 Zentimeter“ / „einen Fuß“ |
| F51 | Bản gỡ băng: Borman (C7, GET 05:57:01): „You got a lot of stuff all around the back end of you.“ Hai phút sau Schirra (C6) thấy dây treo ở Gemini 7, ước dài 10-15 ft; Borman: „That's exactly where you have one, too.“; Schirra: dây „about 8 or 9 feet long and double wire“. [SP4203] tóm: dây, dải dài 3-5 m bay phất phơ sau cả hai tàu | [GT06] tr. 76-78; [SP4203] tr. 288 | **Hai bản**: SP-4203 rút gọn thành „So do you.“ của Schirra (không có trong GT06) → trích nguyên văn theo GT06. Lời: „Hinter beiden Kapseln flattern meterlange Drähte“ |
| F52 | Tấm „Beat Army“ hiện ở cửa sổ Gemini 6A, gửi Borman, người duy nhất xuất thân Học viện Lục quân West Point; Schirra, Stafford, Lovell từ Học viện Hải quân. Trận Army-Navy 27/11/1965 hòa 7-7. Ảnh NASA S65-64040 chụp từ Gemini 7 | [NASA-S65-64040]; [NASA-DUAL] (thông điệp của tổ bay Schirra và Stafford; học viện; tỉ số 7-7); [WP-BIO] (học viện) | **Ai cầm tấm bìa: nguồn lệch** → lời: „im Fenster von Gemini 6 erscheint ein Schild“ / „die Crew von Gemini 6 hält ein Schild ans Fenster“; không nêu tên người cầm. Không nói tấm bìa đang ở bảo tàng nào |
| F53 | Sáng 16/12 (GET 23:57:30 ≈ 8:35 EST), từ Gemini 6: „Gemini VII, this is Gemini VI. We have an object, looks like a satellite going from north to south, probably in a polar orbit… Looks like he might be going to reenter soon. Stand by one… You just might let me try to pick up that thing.“ Ngay sau đó (23:58:03) vang „Jingle Bells“ | [GT06] tr. 116; [SP4203] tr. 289; [NASM-JB]; [NASA-S76]; [NASA-DUAL] | **Người nói: nguồn lệch** – [GT06] ghi C6 (Schirra); [SP4203], [NASM-JB] ghi Stafford; [NASA-DUAL] ghi Schirra; [NASA-S76] chỉ ghi „Gemini VI“. Lời: „meldet Gemini 6“, **không gắn tên** người nói, không thẻ tên trên tiếng gốc. Nguyên văn theo [GT06] („probably in a polar orbit“) |
| F54 | Stafford lắc chuông nhỏ. Frances Slaughter (văn phòng tổ bay ở Cape) từng buộc chuông vào giày ông trong một buổi tập mô phỏng để đùa; ông mang chúng lên làm phần nhịp | [SP4203] tr. 289 (chú thích); [NASM-JB] („small sleigh bells“, Stafford lắc chuông); [NASA-DUAL] | Số chuông lệch (5 / 6 theo hai bản Smithsonian, không mở được) → chỉ nói „kleine Glöckchen“. Không dùng chuyện "mua ở cửa hàng tạp hóa" (raw, trái nguồn) |
| F55 | Kèn: Michael Kapp (nhà sản xuất đĩa) tặng Schirra một kèn harmonica nhỏ 4 lỗ ngày 8/12/1965. Đó là kèn Hohner „Little Lady“ 8 nốt; Schirra thổi | [SP4203] tr. 289 (chú thích); [NASM-JB]; [NASA-S76]; [WP-6A] | Không dùng "3,5 cm" (chưa nguồn chắc); NASM: „tiny harmonica“ |
| F56 | Hohner: hãng nhạc cụ Đức, Matthias Hohner thành lập năm 1857 ở Trossingen (nay thuộc bang Baden-Württemberg). Smithsonian gọi đây là „first musical interlude from space“; [NASA-S76]: kèn và chuông là „the first musical instruments played in outer space“. Hai người tặng kèn và chuông cho NASM năm 1967. Stafford (2005): „Wally came up with the idea… we practiced two or three times before we took off, but of course we didn't tell the guys on the ground.“ | [WP-HOHNER]; [NASM-JB]; [NASA-S76]; [WP-6A] | Nơi **sản xuất chiếc kèn này** chưa có nguồn → lời: „eine Mundharmonika der Firma Hohner aus Trossingen“ (nói về hãng), không nói „in Trossingen gebaut“. Lời: „gilt als das erste Musikinstrument, das im All gespielt wurde“ (không nói "Guinness") |
| F57 | Gemini 6A hạ cánh 16/12/1965, 10:28:50 EST (15:28:50 UTC), Tây Đại Tây Dương, sau 16 vòng. Thời gian bay 25 giờ 51 phút 24 giây (khớp phép trừ giờ phóng/hạ cánh). Cả tổ bay ở lại trong khoang khi khoang được cẩu lên tàu sân bay | [NASA-6]; [SP4203] phụ lục tr. PDF 547 (25 h 51 min 24 s); [SP4002] 16/12; [WP-6A] | [SP4203] chương 12 tr. 291 in „25 hours, 15 minutes, 58 seconds“ (lệch với phụ lục của chính sách; [NASA-S76] chép lại „25 hours and 16 minutes“) → theo 25:51:24. Lời: „gut 25 Stunden“ / „etwas mehr als einen Tag“. Độ lệch điểm đích lệch giữa các nguồn (7-8 dặm, 12,9 km, 13 km, 18 km) → không nói số |
| F58 | Lần thu hồi tàu vũ trụ có người lái đầu tiên được truyền hình trực tiếp qua vệ tinh, từ tàu sân bay USS Wasp (trạm mặt đất vệ tinh di động trên boong). [SP4203]: Schirra chọn ở lại trong khoang khi khoang được cẩu lên boong; [SP4002]: „the crew remained in the spacecraft“ | [SP4203] tr. 291; [NASA-DUAL] (trạm vệ tinh di động trên boong Wasp, truyền hình trực tiếp); [SP4002] 16/12 | Tên vệ tinh Early Bird / Intelsat I chỉ ở [WP-6A], [AX-6] → lời chỉ nói „per Satellit“. Lời về khoang: „die Crew bleibt in der Kapsel“ (cả hai), không nói chỉ Schirra. Không nói châu Âu/Đức xem trực tiếp (không nguồn) |
| F59 | Gemini 7 sau khi Gemini 6A hạ cánh (16/12, 10:28:50 EST) còn bay thêm **46 giờ 36 phút** (gần 2 ngày) tới lúc hạ cánh 18/12, 9:05:04 EST. Cuối chuyến hai động cơ điều chỉnh tư thế (số 3 và 4) chỉ phun nhiên liệu chưa cháy; pin nhiên liệu tới cuối ngày thứ 12 chỉ cho một phần công suất; hai khối pin được ngắt, bốn khối còn lại đủ điện tới lúc trở về. Borman đọc „Roughing It“ (Mark Twain), Lovell đọc „Drums along the Mohawk“ (Walter D. Edmonds) | Phép trừ F57 → F60; [NASA-7] („reentered two days later“); [NASA-DUAL] („remained in space two days after Gemini VI's return“); [SP4002] 4/12 (pin nhiên liệu, động cơ sau 283 giờ); [SP4203] tr. 291-292 (sách; động cơ 3 và 4; pin) | **Đã sửa lỗi nặng lượt 1** („còn gần 3 ngày“ sai phép tính). [SP4203] tr. 291 và [NASA-S76] ghi „almost three days“ / „three more days“, chỉ hợp nếu tính từ lúc hai tàu tách nhau tối 15/12 → **không dùng**. Lời: „Für Gemini 7 bleiben noch knapp zwei Tage“. Không nói "pin dự phòng" (nguồn: bốn khối pin nhiên liệu còn lại) |
| F60 | Gemini 7 hạ cánh 18/12/1965, 9:05:04 EST (14:05:04 UTC), Tây Đại Tây Dương, tàu thu hồi USS Wasp; 206 vòng; 330 giờ 35 phút 1 giây (13 ngày 18 giờ 35 phút) | [NASA-7]; [SP4203] phụ lục; [SP4002] 4/12; [WP-7] | |
| F61 | Gemini 7 giữ kỷ lục chuyến bay có người lái dài nhất tới Soyuz 9 (6/1970), và là chuyến dài nhất của Mỹ tới các chuyến Skylab (1973) | [NASA-DUAL]; [NASA-S76] („a mark that stood for more than 4 years“); [WP-7] | |
| F62 | Tháng 12/1968, Borman và Lovell bay cùng nhau lần nữa trên Apollo 8 (cùng William Anders), bay quanh Mặt Trăng | [NASA-DUAL]; [NASA-7] (Lovell); [WP-BIO] | Nối E001 (Apollo 8) được, một câu |
| F63 | Schirra chỉ huy Apollo 7 (10/1968), chuyến Apollo có người lái đầu tiên; là phi hành gia duy nhất bay cả Mercury, Gemini và Apollo. Sau vụ Apollo 1, ông đòi bằng được Wendt làm trưởng bệ cho chuyến Apollo của mình, thuyết phục Slayton và North American thuê Wendt | [NASA-DUAL] (Apollo 7, duy nhất cả ba chương trình); [WP-BIO] Schirra; [WP-WENDT] | Chuyện đòi thuê Wendt chỉ ở Wikipedia (hai trang) → lời dạng nhẹ: „Schirra setzte durch, dass Wendt wieder sein Pad Leader wurde“ được; không thêm chi tiết |
| F64 | Stafford bay tiếp Gemini 9A (1966), chỉ huy Apollo 10 (1969), chuyến tập dượt hạ cánh Mặt Trăng, chuyến có người lái thứ hai bay quanh Mặt Trăng | [NASA-DUAL]; [WP-BIO] Stafford | |
| F65 | Guenter (Günter) Wendt: sinh 28/08/1923 ở Berlin, mất 03/05/2010; sang Mỹ năm 1949; kỹ sư McDonnell, phụ trách đội đóng khoang ở bệ cho toàn bộ Mercury và Gemini; thời Thế chiến II là kỹ sư bay trên máy bay tiêm kích đêm của Luftwaffe | [WP-WENDT]; [SP4203] (vai trò pad leader, tr. 275, 283-284) | Tuổi tháng 12/1965: **42** (sinh nhật 28/8 đã qua). Quá khứ Luftwaffe: **không nhắc** trong tập (luật cứng 6); nếu nhắc phải kèm phê phán |
| F66 | Tuổi tháng 12/1965 (từ ngày sinh): Wally Schirra sinh 12/03/1923 → **42**; Thomas Stafford sinh 17/09/1930 → **35**; Frank Borman sinh 14/03/1928 → **37**; Jim Lovell sinh 25/03/1928 → **37** | [WP-BIO] | Thẻ nhân vật |
| F67 | Schirra từng bay Mercury-Atlas 8 „Sigma 7“ (6 vòng, 3/10/1962); Gemini 6A là chuyến bay vũ trụ đầu tiên của Stafford | [NASA-DUAL]; [NASA-S76] („space rookie Thomas P. Stafford“); [WP-BIO]; [SP4203] | |
| F68 | Schirra (1998) về khả năng điều khiển khi bay quanh Gemini 7: „There is no turbulence in space so there were no bumps in the road… I was amazed at my ability to maneuver. I did a fly-around inspection of Gemini 7, literally flying rings around it, and I could move to within inches of it in perfect confidence.“ | [AGLE98] (bài gốc, đã đọc bản lưu); [WP-6A] (trích lại) | Lời hồi tưởng 1998, gắn tên Schirra; tùy chọn |
| F69 | Sau khi gặp nhau, Stafford (P6, GET 06:03:39): „There just seem to be a little traffic up here, that's all.“ Trạm mặt đất Hawaii (CC, 06:03:43): „Call a policeman.“ | [GT06] tr. 79 | Một nguồn (bản gỡ băng chính thức). Người đáp là CAPCOM **trạm Hawaii**, không phải Elliot See ở Houston. Tùy chọn |
| F70 | Ngay sau „Jingle Bells“, CAPCOM ở Houston (CC, GET 23:58:36): „You're too much, …“ (chữ cuối không đọc được trong bản gỡ băng). CAPCOM Houston lúc đó là Elliot See | [GT06] tr. 116; [NASA-S76] (Elliot See là CAPCOM trong đoạn này) | Trích đúng „You're too much“, không thêm „Six“. Tùy chọn |

## Mâu thuẫn nguồn đã chốt (tóm tắt cho kịch bản)
1. **1,2 s / ~1 s / 1,5 s / 2,2 s / 3,2 s**: 1,2 s = phích cắm rơi, đồng hồ chạy ([SP4203], F19). Tắt máy: „khoảng một giây sau đánh lửa“ ([SP4002], [NASA-6]); 1,5 s chỉ ở [NASA-DUAL]/[WP-6A] → lời „nach rund einer Sekunde“ / „Sekundenbruchteile später“ (F20). Nắp nhựa sẽ gây tắt máy chậm hơn chừng 1 s ≈ 2,2 s ([SP4002], [WP-6A]); nhả bệ 3,2 s chỉ ở [WP-6A] → lời không đọc số 3,2 (F39). raw.md 3,3-3,4 s và „1,24 s“: bỏ.
2. **Thứ tự nhân quả lỗi kép**: (a) lực đẩy động cơ số 2 đã sụt vì nắp nhựa, trước khi có lệnh tắt (F34, F38); (b) phích cắm rơi ở 1,2 s → đồng hồ chạy + hệ thống tắt máy (F19-F20); (c) phát hiện nắp nhựa sáng 13/12 (F36); (d) theo NASA, không có phích cắm thì nắp nhựa vẫn làm hệ thống tắt máy chậm chừng 1 s, và việc tắt tự động đã ngăn cất cánh (F39). Phích cắm là thứ **tạo ra tín hiệu cất cánh giả**, tức tạo ra tình huống ghế phóng.
3. **Vì sao kéo D-ring làm mất cuộc gặp đầu tiên**: theo luật phải phóng ghế (F25) → gia tốc trên 20 g, có thể thương nặng (F26, F27) + nguy cơ cháy trong khoang oxy 15-16 psi theo Stafford (F28) → khoang tàu hỏng (F29, không nói „hàng tháng“) → Gemini 7 chỉ còn 6 ngày (F30) và hạ cánh 18/12 (F60). Lời kể dùng thể giả định („hätte… wohl“), không mạnh hơn nguồn.
4. **Khoảng cách**: điểm dừng hội ngộ 120 ft ≈ 37 m (F47; lời „knapp 40 Meter“; không dùng 110 m của trang NASA). Gần nhất 1 ft ≈ 30 cm (F50). Ban đêm 6-18 m ([SP4203]). Không dùng "2 m" của danh mục ảnh (chưa đối chiếu). Radar: „rund 400 Kilometer“ (F45). Lúc vào quỹ đạo: „rund 2.000 Kilometer“ (F44).
5. **Thời gian bay Gemini 6A**: 25 h 51 min 24 s (phụ lục SP-4203, NASA) vs 25 h 15 min 58 s (SP-4203 ch. 12) → „gut 25 Stunden“ (F57).
6. **Gemini 7 còn bao lâu sau khi 6A về**: 46 h 36 min = „knapp zwei Tage“ (F59; [NASA-7], [NASA-DUAL]); „gần 3 ngày“ của [SP4203]/[NASA-S76] chỉ đúng nếu tính từ tối 15/12 → không dùng.
7. **Ai nói „We have an object…“**: GT06 ghi Schirra (C6), SP-4203/NASM ghi Stafford → không gắn tên (F53). Kèn: Schirra; chuông: Stafford (F54, F55: các nguồn khớp).
8. **Câu „Sirius“**: GT06 khác SP-4203 → O-Ton theo GT06, lời kể không đặt câu „My gosh…“ trong ngoặc như nguyên văn băng (F46).

## KHÔNG DÙNG (raw.md có, không đối chiếu được hoặc trái nguồn)
- Câu gán cho Chris Kraft „greatest single piece of airmanship I ever saw…“ (raw nói từ *Flight*, 2001): không tìm thấy nguồn.
- Câu gán cho Schirra „You don't fly by the clock, you fly by the seat of your pants“ và „I had my hands on the sequence, not on the D-ring“: không tìm thấy; câu "seat of our pants" có thật là của **Stafford** (F24).
- Các câu raw.md ghi là trích SP-4203 nhưng **không có** trong SP-4203: „After burning for 1.5 seconds, the engines shut down“, „An electrical umbilical… dropped out 2.2 seconds early, 1.2 seconds after engine ignition“, „Mission rules dictated immediate ejection…“, „six minutes after launch… the target vanished from tracking screens“.
- „1,24 s“: không có trong toàn văn NTRS 19660020347 [GLVDEV]; chỉ thấy qua bản sao Scribd của báo cáo Martin ER 13227-6 (không truy cập được, không phải nguồn chính thức) → không dùng.
- Mốc nhả bệ „3,2 s“ như số chắc (chỉ [WP-6A]); „động cơ số 1 gần 100% lực đẩy“ (diễn giải của [WP-6A]).
- Ghế phóng phải ném phi hành gia „ít nhất 800 ft (~240 m)“: chỉ [WP-6A] (dẫn trang space1.com), không có trong nguồn NASA đã đọc.
- „Sứ mệnh hoãn hàng tháng“ sau khi phóng ghế: chỉ một câu Wikipedia không dẫn nguồn (F29).
- Vị trí vòng chữ D („giữa hai đầu gối“ / „trên bảng điều khiển giữa“): nguồn lệch (F25).
- Wendt đóng cửa khoang rồi „hai giờ sau“ mở lại: không có giờ đóng cửa trong nguồn (F31).
- Nắp nhựa sẽ làm tên lửa "hụt hơi rơi sập xuống bệ": trái với nguồn (F39).
- Nắp nhựa "2 xu", "nhỏ bằng đầu ngón tay"; phát hiện "rạng sáng" (nguồn: 9 giờ sáng).
- Lời „So do you.“ như nguyên văn của Schirra: chỉ là bản rút gọn của [SP4203], không có trong [GT06] (F51).
- Câu „My gosh, there is a real bright star out there. That must be Sirius.“ làm tiếng gốc: không có trong bản gỡ băng (F46).
- Tên người nói trong đoạn „We have an object…“: nguồn lệch (F53).
- „Còn gần 3 ngày“ cho Gemini 7 sau khi 6A hạ cánh: sai phép tính (F59).
- Gốc Thụy Sĩ của Schirra (làng Loco, Ticino, công dân danh dự 1976) và câu „It was easier for me to fly to the moon than to get up here“: không nguồn kiểm được. Wikipedia (dẫn Colin Burgess, *Sigma 7*, Springer 2016) ghi ông nội Adam Schirra di cư **từ Bayern**, trong khi danh mục Wikipedia lại ghi "gốc Thụy Sĩ-Ý" → lệch, chưa dùng.
- Đài quan sát Bochum / Heinz Kaminski thu sóng Gemini 6A/7; khán giả Đức xem trực tiếp qua Raisting / Eurovision: không nguồn.
- Kèn dài 3,5 cm, số chuông („5“/„6“: hai bản Smithsonian lệch, không mở được), "Guinness", Stafford "mua chuông ở cửa hàng tạp hóa", tấm BEAT ARMY "ở bảo tàng Học viện Hải quân", tên người cầm tấm BEAT ARMY: không nguồn, trái nguồn hoặc nguồn lệch.
- „You're too much, Six.“ (thêm chữ „Six“): bản gỡ băng không đọc được chữ cuối → chỉ dùng „You're too much“ (F70).
- Thể tích khoang 55 ft³ / 20-27 ft³ mỗi người, bộ G5C nặng 16 lb, "túi đồ lót niêm phong": chưa đối chiếu. (Lovell cởi đồ khoảng giờ thứ 45: đã có nguồn, xem F13.)
- Gemini 6A cách USS Wasp "6,6-7 hải lý"; khoảng cách tới điểm đích lúc hạ cánh (nguồn lệch); Gemini 6A lùi ra qua đêm (16 km [SP4203] / 10 dặm [NASA-S76] / 30 dặm [SP4002] / hơn 30 km [WP-6A] / 50 km [NASA-6]) → không nói số.
- Trang NASA hiện hành ghi điểm dừng hội ngộ „110 meters“: lệch mọi nguồn khác (F47).
- Phim „Proud Conquest: Gemini VII and VI“ (mã NASA HQ-146): bước 2a xác minh trước khi khai `footage.yaml`; không nhắc trong lời.
- Elliot See tử nạn 28/02/1966: đúng sự kiện nhưng ngoài trục chuyện; không đưa vào tập này.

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

