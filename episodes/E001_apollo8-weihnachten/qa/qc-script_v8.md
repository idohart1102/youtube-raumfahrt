# Báo cáo cổng kịch bản (`qc-script`) — Tập E001 (`E001_apollo8-weihnachten`)

## 1. Đánh giá nhanh theo 7 tiêu chí

1. **Dữ kiện (`facts.md`)**: Không có lỗi sai sự thật hay lệch ngày/giờ/số liệu/lời trích. Quy ước giờ Houston (`Houstoner Zeit`) và cách xử lý diễn ý (không đặt ngoặc kép ở bức điện F39 và câu của Anders F65) đều đúng quy tắc. Tuy nhiên có một số chi tiết lịch sử đúng nhưng **chưa ghi rõ nguồn/dòng trong `facts.md`** (chi tiết ở bảng dưới) và hai câu về việc Margaret Hamilton không được sửa phần mềm ở `ch08` chuyển sang thể trần thuật thay vì giữ lời kể của bà theo lưu ý F34.
2. **Lời hứa tiêu đề (`promise.md`)**: Tiêu đề chốt *„Apollo 8: Warum zu Weihnachten 1968 kein Rettungsboot mitflog“* (Apollo 8: Vì sao dịp Giáng sinh 1968 không có xuồng cứu sinh bay cùng).
   - Các yếu tố và con số của tiêu đề xuất hiện rất sớm trong 60 giây đầu: **1968** và **Giáng sinh** ngay câu 1 (`Erster Weihnachtstag 1968…` — Ngày Giáng sinh thứ nhất 1968), **Apollo 8** và **Rettungsboot** ở câu 9 (`…hat Apollo 8 kein Rettungsboot dabei` — Apollo 8 không có xuồng cứu sinh đi cùng).
   - **Trả lời hứa trước mốc 75%**: Được trả cụ thể ngay ở cuối `ch01` (khoảng mốc 8%–25% tổng số chữ) bằng các câu: *„Ihr Name ist LM-3. … Am Ende stehen mehr als hundert ernste Mängel auf ihrer Liste. Für einen Flug im Jahr 1968 ist die Fähre nicht bereit.“* (Tên nó là LM-3… hơn một trăm lỗi nghiêm trọng… không kịp bay năm 1968), *„Am 9. August 1968 hat ein Mann in Houston eine andere Idee. Er heißt George Low. … Wenn die Fähre nicht fertig ist, warum fliegt das Mutterschiff nicht allein?“* (Ngày 9/8/1968 George Low đề xuất tàu mẹ bay một mình tới Mặt Trăng) và chốt ở *„Damit ist klar, warum kein Rettungsboot mitfliegt. Die Mondfähre ist schlicht nicht fertig. Und die NASA entscheidet, nicht darauf zu warten. Das passende Startfenster liegt im Dezember. So erreicht Apollo 8 den Mond genau an Heiligabend.“* (Rõ ràng vì sao không có xuồng cứu sinh: tàu đổ bộ chưa xong, NASA không chờ, cửa sổ phóng rơi vào tháng 12 nên tới Mặt Trăng đúng đêm Giáng sinh).
3. **Cấu trúc**: Mở giữa cảnh (`ch00`, 0:10 sáng 25/12/1968 tại Houston, sau lưng Mặt Trăng), đóng vòng tròn ở `ch09`. Thang câu hỏi 8 bậc và các `[RẼ]` rõ, mạch lạc; hai cặp cài trước–trả sau (một động cơ duy nhất `ch00` → `ch07`; Lovell ngắm sao `ch02` → `ch08`) ăn khớp. Còn vài chỗ lặp ý nhẹ (mô tả LTA-B ở `ch00` và `ch01`; mốc tháng 8 ở cuối `ch01` và giữa `ch02`; nhắc Apollo 13 ba lần ở `ch00`, `ch02`, `ch09`) và một câu lạc mạch ở `ch08`. Tổng thời lượng ước khoảng 19,7 phút (18,4 phút lời đọc + ~1,3 phút tiếng gốc), ngắn hơn mục tiêu 23–24 phút trong `brief.md` nhưng vẫn nằm trong khung 15–30 phút (Điều 7 không kéo dài gượng ép; chỉ lưu ý `ch04` hơi gọn).
4. **Đạo đức**: Tôn trọng người đã khuất (Borman, Anders, Lovell, Margaret Hamilton được nhắc trang trọng), không có băng tử nạn, không có yếu tố Quốc xã/von Braun.
5. **Tiếng Đức**: Tự nhiên, dễ nghe, giọng phim tài liệu chuẩn DACH, dùng Konjunktiv I (lối gián tiếp) chuẩn xác. Còn một vài lỗi nhẹ về dấu câu (nối hai mệnh đề độc lập bằng dấu phẩy), hai chỗ dịch sát tiếng Anh (`Menschen tragen`), trùng âm (`Sonde Sond 5`), lệch chủ ngữ–động từ (`Manöver… laufen`) và vài từ dễ bị TTS đọc sai.
6. **Điều mới (theo `brief.md`)**: Đạt đầy đủ điểm khác biệt so với Quarks, Stellara, Ingenieurswerk: 7 đoạn tiếng gốc (`o01`–`o07`) làm nhân chứng, khối tải giả LTA-B 9 tấn, cú lật P01 gắn chuyện máy mô phỏng của Margaret Hamilton (móc thời sự mất tháng 9/2026), góc DACH với George Low (sinh ở Viên) và giờ Trung Âu lúc Earthrise.
7. **Câu minh bạch AI (90 giây đầu)**: Đặt ở giây ~63–85 (`Bevor wir zurückgehen, ein Hinweis für euch…` — Trước khi quay ngược thời gian, một lưu ý cho các bạn…), chuyển ý rất tự nhiên, không gượng; chỉ cần tách dấu phẩy ở câu thứ ba cho gọn hơi đọc.

---

## 2. Bảng lỗi chi tiết và phương án sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| `ch00`: „An ihrer Stelle fliegt ein schwerer Testkörper aus Metall mit.“ | Nhẹ | Thiếu căn cứ trong `facts.md`: F10 chỉ ghi khối thử LTA-B nặng ~9 tấn, chưa ghi rõ chất liệu kim loại (`aus Metall` — bằng kim loại). Nên bổ sung vào `facts.md` hoặc bỏ hai từ này. | „An ihrer Stelle fliegt ein schwerer Testkörper mit.“ *(hoặc bổ sung chất liệu nhôm/thép vào F10)* |
| `ch00`: „Wo es keine Originalbilder gibt, zeigen wir wenige KI-Illustrationen, fotorealistische Motive sind gekennzeichnet.“ | Nhẹ | Lỗi dấu câu tiếng Đức (nối hai mệnh đề độc lập bằng dấu phẩy); tách câu giúp TTS ngắt hơi tự nhiên hơn. | „Wo es keine Originalbilder gibt, zeigen wir wenige KI-Illustrationen. Fotorealistische Motive sind gekennzeichnet.“ |
| `ch01`: „Im Kennedy Space Center steht die erste Mondfähre, die Menschen tragen soll.“ | Nhẹ | Dịch sát tiếng Anh (*carry humans*); tiếng Đức ít dùng `Menschen tragen` (mang người) cho tàu đổ bộ. | „Im Kennedy Space Center steht die erste Mondfähre, die Astronauten an Bord nehmen soll.“ |
| `ch01`: „In Houston leitet er jetzt das Programmbüro für die Apollo-Raumschiffe.“ | Nhẹ | Thiếu căn cứ chặt trong `facts.md`: F74 chỉ ghi Low ở ASPO, chưa ghi rõ chức vụ đứng đầu (`leitet` — lãnh đạo). Đúng lịch sử, cần bổ sung dòng vào F74. | *(Giữ nguyên câu tiếng Đức; cập nhật F74 ghi rõ Manager/Giám đốc ASPO)* |
| `ch01`: „Im September 1968 fliegt die sowjetische Sonde Sond 5 um den Mond…“ | Nhẹ | Trùng âm khó đọc thành tiếng (`Sonde Sond` — tàu thăm dò Sond). | „Im September 1968 fliegt das sowjetische Raumschiff Sond 5 um den Mond und zurück zur Erde.“ |
| `ch01`: „An ihrem Platz unter dem Raumschiff sitzt ein Testkörper mit dem Namen LTA-B. Er hat keine Tanks für die Crew, keine Batterien, kein Triebwerk.“ | Nhẹ | Lặp ý khá sát với `ch00` (*„Ohne Sauerstoff, ohne Batterien, ohne Antrieb“*). Ở đây chỉ cần nêu tên LTA-B và vai trò làm đối trọng. | „An ihrem Platz unter dem Raumschiff sitzt ein Testkörper mit dem Namen LTA-B – reiner Ballast.“ |
| `ch01`: „Und die NASA entscheidet, nicht darauf zu warten.“ | Nhẹ | Cách dùng `entscheiden` không có phản thân đi với `zu`-Infinitiv hơi cứng trong văn nói tiếng Đức. | „Und die NASA beschließt, nicht darauf zu warten.“ |
| `ch02`: „Neben ihm sitzt Jim Lovell, Pilot der US-Marine.“ | Nhẹ | F46 ghi „sĩ quan Hải quân“ (`Offizier`), chưa ghi rõ „phi công“ (`Pilot`). Đúng lịch sử, nên cập nhật F46 cho khớp. | *(Giữ nguyên câu tiếng Đức; bổ sung „phi công Hải quân“ vào F46)* |
| `ch02`: „Im April 1970 wird er Kommandant von Apollo 13. Ausgerechnet auf dem Flug, auf dem eine Mondfähre zum Rettungsboot wird.“ | Nhẹ | Lặp nhẹ cấu trúc mở đầu `Im April 1970…` với câu mở `ch09` (*„Im April 1970 explodiert auf Apollo 13…“*). Nên rút gọn mốc ngày ở `ch02` để tránh lặp. | „Später wird er Kommandant von Apollo 13 – ausgerechnet auf dem Flug, auf dem eine Mondfähre zum Rettungsboot wird.“ |
| `ch02`: „Bormans Crew rückt schon im August nach vorn. Ihnen bleiben ungefähr vier Monate…“ | Nhẹ | Lặp ý `schon im August` (ngay từ tháng 8) vừa nói ở hai câu cuối `ch01`. | „Bormans Crew rückt für sie nach vorn. Ihr bleiben ungefähr vier Monate, um sich auf den Mond vorzubereiten.“ *(lưu ý: `Crew` là số ít giống cái → `Ihr bleiben` chuẩn ngữ pháp hơn `Ihnen bleiben`)* |
| `ch02`: „Aus diesen Messungen weiß der Bordcomputer, wohin das Schiff zeigt.“ | Nhẹ | Cụm `Aus diesen Messungen weiß…` (từ những phép đo này máy tính biết…) hơi gượng về ngữ pháp/kết hợp từ. | „Anhand dieser Messungen berechnet der Bordcomputer, wohin das Schiff zeigt.“ |
| `ch02`: „…steigen die drei in eine Rakete, die noch nie Menschen getragen hat.“ | Nhẹ | Lặp lỗi dịch sát tiếng Anh `Menschen getragen` (chở người). | „Am Morgen des 21. Dezember steigen die drei in eine Rakete, mit der noch nie Menschen geflogen sind.“ |
| `ch03`: „Ein halbes Jahr später fliegt er selbst mit Apollo 11 zum Mond.“ | Nhẹ | Chưa thật chính xác số tháng: 21/12/1968 tới 16/7/1969 là gần 7 tháng (`gut ein halbes Jahr` — hơn nửa năm). | „Gut ein halbes Jahr später fliegt er selbst mit Apollo 11 zum Mond.“ |
| `ch03`: „Durch die Fenster sehen sie, wie die Erde kleiner wird. Bald passt sie ganz in ein Fenster.“ | Nhẹ | Lặp từ `Fenster` (cửa sổ) ở hai câu liền nhau. | „Durch die Fenster sehen sie, wie die Erde kleiner wird. Bald passt sie ganz in eine einzige Luke.“ *(hoặc „…ganz in ein einziges Sichtfeld.“)* |
| `ch04`: „Ist der Kommandant krank genug, um umzukehren?“ | Nhẹ | Lặp âm `um um-` khi đọc thành tiếng hơi vấp. | „Ist der Kommandant krank genug, um die Mission abzubrechen?“ |
| `ch04`: „Drei Tage lang fliegen sie dem Mond entgegen.“ | Nhẹ | Thực tế từ lúc phóng tới lúc mất tín hiệu (GET 068:58, F16) là gần 69 giờ, chưa trọn 3 ngày. | „Knapp drei Tage lang fliegen sie dem Mond entgegen.“ |
| `ch06`: „In der vierten Runde dreht Borman das Raumschiff.“ | Nhẹ | Thiếu căn cứ trong `facts.md`: F21/F22/F61 chưa ghi việc Borman xoay tàu (đúng lịch sử theo AFJ/SVS 4129, cần bổ sung vào `facts.md`). | *(Giữ nguyên câu tiếng Đức; bổ sung dữ kiện Borman xoay tàu ở vòng 4 vào `facts.md`)* |
| `ch06`: „Wer das Foto gemacht hat, ist lange umstritten. Erst eine Rekonstruktion der NASA aus Bordtonband, Fotos und Mondkarten klärt es. Es war Bill Anders.“ | Nhẹ | Lệch thì dễ hiểu nhầm là hiện nay vẫn đang tranh cãi (`ist lange umstritten` — đang bị tranh cãi lâu nay) sau câu `heißt heute` (ngày nay gọi là). | „Wer das Foto gemacht hat, war lange umstritten. Erst eine Rekonstruktion der NASA aus Bordtonband, Fotos und Mondkarten hat es geklärt. Es war Bill Anders.“ |
| `ch06`: „Ein Bekannter der Crew fragt einen Pressesprecher um Rat, Joe Laitin.“ | Nhẹ | Thiếu chi tiết trong `facts.md`: F62 nêu tên Simon Bourgin và Joe Laitin nhưng chưa ghi chức danh/quan hệ (`Bekannter`, `Pressesprecher`). Đúng lịch sử, nên bổ sung F62. | *(Giữ nguyên câu tiếng Đức; ghi rõ vai trò Simon Bourgin và Joe Laitin trong F62)* |
| `ch07`: „Dieses Manöver heißt Transearth Injection, der Schub zurück zur Erde. Gut 3 Minuten und 20 Sekunden soll es laufen.“ | Nhẹ | Lệch kết hợp chủ ngữ–động từ: đại từ `es` trỏ về `Manöver` (thao tác), mà thao tác thì `dauert` (kéo dài), còn động cơ mới `brennt/läuft` (đốt/chạy). | „Gut 3 Minuten und 20 Sekunden soll das Triebwerk brennen.“ *(hoặc „…soll das Manöver dauern.“)* |
| `ch07`: „Es braucht keinen Funken, es reicht, wenn sich die Ventile öffnen.“ | Nhẹ | Nối hai mệnh đề độc lập bằng dấu phẩy. | „Es braucht keinen Funken. Es reicht, wenn sich die Ventile öffnen.“ |
| `ch08`: „Bedient wird der Bordcomputer über eine kleine Tastatur mit Zahlencodes.“ | Nhẹ | Lạc mạch cấu trúc và lặp ý: chen ngang giữa câu *„Genau dieser Fehler war bekannt“* và *„Margaret Hamilton…“*, đồng thời lặp lại ý gõ số vào bàn phím vừa nói 6 dòng trước. | *(Xóa câu này, hoặc gộp gọn vào câu Lovell gõ bàn phím ở đoạn trên: „…tippt dafür Zahlencodes in die kleine Tastatur.“)* |
| `ch08`: „Margaret Hamilton leitet am MIT die Software für Apollo.“ | Nhẹ | Kết hợp từ chưa tự nhiên (`Software leiten` — lãnh đạo phần mềm); đúng nghĩa F79 là lãnh đạo bộ phận/mảng phát triển phần mềm. | „Margaret Hamilton leitet am MIT die Softwareentwicklung für Apollo.“ |
| `ch08`: „Die Software ändern darf sie nicht. Sie darf nur einen Hinweis in die Unterlagen schreiben: Programm 01 nicht im Flug wählen.“ | Nhẹ | Theo lưu ý F34, đây là lời kể lại của Hamilton chứ không phải biên bản NASA; hai câu này bỏ lối gián tiếp khiến nghe như khẳng định cứng. Nên giữ mạch tường thuật theo lời bà. | „Die Software ändern darf sie laut eigener Aussage nicht. Sie darf nur einen Hinweis in die Unterlagen schreiben: Programm 01 nicht im Flug wählen.“ *(hoặc dùng Konjunktiv I: „Die Software habe sie nicht ändern dürfen, sondern nur einen Hinweis in die Unterlagen schreiben können…“)* |
| `ch09`: „Im April 1970 explodiert auf Apollo 13 ein Sauerstofftank.“ | Nhẹ | F37 chỉ ghi „sau vụ nổ“, chưa ghi cụ thể `Sauerstofftank` (bình oxy). Đúng lịch sử, nên bổ sung vào F37 cho khớp 100%. | *(Giữ nguyên câu tiếng Đức; cập nhật F37 thành „vụ nổ bình oxy“)* |

---

## 3. Đề xuất mục cần bổ sung cho `core/lexicon.yaml` (tránh lỗi TTS)

Các từ/cụm viết tắt và tên riêng dưới đây có nguy cơ cao bị giọng Konrad (`eleven_multilingual_v2`) đọc sai kiểu Đức/Anh hoặc đọc không nhất quán:

- **Nguy cơ cao (bắt buộc kiểm/thêm)**:
  - `Saturn V` → đọc là `Saturn fünf` (tránh TTS đọc thành chữ cái „Saturn Fau“).
  - `MIT` → đọc theo chữ cái `Em-Ei-Ti` (tránh TTS đọc thành giới từ tiếng Đức „mit“ trong cụm `am MIT`!).
  - `Programm 01` → đọc rõ `Programm null eins` (khớp mã P01 và băng gốc).
  - `Transearth Injection` → đọc theo tiếng Anh (tránh đọc thành „Trans-e-art“).
  - `LM-3` → `El Em drei`.
  - `LTA-B` → `El Te A Be`.
  - `TLI` → `Te El I`.
  - `USS Yorktown` → `U Es Es Yorktown` (tránh đọc thành „Uss“).
  - `TIME` → đọc theo tiếng Anh /taɪm/ (tránh đọc „Ti-me“).
  - `KI-Illustrationen` → `Ka I Illustrationen` (tránh đọc „Ki“).
- **Tên riêng & thuật ngữ tiếng Anh cần giữ nhất quán giữa các chương**:
  - `Houston`, `Houstoner` (tránh đọc âm `au` kiểu Đức).
  - `Jim Lovell` (đọc /ˈlʌvəl/, tránh „Lo-fell“ hoặc „Loo-well“).
  - `George Low`, `James McDivitt`, `Deke Slayton`, `Michael Collins`, `Joe Laitin`, `Margaret Hamilton`.
  - `Earthrise`, `Mount Marilyn`, `Cape Kennedy`, `Kennedy Space Center`, `Gemini-Kapsel`, `Sond 5`.

---

## 4. Chấm điểm theo `docs/qc-checklist.md` (mục Kịch bản)

| Mục | Tối đa | Điểm | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 17 | Không sai sự thật; trừ nhẹ vì vài chi tiết đúng lịch sử nhưng chưa có dòng tương ứng trong `facts.md` (xoay tàu, bình oxy, chức vụ Low/Laitin, `aus Metall`), làm tròn nhẹ (3 ngày / nửa năm) và 2 câu lời kể Hamilton ở `ch08`. |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 15 | Đủ mốc `1968`, `Weihnachten`, `Apollo 8`, `Rettungsboot` trong 60 giây đầu; trả rõ nguyên nhân ở `ch01` (~25%). |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 17 | Mạch kể và thang câu hỏi tốt; trừ nhẹ do lặp chi tiết LTA-B (`ch00`/`ch01`), mốc tháng 8 (`ch01`/`ch02`), câu bàn phím lạc mạch ở `ch08`. |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Tôn trọng người đã khuất, không băng tử nạn, không nội dung dính Quốc xã. |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 16 | Văn phong mượt, dễ nghe; trừ nhẹ các lỗi dấu phẩy, 2 chỗ dịch sát `Menschen tragen`, trùng âm `Sonde Sond 5`, lệch thì `ch06`, lệch chủ ngữ `ch07`, `leitet die Software` ở `ch08`. |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Đủ điểm mới theo `brief.md` (7 đoạn tiếng gốc, LTA-B, P01 & Hamilton 2026, George Low gốc Viên). |
| Câu nói rõ giọng tổng hợp và ảnh AI tự nhiên | 5 | 5 | Xuất hiện ở giây ~63–85, đặt đúng nhịp chuyển thời gian, giọng tự nhiên (lỗi dấu phẩy đã trừ ở mục Tiếng Đức). |
| **Tổng** | **100** | **90** | **0 lỗi nặng** (khuyến nghị sửa nhanh các lỗi nhẹ ở bảng trên và cập nhật `facts.md` + `core/lexicon.yaml` trước khi chạy giọng). |

KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0
