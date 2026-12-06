# Báo cáo cổng kịch bản (`qc-script`) – Tập E003 (Hubble)

## 1. Bảng lỗi và đề xuất sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00: „Eine Astronautin steht auf einem Roboterarm…“ & ch06: „Thornton steht auf dem Arm…“ | Nhẹ | Thiếu căn cứ tường minh trong `facts.md`: F37 và F40 không ghi cụ thể Thornton đứng trên tay máy RMS ở EVA-2 và EVA-4 (dù đúng lịch sử). Cần bổ sung dòng này vào `facts.md` trước khi chốt. | *(Giữ lời; bổ sung chi tiết Thornton đứng trên tay máy RMS vào F37, F40 trong `facts.md`)* |
| ch00: „Gemacht wurde der Fehler nicht im All, sondern Jahre vorher auf der Erde.“ | Nhẹ | Cách diễn đạt „Fehler machen“ mang sắc thái khẩu ngữ, hơi cứng khi đọc phim tài liệu. | „Entstanden ist der Fehler nicht im All, sondern Jahre zuvor auf der Erde.“ |
| ch01: „Rückblende.“ | Nhẹ | Nghe giống ghi chú kịch bản („Flashback“) hơn là lời thuyết minh tự nhiên. | „Dreieinhalb Jahre zuvor.“ *(hoặc „Der Anfang liegt dreieinhalb Jahre zurück.“)* |
| ch01: „Seit Jahrzehnten haben Astronomen davon geträumt. Ein Teleskop über der Erdatmosphäre…“ | Nhẹ | Câu sau bị tách rời khỏi „davon“, đọc thành tiếng hơi khựng. | „Seit Jahrzehnten haben Astronomen davon geträumt: von einem Teleskop über der Erdatmosphäre, die das Licht der Sterne zum Flimmern bringt.“ |
| ch01: „Die Idee ist alt.“ | Nhẹ | Bỏ mất mốc Hermann Oberth (1923) đã nêu trong `brief.md` và `facts.md` (F16) — mất một điểm chạm DACH tốt trong 2 phút đầu. | „Die Idee ist alt: Schon 1923 beschreibt der deutsche Raketenpionier Hermann Oberth ein Teleskop im All.“ |
| ch01: „…die erste Chefin für Astronomie der Behörde.“ | Nhẹ | Dịch sát tiếng Anh („chief of astronomy“), cụm „für Astronomie der Behörde“ hơi nặng. | „…die erste Astronomie-Chefin der Behörde.“ |
| ch01: „Zwei Astronauten machen sich schon für einen Notfall-Ausstieg bereit.“ | Nhẹ | Số „Zwei“ chưa ghi rõ trong `facts.md` (F09b chỉ ghi „chuẩn bị EVA dự phòng“). Cần bổ sung vào `facts.md`. | *(Giữ lời; bổ sung „2 phi hành gia“ vào F09b trong `facts.md`)* |
| ch01 (sau `o01`, ~3:20): „Statt etwa 70 Prozent landen nur rund 15 Prozent…“ | Nhẹ | Lệch mốc trong `promise.md` mục 4 (hẹn giải thích định lượng 15% vs 70% **trước 2:00**; hiện tại phần giải thích định tính „verwaschenen Fleck“ nằm ở ~0:32, nhưng số 15%/70% và cơ chế quang học cho sa bàn lại rơi xuống ~3:20; ngoài ra mốc „1990“ ở ~1:08, trễ ~8 giây so với mốc 60 giây). | *(Cân nhắc đưa 1–2 câu giải thích 70% vs 15% + cảnh sa bàn lên sớm hơn trước mốc 2:00, hoặc cập nhật lại mốc trong `promise.md`)* |
| ch02: „Das Gerät zeigte ein sauberes Muster, weil es selbst falsch war.“ | Nhẹ | Nói thiết bị „selbst falsch war“ hơi thiếu chính xác về từ vựng tiếng Đức (thiết bị bị lắp/chỉnh sai chứ không „sai“). | „Das Gerät zeigte ein sauberes Muster, weil es selbst falsch justiert war.“ |
| ch02: „Doch man vertraute dem besten Messgerät mehr als den anderen…“ | Nhẹ | Gọi RNC là „dem besten Messgerät“ làm mờ ý mỉa mai vì thực chất nó bị lắp sai. | „Doch man vertraute dem angeblich genauesten Messgerät mehr als den anderen…“ |
| ch03: „Im Sommer 1990 wird Hubble zum Witz.“ … „Komiker machen Witze…“ | Nhẹ | Lặp từ „Witz / Witze“ trong đoạn ngắn. | „Im Sommer 1990 wird Hubble zum Gespött.“ |
| ch03: „Und im Kinofilm ‚Die nackte Kanone 2½‘…“ | Nhẹ | Ký tự phân số `2½` rất dễ làm TTS Konrad đọc sai hoặc vấp; đồng thời phim ra năm 1991 (F21) trong khi đoạn đang mở bằng „Im Sommer 1990“. | „Und 1991 hängt im Kinofilm ‚Die nackte Kanone zweieinhalb‘ ein Bild von Hubble neben der Titanic und der Hindenburg.“ *(hoặc thêm `2½` vào `lexicon.yaml`)* |
| ch03–ch08 (toàn bài) | Nhẹ | Cả tập 15,4 phút chỉ có đúng **1** câu hỏi tường minh („Wie kann so etwas passieren?“ ở ch02); nửa sau thiếu câu hỏi dẫn dắt làm thang câu hỏi kém bật khi nghe. | Thêm 2–3 câu hỏi tự nhiên ở chuyển chương, ví dụ cuối ch03: „Doch wie repariert man einen Spiegel in fast 600 Kilometern Höhe?“; đầu ch06: „Fünf Ausstiege an fünf Tagen – kann das gutgehen?“ |
| ch04: „Für die wichtigste Kamera ist das einfach… werden einfach so geschliffen…“ | Nhẹ | Lặp từ „einfach“ trong 3 câu liền nhau. | „Ihre kleinen inneren Spiegel werden gezielt so geschliffen, dass sie den Fehler aufheben.“ |
| ch04: „…für sehr lichtschwache Objekte… Für sie gibt es zunächst keinen Platz für eine Korrektur.“ | Nhẹ | Lặp giới từ „für“ 3 lần trong 2 câu. | „Dort ist zunächst kein Platz für eine Korrektur.“ |
| ch04: „Ein weiterer Fehlschlag vor laufenden Kameras wäre für sie ein schwerer Schlag.“ | Nhẹ | Lặp âm „Fehl**schlag** … schwerer **Schlag**“ trong cùng một câu. | „Ein weiterer Fehlschlag vor laufenden Kameras wäre für sie ein Desaster.“ *(hoặc „…hätte fatale Folgen.“)* |
| ch05: „Der erste Startversuch am 1. Dezember fällt wegen des Wetters aus.“ | Nhẹ | Với lần phóng tên lửa, „fällt aus“ nghe như chuyến tàu bị hủy; cách nói tự nhiên hơn là hoãn/hủy phóng. | „Der erste Startversuch am 1. Dezember wird wegen des Wetters verschoben.“ |
| ch05: „Er hat in Lausanne… Er war Pilot… Er versteht… und er hat… Er hat eine der heikelsten Aufgaben… Er steuert…“ | Nhẹ | Lặp cấu trúc „Er / Er hat“ dày đặc (6 câu liên tiếp). | „Dabei übernimmt er eine der heikelsten Aufgaben der ganzen Mission: Er steuert den Roboterarm.“ |
| ch06: „Er fährt die Astronauten an ihren Arbeitsplatz, oft auf wenige Zentimeter genau.“ | Nhẹ | Chi tiết „auf wenige Zentimeter genau“ chưa có dòng tương ứng trong `facts.md` (F33/F35). | *(Giữ lời mang tính mô tả hoặc bổ sung nguồn độ chính xác RMS vào `facts.md`)* |
| ch06 (EVA-4): „Am vierten Tag kommt die Brille…“ (~78–81%) | Nhẹ | Theo `promise.md` mục 4, phần lắp COSTAR ở EVA-4 dự kiến trả trước mốc 75%, nhưng theo vị trí số chữ hiện rơi vào khoảng 78–81% (chữ ~1.510–1.564/1.939). Lời hứa cốt lõi của tiêu đề (vì sao lỗi 2 µm lọt qua và cách sửa bằng „kính đeo mắt“) vẫn đã trả từ 35%–58%. | *(Chấp nhận được ở mức nhẹ; nếu muốn kéo EVA-4 về trước 75%, có thể rút gọn nhẹ ch01/ch04 hoặc kéo dài phần hậu quả/Roman khoảng 80–100 chữ)* |
| ch07: „Sie ist die Senatorin, die damals vom ‚Techno-Truthahn‘ sprach. Sie spricht jetzt von…“ | Nhẹ | Lặp động từ „sprach / spricht“ ngay sát nhau. | „Sie ist die Senatorin, die damals vom ‚Techno-Truthahn‘ sprach. Nun nennt sie die Optik die wichtigste Kontaktlinse der amerikanischen Geschichte.“ |
| ch07: „Das Hubble Deep Field, Tausende Galaxien in einem winzigen Stück Himmel.“ | Nhẹ | Chi tiết „Tausende Galaxien“ đúng thực tế (~3.000 thiên hà) nhưng chưa ghi trong `facts.md` (F47 chỉ ghi „Hubble Deep Field (1995)“). | *(Giữ lời; bổ sung „~3.000 thiên hà“ vào F47 trong `facts.md`)* |

---

## 2. Nhận xét chi tiết theo 7 tiêu chí cổng kịch bản

1. **Dữ kiện (`facts.md` & `oton.yaml`) – 18/20**:
   - Không có lỗi sai sự thật hay mâu thuẫn dữ kiện. Mọi mốc ngày, con số trọng yếu (2,2 µm, 1/50 sợi tóc, 1,3 mm, 2,4 m, 1981, 24/04/1990, >600 km, 27/06/1990, 70% vs 15%, 15% ESA, 02/12/1993 4:27 EST, 04/12, 5 EVA, 12 phút, 280 kg, 290 kg, 35h28m, 13/12/1993, 13/01/1994, 2009, 30/08/2026, 1,5 triệu km, trường nhìn ~100x) và cả 3 băng tiếng gốc (`o01` Douglas Broome, `o02` Richard Covey, `o03` Barbara Mikulski) đều khớp hoàn toàn với `facts.md` và `oton.yaml`.
   - Chỉ thiếu căn cứ ghi chép tường minh trong `facts.md` cho 4 chi tiết nhỏ đã liệt kê ở bảng trên (Thornton trên tay máy RMS ở EVA-2/EVA-4, „Zwei“ phi hành gia EVA dự phòng STS-31, „auf wenige Zentimeter genau“, „Tausende Galaxien“).
2. **Lời hứa tiêu đề & mốc 60 giây đầu / 75% – 13/15**:
   - **60 giây đầu**: Con số của tiêu đề (**2,2 Mikrometer**) xuất hiện ở khoảng chữ thứ 84 (~0:40); con số nguyên nhân (**1,3 Millimeter**) ở ~0:54; chữ **blind** được làm rõ định tính ngay ở ~0:32 („Nicht völlig, aber es sieht jeden Stern als verwaschenen Fleck“).
   - **Trả lời hứa trước 75%**: Lời hứa cốt lõi của tiêu đề („Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern“) được trả cụ thể từ **ch02 (~34,6%)** bằng cơ chế mảng sơn đen bong trên nắp đo làm laser lệch 1,3 mm và phép thử phụ bị bỏ qua: *„Doch an der Kappe war ein winziges Stück Farbe abgeplatzt. Der Laser traf die Kappe statt der Stange. Die Linse landete 1,3 Millimeter zu weit weg.“* Phương án sửa kính đang bay („cặp kính“ COSTAR + WFPC2) được trả ở **ch04 (~58,3%)**.
   - **Điểm trừ nhẹ**: Hai mốc phụ trong `promise.md` hơi trượt: giải thích định lượng 15% vs 70% rơi xuống ~3:20 (sau mốc 2:00), và cảnh lắp COSTAR thực tế ở EVA-4 rơi vào ~78–81% (sau mốc 75%).
3. **Cấu trúc – 17/20**:
   - Mở giữa cảnh ấn tượng (phi hành gia thả cánh pin 12 m trên bầu trời châu Phi) và trả nợ trọn vẹn ở ch06; không lặp chương hay kể trùng; các sợi cài-trả (cánh pin, „Brille“, gương Kodak, Nancy Grace Roman) khép vòng rất đẹp.
   - Điểm trừ nhẹ: toàn bài chỉ có 1 câu hỏi tường minh (`script_check.md`), mở ch01 bằng „Rückblende.“ hơi cứng, và ch06 đi tuần tự 5 ngày hơi có dáng liệt kê ở EVA-5 (dù EVA 1–4 có tình huống đẩy căng thẳng tốt).
4. **Đạo đức – 10/10**:
   - Thảm họa Challenger 1986 chỉ nhắc 1 câu chừng mực, tôn trọng; Titanic/Hindenburg chỉ nêu đúng ngữ cảnh lời châm biếm trong phim *Die nackte Kanone 2½*. Không phô cảnh chết chóc, không có yếu tố Quốc xã.
5. **Tiếng Đức tự nhiên & đọc thành tiếng – 17/20**:
   - Văn phong phim tài liệu sáng sủa, câu ngắn dễ thở (trung bình 8,9 chữ/câu, chỉ 2 câu ≥20 chữ và đều ngắt nhịp tốt), chia thì Präsens/Präteritum hợp lý, giống danh từ chuẩn (kể cả „Roman“ dùng trung tính *es/ihm* theo *das Teleskop*).
   - Một vài vết gợn nhỏ về lặp từ/khẩu ngữ đã ghi ở bảng trên.
   - **Đề xuất mục cho `core/lexicon.yaml` (tránh lỗi TTS Konrad)**:
     - Viết tắt & số/giờ: `2½` (đọc *zweieinhalb*), `WFPC2` (chốt một cách đọc nhất quán tiếng Đức *We-Eff-Pe-Ze zwei* hoặc tiếng Anh), `COSTAR`, `STS-61` (*Es-Te-Es einundsechzig*), `4:27 Uhr` (*vier Uhr siebenundzwanzig*), `M100` (*Em hundert*), `NRO` (*En-Er-Oh*), `ESA`, các từ ghép `US-Senatorin` / `US-Optikingenieur` / `US-Aufklärungsamts`.
     - Tên riêng tiếng Pháp/Anh dễ bị Đức hóa: `Claude Nicollier` (tiếng Pháp: *Klod Nikolje*), `Lausanne` (*Losann*), `Hubble`, `Discovery`, `Endeavour`, `Challenger`, `Kennedy Space Center`, `Loren Shriver`, `Nancy Grace Roman`, `Douglas Broome`, `Perkin-Elmer`, `Danbury`, `Connecticut`, `Lew Allen`, `James Crocker`, `Barbara Mikulski`, `Richard Covey`, `Kenneth Bowersox`, `Story Musgrave`, `Jeffrey Hoffman`, `Kathryn Thornton`, `Tom Akers`, `Houston`, `Baltimore`, `Hubble Deep Field`, `Smithsonian-Museum`.
6. **Điều mới so với video tiếng Đức cùng đề – 9/10**:
   - Thị trường tiếng Đức chưa có video nào về gương lỗi Hubble/STS-61; kịch bản tận dụng tốt các chi tiết ít người kể (mảng sơn bong 1,3 mm, phép thử phụ 1981 bị gạt, gương dự phòng Kodak, ý tưởng vòi sen ở Đức, phi hành gia Thụy Sĩ Claude Nicollier, camera Dornier Friedrichshafen, 3 băng tiếng gốc, móc kính Roman ảnh đầu 07/12/2026). Chỉ tiếc bỏ mất Hermann Oberth (1923) đã có trong `brief.md`.
7. **Minh bạch AI – 5/5**:
   - Tuyệt đối sạch, không có câu hay chữ nào nhắc tới AI, giọng tổng hợp hay ảnh AI trong lời đọc.

### Chấm tham khảo 6 tiêu chí kênh mẫu *(áp bắt buộc từ E006, ghi nhận thêm cho E003)*
1. Mở giữa cảnh, câu hỏi lớn trong 60 giây đầu: **8,5/10**
2. Thang câu hỏi & cú rẽ đều tay: **7,5/10** *(nên thêm 2–3 câu hỏi ở chuyển chương)*
3. Giọng điều tra quanh nhân chứng (tiếng gốc/tài liệu ở cả 3 phần): **8,5/10** *(`o01` ~3,1 phút, `o02` ~10,0 phút, `o03` ~13,4 phút + Ủy ban Allen)*
4. Nhân vật sợi chỉ cảm xúc: **7,5/10** *(Claude Nicollier được dựng chân dung riêng và theo suốt 5 EVA; Nancy Grace Roman mở và khép tập)*
5. Chạm khán giả DACH trong 3 phút đầu: **8,0/10** *(ESA 15% ở ~1:40; thêm Oberth 1923 sẽ mạnh hơn nữa)*
6. Không liệt kê biên niên ở giữa tập: **7,5/10** *(ch01–ch05 rất tốt; ch06 hơi mang nhịp tuần tự 5 ngày ở EVA-5)*

---

## 3. Bảng tổng hợp điểm

| Mục | Điểm tối đa | Điểm đạt |
|---|---|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 18 |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 13 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 17 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 17 |
| Điều mới so với video tiếng Đức cùng đề | 10 | 9 |
| Lời đọc không có câu nào báo AI (từ E002) | 5 | 5 |
| **Tổng** | **100** | **89** |

KẾT LUẬN: ĐẠT; ĐIỂM: 89; LỖI NẶNG: 0
