# Báo cáo QC kịch bản (`qc-script`) — E001_apollo8-weihnachten

Tổng thể kịch bản có cấu trúc tốt, mở giữa cảnh gọn, giữ được nhịp hồi hộp và đưa 7 đoạn tiếng gốc (`oton.yaml`) vào đúng điểm rơi. Tuy nhiên có **1 lỗi nặng** (sai sự thật y khoa, lệch trực tiếp `facts.md` F71) cùng một số lỗi nhẹ về thuật ngữ tiếng Đức, độ chuẩn xác chi tiết và mục cần bổ sung vào `facts.md` / `core/lexicon.yaml`.

---

## 1. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch04: „Ein Grippevirus?“ | **Nặng** | Sai sự thật y khoa và mâu thuẫn `facts.md` F71 („virus đường ruột“). Trong tiếng Đức, *Grippevirus* là virus cúm đường hô hấp, không gây nôn và tiêu chảy như Borman gặp phải (viêm dạ dày–ruột). | `Ein Magen-Darm-Virus?` |
| ch03: „Nach gut einer Runde um die Erde kommt der Funkspruch, auf den alle warten.“ | Nhẹ | Lệch `facts.md` F12 (GET 002:27:22 ≈ 1,67 vòng) và F70 („khoảng một vòng rưỡi quỹ đạo Trái Đất“). „Nach gut einer Runde“ (hơn một vòng một chút) bị thấp hơn thực tế. | `Nach etwa anderthalb Runden um die Erde kommt der Funkspruch, auf den alle warten.` |
| ch07: „Es braucht keinen Funken, nur zwei Ventile, die sich öffnen.“ | Nhẹ | Chi tiết „zwei Ventile“ (chỉ hai van) không có trong `facts.md` F53 và đơn giản hóa quá mức về kỹ thuật (động cơ SPS dùng cụm van dự phòng kép, không chỉ có đúng 2 van). | `Es braucht keinen Funken – es reicht, wenn sich die Ventile öffnen.` |
| ch01: „Sie heißt Zond 5.“ | Nhẹ | Dùng chính tả phiên âm kiểu Anh (*Zond*) thay vì chuẩn tiếng Đức (*Sond 5*). Ngoài ra TTS tiếng Đức sẽ đọc „Z“ thành âm /ts/ („Tsond“). | `Sie heißt Sond 5.` |
| ch06: „Er nennt ihn nach seiner Frau: Mount Marilyn.“ | Nhẹ | Sai động từ quán dụng tiếng Đức: đặt tên theo ai phải dùng *benennen nach* (chứ không dùng *nennen nach*). | `Er benennt ihn nach seiner Frau: Mount Marilyn.` |
| ch05: „Das Bremsmanöver hat sie gelöscht.“ | Nhẹ | Dùng *löschen* (xóa, kiểu dữ liệu máy tính) cho quỹ đạo bay (*freie Rückkehrbahn*) nghe không tự nhiên trong tiếng Đức. | `Das Bremsmanöver hat sie aufgehoben.` (hoặc `Mit dem Bremsmanöver verlassen sie diese Bahn.`) |
| ch01: „Er hat keine Tanks für die Crew, keine Batterien, keinen Motor.“ | Nhẹ | *Motor* mang sắc thái động cơ xe cộ; nên dùng *Triebwerk* (động cơ đẩy) hoặc *Antrieb* (hệ thống đẩy) để nhất quán toàn bài. | `Er hat keine Tanks für die Crew, keine Batterien, kein Triebwerk.` |
| ch07: „Seit Stunden hing alles an einem einzigen Bauteil.“ | Nhẹ | *Bauteil* nghĩa là một linh kiện/chi tiết rời; cả động cơ chính SPS không phải một „Bauteil“. | `Seit Stunden hing alles an diesem einen Triebwerk.` |
| ch00: „Anderthalb Jahre später rettet genau so eine Fähre die Besatzung von Apollo 13.“ | Nhẹ | Từ tháng 12/1968 đến tháng 4/1970 là 16 tháng (gần một năm rưỡi, không tròn 18 tháng). | `Knapp anderthalb Jahre später rettet genau so eine Fähre die Besatzung von Apollo 13.` |
| ch01: „Damit ist klar, warum kein Rettungsboot mitfliegt. Es ist schlicht nicht fertig.“ | Nhẹ | Đại từ „Es“ trỏ lại „Rettungsboot“ (xuồng cứu sinh) nghe hơi lệch nghĩa thực tế vì năm 1968 họ đang chế tạo tàu đổ bộ, chưa gọi là xuồng cứu sinh (quy ước F38). | `Damit ist klar, warum kein Rettungsboot mitfliegt. Die Mondfähre ist schlicht nicht fertig.` |
| ch02: „Die Crew gibt es schon, allerdings für einen anderen Flug.“ và „Eigentlich war ihre Mission eine andere.“ | Nhẹ | Lặp cùng một ý trong nội bộ một chương ngắn (205 chữ). | Bỏ câu „Eigentlich war ihre Mission eine andere.“ và nối thẳng: `Für den Flug mit der Mondfähre hat eine zweite Crew um James McDivitt monatelang trainiert.` |
| ch03: „Die Saturn V ist rund 110 Meter hoch.“ | Nhẹ | F47 ghi 110,6 m; „gut 110 Meter“ (hơn 110 mét) chính xác hơn „rund 110 Meter“ (và tránh nhầm làm tròn xuống). | `Die Saturn V ist gut 110 Meter hoch.` |
| ch06: „Der Text kommt auf feuerfestem Papier ins Flugheft.“ | Nhẹ | *Flugheft* (quyển sổ bay) kém tự nhiên bằng *Flugplan* (kế hoạch bay — thuật ngữ chuẩn tiếng Đức cho *flight plan*). | `Der Text kommt auf feuerfestem Papier in den Flugplan.` |
| ch08: „Margaret Hamilton ist im September 2026 gestorben. Auf diesem Flug hat ihr Team einen Fehler aufgefangen, vor dem sie gewarnt hatte.“ | Nhẹ | Đặt thông tin Margaret Hamilton qua đời tháng 9/2026 chen ngang đúng lúc đang xử lý sự cố P01 ngay trước đoạn tái nhập khí quyển gây khựng nhịp. Nên nối mượt bằng mệnh đề quan hệ hoặc chuyển sang ch09 (*Was bleibt*). | `Margaret Hamilton, die im September 2026 gestorben ist, hat mit ihrem Team damals einen Fehler aufgefangen, vor dem sie selbst gewarnt hatte.` |
| ch00: „Und warum zu Weihnachten?“ | Nhẹ | Câu hỏi phụ được đặt ở mở đầu nhưng ch01 chỉ trả lời gián tiếp qua mốc 4 tháng chuẩn bị, chưa nói rõ vì sao lịch rơi đúng dịp Giáng sinh (cửa sổ phóng tháng 12). | Thêm 1 câu cuối ch01 (sau khi kiểm nguồn vào `facts.md`): `Und das passende Startfenster fällt genau in den Dezember – kurz vor Weihnachten.` |
| ch01: cụm câu về George Low và Zond 5 | Nhẹ | Nhịp đọc hơi rời rạc vì nhiều câu đơn 4–6 chữ liên tiếp (trung bình toàn bài 7,9 chữ/câu, 0 câu ≥20 chữ). | Gộp nhẹ để đọc trôi hơn, ví dụ: `Im September 1968 fliegt die sowjetische Sonde Sond 5 um den Mond und zurück zur Erde – mit Schildkröten an Bord, die die Reise überleben.` |
| ch00: „Wo es keine Originalbilder gibt, zeigen wir wenige KI-Illustrationen, und sie sind gekennzeichnet.“ | Nhẹ | Nếu lúc dựng có dùng ảnh kiểu minh họa (*illustration*) không gắn nhãn (theo luật kênh chỉ gắn nhãn cho ảnh AI trông như ảnh thật), câu này sẽ hơi quá lời. Chỉ cần chỉnh nếu tập có dùng ảnh minh họa không nhãn. | Giữ nguyên nếu mọi ảnh AI trong tập đều gắn nhãn; nếu không, sửa: `Wo es keine Originalbilder gibt, zeigen wir wenige KI-Illustrationen – fotorealistische Motive sind gekennzeichnet.` |

---

## 2. Rà soát chi tiết 7 mục chấm

### (1) Dữ kiện và các câu thiếu căn cứ tường minh trong `facts.md`
Phần lớn số liệu, ngày giờ, tên người và lời trích (kể cả 7 đoạn tiếng gốc trong `oton.yaml` đã đối chiếu AFJ) đều khớp tốt. Ngoài **1 lỗi nặng** (`Ein Grippevirus?` lệch F71) và **2 lỗi nhẹ về độ chính xác** (`Nach gut einer Runde`, `nur zwei Ventile`), có **7 chi tiết đúng lịch sử nhưng chưa được ghi tường minh trong `facts.md`** (nên bổ sung vào `facts.md` để đảm bảo đối chiếu 1–1):
- ch00: „aus Metall“ (bằng kim loại) — F10 chưa ghi vật liệu của LTA-B.
- ch01: „leitet er jetzt das Programmbüro“ (ông đang lãnh đạo văn phòng chương trình) — F74 mới ghi „ở ASPO“, chưa ghi chức vụ lãnh đạo (Manager of ASPO).
- ch02: „Pilot der US-Marine“ (phi công Hải quân Mỹ) — F46 mới ghi „sĩ quan Hải quân“.
- ch06: „In der vierten Runde dreht Borman das Raumschiff.“ (vòng 4 Borman xoay tàu) — F21/F22 chưa ghi thao tác xoay tàu của Borman.
- ch06: „aus Bordtonband, Fotos und Mondkarten“ (từ băng trên tàu, ảnh và bản đồ Mặt Trăng) — F61 chỉ ghi chung „NASA SVS phục dựng (2013)“.
- ch06: „einen Pressesprecher …, Joe Laitin“ (một người phát ngôn báo chí) — F62 chưa ghi nghề nghiệp của Joe Laitin.
- ch09: „explodiert auf Apollo 13 ein Sauerstofftank“ (nổ bình oxy) — F37 mới ghi „sau vụ nổ“.

### (2) Lời hứa của tiêu đề (`promise.md`)
- Tiêu đề đã chốt: *„Apollo 8: Warum zu Weihnachten 1968 kein Rettungsboot mitflog“* (Vì sao Giáng sinh 1968 không có xuồng cứu sinh bay cùng).
- **Con số và móc tiêu đề trong 60 giây đầu**: ĐẠT. „1968“ và „Erster Weihnachtstag“ xuất hiện ngay câu 1 (~giây thứ 3); „kein Rettungsboot“ xuất hiện ở dòng 9 (~giây thứ 30).
- **Trả lời hứa trước mốc 75%**: ĐẠT. Được trả cụ thể ngay cuối **chương 1** (mốc ~24% thời lượng), qua chuỗi nguyên nhân: LM-3 có hơn 100 lỗi nghiêm trọng (F04), đề xuất ngày 9/8/1968 của George Low bay một mình lên Mặt Trăng (F05), sức ép hạn chót của Kennedy và Zond 5 (F07, F43), chốt bằng câu trả rõ ràng: *„Damit ist klar, warum kein Rettungsboot mitfliegt. Es ist schlicht nicht fertig. Und die NASA entscheidet, nicht darauf zu warten.“* Sau đó câu chuyện nối mượt sang cao trào TEI ở ch07 (~71–79%).

### (3) Cấu trúc
- **Mở giữa cảnh**: Rất tốt — vào thẳng 00:10 sáng 25/12/1968 sau lưng Mặt Trăng, mất liên lạc, chờ đốt động cơ.
- **Thang câu hỏi & cài-trả**: Rõ ràng theo đúng 8 bậc trong `brief.md`; chi tiết cài ở ch02 (*„Merkt euch diese Sterne.“* — hãy nhớ những ngôi sao này) được trả gọn ở ch08 khi Lovell căn lại hệ thống bằng sao.
- **Cú rẽ**: 15 điểm rẽ (0,8/phút), đặt hợp lý.
- **Điểm cần lưu ý nhẹ**:
  - Chuyển từ ch03 sang ch04 hơi lệch nhịp: cuối ch03 treo nguy hiểm ở Mặt Trăng (*„Doch diese Sicherheit endet am Mond.“*), nhưng ch04 quay lại sự cố Borman ốm ở giờ bay thứ 19.
  - Nhắc lại ngắn về LTA-B (ch00 và ch01) và Apollo 13 (ch00, ch02, ch09) — mức độ chấp nhận được vì phục vụ khung đầu–cuối, chỉ cần gọn lại đoạn lặp nội bộ ở ch02.
  - Lưu ý thời lượng: `script_check.md` ước ~18,3 phút (2.209 chữ; cộng khoảng lặng và màn hình kết khoảng 19,5–20 phút), vẫn nằm trong khung kênh 15–30 phút nhưng ngắn hơn ~500 chữ so với mục tiêu 2.700 chữ (22–26 phút) trong `brief.md` (ghi nhận để Sếp/Opus cân nhắc, không ép kéo dài).

### (4) Đạo đức
- ĐẠT tuyệt đối. Không có tử vong trong sứ mệnh; nhắc việc qua đời của Borman, Anders, Lovell, Hamilton trang trọng, chừng mực; không phát băng tử nạn (`oton.yaml` đã kiểm); không nhắc von Braun (đúng `brief.md`).

### (5) Tiếng Đức và đề xuất mục cho `core/lexicon.yaml`
Ngữ pháp nhìn chung vững, dùng đúng *Konjunktiv I* (lối tường thuật gián tiếp) cho các câu diễn ý không đặt ngoặc kép (F39, F65). Ngoài các điểm sửa trong bảng mục 1, cần **khóa sẵn các mục sau vào `core/lexicon.yaml`** trước khi chạy giọng Konrad (`eleven_multilingual_v2`):

| Từ/viết tắt trong kịch bản | Rủi ro TTS đọc sai | Đề xuất cách đọc (`core/lexicon.yaml`) |
|---|---|---|
| `Saturn V` | Dễ đọc thành „Saturn Fau“ (chữ V tiếng Đức) | Đọc là `Saturn fünf` |
| `MIT` | Dễ đọc thành giới từ „mit“ (/mɪt/) | Đánh vần `Em-Ai-Ti` (hoặc `Em-I-Te`, nhất quán) |
| `TIME` | Viết hoa toàn bộ dễ bị đánh vần „Te-I-Em-E“ | Đọc tiếng Anh `Taim` (/taɪm/) |
| `LM-3` | Dễ đọc „El-Em minus drei“ | Đọc là `El Em drei` |
| `LTA-B` | Dễ đọc liền „Lta-Be“ hoặc đọc dấu gạch ngang | Đọc là `El Te A Be` |
| `TLI` | Lệch giữa kiểu Đức (`Te-El-I`) và kiểu Anh trong `o01` | Khóa nhất quán `Te El I` (hoặc `Ti El Ai`) |
| `Programm 01` | Có thể lúc đọc „null eins“, lúc đọc „eins“ | Khóa `Programm null eins` |
| `Houstoner` | Tính từ Đức hóa từ tên thành phố Mỹ, dễ đọc sai „Hau-stoner“ | Khóa `Hju-stoner` |
| `Deke Slayton` | „Deke“ dễ bị đọc thành „Decke“ (/ˈdɛkə/) | Khóa `Diek Släiton` (/diːk ˈsleɪtən/) |
| `USS Yorktown` | „USS“ dễ đọc thành „Uss“ | Khóa `U Es Es Jorktaun` |
| `Jim Lovell` | Dễ nhấn sai âm tiết hai („Lo-WELL“) | Khóa trọng âm đầu (/ˈlʌvəl/) |
| `George Low`, `James McDivitt`, `Joe Laitin`, `Cape Kennedy`, `Mount Marilyn`, `Earthrise`, `Transearth Injection`, `Gemini-Kapsel` | Dễ bị Đức hóa hoặc đọc không nhất quán giữa các chương | Kiểm và khóa phát âm chuẩn/nhất quán trong lexicon |

*(Ghi chú thêm cho `oton.yaml`: phụ đề `o04` „Und von der Besatzung von Apollo 8 schließen wir mit…“ hơi sát nghĩa gốc tiếng Anh; có thể cân nhắc „Im Namen der Besatzung von Apollo 8 schließen wir mit…“ cho tự nhiên hơn.)*

### (6) Điều mới so với video tiếng Đức cùng đề (`brief.md`)
- ĐẠT đầy đủ cả 4 mũi khác biệt đã đặt trong `brief.md`:
  1. 7 đoạn băng không–đất và băng trên tàu làm nhân chứng xuyên suốt.
  2. Khối dằn LTA-B nặng 9 tấn thay chỗ tàu đổ bộ.
  3. Sự cố P01 và câu chuyện máy mô phỏng của Margaret Hamilton (gắn móc thời sự bà mất tháng 9/2026) cùng mốc Lovell qua đời tháng 8/2025.
  4. Góc DACH gắn trực tiếp vào chuyện: George Low sinh ở Viên (ch01) và giờ Trung Âu lúc chụp Earthrise vào chiều tối đêm Giáng sinh (ch06).

### (7) Câu nói rõ giọng tổng hợp và ảnh AI trong 90 giây đầu
- ĐẠT. Nằm ở cuối phần mở đầu (~giây 61–84, gọn trong 90 giây đầu), mở chuyển ý rất tự nhiên (*„Bevor wir zurückgehen, ein Hinweis für euch.“* — Trước khi quay ngược thời gian, một lưu ý nhỏ cho các bạn), văn phong tài liệu điềm tĩnh, không gượng.

---

## 3. Bảng điểm theo `docs/qc-checklist.md` (mục Kịch bản)

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 15 | 1 lỗi nặng (`Grippevirus` lệch F71), 2 chỗ thiếu chính xác nhẹ (`gut einer Runde`, `zwei Ventile`), 7 chi tiết lịch sử cần bổ sung vào `facts.md` |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 14 | Đủ mốc `1968` trong 5 giây đầu, trả lời hứa ở ~24%; câu hỏi phụ „warum zu Weihnachten?“ trả hơi gián tiếp |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 17 | Rất chặt; trừ nhẹ lặp nội bộ ch02, nhịp chuyển ch03→ch04 và vị trí câu về Hamilton ở ch08 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Đạt hoàn toàn |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 16 | Trôi chảy, đúng ngữ pháp; trừ nhẹ `Zond 5`, `nennt nach`, `gelöscht`, `Motor`/`Bauteil`/`Flugheft`, nhịp câu hơi ngắn đều ở vài đoạn |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Đủ 4 điểm khác biệt và góc DACH theo `brief.md` |
| Câu nói rõ giọng tổng hợp và ảnh AI tự nhiên | 5 | 5 | Rõ ràng, tự nhiên, nằm trong 90 giây đầu |
| **Tổng** | **100** | **87** | **Không đạt do còn 1 lỗi nặng (theo `docs/review-brief.md`)** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 87; LỖI NẶNG: 1
