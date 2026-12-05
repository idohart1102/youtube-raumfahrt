# Báo cáo chấm kịch bản (`qc-script`) — Tập E001 (Apollo 8)

## 1. Bảng điểm theo `docs/qc-checklist.md`

| Mục | Điểm | Nhận xét ngắn |
|---|---:|---|
| 1. Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 15 / 20 | Đại đa số ngày giờ (theo giờ Houston), con số, tên riêng và quy ước trích dẫn khớp rất chặt. Có **1 lỗi nặng** ở `ch08` làm lệch nguồn `F34` (câu chuyện P01 của Margaret Hamilton) và vài chi tiết nhỏ đúng thực tế nhưng chưa ghi trong `facts.md`. |
| 2. Lời hứa tiêu đề trả trước mốc 75%; con số tiêu đề trong 60s đầu | 15 / 15 | „1968“, „Weihnachtstag“, „Rettungsboot“ đều xuất hiện trong ~35 giây đầu; câu hỏi „Warum … zu Weihnachten?“ nằm trong 60 giây đầu. Lời hứa được trả cụ thể tại cuối `ch01` (~25%). |
| 3. Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 17 / 20 | Mở giữa cảnh tốt, đủ thang 8 bậc câu hỏi, cài–trả (động cơ SPS; Lovell ngắm sao) ăn khớp. Còn lặp chi tiết khối LTA-B (`ch00`–`ch01`), lặp câu chuyện Apollo 13 làm „Rettungsboot“ 3 lần (`ch00`, `ch02`, `ch09`), và `ch07` (đỉnh TEI) hơi ngắn (193 chữ). |
| 4. Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 / 10 | Không có băng tử nạn; nhắc việc 3 phi hành gia và Margaret Hamilton qua đời trang trọng. Không nhắc von Braun/Quốc xã. |
| 5. Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 16 / 20 | Nhịp kể gọn, đúng phong cách tài liệu DACH, nhất quán ngôi `ihr/euch` và giống danh từ. Còn 1 lỗi dấu phẩy nối câu (`Kommaspleiß`), cụm vấp miệng `Sonde Sond 5`, một số cụm dịch hơi cứng và 1 câu 24 chữ cần tách. |
| 6. Điều mới so với video tiếng Đức cùng đề | 9 / 10 | Khác biệt rõ (7 đoạn O-Ton, khối ballast LTA-B, góc DACH George Low sinh tại Viên + giờ Trung Âu, cú lật P01 và móc hiện tại 2025–2026). Bị giảm nhẹ điểm độc đáo ở `ch08` do bỏ chi tiết con gái Lauren của Hamilton. |
| 7. Câu nói rõ giọng tổng hợp và ảnh AI trong 90 giây đầu | 4 / 5 | Đặt ở khoảng giây 60–85, nối mạch tự nhiên, đủ cả giọng tổng hợp và ảnh AI. Trừ 1 điểm lỗi dấu câu và từ `wenige`. |
| **Tổng** | **86 / 100** | **Không đạt ở vòng 1 do còn 1 lỗi nặng (`ch08`, lệch `F34`).** |

---

## 2. Xác nhận trả lời hứa (`promise.md`) và độ dài

- **Tiêu đề đã chốt:** *„Apollo 8: Warum zu Weihnachten 1968 kein Rettungsboot mitflog“*
- **Con số & từ khóa tiêu đề trong 60 giây đầu:**
  - *„Erster Weihnachtstag **1968**, zehn Minuten nach Mitternacht in Houston.“* (`ch00`, câu 1, ~0–4 giây)
  - *„Und anders als spätere Missionen hat Apollo 8 **kein Rettungsboot** dabei.“* (`ch00`, câu 9, ~25–30 giây)
  - *„Warum schickt die NASA drei Menschen ausgerechnet so zum Mond? Und warum **zu Weihnachten**?“* (`ch00`, câu 16–17, ~55–60 giây)
- **Câu trả lời hứa trước mốc 75%:** Trả bằng lý do cụ thể (LM-3 có hơn 100 lỗi không kịp bay năm 1968, đề xuất ngày 9/8/1968 của George Low, sức ép Sond 5, cửa sổ phóng tháng 12) tại cuối `ch01` (~chữ 535–567 / 2.207 chữ, tức **mốc ~24–25%**):
  > *„Damit ist klar, warum kein Rettungsboot mitfliegt. Die Mondfähre ist schlicht nicht fertig. Und die NASA entscheidet, nicht darauf zu warten. Das passende Startfenster liegt im Dezember. So erreicht Apollo 8 den Mond genau an Heiligabend.“*
- **Lưu ý độ dài:** `qa/script_check.md` ước 18,3 phút lời đọc (2.207 chữ) + ~76 giây từ 7 đoạn O-Ton + khoảng nghỉ ≈ **20–21 phút**. Đạt khung hiến pháp (15–30 phút) nhưng hơi ngắn so với mục tiêu 22–26 phút (~2.700 chữ) trong `brief.md`. Khi sửa vòng 2 có thể mở rộng nhẹ `ch07` (hiện chỉ 193 chữ, hơi vội cho cao trào chính) và làm rõ câu chuyện Margaret Hamilton ở `ch08`.

---

## 3. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| `ch08`: *„Bei einem Test hat genau dieser Fehler schon einmal einen Simulator abstürzen lassen. Gegen den Fehler darf Hamilton nur einen Hinweis einbauen: Programm 01 nicht im Flug wählen.“* | **Nặng** | Lệch dữ kiện nguồn `F34`: (1) `F34` cảnh báo rõ đây là **lời kể lại của chính Margaret Hamilton, không phải biên bản NASA**, nhưng kịch bản khẳng định như sự kiện chính thức và đổi chuyện con gái bà (Lauren) nghịch bàn phím thành „Bei einem Test“ (một bài thử nghiệm); (2) động từ `einbauen` gây hiểu nhầm rằng bà được lập trình cảnh báo vào phần mềm, trong khi thực tế bà chỉ được thêm dòng ghi chú trong tài liệu hướng dẫn. | *„Wie Hamilton später erzählt, hatte ihre kleine Tochter Lauren genau diesen Fehler schon einmal ausgelöst – sie drückte im Labor auf den Simulator und brachte das Programm zum Absturz. Die Software durfte Hamilton damals nicht ändern; sie konnte nur eine Warnung in die Dokumentation aufnehmen: Programm 01 nicht im Flug wählen.“* |
| `ch00`: *„An ihrer Stelle fliegt ein schwerer Testkörper aus Metall mit.“* | Nhẹ | Thiếu căn cứ trong `facts.md`: `F10` không ghi chất liệu „aus Metall“ (đúng thực tế lịch sử nhưng chưa có trong `facts.md`). | Giữ nguyên và bổ sung chất liệu vào `F10`, hoặc sửa gọn: *„An ihrer Stelle fliegt ein schwerer Testkörper mit.“* |
| `ch00`: *„Wo es keine Originalbilder gibt, zeigen wir wenige KI-Illustrationen, fotorealistische Motive sind gekennzeichnet.“* | Nhẹ | Lỗi dấu phẩy nối hai mệnh đề độc lập (`Kommaspleiß`); `wenige` đọc hơi cứng so với `vereinzelt`. | *„Wo es keine Originalbilder gibt, zeigen wir vereinzelt KI-Illustrationen. Fotorealistische Motive sind gekennzeichnet.“* |
| `ch01`: *„Am Ende stehen mehr als hundert ernste Mängel auf ihrer Liste.“* | Nhẹ | `ernste Mängel` hơi mang màu dịch sát tiếng Anh („serious defects“), tiếng Đức kỹ thuật dùng `gravierende` hoặc `erhebliche` tự nhiên hơn. | *„Am Ende stehen mehr als hundert erhebliche Mängel auf ihrer Liste.“* |
| `ch01`: *„In Houston leitet er jetzt das Programmbüro für die Apollo-Raumschiffe.“* | Nhẹ | Thiếu căn cứ trong `facts.md`: `F74` chỉ ghi „Low ở ASPO“, chưa ghi rõ chức danh lãnh đạo (đúng sự thật; cần bổ sung vào `F74`). | Giữ nguyên câu tiếng Đức và bổ sung „trưởng phòng ASPO“ vào `F74`. |
| `ch01`: *„Im September 1968 fliegt die sowjetische Sonde Sond 5 um den Mond und zurück zur Erde.“* | Nhẹ | Lặp âm khó đọc thành tiếng (`Sonde Sond` đọc gần giống nhau, dễ vấp miệng với TTS). | *„Im September 1968 fliegt die sowjetische Raumsonde Sond 5 um den Mond und zurück zur Erde.“* |
| `ch01`: *„An ihrem Platz unter dem Raumschiff sitzt ein Testkörper mit dem Namen LTA-B. Er hat keine Tanks für die Crew, keine Batterien, kein Triebwerk.“* | Nhẹ | Lặp cấu trúc và thông tin vừa kể ở `ch00` (*„Ohne Sauerstoff, ohne Batterien, ohne Antrieb“*). | *„An ihrem Platz unter dem Raumschiff sitzt ein Testkörper mit dem Namen LTA-B – reiner Ballast, ohne jede Technik für die Crew.“* |
| `ch03`: *„Ein halbes Jahr später fliegt er selbst mit Apollo 11 zum Mond.“* | Nhẹ | Chưa sát mốc thời gian: từ 21/12/1968 đến 16/7/1969 là gần 7 tháng (`F01`, `F58`). | *„Sieben Monate später fliegt er selbst mit Apollo 11 zum Mond.“* (hoặc *„Gut ein halbes Jahr später…“*) |
| `ch04`: *„Die Crew berichtet den Ärzten über eine nicht öffentliche Verbindung.“* | Nhẹ | Cụm `nicht öffentliche Verbindung` hơi nặng tính văn bản hành chính khi đọc thành tiếng. | *„Die Crew spricht mit den Ärzten über eine private Funkverbindung.“* |
| `ch05`: *„Lovell beschreibt die Oberfläche über Funk für Houston.“* | Nhẹ | Hai cụm giới từ `über Funk für Houston` nối tiếp nhau nghe hơi cứng. | *„Lovell beschreibt Houston über Funk, was er sieht.“* |
| `ch06`: *„In der vierten Runde dreht Borman das Raumschiff.“* | Nhẹ | Thiếu căn cứ trong `facts.md`: `F21`–`F22` không ghi chi tiết Borman là người xoay tàu (đúng lịch sử; cần bổ sung vào `F21`/`F22` theo AFJ/SVS 4129). | Giữ nguyên câu tiếng Đức và bổ sung nguồn thao tác xoay tàu vào `facts.md`. |
| `ch06`: *„In Mitteleuropa ist es da früher Abend, Heiligabend.“* | Nhẹ | Cụm hậu vị `, Heiligabend` hơi đứt nhịp khi đọc thành tiếng. | *„In Mitteleuropa beginnt gerade der Heiligabend.“* (hoặc *„In Mitteleuropa ist es da der frühe Abend des Heiligabends.“*) |
| `ch06`: *„Ein Bekannter der Crew fragt einen Pressesprecher um Rat, Joe Laitin.“* | Nhẹ | (1) Đảo tên `, Joe Laitin` ra cuối câu đọc hơi gượng; (2) `F62` chưa ghi rõ chức danh „Pressesprecher“ của Laitin hay quan hệ „Bekannter der Crew“ của Simon Bourgin. | *„Ein Bekannter der Crew fragt den Pressesprecher Joe Laitin um Rat.“* (kèm bổ sung chi tiết vào `F62`). |
| `ch06`: *„Schätzungen zufolge hören und sehen Hunderte Millionen Menschen zu.“* | Nhẹ | Ghép `hören und sehen ... zu` đúng ngữ pháp nhưng đọc thành tiếng hơi cồng kềnh. | *„Schätzungen zufolge verfolgen Hunderte Millionen Menschen die Übertragung.“* |
| `ch08`: *„Truthahn mit Soße, verpackt in Folie. Dazu kleine Flaschen Brandy, eingepackt von ihrem Chef Deke Slayton.“* | Nhẹ | Chi tiết nhỏ `verpackt in Folie` và chức danh `ihrem Chef` chưa ghi trong `F63` (đúng thực tế; nên bổ sung vào `F63`). | Giữ nguyên câu tiếng Đức và bổ sung vào `F63` (hoặc lược *„verpackt in Folie“*). |
| `ch08`: *„Margaret Hamilton, die im September 2026 gestorben ist, hat mit ihrem Team damals einen Fehler aufgefangen, vor dem sie selbst gewarnt hatte.“* | Nhẹ | Câu dài 24 chữ, mệnh đề quan hệ chen giữa chủ ngữ và động từ làm nặng nhịp đọc thành tiếng. | *„Margaret Hamilton und ihr Team fangen damals einen Fehler auf, vor dem sie selbst gewarnt hatte. Hamilton starb im September 2026.“* |
| `ch09`: *„Im April 1970 explodiert auf Apollo 13 ein Sauerstofftank. Die Crew überlebt, weil sie in ihre Mondfähre umsteigen kann. Erst seitdem spricht man von der Fähre als Rettungsboot.“* | Nhẹ | (1) Lặp lại câu chuyện Apollo 13 làm „Rettungsboot“ lần thứ 3 (`ch00`, `ch02`, `ch09`), lặp cả mốc `Im April 1970` với `ch02`; (2) `F37` chỉ ghi „sau vụ nổ“, chưa ghi cụ thể „bình oxy / Sauerstofftank“. | Rút gọn theo mạch nhắc lại và bổ sung „bình oxy“ vào `F37`: *„Erst nach der Sauerstofftank-Explosion bei Apollo 13 spricht man von der Mondfähre als Rettungsboot.“* |

---

## 4. Đề xuất mục cho `core/lexicon.yaml` (TTS Konrad dễ đọc sai)

Nên kiểm tra và thêm sẵn các mục sau vào `core/lexicon.yaml` trước khi chạy bước `giong`:

| Từ / cụm trong kịch bản | Rủi ro đọc sai trên `eleven_multilingual_v2` | Gợi ý chuẩn phát âm |
|---|---|---|
| `Saturn V` | Rất dễ bị đọc thành „Saturn Fau“ thay vì số La Mã | Đọc là **Saturn fünf** |
| `Jim Lovell` | Dễ bị Đức hóa thành „Lo-well“ | Phát âm kiểu Anh `/ˈlʌvəl/` |
| `George Low` | Dễ bị đọc thành „Lof“ hoặc „Lau“ | Phát âm kiểu Anh `/loʊ/` |
| `Deke Slayton` | „Deke“ dễ thành „De-ke“, „Slayton“ thành „Schlai-ton“ | Phát âm `/diːk ˈsleɪtən/` |
| `Joe Laitin` | Dễ đọc thành „Lai-tin“ | Phát âm `/dʒoʊ ˈleɪtɪn/` |
| `Houston` / `Houstoner` | Dễ bị đọc „Hau-ston“ | Thống nhất `/ˈhjuːstən/` · `/ˈhjuːstənɐ/` |
| `Earthrise` | Rất dễ bị đọc kiểu Đức „E-art-ri-se“ | Phát âm `/ˈɜːrθraɪz/` |
| `Transearth Injection` | Cụm tiếng Anh giữa câu tiếng Đức, dễ bị méo trọng âm | Phát âm `/trænzˈɜːrθ ɪnˈdʒɛkʃən/` |
| `Mount Marilyn` | Dễ bị Đức hóa | Phát âm `/maʊnt ˈmærɪlɪn/` |
| `TIME` | Viết in hoa dễ bị TTS đánh vần „Te-I-Em-E“ | Đọc thành chữ `/taɪm/` |
| `USS Yorktown` | Dễ lẫn cách đọc chữ viết tắt và tên tàu | Chốt nhất quán `U-Es-Es Yorktown` (hoặc `/juː ɛs ɛs ˈjɔːrktaʊn/`) |
| `LM-3`, `LTA-B`, `TLI`, `MIT` | Dễ nhảy qua lại giữa đánh vần kiểu Đức và kiểu Anh | Chốt một quy ước thống nhất (ví dụ kiểu Đức: `El-Em drei`, `El-Te-A-Be`, `Te-El-I`, `Em-I-Te`) |
| `Programm 01` | Có thể bị đọc „Programm eins“ thay vì „null eins“ | Chốt đọc **Programm null eins** |
| `Cape Kennedy`, `Gemini-Kapsel`, `James McDivitt`, `Michael Collins` | Dễ bị Đức hóa nguyên âm/phụ âm | Chốt phát âm nhất quán giữa các chương |
| `7 Uhr 51`, `9 Uhr 51`, `1.400`, `384.000`, `39.000` | Lỗi vặt #11: tách số hoặc đọc dấu chấm kiểu Anh | Soi kỹ lúc `qa/voice_check.md` |

---

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 86; LỖI NẶNG: 1
