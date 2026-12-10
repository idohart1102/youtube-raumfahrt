# Báo cáo chấm kịch bản E008 (`qc-script`)

Đã đọc trực tiếp toàn bộ dữ liệu cung cấp: `docs/qc-checklist.md`, `docs/review-brief.md`, `qa/script_check.md` (A.9: ĐẠT, 0 lỗi chặn, 0 cảnh báo), `promise.md`, `brief.md`, `facts.md`, `oton.yaml`, `script.de.md`.

---

## 1. Thẩm định chi tiết theo 7 mục

### 1.1. Dữ kiện (`facts.md`) và rà soát các dòng một nguồn
- Nhìn chung kịch bản bám `facts.md` rất chặt, tránh được toàn bộ các bẫy đã đính chính từ `raw.md` (không nói "điều kiện duy nhất", không nói "đối tác Đức duy nhất", không nhắc DLR, không nói "nét/mạnh gấp 100 lần", không khẳng định KH-11 hay FIA, không dùng T+2:24, không dùng câu chưa kiểm chứng của Roman/Spergel, giữ câu an toàn cho chiếc gương thứ hai).
- **Soi các câu dựa trên dòng `facts.md` chỉ có một nguồn**:
  - **F01** (01/2011 NRO báo NASA): khớp (`Januar 2011. Die NRO meldet sich bei der NASA...`).
  - **F03** (gương chính + phụ tùng chiếc thứ ba): khớp (`einen dritten Hauptspiegel und Teile für ein drittes Gerät`).
  - **F05** (gương thứ cấp chỉnh được): khớp (`Die kleineren Fangspiegel lassen sich sogar bewegen und nachjustieren`).
  - **F09** (loại trừ nhìn trực tiếp Trái Đất): khớp, không nói "duy nhất" (`Nur eines ist ausgeschlossen: der direkte Blick zurück auf die Erde`).
  - **F12/F71** (250 triệu USD / 1,5 tỷ USD, quy cho lãnh đạo vật lý thiên văn NASA nói với NYT): khớp, giữ được mức gián tiếp.
  - **F14** (ý tưởng gửi lên Sao Hỏa, nét gấp ~4 lần HiRISE): khớp.
  - **F16** (KH-11 gương 2,4 m): khớp, tách bạch rõ với việc chưa xác nhận nguồn gốc phần cứng ở Rochester.
  - **F51** (sứ mệnh chính 5 năm): khớp.
- **Điểm cần chỉnh (đều mức Nhẹ)**:
  - **F08**: câu `Alles unbenutzt, gelagert in einem Reinraum.` (ch00) dùng chữ `unbenutzt` (chưa dùng) hơi mạnh hơn `facts.md` F08 (chỉ có nguồn "không còn cần / nằm trong kho, chưa có nhiệm vụ").
  - **F39**: câu `gibt sie der NASA in Goddard ein langes Interview.` (ch04) thêm chữ `langes` (dài) không có trong F39.
  - **F15**: câu `eine spätere Generation der KH-11-Satelliten, genannt Block III` (ch02) thêm ý "thế hệ sau"; sát nguồn hơn là `die Baureihe KH-11 Block III`.
  - **F52/F72**: câu `Drei Raketenstufen nebeneinander` (ch06) dễ hiểu nhầm thành 3 tầng xếp nối tiếp; chuẩn kỹ thuật là `Drei Erststufen nebeneinander` (ba tầng một đặt cạnh nhau). Câu tiếp theo (`Die seitlichen Booster trennen sich. Dann arbeitet die Oberstufe allein weiter.`) nhảy cóc qua tầng giữa (`Mittelstufe`).
  - **F17c**: ch09 viết `die übrigen Teleskope` (số nhiều) ngay sau mạch kể đang xoay quanh "der zweite Spiegel" (số ít) và sau ch02 nói NASA đã nhận quà, dễ gây khựng logic cho người nghe nếu không làm rõ ý "phần cứng còn lại (chiếc thứ hai và linh kiện chiếc thứ ba)".
  - **F72** (lưu ý bổ sung nguồn): chi tiết L2 và Webb ở ch06 là kiến thức chung đúng, nhưng `facts.md` F72 chưa gắn link trang NASA — nên bổ sung link vào `facts.md` để khép hồ sơ nguồn.
- Phép tính tự kiểm trong kịch bản đều khớp: `40 Millibogensekunden` ≈ 1 cm nhìn từ ~51,6 km (`rund 50 Kilometern`, F28a); từ 30/08/2026 tới 07/12/2026 đúng `99 Tage` (F65).

### 1.2. Lời hứa tiêu đề (`promise.md`) & 60 giây đầu
- Tiêu đề đã duyệt: *Nancy Grace Roman: Warum ein Geheimdienst sein Teleskop verschenkte* (không có con số trong tiêu đề; 60 giây đầu vẫn có neo số mạnh: `zehn Milliarden Pixel`, `300 Millionen Sterne`, `2,4 Metern`).
- **Trong 60 giây đầu** (ch00):
  - Giải thích "Geheimdienst" là NRO ở ~25 giây (`Er stammt aus dem Besitz des National Reconnaissance Office, kurz NRO. Das ist der Geheimdienst, der die Spionagesatelliten der USA betreibt.`).
  - Làm rõ không phải kính hoàn chỉnh ở ~35–55 giây (`Kein fertiges Teleskop. Sondern zwei Teleskopkörper mit je einem Hauptspiegel von 2,4 Metern... Ohne Detektoren, ohne Elektronik, ohne Sternsensoren.`).
  - Lưu ý nhẹ: câu hỏi tường minh `Doch warum verschenkt ein Geheimdienst so etwas überhaupt?` đặt sau `[O-TON o01]` nên rơi vào khoảng giây 77 (hơi quá mốc 60 giây).
- **Trả lời câu hỏi tiêu đề trước mốc 75%**: trả lời cụ thể ở **ch02 (`Die Bedingung`, khoảng 18–28% thời lượng)** qua các câu:
  - `Die offizielle Antwort ist kurz. Die Hardware wird für Aufgaben der Aufklärung nicht mehr gebraucht. Mehr erklärt die NRO öffentlich nicht.`
  - `Analysten vermuten zwei mögliche Herkünfte... KH-11-Satelliten, genannt Block III... Future Imagery Architecture... Es wird später abgebrochen.`
  - `Ein Grund lässt sich aber leicht nachvollziehen. Ungenutzte Hardware kostet Geld. Ein Reinraum kostet, jedes Jahr. Laut der Planetary Society zahlt nach der Übergabe die NASA für diese Lagerung, rund 100.000 Dollar im Jahr... Wer etwas nicht mehr braucht, aber jedes Jahr dafür zahlt, gibt es irgendwann ab.`
  - Sau đó khép vòng tại **ch05 (~60% thời lượng)**: `Hier schließt sich ein Kreis zur Titelfrage. Die NRO hat ihre Spiegel hergegeben, weil sie sie nicht mehr brauchte. Jetzt soll das fertige Teleskop selbst wegfallen.`
- Mốc 01/2011 → 08/2011 → 04/06/2012 (ch01–ch02), phóng 30/08/2026 (ch06), 7 ảnh đầu 07/12/2026 (ch08) đều đủ và đúng chỗ.

### 1.3. Cấu trúc, 6 tiêu chí kênh mẫu và luật v5.8
- **Cấu trúc chung**: mở giữa cảnh tại San Francisco (07/12/2026), thang câu hỏi 7 bậc rõ, 2 cặp cài–trả (`zwei Spiegel` → ch09; `Blick zurück auf die Erde` → câu kết ch09) ăn khớp, 2 kết thúc giả (cuối ch04, cuối ch06).
- **Hai điểm trùng/lỏng cấu trúc (Nhẹ)**:
  1. ch00 đã nói đủ `zwei Teleskopkörper... einen dritten Hauptspiegel und Teile für ein drittes Gerät`, nhưng ~2 phút sau ở ch01 lại lặp y hệt như một cú hé lộ mới kèm `[PAUSE 1.0s]` (`Und es ist nicht ein Teleskop. Es sind zwei.`).
  2. ch08 liệt kê cả 7 ảnh bằng điệp cấu trúc `Es gibt... Es gibt... Es gibt... Und es gibt...` (trái khuyến nghị `brief.md` "chọn 3-4 ảnh, không kê đủ 7"), làm nhịp chương chùng xuống ngay trước đoạn kết.
- **Chấm 6 tiêu chí kênh mẫu** (dưới 6 = nhẹ, dưới 5 = nặng):
  1. *Mở giữa cảnh, câu hỏi lớn rõ trong 60 s đầu*: **7/10** — mở giữa cảnh mạnh, lật NRO và phần cứng rõ trước 60 s; chỉ riêng câu hỏi tường minh `Doch warum...` trễ sang ~77 s vì đứng sau `o01`.
  2. *Thang câu hỏi và cú rẽ đều tay*: **8/10** — mỗi chương ~2–2,8 phút đều có cú rẽ/móc nối rõ.
  3. *Giọng điều tra quanh nhân chứng (tiếng gốc/tài liệu gốc ở mỗi phần ba)*: **9/10** — 8 đoạn `[O-TON]` rải đều cả 3 phần ba (phần 1: `o01`, `o03`; phần 2: `o05`, `o02`, `o08`; phần 3: `o06`, `o07`, `o04`) cùng tài liệu gốc xuyên suốt.
  4. *Một nhân vật làm sợi chỉ cảm xúc*: **7/10** — tấm gương là sợi chỉ xuyên suốt từ phòng sạch đến câu kết `Nur nicht nach Hause`; Nancy Grace Roman có chương riêng (ch04), dù hơi thiên tiểu sử vì thiếu câu trích gốc.
  5. *Chạm khán giả Đức/Áo/Thụy Sĩ trong 3 phút đầu khi đề có chất liệu thật*: **5/10 (Lỗi nhẹ)** — tập có chất liệu DACH rất chắc (MPIA Heidelberg, Schwetzingen, Krause, ESA ở ch07 + giờ Đức ở ch06), nhưng **3 phút đầu (ch00–ch01) chưa nhá một câu nào về sự tham gia của Đức/Heidelberg**.
  6. *Không kể liệt kê biên niên ở giữa tập*: **7/10** — giữa tập (ch02–ch06) giữ căng thẳng tốt; chỉ ch08 bị liệt kê 7 ảnh và đầu ch04 hơi biên niên.
- **Luật v5.8 (A.12)**:
  - Đúng 1 câu mời đăng ký (~3,5 s) đặt sau điểm giải tỏa ở ch06 (`Wenn euch solche Geschichten interessieren: Abonniert Raumzeugen.`): **Đạt**.
  - Câu hỏi gợi tranh luận gần cuối ở ch09 (`Was hättet ihr mit dem zweiten Spiegel gemacht...`): **Đạt**.
  - 8–10 giây cuối là cầu nối sang tập Hubble (~9,7 s), không lời chào: **Đạt**.

### 1.4. Đạo đức
- Không có yếu tố người tử nạn hay Quốc xã. Cái chết của Nancy Grace Roman (2018) được nhắc trang trọng. Phần ngân sách giữ thái độ trung lập, không bình luận đảng phái, lược bỏ câu trích quá gắt (`shoot it through the head`). **Đạt hoàn toàn.**

### 1.5. Tiếng Đức & đề xuất `core/lexicon.yaml`
- Văn phong phim tài liệu tự nhiên, câu ngắn gọn (trung bình 8,1 chữ), dùng Konjunktiv I và giống danh từ (`die NRO`, `es` cho `das Teleskop`, `er` cho `der Spiegel`) nhất quán, có nhiều ví von rất hay (`Schlüsselloch` vs `Fenster`, `Nur nicht nach Hause`).
- Vài chỗ gượng nhỏ khi đọc to đã liệt kê ở bảng lỗi bên dưới.
- **Đề xuất kiểm tra / bổ sung vào `core/lexicon.yaml`** (tránh Konrad TTS Đức hóa hoặc đọc sai):
  - `Nancy Grace Roman`, `Roman-Weltraumteleskop`, `Roman-Projekt` (ưu tiên cao nhất: tránh TTS đọc thành "Ro-mahn" nghĩa là tiểu thuyết thay vì tên Anh *Roh-män*).
  - `Block III` → đổi thành `Block drei` trong kịch bản hoặc thêm lexicon (tránh đọc "I-I-I").
  - `von Hoerner & Sulger` → đổi `&` thành `und` trong kịch bản để TTS đọc liền mạch.
  - Viết tắt & tên tổ chức Anh: `NRO`, `National Reconnaissance Office`, `ITT Exelis`, `KH-11`, `WFIRST`, `Future Imagery Architecture`, `CGI`, `JPL`, `PAM`, `Precision Alignment Mechanisms`, `ESA`, `L2`, `Teledyne`, `SpaceX`, `Falcon Heavy`, `Planetary Society`, `Scientific American`, `American Geophysical Union`.
  - Tên người & địa danh Anh/Pháp/Latin: `Jared Isaacman`, `Jackie Townsend`, `Julie McEnery`, `Jim Bridenstine`, `Shawn Domagal-Goldman`, `Nicky Fox`, `Goddard`, `Rochester`, `Nashville`, `New Norcia`, `Lagrange-Punkt` (*La-gransch*), `Beta Carinae`, `HiRISE`, `Mars Reconnaissance Orbiter`, `Abell 3128`, `Fornax A`.

### 1.6. Điều mới
- Rất rõ so với video tiếng Đức cùng đề: kết hợp mốc nóng 7 ảnh đầu (07/12/2026) với góc nguồn gốc gián điệp NRO, gỡ huyền thoại "mạnh gấp 100 lần Hubble", đưa đóng góp cụ thể từ Heidelberg/Schwetzingen và khép mở trung thực về chiếc gương thứ hai kèm tiếng gốc `o04`.

### 1.7. Minh bạch AI
- Toàn bộ lời đọc **không có** câu nào nhắc giọng tổng hợp hay ảnh AI. **Đạt hoàn toàn.**

---

## 2. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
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

---

## 3. Bảng điểm (`docs/qc-checklist.md` — mục Kịch bản)

| Mục | Điểm tối đa | Điểm chấm | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 18 | Rất sạch, không sai sự thật; trừ 2 điểm cho các chi tiết hơi vượt/thiếu chính xác nhẹ (F08, F15, F39, F52/F72). |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 14 | Trả lời hứa rõ ở ch02 (~20%) và khép ở ch05; 60 s đầu rõ NRO và phần cứng; trừ 1 điểm vì câu hỏi chữ đặt sau `o01` (~77 s). |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 16 | Mạch chắc, đủ 3 yêu cầu v5.8; trừ 4 điểm vì ch01 lặp cú hé lộ ch00, ch08 liệt kê 7 ảnh và chưa nhá DACH trong 3 phút đầu (tiêu chí #5 = 5/10). |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Đạt tuyệt đối, trung lập và tôn trọng. |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 17 | Giọng tài liệu tốt, nhịp sắc; trừ 3 điểm cho vài cụm gượng nhỏ và 2 chỗ rủi ro TTS (`Block III`, `&`). |
| Điều mới so với video tiếng Đức cùng đề | 10 | 9 | Góc NRO + 7 ảnh mới + gỡ huyền thoại Hubble + Heidelberg rõ nét; trừ 1 điểm vì ch04 chưa có trích dẫn sống của chính Nancy Roman. |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 | 5 | Không có câu báo AI nào. |
| **Tổng** | **100** | **89** | **0 lỗi nặng** (khuyến nghị gọt nhanh các lỗi nhẹ ở bảng trên trước khi tạo giọng, đặc biệt `Block drei`, `&` và bổ sung `lexicon.yaml`). |

KẾT LUẬN: ĐẠT; ĐIỂM: 89; LỖI NẶNG: 0
