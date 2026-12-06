# Báo cáo QC kịch bản (qc-script) – E005 (Apollo 11)

## 1. Đánh giá theo 7 mục cổng kịch bản

1. **Dữ kiện khớp `facts.md` (15/20):**
   - Toàn bộ con số, mốc giờ (GET/UTC/MEZ), tên người, tên thiết bị, lời trích chính và số lần báo động (4× 1202 + 1× 1201 = 5 lần) khớp `facts.md` và `oton.yaml`.
   - **Còn 1 lỗi nặng** ở `ch03`: câu *"Die Leute im Nebenraum nahmen es nicht so ernst."* không có căn cứ trong `facts.md` và **tự mâu thuẫn trực tiếp** với câu ngay trước đó dẫn `F29` (*"dass dieser Moment alle zu Tode erschreckt hat"* – chính Garman, người ngồi phòng sau, kể vậy).
   - **Các câu thiếu căn cứ trong `facts.md` (lỗi nhẹ):**
     - `ch03`: *"Garman hilft ihnen dabei, Computerfehler zu erfinden."* (không có trong `facts.md`; `F62` chỉ nêu một người của Koos muốn cài lỗi).
     - `ch04`: *"Die Fähre dreht sich nicht."* (không có trong `facts.md`).
     - `ch06`: *"Den Computer lässt er weiter die Sinkrate regeln."* (đúng về mặt kỹ thuật chế độ P66 nhưng chưa có trong `facts.md`, cần bổ sung nguồn vào `facts.md` hoặc lược bớt).
     - `ch07`: *"Und dann ein Satz, den in Houston noch nie jemand gehört hat, in keiner einzigen Übung."* (`F47` chỉ ghi Garman nhớ câu bụi của Aldrin và nghĩ *"My god, this is the real thing"*, không có ý "chưa từng nghe trong bất kỳ buổi tập nào").
   - **Lệch nhẹ so với nguồn (lỗi nhẹ):** `ch05` (*"seine eigene Stimme"* → `F33` là lời nói *"Same type!"* được Bales và Duke lặp lại, không phải giọng của chính Garman vang qua dây); `ch06` (*"Eagle sinkt nicht."* → tàu hạ rất chậm khi bay ngang qua hố, không phải ngừng hạ hoàn toàn); `ch08` (*"der Jahre alt ist"* → `F22` không ghi mốc năm thử LM-1, thực tế khoảng 1,5–2 năm, dùng số nhiều *"Jahre"* hơi quá).

2. **Lời hứa của tiêu đề (15/15):**
   - Tiêu đề đã duyệt (`promise.md`): *"Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte"*.
   - Con số trong tiêu đề xuất hiện trong 60 giây đầu: *"Apollo 11"* (~giây 6), *"Er ist 26 Jahre alt."* (từ thứ 108 + 4,8 giây tiếng gốc/nghỉ ≈ giây 50–55).
   - **Câu trả lời hứa trước mốc 75%:** Lời hứa cốt lõi (vì sao chàng trai 26 tuổi dám nói "Go" bất chấp báo động) được trả trực tiếp ở `ch04` (~44% kịch bản): *"Für Garman heißt das: Solange der Alarm nicht ständig kommt, fliegt der Computer weiter. Er sagt es Bales über die Leitung. ‚Solange es sich nicht wiederholt, ist es in Ordnung.‘ … Bales sagt: Go. Kranz gibt es weiter an Duke. Und Duke funkt zum Mond."* + `[O-TON o02]`, và khép lại trọn vẹn mạch hạ cánh tại `ch07` (~72%, trước mốc 75%).

3. **Cấu trúc (19/20):**
   - Mở giữa cảnh rất tốt (20/07/1969, sau 21 giờ ở Đức, đèn báo động 1202 sáng ngay giữa lúc hạ cánh, kèm `[O-TON o01]`).
   - Thang câu hỏi rõ và nối nhịp đều tay từ đầu đến cuối; cấu trúc hồi tưởng `ch00 → ch02 → ch03` không lặp chương, không kể một chuyện hai lần; cài – trả (tờ giấy viết tay, sai lầm 11 ngày trước, mốc nhiên liệu 30 giây vs 45 giây) khít mạch.
   - **Góp ý nhẹ:** Ở `ch04`, câu *"Hamilton ist am 30. September 2026 gestorben, mit 90 Jahren."* đặt ngay giữa cao trào 27 giây chờ lệnh "Go" làm hơi đứt nhịp thời gian thực năm 1969; chuyển sang `ch08` (khi nhắc phòng thí nghiệm MIT) hoặc `ch10` (cùng đoạn kết về Garman) sẽ giữ mạch căng thẳng tốt hơn.

4. **Đạo đức (10/10):**
   - Sứ mệnh không có người tử nạn. Việc nhắc Margaret Hamilton (2026) và Jack Garman (2016) qua đời trang trọng, đúng mực. Không dính chủ đề Quốc xã. Bảo vệ tổ bay khỏi gán lỗi sai sự thật ở công tắc radar (`F25`).

5. **Tiếng Đức & đọc thành tiếng / TTS (17/20):**
   - Tiếng Đức tự nhiên, gãy gọn, giàu nhịp phim tài liệu (trung bình 7,7 từ/câu), ngữ pháp và giống danh từ chuẩn, xưng *"ihr"* nhất quán.
   - **Kiểm tra cảnh báo `qa/script_check.md`:** Câu *"Er merkt: Sie sind zu früh dran."* là đại từ ngôi 3 số nhiều ("họ" – Armstrong và Aldrin), viết hoa đúng quy tắc sau dấu hai chấm, **không phải** lỗi xưng *"Sie"*.
   - Còn 1 câu lồng mệnh đề dài khó đọc ở `ch10`, vài chỗ diễn đạt nhỏ (`ch02`, `ch03`, `ch05`, `ch09`), không nhất quán từ `Plastikscheibe`/`Plastikfolie` (`ch03`/`ch10`), và đặc biệt là rủi ro TTS với chữ số `1202`/`1201` (lúc viết chữ, lúc viết số), `Saturn V`, `MIT` (dễ đọc thành giới từ *"mit"*).

6. **Điều mới so với video tiếng Đức cùng đề (10/10):**
   - Đủ toàn bộ góc mới theo `brief.md`: buổi mô phỏng cuối và lời Richard Koos (OH 2023), kênh thoại phòng sau và cuộn băng Lynn Dunseith, lỗi lệch pha 800 Hz biết từ LM-1 nhưng không sửa, 13% năng lực tính toán, phản biện của Paul Fjeld, gỡ huyền thoại nhiên liệu (~350 kg / ~45 giây), ống nhiên liệu đóng băng sau khi đáp, bài phát biểu *"Stop / Wait / Go"* của Nixon.

7. **Minh bạch AI (5/5):**
   - Không có bất kỳ câu hay từ nào báo AI (giọng tổng hợp, ảnh AI) trong toàn bộ lời đọc.

---

## 2. Bảng lỗi và đề xuất sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| `ch03`: „Die Leute im Nebenraum nahmen es nicht so ernst.“ | **Nặng** | Không có căn cứ trong `facts.md` và mâu thuẫn trực tiếp với câu ngay trước dẫn `F29` („alle zu Tode erschreckt hat“, do chính Garman ở phòng sau kể). | Xóa câu này, nối thẳng sang Kranz: `Gene Kranz ist alles andere als zufrieden. Er denkt nicht an die Übung.` (khớp `F62`) |
| `ch03`: „Garman hilft ihnen dabei, Computerfehler zu erfinden.“ | Nhẹ | Không có căn cứ trong `facts.md` (`F62` chỉ nêu một người của Koos cài lỗi). Cần bổ sung nguồn `[GAR]` vào `facts.md` hoặc bỏ câu này. | *(Bỏ câu, hoặc giữ nguyên nếu bổ sung trích dẫn `[GAR]` vào `facts.md`)* |
| `ch02`: „Sie werden zu weit hinten landen, jenseits des Zielgebiets.“ | Nhẹ | „zu weit hinten“ dễ gây hiểu nhầm hướng bay (hụt/lùi sau thay vì bay vượt qua điểm đích „land long“). | `Sie werden zu weit fliegen, über das Zielgebiet hinaus.` |
| `ch02`, `ch04`, `ch05`: „Es ist ein 1202.“ / „Was ist ein 1202?“ / „1202“ / „1201“ | Nhẹ | Viết lẫn lộn giữa chữ (`Zwölfhundertzwei`, `Zwölfhunderteins`) và số (`1202`, `1201`); TTS tiếng Đức dễ đọc số thành „eintausendzweihundertzwei“. | Thống nhất viết chữ `Zwölfhundertzwei` / `Zwölfhunderteins` trong kịch bản (hoặc khai trong `core/lexicon.yaml`). |
| `ch02`: „Eine Saturn V hebt ab.“ | Nhẹ | TTS dễ đọc chữ số La Mã `V` thành „Saturn Fau“ thay vì „Saturn fünf“. | `Eine Saturn fünf hebt ab.` (hoặc khai `Saturn V` trong `core/lexicon.yaml`). |
| `ch03`: „Sie gehen den ganzen Code durch, Alarm für Alarm.“ | Nhẹ | „den ganzen Code“ dễ hiểu là toàn bộ mã nguồn máy tính, trong khi `F31`/`F64` là rà toàn bộ các mã báo động. | `Sie gehen alle Alarmcodes durch, einen nach dem anderen.` |
| `ch04`: „Hamilton ist am 30. September 2026 gestorben, mit 90 Jahren.“ | Nhẹ | Chèn mốc 2026 ngay giữa 27 giây căng thẳng năm 1969 làm hơi đứt mạch nhập vai (cũng nên khai `MIT` vào lexicon để TTS không đọc thành „mit“). | Chuyển câu này sang `ch08` (đoạn nhắc phòng thí nghiệm MIT) hoặc `ch10` (đoạn kết về Bales & Garman). |
| `ch04`: „Die Fähre dreht sich nicht.“ | Nhẹ | Không có căn cứ riêng trong `facts.md`. | `Die Fähre fliegt stabil.` (khớp `F24`, `F65`) |
| `ch05`: „Über Funk geht es in Sekunden hin und her.“ | Nhẹ | Chuỗi lệnh chạy một chiều từ phòng sau ra tới Mặt Trăng, không phải „hin und her“ (qua lại). | `In Sekunden läuft der Ruf die Kette entlang.` |
| `ch05`: „er habe seine eigene Stimme durch die Leitungen hallen hören.“ | Nhẹ | Lệch nhẹ so với `F33`: Garman nghe *từ ngữ* của mình được Bales và Duke lặp lại, không phải giọng của chính ông vang vọng. | `er habe seine eigenen Worte durch die Leitungen hallen hören.` |
| `ch06`: „Den Computer lässt er weiter die Sinkrate regeln.“ | Nhẹ | Đúng thực tế (P66) nhưng chưa ghi trong `facts.md`. | Bổ sung vào `facts.md` (từ `[ALSJ]`), hoặc rút gọn: `Er übernimmt die Richtung selbst.` |
| `ch06`: „Aldrin kann nicht nach draußen schauen.“ | Nhẹ | Hơi tuyệt đối (Aldrin tập trung đọc đồng hồ, không phải không thể nhìn ra ngoài). | `Aldrin schaut kaum nach draußen.` |
| `ch06`: „Und die Zahlen zeigen: Eagle sinkt nicht.“ | Nhẹ | Hơi quá tay so với thực tế tàu vẫn hạ chậm khi lướt ngang qua hố (`F40`, `F44`). | `Und die Zahlen zeigen: Eagle sinkt kaum noch.` |
| `ch07`: „Und dann ein Satz, den in Houston noch nie jemand gehört hat, in keiner einzigen Übung.“ | Nhẹ | Không có căn cứ trong `facts.md` (`F47` chỉ nêu phản ứng của Garman khi nghe nhắc tới bụi). | `Und dann sagt Aldrin etwas, das es in keiner Simulation so gab.` *(hoặc đơn giản hơn, bám sát `F47`: `Und dann ein Satz, der alles real macht.`)* |
| `ch08`: „Und da liegt ein Fehler, der Jahre alt ist.“ | Nhẹ | `F22` không nêu mốc năm thử LM-1 (thực tế chưa tròn hai năm trước 07/1969). | `Und da liegt ein alter Fehler.` hoặc `Und da liegt ein Fehler, der längst bekannt war.` |
| `ch09`: „Armstrong sei auch mit den Alarmen weitergeflogen, weil die Fähre sich gut anfühlte.“ | Nhẹ | Nên dùng Konjunktiv II (`wäre`) để thể hiện rõ ý giả định của Koos („vẫn sẽ bay tiếp dù không có buổi tập“, `F65`). | `Armstrong wäre auch so weitergeflogen, weil die Fähre sich gut anfühlte.` |
| `ch10`: „Das sei der junge Mann, der, als die Computer verwirrt schienen und er ‚Stopp‘ hätte sagen können oder ‚Warte‘, ‚Go‘ gesagt hat.“ | Nhẹ | Mệnh đề lồng kép (23 từ) khó ngắt hơi và dễ bị cứng ngữ điệu khi TTS đọc thành tiếng. | `Das sei der junge Mann, der „Go“ gesagt hat – als die Computer verwirrt schienen und er „Stopp“ oder „Warte“ hätte sagen können.` |
| `ch03` vs `ch10`: „Plastikscheibe“ / „Plastikfolie“ | Nhẹ | Dùng hai từ khác nhau cho cùng „piece of plastic“ (`F31`). | Thống nhất dùng `Plastikfolie` (hoặc `Plastikscheibe`) ở cả hai chương. |

---

## 3. Đề xuất mục cho `core/lexicon.yaml` (tránh lỗi phát âm TTS Konrad)

- **Viết tắt & số dễ đọc sai (ưu tiên cao):** `MIT` (tránh đọc thành giới từ *mit*), `Saturn V` → *Saturn fünf*, `1202` → *Zwölfhundertzwei*, `1201` → *Zwölfhunderteins*, `GUIDO`, `Capcom`.
- **Tên riêng & thuật ngữ tiếng Anh/nước ngoài:** `Steve Bales`, `Jack Garman`, `Gene Kranz`, `Charlie Duke`, `Richard Koos`, `Paul Fjeld`, `Lynn Dunseith`, `Buzz Aldrin`, `Neil Armstrong`, `Michael Collins`, `Margaret Hamilton`, `Ottumwa`, `Iowa`, `Houston`, `Eagle`, `the Trench`, `Guidance Officer`, `West Crater`, `Same type`, `Rendezvous-Radar`.

---

## 4. Bảng điểm (`docs/qc-checklist.md` – Kịch bản)

| Mục | Điểm đạt / Tối đa |
|---|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 15 / 20 |
| Lời hứa của tiêu đề trả trước mốc 75%; con số tiêu đề trong 60 giây đầu | 15 / 15 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 19 / 20 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 / 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 17 / 20 |
| Điều mới so với video tiếng Đức cùng đề | 10 / 10 |
| Lời đọc không có câu nào báo AI (từ E002) | 5 / 5 |
| **Tổng** | **91 / 100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 91; LỖI NẶNG: 1
