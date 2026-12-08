# Báo cáo cổng `qc-script` (Neon High) — Tập E006

## 1. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch04: `Der Stecker hat also nicht den Start gestoppt.` | **Nặng** | **Sai sự thật & tự mâu thuẫn** (mã F20, F39): thực tế phích cắm tuột *đã* kích hoạt lệnh tắt máy ngăn cất cánh (F39: „lần tắt thực tế do phích cắm“); câu này cũng mâu thuẫn trực tiếp với câu ngay trên đó (`Auch ohne den Stecker hätte die Kappe das System auslösen lassen. Nur etwa eine Sekunde später.`). Điều phích cắm *không* làm là trở thành yếu tố duy nhất cứu mạng họ. | `Der Stecker hat die beiden also nicht allein vor einem Fehlstart bewahrt. Vor allem hat er die Uhr im Cockpit anlaufen lassen.` |
| Hook (toàn đoạn mở đầu, 218 chữ ≈ ~1:40 ở 130 chữ/phút): `Zieht er?` (~1:11) và `Warum hätte ein einziger Zug an diesem Ring die NASA genau dieses Treffen kosten können?` (~1:33) | Nhẹ | **Câu hỏi lớn trễ quá mốc 60 giây đầu** (tiêu chí kênh mẫu #1: 5/10; `brief.md` mục 3 đặt hook 0:00–0:50). Đoạn giải thích phích cắm và dẫn sang Gemini 7 hơi dài, đẩy câu hỏi tiêu đề sang phút thứ hai. | Rút gọn khoảng 45–55 chữ ở đoạn 2–3 và đoạn 5 (giữ tên `Gemini 6`, Schirra, Stafford trong 30 s đầu và `136 Tonnen`, `eins Komma zwei Sekunden` trong 45 s đầu) để câu hỏi `Warum hätte ein einziger Zug…` rơi vào khoảng giây 50–58. |
| Hook: `Über den beiden, im Orbit, kreist seit acht Tagen Gemini 7.` | Nhẹ | **Làm tròn thời gian hơi quá** (mã F11, F18): từ 14:30 ngày 4/12 tới 9:54 ngày 12/12 là 7 ngày 19 giờ 24 phút, chưa đủ tròn 8 ngày. | `Über den beiden, im Orbit, kreist seit fast acht Tagen Gemini 7.` |
| ch01: `Viele halten das zuerst für zu gewagt.` | Nhẹ | **Thiếu dòng căn cứ rõ trong `facts.md`** (mã F08, F09): ý này có trong `brief.md` nhưng bảng dữ kiện `facts.md` chưa ghi dòng nguồn cho phản ứng hoài nghi ban đầu. | Nếu giữ câu này cần bổ sung dòng nguồn vào `facts.md` (từ SP-4203 tr. 269–272), hoặc viết gọn bám sát F08–F09: `Drei Tage später, am 28. Oktober, gibt das Weiße Haus in Texas den Plan bekannt.` |
| ch02: `Die Kapsel sei kleiner gewesen als der Vordersitz eines VW Käfer. […] Auf dem Raum einer Vorderbank.` và ch06: `Nach 330 Stunden und 35 Minuten auf dem Raum eines Käfer-Vordersitzes.` | Nhẹ | **Dịch sát tiếng Anh + sai chi tiết xe + dùng lời ví như số đo** (mã F14): „front seat of a Volkswagen Bug“ là hàng ghế trước (2 ghế rời: `die Vordersitze`), không phải một ghế (`der Vordersitz`) và VW Käfer không có băng ghế liền (`Vorderbank`). Ngoài ra, câu ở ch06 nhắc lại `auf dem Raum eines Käfer-Vordersitzes` như kích thước thật, lệch lưu ý F14 („chỉ là lời ví của Borman, không phải số đo“). | ch02: `Die Kapsel sei kleiner gewesen als die Vordersitze eines VW Käfer. Zwei erwachsene Männer. Zwei Wochen. Auf so engem Raum.`<br>ch06: `Nach 330 Stunden und 35 Minuten in dieser engen Kapsel.` |
| ch02: `Schon am 5. Dezember steht dort die nächste Titan II.` | Nhẹ | **Đại từ `dort` mơ hồ** (tiếng Đức): câu trước đang nói về Borman/Lovell và `am Boden`, còn `Rampe 19` ở tận đầu chương. | `Schon am 5. Dezember steht auf Rampe 19 die nächste Titan II.` |
| ch02: `Guenter Wendt bekommt den Zeitplan für die Rampe.` (đặt sau mốc 5/12) | Nhẹ | **Dễ hiểu nhầm trình tự thời gian** (mã F12, F15): đặt ở thì hiện tại sau câu ngày 5/12 khiến người nghe tưởng Wendt mới nhận lịch sau khi dựng Titan II, thực tế ông xem lịch trước khi Gemini 7 phóng (SP-4203 tr. 275). | `Schon zuvor hat Guenter Wendt den Zeitplan für die Rampe bekommen.` |
| ch03: `„Der Treibstoffdruck sinkt.“ Mehr sagt er nicht.` | Nhẹ | **Nói mạnh hơn dòng 1 nguồn** (mã F22, sổ lỗi 88): F22 chỉ có 1 nguồn [SP4203] ghi câu trích này, không xác nhận rằng Schirra hoàn toàn không nói thêm gì khác. | `„Der Treibstoffdruck sinkt.“ Kein Zittern, keine Hektik.` (hoặc bỏ câu `Mehr sagt er nicht.`) |
| ch03: `„Wenn wir wirklich abgehoben hätten und zurück auf die Rampe gesackt wären, dann gab es keine Wahl“, sagt Schirra später.` | Nhẹ | **Lệch thức động từ tiếng Đức**: mệnh đề `Wenn` dùng Konjunktiv II (`abgehoben hätten… gesackt wären`) nên mệnh đề chính cần dùng Konjunktiv II thay vì Indikativ Präteritum `gab es`. | `„Wenn wir wirklich abgehoben hätten und zurück auf die Rampe gesackt wären, dann gäbe es keine Wahl“, sagt Schirra später.` |
| ch03: `„zwei römische Lichter“` | Nhẹ | **Chính tả/ngữ nghĩa tiếng Đức**: loại pháo hoa *Römisches Licht* theo Duden viết hoa `Römische Lichter` để tránh hiểu nhầm sang „ngọn đèn La Mã“. | `„zwei Römische Lichter“` |
| ch05: `Gegen halb drei Uhr nachmittags Florida-Zeit ist es geschafft.` | Nhẹ | **Sai cách nói giờ tiếng Đức**: `halb drei` không đi kèm từ `Uhr`. | `Gegen halb drei nachmittags Florida-Zeit ist es geschafft.` |
| ch05: `Damals fliegen die sowjetischen Kapseln Wostok 3 und Wostok 4 etwa fünf Kilometer aneinander vorbei.` | Nhẹ | **Diễn đạt tiếng Đức thiếu tự nhiên**: `fünf Kilometer aneinander vorbei` dễ hiểu thành bay trượt quá nhau 5 km thay vì lướt qua ở khoảng cách 5 km. | `Damals fliegen die sowjetischen Kapseln Wostok 3 und Wostok 4 in etwa fünf Kilometern Abstand aneinander vorbei.` |
| ch06: `[KAPITEL: Ein Objekt auf Polbahn]` | Nhẹ | **Sai thuật ngữ tiếng Đức**: `Polbahn` là thuật ngữ động học; quỹ đạo cực trong vũ trụ gọi là `Polarbahn` (hoặc `polare Bahn`, khớp với chính câu lời đọc bên dưới `auf einer polaren Bahn`). | `[KAPITEL: Ein Objekt auf Polarbahn]` |

---

## 2. Xác nhận từng yêu cầu kiểm tra

- **Dữ kiện & kiểm dòng 1 nguồn (sổ lỗi 88)**: Không lọt bất kỳ chi tiết nào từ mục `KHÔNG DÙNG` trong `facts.md` (không 1,24 s / 1,5 s / 3,2 s / 240 m / hoãn hàng tháng / 110 m / Bochum / Raisting / gốc Thụy Sĩ / „So do you.“ / tên người nói đoạn UFO). Các dòng 1 nguồn (F07, F12, F23, F24, F27, F28, F37, F40, F43, F48, F63, F68) đều được gắn tên người nói hoặc nguồn cẩn thận; chỉ có 1 lỗi nặng sai nhân quả ở ch04 (`Der Stecker hat also nicht den Start gestoppt.`, F20/F39) và vài chỗ chỉnh nhẹ đã nêu trong bảng.
- **Trả lời hứa tiêu đề trước mốc 75%**: **ĐẠT.** Lời hứa của tiêu đề („Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet“) được trả lời đầy đủ ở **chương 3 (~43%–49% tập)** bằng 3 lớp lý do (nguy cơ chấn thương >20 g, nguy cơ cháy khoang oxy nguyên chất theo Stafford, và hỏng khoang tàu), chốt trực tiếp ở các câu:
  > `Nach dem Ausstieg per Schleudersitz wäre die Kapsel unbrauchbar gewesen. Gemini 7 aber hat an diesem Sonntag nur noch sechs Tage im Orbit. Mit einer unbrauchbaren Kapsel wäre in dieser Zeit wohl kein Start mehr möglich gewesen. Ein Zug am Ring, und das erste Treffen im All hätte wohl nicht stattgefunden.`
  Con số/mốc cốt lõi (`Gemini 6`, Schirra, Stafford trong ~15 s; `136 Tonnen Treibstoff` ~8 s; `Eins Komma zwei Sekunden` ~45 s) đều nằm trong 60 giây đầu.
- **Cấu trúc**: Mở giữa cảnh (K1), 4 bậc câu hỏi rõ, cài–trả mượt (đồng hồ buồng lái, Guenter Wendt đóng/mở cửa khoang, tiếng hô „Liftoff“ ngày 4/12 đối lập ngày 12/12), kết thúc giả cuối ch03 và cú lật lỗi kép ở ch04 tốt, không lặp chương. Chỉ cần rút gọn hook ~45–55 chữ để câu hỏi lớn nằm gọn trong 60 giây đầu.
- **Đạo đức**: Tôn trọng người chết (nhắc Apollo 1 đúng 1 câu trang trọng, không tả chi tiết bi kịch); không nhắc quá khứ Luftwaffe của Wendt (phù hợp `brief.md` mục 6 và luật cứng 6).
- **Điều mới so với video tiếng Đức**: Đạt đầy đủ theo `brief.md` (lỗi kép phích cắm + nắp nhựa Baltimore lắp bằng gương soi, gỡ huyền thoại „phích cắm cứu mạng“ bằng đối chiếu Stafford 1997 vs tài liệu NASA, thử nghiệm ghế phóng bằng nitơ ở China Lake, chi tiết Al Bean không hô „Liftoff“, góc DACH có nguồn).
- **Minh bạch AI**: **ĐẠT.** Không có câu hay chữ nào báo AI (giọng tổng hợp, ảnh AI) trong toàn bộ lời đọc.

---

## 3. Chấm 6 tiêu chí kênh mẫu (áp từ E006)

| # | Tiêu chí | Điểm | Nhận xét |
|---|---|---|---|
| 1 | Mở giữa cảnh, câu hỏi lớn rõ trong 60 giây đầu | **5/10** *(nhẹ)* | Mở giữa cảnh rất tốt, tên tàu/người/1,2 s vào sớm, nhưng hook dài 218 chữ đẩy câu hỏi lớn sang ~1:25–1:33. |
| 2 | Thang câu hỏi và cú rẽ đều tay (không quá 2–3 phút thiếu điều mới) | **9/10** | 4 bậc câu hỏi rõ, 20 điểm rẽ, nhịp chặt, kết thúc giả + cú lật hiệu quả. |
| 3 | Giọng điều tra quanh nhân chứng: tiếng gốc hoặc tài liệu gốc ở mỗi phần ba | **8/10** | Phần ba 1 có `o01` (~3,9 phút); phần ba 2 có trích băng Schirra, phỏng vấn Stafford 1997, đường đo lực đẩy và báo cáo NASA 1966; phần ba 3 có `o02` (~14,4 phút) và `o03` (~17,7 phút). |
| 4 | Một nhân vật làm sợi chỉ cảm xúc, được dừng lại kể | **8/10** | Wally Schirra xuyên suốt toàn tập (quyết định trên bệ → 30 cm → harmonica → Apollo 7), kết hợp tuyến phụ ấm áp Guenter Wendt. |
| 5 | Chạm khán giả DACH trong 3 phút đầu (khi có chất liệu thật) | **9/10** | Guenter Wendt (Berlin) vào ngay đầu ch01 (~2:00–2:10); sau đó có VW Käfer (ch02) và Hohner Trossingen (ch06), tự nhiên và có nguồn. |
| 6 | Không kể liệt kê biên niên ở giữa tập | **9/10** | Ch02–ch04 dựng theo mạch đua thời gian và điều tra nguyên nhân, không liệt kê khô khan. |

---

## 4. Đề xuất bổ sung cho `core/lexicon.yaml` (từ/tên/viết tắt TTS dễ đọc sai)

- **Tên tàu, chương trình & số La Mã**: `Gemini 6`, `Gemini 6A` (đọc `sechs A`, thống nhất phát âm `Gemini`), `Gemini 7`, `Titan II` (`Titan zwei`), `Agena`, `Sojus 9`, `Skylab`, `USS Wasp` (tránh đọc kiểu Đức `Uss Wasp`).
- **Tên riêng tiếng Anh / dễ lệch trọng âm**: `Wally Schirra`, `Tom Stafford`, `Jim Lovell` (tránh đọc `Lo-well`), `Al Bean` (tránh đọc thành `AI` hoặc `Ahl`), `Guenter Wendt` (bảo đảm đọc `Günter`), `McDonnell`, `Aerojet`, `Chris Kraft`, `Mark Twain`.
- **Địa danh & cụm tiếng Anh**: `Cape Kennedy`, `China Lake` (TTS Đức rất hay đọc `Chi-na` tiếng Đức), `Baltimore`, `Pad Leader`, `Air Force`, `No joy`, `Spirit of ’76` (dấu nháy `'76` dễ làm TTS vấp), `Liftoff`, `VW Käfer` (`VW` → `Fau-Weh`), `BEAT ARMY` (chữ in hoa toàn bộ dễ bị đánh vần từng chữ), `Jingle Bells`, `Little Lady`, `Smithsonian-Museum`, `Roughing It`, `Drums along the Mohawk`.

---

## 5. Bảng điểm theo `docs/qc-checklist.md` (Kịch bản)

| Mục | Điểm |
|---|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 13 / 20 |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 12 / 15 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 17 / 20 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 / 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 16 / 20 |
| Điều mới so với video tiếng Đức cùng đề | 10 / 10 |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 / 5 |
| **Tổng** | **83 / 100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 83; LỖI NẶNG: 1
