Báo cáo chấm cổng kịch bản tiếng Đức (`qc-script`) cho tập **E003** (`script.de.md`), đối chiếu với `facts.md`, `promise.md`, `brief.md`, `oton.yaml`, `qa/script_check.md`, `docs/review-brief.md` và `docs/qc-checklist.md`.

---

### 1. Bảng lỗi và đề xuất sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| **ch03:** `Doch Hubble hat einen Vorteil, den kein Teleskop vor ihm hatte.` | **Nặng** | **Sai sự thật và thiếu căn cứ trong `facts.md` (F23).** F23 chỉ ghi Hubble được thiết kế để bảo dưỡng trên quỹ đạo, không khẳng định "chưa kính nào trước đó có". Thực tế, vệ tinh quan sát Mặt Trời *Solar Maximum Mission (SolarMax)* (phóng 1980, mang các kính thiên văn Mặt Trời dạng mô-đun) đã được phi hành gia tàu con thoi sửa trực tiếp trên quỹ đạo tháng 4/1984 (STS-41-C). | `Doch Hubble hat einen entscheidenden Vorteil. Es wurde von Anfang an so gebaut, dass Astronauten es im All reparieren können.` |
| **ch08:** `… das der NASA 2012 zwei fertige Teleskope überlassen hat.` | **Nặng** | **Sai sự thật kỹ thuật và không khớp `facts.md` (F53).** F53 ghi NRO tặng phần cứng gồm hai kính 2,4 m, không phải "kính thiên văn hoàn chỉnh" (`fertige Teleskope`). Thực tế NRO chuyển giao hai cụm quang học/gương thô (optical telescope assemblies — chưa có thiết bị khoa học, hệ thống điện tử hay thân tàu). | `… das der NASA 2012 zwei fertige Teleskop-Optiken überlassen hat.` (hoặc `zwei ungenutzte Spiegelsysteme`) |
| **ch01:** `Statt etwa 70 Prozent landen nur rund 15 Prozent des Sternenlichts im scharfen Kern.` | Nhẹ | **Trễ mốc so với `promise.md` mục 4.** `ch00` đã giải thích nhanh nghĩa "blind" ở ~25s (`verwaschenen Fleck`), nhưng số liệu `70% / 15%` và đoạn giải thích cầu sai nằm sau `[O-TON o01]` ở ~3:15–3:25, trễ hơn mốc `< 2:00` mà `promise.md` đặt (đồng thời ảnh hưởng chỗ đặt sa bàn cầu sai trước 2:00). | Đưa 2 câu giải thích `70% / 15%` lên ngay sau câu `verwaschenen Fleck` ở `ch00` hoặc đầu `ch01` trước mốc 2:00, hoặc cập nhật lại mốc kế hoạch sa bàn trong `promise.md`. |
| **ch06:** `Am vierten Tag kommt die Brille… Am Boden melden die Techniker: Das Gerät antwortet.` | Nhẹ | **Lệch nhẹ mốc 75% của `promise.md` mục 4.** Nguyên nhân 2 µm (ch02, ~34%) và giải pháp COSTAR (ch04, ~57%) đã trả sớm, nhưng riêng mốc thực thi EVA-4 lắp COSTAR (mà `promise.md` ghi `trước mốc 75%`) đang rơi vào chữ 1.494–1.547 / 1.941 (**~77%–80%**). | Rút gọn khoảng 80–100 chữ ở `ch01`–`ch05` (hoặc nén nhẹ mô tả EVA-1/2/3) để đoạn EVA-4 lắp COSTAR kết thúc trước chữ thứ ~1.450 (<75%). |
| **Toàn kịch bản** (`ch02` có câu hỏi duy nhất `Wie kann so etwas passieren?`) | Nhẹ | **Thang câu hỏi ít điểm neo trực tiếp.** Cả bài 15,4 phút chỉ có 1 câu hỏi (`qa/script_check.md`: 0,1 câu hỏi/phút). Nửa sau câu chuyển tốt bằng câu trần thuật treo nhưng dễ phẳng ngữ điệu khi đọc bằng TTS. | Thêm 2–3 câu hỏi ngắn ở các điểm chuyển chương, ví dụ cuối `ch03`: `Doch wie repariert man ein Teleskop in fast 600 Kilometern Höhe?` hoặc cuối `ch06`: `Doch hat die Brille das Problem wirklich gelöst?` |
| **ch00:** `Eine Astronautin steht auf einem Roboterarm…` / **ch06:** `Er fährt die Astronauten an ihren Arbeitsplatz, oft auf wenige Zentimeter genau.` / `Thornton steht auf dem Arm…` | Nhẹ | **Chi tiết đúng lịch sử nhưng chưa có dòng căn cứ trong `facts.md` (F33, F37, F40).** | Bổ sung 1 dòng nguồn (NASA STS-61 Mission Report) vào `facts.md` cho việc Thornton đứng trên tay máy RMS ở EVA-2/EVA-4 và độ chính xác thao tác tay máy của Nicollier. |
| **ch07:** `Das Hubble Deep Field, Tausende Galaxien in einem winzigen Stück Himmel.` | Nhẹ | **Thiếu chi tiết số lượng trong `facts.md` (F47).** F47 chỉ ghi `Hubble Deep Field (1995)`, chưa ghi "Tausende Galaxien" (~3.000 thiên hà). | Bổ sung `(~3.000 Galaxien)` vào F47 trong `facts.md`. |
| **ch03:** `Im Sommer 1990 wird Hubble zum Witz… Und im Kinofilm „Die nackte Kanone 2½“ hängt ein Bild…` | Nhẹ | **Mốc năm hơi nhập nhằng & bẫy đọc TTS ở ký tự `2½`.** Phim ra mắt năm 1991 (F21), đặt liền sau `Im Sommer 1990` dễ gây hiểu nhầm năm; ký tự phân số `2½` rất dễ bị TTS đọc sai hoặc nuốt chữ. | `Und 1991 hängt im Kinofilm „Die nackte Kanone zweieinhalb“ ein Bild von Hubble neben der Titanic und der Hindenburg.` |
| **ch00:** `Gemacht wurde der Fehler nicht im All, sondern Jahre vorher auf der Erde.` | Nhẹ | **Tiếng Đức hơi cứng kiểu văn nói (`einen Fehler machen` ở thể bị động).** | `Entstanden ist der Fehler nicht im All, sondern Jahre zuvor auf der Erde.` |
| **ch01:** `… die erste Chefin für Astronomie der Behörde.` | Nhẹ | **Dịch hơi sát chữ từ "chief of astronomy", sắc thái hơi văn nói.** | `… die erste Chefastronomin der Behörde.` (hoặc `die erste Leiterin für Astronomie bei der NASA.`) |
| **ch01:** `Der Rest bildet einen Lichthof drumherum.` | Nhẹ | **`drumherum` hơi xuồng xã (Umgangssprache)** so với giọng phim tài liệu của toàn bài. | `Der Rest bildet einen hellen Lichthof darum herum.` (hoặc `Der Rest bildet einen verschwommenen Lichthof.`) |
| **ch02:** `Doch man vertraute dem besten Messgerät mehr als den anderen…` | Nhẹ | **`dem besten Messgerät` hơi gây hiểu nhầm** vì thực tế nó bị lắp sai; nên thể hiện rõ là thiết bị *được cho là* chính xác nhất. | `Doch man vertraute dem vermeintlich genauesten Messgerät mehr als den anderen und legte die Ergebnisse zur Seite.` |
| **ch07:** `Sie ist die Senatorin, die damals vom „Techno-Truthahn“ sprach. Sie spricht jetzt von der wichtigsten Kontaktlinse…` | Nhẹ | **Lặp động từ `sprach` / `spricht`** ở hai câu liền kề. | `Sie ist die Senatorin, die damals vom „Techno-Truthahn“ sprach. Jetzt nennt sie COSTAR die wichtigste Kontaktlinse der amerikanischen Geschichte.` |
| **ch08:** `Man nennt sie die Mutter von Hubble… Doch Roman fliegt viel weiter weg… Dorthin kann niemand fliegen, um es zu reparieren.` | Nhẹ | **Chuyển đại từ nhân xưng (`sie` = bà Roman → `Roman` → `es`/`ihm` = kính)** trong phạm vi ngắn có thể khiến người nghe hơi khựng một nhịp. Ngoài ra `In diesen Tagen, Anfang Dezember` hơi bám sát một tuần cụ thể khi xem lại về sau. | Đổi câu `Doch Roman fliegt…` thành `Doch das Roman-Teleskop fliegt viel weiter weg…` để `es`/`ihm` nối tự nhiên; có thể cân nhắc `Anfang Dezember 2026 zeigt die NASA seine ersten Bilder.` |

---

### 2. Kiểm tra lời hứa tiêu đề & mốc 75%

- **Con số của tiêu đề trong 60 giây đầu:** **Đạt.** Tiêu đề `Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern` có con số `2 Mikrometern` → kịch bản đưa `2,2 Mikrometer` ở ~40 giây (`ch00`: `Sein Rand ist um 2,2 Mikrometer zu flach geschliffen.`). (Lưu ý nhỏ: năm `1990` nêu trong `promise.md` xuất hiện ở ~67 giây đầu `ch01`.)
- **Câu trả lời lời hứa trước mốc 75%:**
  - *Trả lời lõi tiêu đề ("vì sao mù vì 2 µm"):* trả lời trọn vẹn ở **ch02 (~34%)** qua các câu: `Doch an der Kappe war ein winziges Stück Farbe abgeplatzt. Der Laser traf die Kappe statt der Stange. Die Linse landete 1,3 Millimeter zu weit weg.` và `Andere, einfachere Prüfgeräte zeigten schon damals eine Abweichung. Doch man vertraute dem besten Messgerät mehr als den anderen und legte die Ergebnisse zur Seite.`
  - *Trả lời cách sửa ("đeo kính"):* trả lời phương án kỹ thuật ở **ch04 (~57%)** qua câu `Daraus wird COSTAR, ein Kasten etwa so groß wie eine Telefonzelle. Hubbles Brille.`, nhưng cảnh lắp đặt thực tế EVA-4 (`Am vierten Tag kommt die Brille… Das Gerät antwortet.`) đang nằm ở **~77%–80%** (hơi trễ so với mốc `<75%` ghi trong `promise.md`).

---

### 3. Đề xuất mục cho `core/lexicon.yaml` (từ/viết tắt dễ bị TTS đọc sai)

Trước khi chạy bước `giong`, cần kiểm tra và bổ sung vào `core/lexicon.yaml` (nếu chưa có):

- **Viết tắt, mã, số giờ, phân số:**
  - `2½` → tốt nhất đổi thẳng trong kịch bản thành `zweieinhalb`
  - `4:27 Uhr` → kiểm tra đọc giờ kiểu Đức (`vier Uhr siebenundzwanzig`), tránh đọc kiểu Anh
  - `WFPC2` → thống nhất cách đọc tiếng Đức (`We-Eff-Pe-Ze-Zwei`) hoặc tiếng Anh
  - `COSTAR` → cách đọc chuẩn (`Kostar` / `Koh-star`, trọng âm âm tiết 1)
  - `STS-61` → `Es-Te-Es einundsechzig`
  - `NRO` → `En-Er-Oh`
  - `M100` → `Em hundert` (hoặc `Em einhundert`)
  - `ESA`, `NASA` → kiểm tra nhất quán (thường TTS đọc ổn, vẫn nên khóa)
- **Tên riêng tiếng Pháp / Thụy Sĩ (rất dễ bị Đức hóa):**
  - `Claude Nicollier` (đọc kiểu Pháp Thụy Sĩ: *Klohd Ni-ko-ljeh*, tránh đọc thành *Nikollier* nặng chữ r)
  - `Lausanne` (*Lo-sann*)
  - `Dornier` (*Dor-njeh*)
- **Tên riêng & địa danh tiếng Anh:**
  - `Lew Allen` (*Luh Ällen* — rất dễ bị đọc thành *Leff* hoặc *Löw*)
  - `Perkin-Elmer`, `Danbury`, `Connecticut`
  - `Endeavour`, `Discovery`, `Challenger`, `Hubble`, `Hubble Deep Field`, `Smithsonian`
  - `Kennedy Space Center`, `Houston`, `Baltimore`
  - `Loren Shriver`, `Douglas Broome`, `James Crocker`, `Richard Covey`, `Kenneth Bowersox`, `Story Musgrave`, `Jeffrey Hoffman`, `Kathryn Thornton`, `Tom Akers`, `Barbara Mikulski`, `Nancy Grace Roman`

---

### 4. Bảng chấm điểm (`docs/qc-checklist.md` — mục Kịch bản)

| Mục | Điểm tối đa | Điểm đạt | Nhận xét ngắn |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 14 | 2 lỗi nặng sai sự thật/vượt `facts.md` (`kein Teleskop vor ihm`, `zwei fertige Teleskope`); 3 chi tiết mô tả thiếu dòng ghi trong `facts.md`. |
| Lời hứa tiêu đề trả trước mốc 75%; con số tiêu đề trong 60 giây đầu | 15 | 12 | `2,2 Mikrometer` có ở ~40s; lõi tiêu đề trả ở 34% và 57%; nhưng `15%/70%` rơi sau 2:00 (~3:15) và EVA-4 COSTAR rơi ở ~77–80%. |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 18 | Mở giữa cảnh mạnh, cú rẽ và cài-trả rất gọn, không lặp chương; trừ điểm do cả tập chỉ có 1 câu hỏi trực tiếp. |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Không dính Quốc xã; nhắc Challenger 1986 ngắn gọn, tôn trọng. |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 17 | Văn phong tài liệu sắc, câu ngắn dễ đọc (TB 8,9 chữ); vài chỗ diễn đạt/lặp từ nhỏ và bẫy TTS `2½`, `4:27 Uhr`. |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Ngách tiếng Đức trống; góc DACH tự nhiên (ESA 15%, Dornier, khách sạn Đức, Nicollier), 3 băng gốc tốt, móc thời sự Roman 2026 sắc. |
| Lời đọc không có câu nào báo AI (từ E002) | 5 | 5 | Sạch hoàn toàn, không có câu/từ báo AI. |
| **Tổng cộng** | **100** | **86** | Cần sửa 2 lỗi nặng dữ kiện trước khi sang bước tạo giọng (`giong`). |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 86; LỖI NẶNG: 2
