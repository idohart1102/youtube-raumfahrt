# Báo cáo QC kịch bản (qc-script) — Tập E001 (`E001_apollo8-weihnachten`)

## 1. Đánh giá theo 7 tiêu chí (`docs/qc-checklist.md`)

| Mục | Điểm | Nhận xét ngắn |
|---|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 17/20 | Mọi mốc thời gian (kể cả quy đổi giờ Houston CST cho P01 lúc 17:18 chiều 25/12), con số, tên và 7 đoạn O-Ton đều khớp `facts.md` và `oton.yaml`. Có vài chi tiết đúng lịch sử nhưng chưa có dòng riêng trong `facts.md` và 2–3 chỗ diễn đạt hơi rộng/mạnh hơn dữ kiện nguồn. |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15/15 | Tiêu đề đã chốt (*„Apollo 8: Warum zu Weihnachten 1968 kein Rettungsboot mitflog“* — „Apollo 8: Vì sao Giáng sinh 1968 không có xuồng cứu sinh bay cùng“): năm `1968` và `Weihnachten` xuất hiện ngay câu 1; `Apollo 8` và `kein Rettungsboot` ở giây ~20–25. Lời hứa được trả dứt khoát ngay Chương 1 (~8–25% kịch bản, rất xa mốc 75%). |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 18/20 | Mở giữa cảnh TEI rất điện ảnh; thang 8 bậc câu hỏi rõ; 5 cú `[RẼ]` đúng nhịp; 2 điểm cài trước – trả sau (động cơ đơn → TEI; Lovell ngắm sao → sửa lỗi P01) khép gọn; không lặp chương. Còn 1 câu đặt lạc mạch ở Chương 8 và lặp nhẹ mô tả LTA-B (ch00/ch01). |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10/10 | Nhắc sự ra đi của tổ bay và Margaret Hamilton chừng mực, tôn trọng; không có cảnh/băng tử nạn; không nhắc nhân vật/yếu tố Quốc xã (đúng `brief.md`). |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 17/20 | Giọng phim tài liệu Đức tự nhiên, câu gọn (TB 8,0 chữ), xưng `ihr/euch` nhất quán, dùng Konjunktiv I chuẩn. Còn vài lỗi nhẹ: cụm lặp âm `Sonde Sond 5`, lỗi dấu phẩy nối 2 mệnh đề chính ở câu khai báo AI, 1 câu 23 chữ nhiều mệnh đề phụ ở Chương 8, vài điểm gọt văn/chuyển thì nhẹ. |
| Điều mới so với video tiếng Đức cùng đề | 10/10 | Có đủ 4 điểm mới theo `brief.md`: 7 đoạn băng không-đất & băng trên tàu làm nhân chứng, khối dằn LTA-B 9 tấn, sự cố P01 gắn câu chuyện Margaret Hamilton (mất 9/2026), góc DACH George Low (sinh ở Viên) + giờ Trung Âu lúc Earthrise. |
| Câu nói rõ giọng tổng hợp và ảnh AI tự nhiên | 4/5 | Câu chuyển *„Bevor wir zurückgehen, ein Hinweis für euch.“* („Trước khi quay ngược thời gian, một lưu ý nhỏ cho các bạn.“) mượt, không gượng. Tuy nhiên ở cuối ch00 (184 chữ + pause 1s ≈ 86 giây ở 130 chữ/phút), khá sát trần 90 giây nếu giọng đọc thực tế chậm hơn một chút; câu về KI-Illustrationen có lỗi dấu phẩy. |
| **Tổng cộng** | **91/100** | **0 lỗi nặng; 13 lỗi nhẹ** |

---

## 2. Chi tiết kiểm tra lời hứa tiêu đề & độ dài
- **Câu trả lời hứa tiêu đề (Chương 1, ~8–25% thời lượng, trước mốc 75%):**
  - *„Am Ende stehen mehr als hundert ernste Mängel auf ihrer Liste. Für einen Flug im Jahr 1968 ist die Fähre nicht bereit.“* („Cuối cùng danh sách ghi hơn một trăm lỗi nghiêm trọng. Tàu đổ bộ chưa sẵn sàng để bay trong năm 1968.“)
  - *„Damit ist klar, warum kein Rettungsboot mitfliegt. Die Mondfähre ist schlicht nicht fertig. Und die NASA entscheidet, nicht darauf zu warten. Das passende Startfenster liegt im Dezember. So erreicht Apollo 8 den Mond genau an Heiligabend.“* („Vậy là rõ vì sao không có xuồng cứu sinh bay cùng. Tàu đổ bộ đơn giản là chưa xong. Và NASA quyết định không chờ. Cửa sổ phóng phù hợp rơi vào tháng 12. Nhờ vậy Apollo 8 tới Mặt Trăng đúng đêm Giáng sinh.“)
- **Lưu ý vận hành về độ dài:** `script_check.md` ước 18,4 phút lời đọc (2.223 chữ) + 7 đoạn O-Ton (~1,3 phút) + khoảng lặng ≈ **19,5–20 phút**. Thời lượng này hợp lệ theo hiến pháp (15–30 phút, không kéo dài giả tạo), nhưng ngắn hơn mục tiêu 22–26 phút (2.700 chữ) ghi trong `brief.md` và `promise.md` — báo để khâu dựng nắm trước.

---

## 3. Bảng lỗi và đề xuất sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00, câu 9–10 (`Und anders als spätere Missionen hat Apollo 8 kein Rettungsboot dabei…`) | Nhẹ | Đặt sát câu về động cơ SPS khi đốt TEI (`kein anderes Triebwerk`), hơi dễ gây hiểu nhầm nhẹ với quy ước F41 (tàu đổ bộ không thay được SPS cho TEI), dù câu sau có ghi `unterwegs`. | Tách đoạn và nối rõ hơn: `Auch für den Weg selbst fehlt eine zweite Sicherheit: Anders als spätere Missionen hat Apollo 8 kein Rettungsboot dabei.` |
| ch00, câu 12 (`An ihrer Stelle fliegt ein schwerer Testkörper aus Metall mit.`) | Nhẹ | Chi tiết `aus Metall` (bằng kim loại) đúng thực tế nhưng chưa ghi trong F10 (`facts.md`). Ngoài ra, liệt kê `Ohne Sauerstoff, ohne Batterien, ohne Antrieb` bị lặp lại cấu trúc ở ch01. | Bổ sung „bằng nhôm/kim loại“ vào F10, hoặc bỏ `aus Metall`: `An ihrer Stelle fliegt ein schwerer Testkörper mit.` (và rút gọn câu lặp ở ch01). |
| ch00, câu 18 (`Wo es keine Originalbilder gibt, zeigen wir wenige KI-Illustrationen, fotorealistische Motive sind gekennzeichnet.`) | Nhẹ | Lỗi dấu phẩy ghép 2 mệnh đề độc lập (Kommafehler); từ `wenige` đứng một mình hơi cụt. Đoạn lưu ý nằm khoảng giây 75–86, hơi sát trần 90 giây nếu đọc chậm. | `Wo es keine Originalbilder gibt, zeigen wir einzelne KI-Illustrationen. Fotorealistische Motive sind dabei gekennzeichnet.` (nên rút gọn nhẹ 5–10 chữ ở đoạn trên để luôn kết thúc trước giây 80). |
| ch01 (`In Houston leitet er jetzt das Programmbüro…`) | Nhẹ | F74 trong `facts.md` chỉ ghi „Low ở ASPO tại Houston năm 1968“, chưa ghi rõ chức danh trưởng phòng (`leitet`). | Giữ câu tiếng Đức (đúng lịch sử) và bổ sung „trưởng phòng ASPO“ vào F74 của `facts.md`. |
| ch01 (`Im September 1968 fliegt die sowjetische Sonde Sond 5 um den Mond…`) | Nhẹ | Lặp âm `Sonde Sond 5` rất vướng tai khi đọc thành tiếng. | `Im September 1968 fliegt das unbemannte sowjetische Raumschiff Sond 5 um den Mond und zurück zur Erde.` |
| ch01 (`Er hat keine Tanks für die Crew, keine Batterien, kein Triebwerk.`) | Nhẹ | Lặp lại liệt kê `Ohne Sauerstoff, ohne Batterien, ohne Antrieb` đã nói ở ch00. | `Er ist reiner Ballast, ganz ohne eigene Systeme. Er sorgt nur dafür, dass die Rakete die Last trägt, für die sie gebaut ist.` |
| ch03 (`Ein halbes Jahr später fliegt er selbst mit Apollo 11 zum Mond.`) | Nhẹ | Làm tròn thời gian hơi lỏng: từ 21/12/1968 đến 7/1969 (F58) là 7 tháng. | `Sieben Monate später fliegt er selbst mit Apollo 11 zum Mond.` |
| ch03 (`TLI steht für den Schub in Richtung Mond.`) | Nhẹ | Cách dùng `steht für` trong tiếng Đức thường dành cho từ gốc của chữ viết tắt; TLI không phải viết tắt của „Schub in Richtung Mond“. | `TLI steht für Trans-Lunar Injection – den Schub in Richtung Mond.` (hoặc `TLI nennt die NASA den Schub in Richtung Mond.`) |
| ch06 (`In der vierten Runde dreht Borman das Raumschiff.`) | Nhẹ | Chi tiết đúng lịch sử (SVS 4129 / AFJ) nhưng chưa có dòng căn cứ trong `facts.md`. | Bổ sung vào F21/F22 của `facts.md` (nguồn SVS 4129 / AFJ vòng 4), giữ nguyên câu tiếng Đức. |
| ch06 (`Anders greift zu einem Farbfilm und drückt ab.`) | Nhẹ | Hơi rút gọn so với F73 (Anders xin cuộn phim màu từ đồng đội trước khi chụp). | `Anders lässt sich einen Farbfilm reichen und drückt ab.` |
| ch06 (`In Mitteleuropa ist es da früher Abend, Heiligabend.` và `Wer das Foto gemacht hat, ist lange umstritten.`) | Nhẹ | Cụm `früher Abend, Heiligabend` hơi cộc; dùng thì hiện tại `ist lange umstritten` nghe như hiện giờ vẫn đang tranh cãi (trong khi đã rõ từ 2013). | `In Mitteleuropa ist es zu diesem Zeitpunkt früher Heiligabend.` và `Wer das Foto gemacht hat, war lange umstritten.` |
| ch06 (`Ein Bekannter der Crew fragt einen Pressesprecher um Rat, Joe Laitin.`) | Nhẹ | F62 không ghi chức danh `Pressesprecher` (phát ngôn viên) hay quan hệ `Bekannter der Crew`; vị trí tên `Joe Laitin` cuối câu hơi vấp. | Bổ sung vai trò Simon Bourgin / Joe Laitin vào F62 (theo nguồn Smithsonian đã dẫn) và viết mượt hơn: `Ein Bekannter der Crew fragt den früheren Pressesprecher Joe Laitin um Rat.` |
| ch08 (`…und tippt dafür Zahlen in die Tastatur.` + `Bedient wird der Bordcomputer über eine kleine Tastatur mit Zahlencodes.`) | Nhẹ | (1) `tippt … in die Tastatur` thiếu tiền tố `ein-` (`eintippen`); (2) Câu `Bedient wird der Bordcomputer…` sau `[O-TON o06]` vừa lặp ý vừa chen ngang làm đứt mạch giữa `Genau dieser Fehler war bekannt` và Margaret Hamilton; (3) Câu `Genau dieser Fehler war bekannt` khẳng định hơi mạnh trước khi dẫn lời kể của Hamilton (F34). | Trước O-Ton: `Er will wieder Sterne anpeilen und tippt dafür Zahlencodes in die kleine Tastatur ein.` Sau O-Ton bỏ câu thừa và dịu hóa theo F34: `Erstaunlich ist: Genau dieser Fehler war laut einer späteren Erzählung schon einmal aufgetreten. Margaret Hamilton leitet am MIT die Software für Apollo.` |
| ch08 (`Margaret Hamilton, die im September 2026 gestorben ist, hat mit ihrem Team damals einen Fehler aufgefangen, vor dem sie selbst gewarnt hatte.`) | Nhẹ | Câu dài 23 chữ (dài nhất kịch bản) lồng 2 mệnh đề quan hệ, đọc thành tiếng một hơi hơi nặng. | `Margaret Hamilton ist im September 2026 gestorben. Damals hat sie mit ihrem Team genau den Fehler aufgefangen, vor dem sie selbst gewarnt hatte.` |
| ch09 (`Im April 1970 explodiert auf Apollo 13 ein Sauerstofftank.` / `Nach der Landung bekommt Borman…` / câu áp chót `ohne Rettungsboot`) | Nhẹ | (1) F37 chưa ghi chữ `Sauerstofftank` (nên bổ sung vào F37); (2) Chuyển thì Präteritum/Perfekt → Präsens (`bekommt`, `wählt`) → Präteritum (`starb`) ở ch09 hơi giật; (3) Câu áp chót đặt `ohne Rettungsboot` sát `zündet ein einziges Triebwerk` hơi gần ranh giới F41. | Bổ sung „bình oxy“ vào F37; đổi 2 câu hồi cố sang Präteritum cho đồng nhất (`Nach der Landung erhielt Borman ein Telegramm… Das Magazin TIME wählte die drei…`); câu áp chót: `Hinter dem Mond, ohne Funk, zündet ein einziges Triebwerk – auf einer Mission ohne Rettungsboot.` |

---

## 4. Đề xuất bổ sung cho `core/lexicon.yaml` (tránh lỗi đọc TTS)

Các từ viết tắt, số La Mã và tên riêng tiếng Anh trong kịch bản có nguy cơ cao bị `eleven_multilingual_v2` (giọng Konrad) đọc sai hoặc lẫn Anh/Đức:

- **Nguy cơ rất cao (bắt buộc kiểm/thêm trước khi chạy TTS):**
  - `MIT` → đọc tách chữ tiếng Anh/Đức (tránh bị đọc thành giới từ tiếng Đức *„mit“* = „với“).
  - `Saturn V` → đọc `Saturn fünf` (tránh bị đọc thành *„Saturn Vau“*).
  - `LTA-B` → quy định đọc rõ chữ cái, tránh đọc dấu `-` thành „minus“ (`El-Te-A-Be` hoặc phiên âm thống nhất).
  - `LM-3` → đọc `El-Em drei` (tránh „minus drei“).
  - `TLI` → đọc tách chữ (`Te-El-I`), không đọc dính thành 1 âm tiết.
  - `Transearth Injection` → nên khai cách đọc rõ ranh giới `Trans-Earth` (viết liền `Transearth` dễ bị tách âm sai thành *Tran-se-arth*).
  - `KI-Illustrationen` → đọc `Ka-I-Illustrationen`, tránh đọc thành *„Ki“*.
  - `TIME` → đọc tiếng Anh `/taɪm/`, tránh đọc kiểu Đức *„Ti-me“*.
  - `Programm 01` → cố định đọc `Programm null eins` (tránh lúc đọc „eins“, lúc đọc „null eins“).
- **Tên riêng / địa danh cần khóa phát âm nhất quán:**
  - `George Low` (`Low` phát âm /loʊ/, tránh /loːf/), `Jim Lovell` (/ˈlʌvəl/), `James McDivitt`, `Deke Slayton` (`Deke` = /diːk/, tránh *„De-ke“*), `Joe Laitin` (/ˈleɪtən/), `Michael Collins`, `William Anders`, `Frank Borman`, `Margaret Hamilton`.
  - `Houston` và tính từ Đức hóa `Houstoner` (tránh bị đọc *„Hau-sto-ner“*).
  - `Cape Kennedy`, `Kennedy Space Center`, `USS Yorktown`, `Mount Marilyn`, `Earthrise`, `Gemini-Kapsel`, `Sond 5` (đảm bảo đọc /zɔnt fʏnf/), `NASA`.

KẾT LUẬN: ĐẠT; ĐIỂM: 91; LỖI NẶNG: 0
