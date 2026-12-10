# Báo cáo QC kịch bản (qc-script · Neon High) — Tập E008 (`roman-teleskop`)

Báo cáo chấm trực tiếp trên `script.de.md`, đối chiếu `facts.md`, `promise.md`, `brief.md`, `oton.yaml`, `qa/script_check.md`, `docs/review-brief.md` và `docs/qc-checklist.md`. (Máy đã chạy A.9 ĐẠT: 0 lỗi chặn, 0 cảnh báo, 2.774 chữ ≈ 23,1 phút).

---

## 1. Kiểm tra từng hạng mục

### 1.1. Dữ kiện & nguồn đơn lẻ (`facts.md`)
- Mọi con số, ngày tháng, tên riêng, trích dẫn gián tiếp và 8 đoạn `[O-TON]` đều khớp `facts.md` và `oton.yaml`; không có câu bịa hay câu thiếu căn cứ.
- Kịch bản tránh tốt toàn bộ danh sách cấm và nguồn chưa xác minh (không dùng 4,3 tỷ USD, T+2:24, f/24, EMCCD, Euclid/ESOC, DLR, "einziger deutscher Partner", "nie geflogen", "die einzige Bedingung", hay lời trích chưa kiểm).
- Các dòng dựa trên **một nguồn** (`F01` tháng 01/2011, `F05` gương thứ cấp chỉnh được, `F09` loại trừ nhìn thẳng Trái Đất, `F12` tiết kiệm tới 250 triệu USD / ngân sách 1,5 tỷ, `F14` ý tưởng Sao Hỏa nét hơn HiRISE ~4 lần, `F16` KH-11 gương 2,4 m, `F51` sứ mệnh chính 5 năm) đều diễn đạt trung thực, không nói mạnh hơn nguồn.
- Có 3 điểm diễn đạt hơi lệch nhẹ về độ chính xác tinh (`F02`, `F40`, `F17c`) và 1 điểm thiếu mốc thời gian ("damals" ở `F12`) — ghi chi tiết ở bảng lỗi bên dưới (đều mức **Nhẹ**).

### 1.2. Trả lời hứa của tiêu đề (`promise.md`)
Tiêu đề đã duyệt: *„Nancy Grace Roman: Warum ein Geheimdienst sein Teleskop verschenkte“* (không có con số trong tiêu đề).
- **Trong 60 giây đầu (ch00)**:
  - Giải thích „Geheimdienst“ = NRO: *„Er stammt aus dem Besitz des National Reconnaissance Office, kurz NRO. Das ist der Geheimdienst, der die Spionagesatelliten der USA betreibt.“* (~37 giây).
  - Nói rõ không phải kính hoàn chỉnh: *„Hergegeben hat die NRO aber kein fertiges Teleskop. Sondern zwei Teleskopkörper mit je einem Hauptspiegel von 2,4 Metern. Dazu einen dritten Hauptspiegel und Teile für ein drittes Gerät. … Es fehlen Detektoren, Elektronik und Sternsensoren. Den Rest muss die NASA selbst bauen.“* (~59 giây).
- **Mốc bàn giao (ch01–ch02)**: nêu đủ 01/2011 → 08/2011 → 04/06/2012, không nói gọn "tặng năm 2012".
- **Trả lời câu hỏi „Warum“ trước mốc 75%**:
  - Trả lời cụ thể tại **ch02 (~15–25%)**: *„Die offizielle Antwort ist kurz. Die Hardware wird für Aufgaben der Aufklärung nicht mehr gebraucht.“* + nhận định giới phân tích (KH-11 Block III hoặc Future Imagery Architecture bị hủy) + lý do chi phí kho phòng sạch (*„Ungenutzte Hardware kostet Geld. … rund 100.000 Dollar im Jahr allein für diese Lagerung. … Wer etwas nicht mehr braucht, aber jedes Jahr dafür zahlt, gibt es irgendwann ab.“*).
  - Nhắc lại và nối vòng tại **ch05 (~58%, trước mốc 75%)**: *„Hier schließt sich ein Kreis zur Titelfrage. Die NRO hat ihre Spiegel hergegeben, weil sie sie nicht mehr brauchte.“*
- **Kết chuyện**: phóng 30/08/2026 (ch06) và 7 ảnh đầu 07/12/2026 (ch08).

### 1.3. Cấu trúc, 6 tiêu chí kênh mẫu & Luật v5.8
- **6 tiêu chí kênh mẫu** (không tiêu chí nào dưới 6/10):
  1. *Mở giữa cảnh, câu hỏi lớn rõ trong 60 giây đầu*: **9/10** — mở trực tiếp tại San Francisco 07/12/2026 với bức ảnh 300 triệu sao, lật ngay sang gương NRO và đặt câu hỏi tiêu đề.
  2. *Thang câu hỏi và cú rẽ đều tay*: **8/10** — thang 7 bậc rõ, 2 cái kết giả (cuối ch04, giữa ch06), 2 cặp cài–trả mạch lạc; chỉ hơi lặp ý nhẹ ở mối nối ch00→ch01 và ch04→ch05.
  3. *Giọng điều tra quanh nhân chứng (tiếng gốc/tài liệu ở cả 3 phần ba)*: **9/10** — 8 đoạn `[O-TON]` rải đều cả 3 phần (`o01`, `o03`, `o05` ở phần đầu; `o02`, `o08` ở phần giữa; `o06`, `o07`, `o04` ở phần cuối).
  4. *Một nhân vật (người hoặc máy) làm sợi chỉ cảm xúc*: **8/10** — tấm gương/kính Roman xuyên suốt 15 năm số phận, cộng chương riêng dừng kể Nancy Grace Roman (ch04).
  5. *Chạm khán giả Đức/Áo/Thụy Sĩ trong 3 phút đầu*: **9/10** — nhắc Heidelberg ngay trong 60 giây đầu (*„Ein Teil davon kommt am Ende sogar aus Heidelberg.“*), nối tiếp bằng giờ Đức 13:26 (ch06) và cụm MPIA Heidelberg / Schwetzingen / ESA (ch07).
  6. *Không liệt kê biên niên ở giữa tập*: **8/10** — khúc giữa (ch03–ch05) đi theo gỡ huyền thoại, nhân vật và xung đột ngân sách đẩy căng thẳng.
- **Luật v5.8 (A.12)**:
  - Câu mời đăng ký: đúng 1 câu (~3,2 s), đặt ở ch06 ngay sau điểm giải tỏa tàu tách khỏi tên lửa (*„Wenn euch solche Geschichten interessieren: Abonniert Raumzeugen.“*) → **ĐẠT**.
  - Câu hỏi gợi tranh luận gần cuối: có ở ch09 (*„Was hättet ihr mit dem zweiten Spiegel gemacht…“*) → **ĐẠT**.
  - 8–10 giây cuối cầu nối sang video kế tiếp, không lời chào: có 2 câu cuối ch09 (~10 s, nối sang kính Hubble, không lời chào) → **ĐẠT**.

### 1.4. Đạo đức, Điều mới & Minh bạch AI
- **Đạo đức**: kể tôn trọng Nancy Grace Roman; phần ngân sách trung lập, bám nguồn; không có yếu tố Quốc xã hay tai nạn chết người → **ĐẠT**.
- **Điều mới**: kết nối câu chuyện tình báo NRO với bộ ảnh đầu mới công bố 07/12/2026, gỡ huyền thoại "mạnh gấp 100 lần Hubble", góc Đức có nguồn cứng (MPIA/Schwetzingen), giữ trung thực bí ẩn chiếc gương thứ hai → **ĐẠT**.
- **Minh bạch AI**: không có bất kỳ câu hay chữ nào báo AI / giọng tổng hợp / ảnh AI trong toàn bộ lời đọc → **ĐẠT**.

---

## 2. Bảng lỗi cần sửa / tinh chỉnh

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00 · „Es ist eines der ersten Bilder des Nancy-Grace-Roman-Weltraumteleskops.“ | Nhẹ | Từ ghép nối gạch ngang tiếng Anh–Đức quá dài, đọc thành tiếng và TTS dễ vấp nhịp. | „Es ist eines der ersten Bilder des Weltraumteleskops Nancy Grace Roman.“ |
| ch01 · „Sie habe Teleskop-Hardware, die sie nicht mehr braucht.“ | Nhẹ | Lệch thức gián tiếp trong cùng một câu (Konjunktiv I „habe“ đi với Indikativ „braucht“). | „Sie habe Teleskop-Hardware, die sie nicht mehr brauche.“ |
| ch01 · „Was genau steht da also im Reinraum? … Keine Sternsensoren… Keine Detektoren. Die Elektronik und die Bildsensoren hat man ausgebaut.“ | Nhẹ | Hơi lặp lại danh sách linh kiện thiếu đã nêu ở ch00 (~90 s trước), câu hỏi „Was genau steht da also…“ nghe như hỏi lại điều vừa trả lời. | „Schaut man genauer hin, wird das Bild klarer. Die Planetary Society zählt es später nüchtern auf: Teleskopkörper, Spiegel und ein Radiator, der Wärme abführt. …“ (gộp gọn phần thiếu: „All das, womit ein Teleskop ein Bild macht, fehlt noch: Sternsensoren, Filter, Detektoren und Elektronik.“) |
| ch02 · „Eine Behörde, die über ihre Satelliten fast nie spricht, macht ein Geschenk öffentlich.“ | Nhẹ | Chưa sát hẳn `F02`: theo nguồn, NASA mới là bên công bố món quà ngày 04/06/2012 (với sự đồng ý của NRO). | „Eine Behörde, die über ihre Satelliten fast nie spricht, stimmt zu, dass ein Geschenk öffentlich wird.“ |
| ch02 · „Das steht für ein Weitfeld-Teleskop, das den Himmel im Infrarot durchmustern soll.“ | Nhẹ | Diễn đạt „Das steht für…“ hơi lỏng vì chữ viết tắt tiếng Anh WFIRST không đứng thay cho cụm tiếng Đức „ein Weitfeld-Teleskop“. | „Geplant ist ein Weitfeld-Teleskop, das den Himmel im Infrarot durchmustern soll.“ |
| ch02 · „Das Budget liegt bei rund 1,5 Milliarden.“ | Nhẹ | Thiếu chữ „damals“ (`F12`), dễ khiến người nghe nhầm với con số ngân sách 3,5 tỷ USD ở ch05 (`F46`). | „Das damalige Budget liegt bei rund 1,5 Milliarden Dollar.“ |
| ch03 · „Mehr als viermal leichter.“ | Nhẹ | Khẩu ngữ; tiếng Đức chuẩn và trôi chảy hơn khi dùng „so leicht“. | „Mehr als viermal so leicht.“ |
| ch05 · „Im Vorschlag für 2021 fehlt das Teleskop ganz.“ | Nhẹ | Lặp gần nguyên văn câu cuối ch04 („Im Haushaltsentwurf für das Jahr 2021 kommt das Teleskop nicht vor.“) chỉ cách vài câu. | Bỏ câu này, nối thẳng: „Für das Jahr 2021 hält der Kongress das Programm trotzdem am Leben.“ |
| ch05 · „Ein durchgesickerter Entwurf für den Haushaltsvorschlag des Präsidenten für 2026.“ | Nhẹ | Lặp từ „für“ hai lần trong một cụm ngắn, hơi nặng khi đọc thành tiếng. | „Ein durchgesickerter Haushaltsentwurf des Präsidenten für das Jahr 2026.“ |
| ch05 · „Ein fertiges Teleskop, das nicht startet.“ và „Jetzt soll das fertige Teleskop selbst wegfallen.“ | Nhẹ | Hơi nói mạnh hơn `F40` (và chính câu trước đó): tháng 04/2025 kính vẫn còn chờ tích hợp và thử nghiệm cuối („fast fertig“). | „Ein fast fertiges Teleskop, das nicht startet.“ và „Jetzt soll das fast fertige Teleskop selbst wegfallen.“ |
| ch07 · „…ist direkter Partner von NASA und JPL beim CGI.“ | Nhẹ | `JPL` xuất hiện lần đầu trong tập nhưng chưa được giải thích ngắn cho khán giả phổ thông. | „…ist direkter Partner der NASA und ihres Jet Propulsion Laboratory beim CGI.“ (hoặc „…von NASA und dem NASA-Zentrum JPL…“) |
| ch07 · „Unterstützt wird der Bau von der Firma von Hoerner und Sulger aus Schwetzingen.“ | Nhẹ | Hai từ „von“ gần nhau („von der Firma von Hoerner“) gây khựng nhẹ khi đọc to. | „Die Firma von Hoerner und Sulger aus Schwetzingen unterstützt den Bau.“ |
| ch09 · „Laut Scientific American hat die NASA später auf die übrige Hardware verzichtet. Also auf das zweite Teleskop und die Teile für ein drittes. Eines der übrigen Teleskope hatte einen kleinen Fehler im Spiegel.“ | Nhẹ | Theo `F17c` (mục mâu thuẫn), SciAm ghi „the other telescopes, one of which had a slight fault…“; vừa viết „Teile für ein drittes“ rồi viết ngay „Eines der übrigen Teleskope“ hơi cấn logic và nên dùng Konjunktiv I để giữ rõ dẫn nguồn. | „Laut Scientific American hat die NASA später auf die übrigen Teleskope verzichtet. Eines davon habe einen kleinen Fehler im Spiegel gehabt.“ |
| ch09 · „Was hättet ihr mit dem zweiten Spiegel gemacht: zum Mars schicken, ein zweites Roman bauen oder im Lager lassen?“ | Nhẹ | Lệch dạng động từ sau dấu hai chấm so với „hättet … gemacht“ (Infinitiv thay vì Partizip II). | „Was hättet ihr mit dem zweiten Spiegel gemacht: zum Mars geschickt, ein zweites Roman gebaut oder im Lager gelassen?“ |
| ch09 · „Dass ein Spiegel von 2,4 Metern ein ganzes Teleskop beinahe scheitern lassen kann, zeigt Hubble.“ | Nhẹ | Cụm 3 động từ liền nhau („scheitern lassen kann“) hơi nặng nhịp ở câu kết cầu nối. | „Dass ein Spiegel von 2,4 Metern ein ganzes Teleskop beinahe zum Scheitern bringt, zeigt Hubble.“ |

---

## 3. Đề xuất mục bổ sung cho `core/lexicon.yaml` (tránh lỗi phát âm Konrad TTS)

Các từ tiếng Anh, tên riêng, chữ viết tắt và số/giờ xuất hiện trong `script.de.md` cần rà/bổ sung vào từ điển phát âm trước bước tạo giọng:
- **Tên riêng / địa danh tiếng Anh**: `Nancy Grace Roman`, `Jared Isaacman`, `Jackie Townsend`, `Julie McEnery`, `Jim Bridenstine`, `Shawn Domagal-Goldman`, `Nicky Fox`, `Rochester`, `Nashville`, `Goddard`, `New Norcia`, `ITT Exelis`, `Teledyne`, `SpaceX`, `Falcon Heavy`, `Planetary Society`, `Scientific American`, `American Geophysical Union`, `Future Imagery Architecture`, `Precision Alignment Mechanisms`, `Mars Reconnaissance Orbiter`, `HiRISE`, `Space Telescope`.
- **Tên thiên thể / La-tinh / Pháp**: `Lagrange-Punkt` (tránh đọc cứng kiểu Đức), `Beta Carinae`, `Carina-Nebel`, `Abell 3128` (cần chốt đọc „Abell dreitausendeinhundertachtundzwanzig“ hay tách cặp số), `Fornax A`.
- **Chữ viết tắt & mã**: `NRO`, `WFIRST`, `KH-11` (đọc „Ka-Ha-elf“, tránh đọc „minus elf“), `CGI`, `JPL`, `PAM`, `ESA`, `39A` („neununddreißig A“), `L2` („Ell zwei“).
- **Giờ & số (hay bị đọc kiểu Anh)**: `7:26 Uhr`, `13:26 Uhr`, `100.000`, `0,8 mal 0,4`, `2,4`, `1,5`, `3,5`, `1,6`, `2,5`.
- **Từ ghép dài cần nghe kỹ trọng âm**: `Millibogensekunden`, `Nutzlastverkleidung`, `Beobachtungsinstrument`, `sonnenabgewandten`.

---

## 4. Bảng chấm điểm (`docs/qc-checklist.md` mục "Kịch bản")

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 18 | Không sai sự thật; trừ nhẹ 3 điểm tinh chỉnh độ sát nguồn (`F02`, `F40`, `F17c`) và „damals“ ở `F12` |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 15 | Tiêu đề không có số; NRO & phần cứng rõ trong 60 s đầu; „Warum“ trả ở ch02 (~20%) và chốt lại ở ch05 (~58%) |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 18 | Thang 7 bậc, 2 kết giả, 6 tiêu chí kênh mẫu đều 8–9/10, luật v5.8 đạt; trừ nhẹ vết lặp ở nối ch00→ch01 và ch04→ch05 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Tôn trọng nhân vật, trung lập chính trị, không dính Quốc xã |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 17 | Nhịp đọc tốt (trung bình 8,1 chữ/câu); trừ nhẹ vài lỗi ngữ pháp/văn phong nhỏ cần mượt lại |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Ghép chuyện NRO với bộ ảnh 07/12/2026, gỡ huyền thoại 100x, góc Đức MPIA/Schwetzingen, kết mở chiếc gương thứ hai |
| Lời đọc không có câu nào báo AI (từ E002) | 5 | 5 | Hoàn toàn sạch |
| **Tổng** | **100** | **93** | **0 lỗi nặng** (khuyến nghị sửa nhanh các mục nhẹ trong bảng trước khi tạo giọng) |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
