# Báo cáo cổng kịch bản (`qc-script`) – Tập E003

## 1. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00: *„Der Flügel treibt langsam davon, hinaus in die Dunkelheit.“* | Nhẹ | Hơi vênh với ch06 (*„bis die Sonne aufgeht. Bei Tageslicht kann man genau verfolgen, wohin er treibt“*): dễ gây hiểu nhầm cánh pin bị thả trong bóng tối thay vì ban ngày ngoài không gian. | *„Der Flügel treibt langsam davon, hinaus ins All.“* |
| ch00: *„Eine Astronautin steht auf einem Roboterarm…“* & ch06 (EVA-4): *„Thornton steht auf dem Arm, Nicollier fährt sie in Position. Sie zieht das alte Lichtmessgerät aus dem Teleskop. Dann schiebt sie COSTAR an seine Stelle…“* | Nhẹ | Thiếu căn cứ trong `facts.md`: `F37` và `F40` không ghi ai đứng trên tay máy; `F40` ghi cả hai người (`Thornton/Akers rút HSP, lắp COSTAR`), kịch bản bỏ mất vai trò của Akers ở EVA-4. (Nên sửa lời khớp `F40` hoặc bổ sung nguồn vào `facts.md`.) | ch06: *„Thornton und Akers ziehen das alte Lichtmessgerät aus dem Teleskop. Dann schieben sie COSTAR an seine Stelle…“* |
| ch01: *„Ein Teleskop über der Luft, die das Licht der Sterne zum Flimmern bringt.“* | Nhẹ | Cách diễn đạt *„über der Luft“* không tự nhiên trong tiếng Đức phim tài liệu (nghe hơi trẻ con). | *„Ein Teleskop über der Erdatmosphäre, die das Licht der Sterne zum Flimmern bringt.“* |
| ch01: *„Zwei Astronauten machen sich schon für einen Notfall-Ausstieg bereit.“* | Nhẹ | Chi tiết nhỏ chưa ghi rõ số lượng trong `facts.md` (`F09b` chỉ ghi *„chuẩn bị EVA dự phòng“*). | Giữ câu và bổ sung số phi hành gia (2) vào `facts.md`, hoặc sửa: *„An Bord bereitet man sich schon auf einen Notfall-Ausstieg vor.“* |
| ch01 cuối chương (*„Statt etwa 70 Prozent landen nur rund 15 Prozent…“*) | Nhẹ | Lệch mốc thời gian trong `promise.md`: dù nghĩa định tính của *„blind“* (*„verwaschenen Fleck“*) có từ ~0:35, nhưng giải thích định lượng 70% vs 15% và đường tia sáng (chỗ đặt sa bàn trước 2:00) lại rơi vào ~3:15–3:35 (sau `[O-TON o01]` ở ~3,1 phút). | Chuyển phần giải thích đường tia sáng + 70% vs 15% lên sớm hơn (ngay sau ch00 hoặc đầu ch01, trước mốc 2:00) nếu muốn đặt sa bàn quang học trước 2:00 đúng `promise.md`. |
| ch03: *„Und im Kinofilm ‚Die nackte Kanone 2½‘…“* | Nhẹ | Ký tự phân số Unicode `2½` rất dễ khiến TTS (Konrad) đọc lỗi hoặc đọc sang tiếng Anh. | *„Und im Kinofilm ‚Die nackte Kanone zweieinhalb‘…“* (hoặc khóa trong `core/lexicon.yaml`). |
| ch04: *„Nach dem Unglück der Challenger 1986 und nach dem Spiegel braucht die Behörde einen Erfolg. Eine zweite Blamage vor laufenden Kameras kann sie sich nicht leisten.“* | Nhẹ | (1) *„nach dem Spiegel“* cụt nghĩa trong tiếng Đức; (2) đặt *„Eine zweite Blamage“* (nỗi bẽ mặt thứ hai) ngay sau thảm họa chết người Challenger dễ gây cảm giác thiếu tôn trọng nạn nhân và mơ hồ về số đếm. | *„Nach dem Unglück der Challenger 1986 und der Spiegel-Panne braucht die Behörde dringend einen Erfolg. Ein weiteres Scheitern vor laufenden Kameras kann sie sich nicht leisten.“* |
| ch06 (EVA-3 & EVA-5): *„…mit nur wenigen Millimetern Spiel.“* / *„Kleine Schrauben dürfen dabei nicht davonfliegen.“* | Nhẹ | Hai chi tiết mô tả chưa có dòng căn cứ tương ứng trong `facts.md` (`F39`, `F41`). | Bổ sung căn cứ vào `facts.md` hoặc lược bớt: *„Die neue WFPC2, rund 280 Kilogramm schwer, gleitet genau in ihre Schiene.“* / bỏ câu *„Kleine Schrauben…“* nếu không có nguồn. |
| ch06 (EVA-4): vị trí lắp COSTAR (~từ 1.494–1.549 / 1.949 chữ ≈ 77–80%) | Nhẹ | Trễ nhẹ so với mục tiêu *„STS-61 EVA-4 COSTAR trước mốc 75%“* trong `promise.md` mục 4 (tuy lời hứa chính của tiêu đề đã trả ở ch02 ~30% và giải pháp COSTAR ở ch04 ~55%). | Gọn bớt 60–80 chữ ở ch01 hoặc EVA-1/EVA-2 nếu muốn kéo đoạn lắp COSTAR về trước 75%. |
| ch07: *„Mitte Dezember im Institut für Hubble in Baltimore.“* | Nhẹ | *„Institut für Hubble“* không tự nhiên trong tiếng Đức. | *„Mitte Dezember am Weltraumteleskop-Institut in Baltimore.“* |
| ch08: *„Dorthin fliegt keine Raumfähre.“* | Nhẹ | Diễn đạt hơi lệch thời đại: tàu con thoi (*Raumfähre*) đã ngừng bay từ năm 2011, nói như vậy trong bối cảnh năm 2026 nghe như tàu con thoi vẫn đang bay ở nơi khác. | *„Dorthin kann kein Wartungsteam fliegen.“* |
| ch08: *„In diesen Tagen, Anfang Dezember, zeigt die NASA seine ersten Bilder.“* … *„Wenn ihr in diesen Tagen die ersten Bilder von Roman seht…“* | Nhẹ | Lặp nguyên cụm *„in diesen Tagen … die ersten Bilder“* trong vòng ~100 chữ (~45 giây). | Đoạn cuối: *„Wenn ihr jetzt die ersten Aufnahmen von Roman seht, dann steckt in ihnen auch diese Geschichte.“* |
| ch08: *„Die Geschichte eines Teleskops, das am Anfang fast nichts erkennen konnte.“* | Nhẹ | Nói quá và mâu thuẫn nhẹ với ch01 (`F12`, `F14`: ảnh Hubble nét hơn kính mặt đất với vật sáng, chỉ mất vật mờ). | *„Die Geschichte eines Teleskops, das am Anfang nur verschwommen sah.“* |

---

## 2. Đánh giá theo 7 mục (`docs/qc-checklist.md`)

1. **Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ — 17/20**
   - Toàn bộ ngày tháng, con số cốt lõi (`2,2 µm`, `1/50`, `1,3 mm`, `24.04.1990`, `27.06.1990`, `70%` vs `15%`, `2,4 m`, `1981`, `15% ESA`, `02.12.1993 4:27`, `04.12`, `05.12`, `12 phút`, `280 kg`, `290 kg`, `35 giờ 28 phút`, `13.12.1993`, `13.01.1994`, `2009`, `30.08.2026`, `2012 NRO`, `100×`, `1,5 triệu km`), tên riêng và 3 tiếng gốc (`o01` Broome, `o02` Covey, `o03` Mikulski) khớp hoàn toàn với `facts.md` và `oton.yaml`. Không có lỗi sai sự thật.
   - Trừ 3 điểm nhẹ cho các chi tiết nhỏ chưa có căn cứ rõ trong `facts.md` (ai đứng trên tay máy ở ch00/ch06, bỏ Akers ở EVA-4, *„wenigen Millimetern Spiel“*, *„Kleine Schrauben“*, *„Zwei Astronauten“* ở STS-31) và câu kết *„fast nichts erkennen konnte“* nói quá so với `F12/F14`.

2. **Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu — 12/15**
   - **Con số trong 60 giây đầu**: `2,2 Mikrometer` xuất hiện ở từ ~90 (~43 giây); `1,3 Millimeter` ở từ ~120 (~56 giây). Đạt.
   - **Câu trả lời hứa trước mốc 75%**:
     - Lời hứa chính của tiêu đề (*vì sao kính quan trọng nhất thế giới bị „mù“ vì 2 micromet*): trả cụ thể ở **ch02 (~26–31%)** bằng chuỗi câu: *„Doch an der Kappe war ein winziges Stück Farbe abgeplatzt. Der Laser traf die Kappe statt der Stange. Die Linse landete 1,3 Millimeter zu weit weg.“* và *„Andere, einfachere Prüfgeräte zeigten schon damals eine Abweichung. Doch man vertraute dem besten Messgerät mehr als den anderen…“*
     - Câu hỏi treo *làm sao sửa kính đang bay*: trả giải pháp cụ thể ở **ch04 (~52–56%)** bằng câu: *„Crocker hat die Idee: Kleine Spiegel an Armen, die zusammengeklappt in einen Kasten passen. Im Teleskop fahren sie aus und schieben sich genau vor die Instrumente. Daraus wird COSTAR…“*
   - Trừ 3 điểm nhẹ: giải thích định lượng `70%` vs `15%` (và cơ chế quang học cho sa bàn) rơi vào ~3:15–3:35 thay vì trước 2:00 như `promise.md`; và đoạn lắp COSTAR thực tế (EVA-4) rơi vào ~77–80% thay vì trước 75%.

3. **Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương — 18/20**
   - Mở giữa cảnh ấn tượng (12/1993, trên tay máy thả cánh pin qua châu Phi), lùi 1990 rồi đi xuôi mạch lạc tới 1994 và nối 2026.
   - Cài trước – trả sau làm rất tốt: cánh pin (ch00 → ch06), Nancy Grace Roman (ch01 *„Ihren Namen sollte man sich merken“* → ch08), gương dự phòng Kodak (ch02 → ch07). Không lặp chương, không kể một chuyện hai lần.
   - Trừ 2 điểm nhẹ: độ vênh nhỏ sáng/tối ở cảnh cánh pin (ch00 vs ch06), lặp cụm *„in diesen Tagen … die ersten Bilder“* ở ch08, và toàn bài chỉ có 1 câu hỏi tường minh (`ch02`); thêm 1–2 câu hỏi chuyển chương ngắn sẽ sắc hơn.

4. **Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã — 9/10**
   - Không có chi tiết phô cảnh cái chết, không phát băng tử nạn; không dính đề tài Quốc xã (Oberth cũng không đưa vào lời đọc).
   - Trừ 1 điểm nhẹ cho câu *„Eine zweite Blamage“* đứng sát *„Unglück der Challenger 1986“* ở ch04 (dễ bị nghe như xếp tai nạn chết người vào nhóm „bẽ mặt“).

5. **Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy — 17/20**
   - Giọng văn tài liệu tiếng Đức rất chắc, gọn, dễ đọc thành tiếng (trung bình 8,9 chữ/câu, chỉ 2 câu ≥ 20 chữ), đúng ngữ pháp và giống danh từ.
   - Trừ 3 điểm nhẹ cho một vài cụm chưa mượt (*„über der Luft“*, *„nach dem Spiegel“*, *„Institut für Hubble“*, *„keine Raumfähre“*) và ký tự `2½` dễ gây lỗi đọc TTS.

6. **Điều mới so với video tiếng Đức cùng đề — 10/10**
   - Đề tài chưa có video dài tiếng Đức nào theo `brief.md`, đồng thời cài đầy đủ góc nhìn mới và móc DACH mạnh: cơ chế mảng sơn đen 1,3 mm, phép thử phụ bị gạt, gương dự phòng Kodak, COSTAR từ vòi sen khách sạn ở Đức, Dornier Friedrichshafen, ESA 15%, nhân vật Claude Nicollier (Thụy Sĩ) giữ tay máy suốt 5 EVA, và nhịp thời sự nối kính Roman đầu tháng 12/2026.

7. **Lời đọc không có câu nào báo AI — 5/5**
   - Hoàn toàn sạch, không có bất kỳ câu hay chữ nào nhắc giọng tổng hợp, ảnh AI hay KI.

---

## 3. Đề xuất mục thêm/kiểm trong `core/lexicon.yaml` (tránh lỗi TTS Konrad)

- **Viết tắt, mã số, ký tự dễ đọc sai**:
  - `2½` → `zweieinhalb` (nên đổi thẳng trong kịch bản)
  - `WFPC2` → đọc nhất quán kiểu Đức (`We-Ef-Pe-Ze-zwei`) hoặc phiên âm rõ
  - `COSTAR` → `Kostar` (tránh nuốt âm hoặc nhấn sai)
  - `STS-61` → `Es-Te-Es einundsechzig` (tránh đọc dấu gạch thành *minus* hoặc đọc tiếng Anh)
  - `NRO` → `En-Er-Oh`
  - `M100` → `Em einhundert` (hoặc `Em hundert`)
  - `4:27 Uhr` → kiểm tra đọc `vier Uhr siebenundzwanzig` (tránh tách số kiểu Anh)
- **Tên riêng tiếng Anh / tiếng Pháp (dễ bị Đức hóa)**:
  - `Hubble` (tránh *Hub-bel*), `Endeavour` (rất hay bị đọc sai), `Discovery`, `Challenger`
  - `Claude Nicollier` (tiếng Pháp/Thụy Sĩ: *Klohd Ni-ko-ljeh*), `Lausanne` (*Lo-sann*), `Dornier` (*Dor-njeh*)
  - `Nancy Grace Roman` (*Nänsi Grejs Roh-men*, tránh đọc *Ro-mahn* như „cuốn tiểu thuyết“)
  - `Danbury, Connecticut` (*Konnektiket*), `Perkin-Elmer`, `Lew Allen` (*Luh Ällen*), `Loren Shriver` (*Schraiwer*), `Douglas Broome` (*Daglas Bruhm*), `Richard Covey` (*Kawi*), `Story Musgrave` (*Masgrejw*), `Tom Akers` (*Eykers*), `Kathryn Thornton`, `Kenneth Bowersox`, `Houston` (*Hjuhsten*)
  - `Hubble Deep Field`, `Smithsonian`

---

KẾT LUẬN: ĐẠT; ĐIỂM: 88; LỖI NẶNG: 0
