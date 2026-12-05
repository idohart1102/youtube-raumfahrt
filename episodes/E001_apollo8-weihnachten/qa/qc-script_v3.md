# Báo cáo QC kịch bản (`qc-script`) — Tập E001 (`Apollo 8`)

Báo cáo chấm bản `script.de.md` (đối chiếu với `facts.md`, `promise.md`, `brief.md`, `oton.yaml` và `qa/script_check.md`). Không có lỗi nặng về sự thật, thời đại, đạo đức hay lời hứa tiêu đề; các góp ý dưới đây đều ở mức **Nhẹ** để kịch bản chặt căn cứ hơn và đọc thành tiếng trôi chảy hơn trước khi chạy giọng Konrad.

---

## 1. Bảng lỗi và đề xuất sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00: *„Und anders als spätere Missionen hat Apollo 8 kein Rettungsboot dabei.“* | Nhẹ | Đặt sát câu động cơ TEI (*„kein anderes Triebwerk, das stark genug wäre“*) dễ làm người xem lướt tưởng tàu đổ bộ thay được SPS cho TEI (lưu ý F41). | *„Und auch für den Weg dorthin hat Apollo 8, anders als spätere Missionen, kein Rettungsboot dabei.“* *(Và cả cho chặng đường tới đó, khác với các sứ mệnh sau, Apollo 8 cũng không có xuồng cứu sinh đi cùng.)* |
| ch00: *„An ihrer Stelle fliegt ein schwerer Testkörper aus Metall mit. Rund 9 Tonnen schwer.“* | Nhẹ | Lặp từ *schwerer … schwer* ở hai câu liền nhau; chi tiết *„aus Metall“* (bằng kim loại) chưa ghi rõ trong F10 (cần bổ sung vào `facts.md`). | *„An ihrer Stelle fliegt ein metallener Testkörper mit, rund neun Tonnen schwer.“* *(Thay vào chỗ đó là một khối thử bằng kim loại, nặng khoảng chín tấn.)* |
| ch00: *„Wo es keine Originalbilder gibt, zeigen wir wenige KI-Illustrationen, fotorealistische Motive sind gekennzeichnet.“* | Nhẹ | Nối hai mệnh đề độc lập bằng dấu phẩy (cần tách câu cho nhịp thở TTS); *„wenige“* nghe hơi gượng bằng *„einzelne“* (một vài). | *„Wo es keine Originalbilder gibt, zeigen wir einzelne KI-Illustrationen. Fotorealistische Motive sind gekennzeichnet.“* *(Nơi không có hình gốc, chúng tôi dùng một vài hình minh họa AI. Những hình trông như ảnh thật đều có nhãn.)* |
| ch01: *„Am 9. August 1968 hat ein Mann in Houston eine andere Idee. Er heißt George Low. Geboren 1926 in Wien.“* | Nhẹ | Nhịp cắt câu hơi cụt kiểu điện báo; câu sau *„leitet er jetzt das Programmbüro“* (đứng đầu văn phòng chương trình) chưa ghi chữ „đứng đầu“ trong F74 (cần cập nhật F74). | *„Am 9. August 1968 hat ein Mann in Houston eine andere Idee: George Low, geboren 1926 in Wien.“* *(Ngày 9/8/1968, một người ở Houston có ý tưởng khác: George Low, sinh năm 1926 tại Viên.)* |
| ch01: *„Er wächst dort auf und wandert 1940 in die USA aus.“* | Nhẹ | Nhạy cảm ngữ cảnh DACH: một thiếu niên Viên rời Áo giai đoạn 1938–1940 nói *„wandert … aus“* (di cư) dễ bị khán giả Đức–Áo bình luận là nói giảm bối cảnh chạy nạn Quốc xã. Cần kiểm lại nguồn tiểu sử NASA/Áo trong F06 trước khi chốt chữ. | Giữ nguyên nếu F06 không mở rộng nguồn; nếu xác minh nguồn bổ sung vào F06 thì sửa thành: *„Er wächst dort auf und gelangt 1940 nach der Flucht aus Österreich in die USA.“* *(Ông lớn lên ở đó và tới Mỹ năm 1940 sau khi rời bỏ nước Áo.)* |
| ch01: *„Im September 1968 fliegt die sowjetische Sonde Sond 5 um den Mond…“* | Nhẹ | Vấp âm **„Sonde Sond“** khi đọc thành tiếng (dễ nghe như giọng TTS bị lắp). | *„Im September 1968 fliegt die sowjetische Raumkapsel Sond 5 um den Mond und zurück zur Erde.“* *(Tháng 9/1968, tàu khoang Sond 5 của Liên Xô bay vòng Mặt Trăng rồi về Trái Đất.)* |
| ch01: *„Er hat keine Tanks für die Crew, keine Batterien, kein Triebwerk.“* | Nhẹ | Lặp danh sách phủ định của ch00 (*„ohne Batterien, ohne Antrieb“*); cụm *„Tanks für die Crew“* (bình chứa cho tổ bay) tiếng Đức hơi tối nghĩa. | *„Er hat keinerlei eigene Systeme – er ist reiner Ballast.“* *(Nó không có bất kỳ hệ thống riêng nào – chỉ thuần túy là vật dằn.)* |
| ch02: *„Neben ihm sitzt Jim Lovell, Pilot der US-Marine.“* | Nhẹ | F46 chỉ ghi *„sĩ quan Hải quân“*, chưa ghi *„phi công“* (dù đúng lịch sử — bổ sung F46). | Giữ nguyên câu tiếng Đức và cập nhật F46 trong `facts.md`. |
| ch02: *„Bormans Crew rückt schon im August nach vorn.“* | Nhẹ | *„nach vorn rücken“* dễ hiểu mơ hồ về vị trí không gian thay vì đẩy lịch bay lên trước; nên nói rõ chuyển suất bay. | *„Bormans Crew übernimmt schon im August den früheren Startplatz.“* *(Tổ bay của Borman đã tiếp quản suất phóng sớm hơn ngay từ tháng 8.)* |
| ch02: *„Aus diesen Messungen weiß der Bordcomputer, wohin das Schiff zeigt.“* | Nhẹ | *„Aus … wissen“* kém tự nhiên trong tiếng Đức. | *„Anhand dieser Messungen berechnet der Bordcomputer, wohin das Schiff zeigt.“* *(Dựa vào các phép đo này, máy tính trên tàu tính ra tàu đang hướng về đâu.)* |
| ch03: *„Ein halbes Jahr später fliegt er selbst mit Apollo 11 zum Mond.“* | Nhẹ | Từ 21/12/1968 tới 16/7/1969 là gần 7 tháng; nói chính xác hơn thì chặt số liệu hơn. | *„Sieben Monate später fliegt er selbst mit Apollo 11 zum Mond.“* *(Bảy tháng sau, chính ông bay tới Mặt Trăng trên Apollo 11.)* |
| ch03: *„Die dritte Stufe zündet noch einmal, gut 5 Minuten lang.“* | Nhẹ | Trước đó kịch bản chưa nhắc tầng ba đã đốt lần đầu để vào quỹ đạo Trái Đất nên *„noch einmal“* (một lần nữa) hơi đột ngột; F13 ghi *„khoảng 5 phút“*. | *„Die dritte Stufe zündet erneut, um die Erdumlaufbahn zu verlassen – gut fünf Minuten lang.“* *(Tầng ba đánh lửa lần nữa để rời quỹ đạo Trái Đất – kéo dài hơn năm phút.)* |
| ch03: *„Zum ersten Mal verlassen Menschen die Umgebung der Erde. Durch die Fenster sehen sie, wie die Erde kleiner wird. Bald passt sie ganz in ein Fenster.“* | Nhẹ | *„Umgebung der Erde“* (vùng lân cận Trái Đất) hơi nhạt; lặp từ *Fenster … Fenster* ở hai câu liền nhau. | *„Zum ersten Mal verlassen Menschen die Erdumlaufbahn. Durch die kleinen Fenster sehen sie, wie die Erde schrumpft. Bald passt sie ganz hinein.“* *(Lần đầu tiên con người rời khỏi quỹ đạo Trái Đất. Qua các ô cửa nhỏ, họ thấy Trái Đất thu nhỏ lại. Chẳng mấy chốc nó nằm trọn bên trong.)* |
| ch03: *„…dass die Schwerkraft des Mondes das Schiff um ihn herumlenkt.“* | Nhẹ | Cụm *„um ihn herumlenkt“* hơi xoắn lưỡi khi đọc thành tiếng. | *„…dass die Schwerkraft des Mondes das Schiff hinter dem Mond herumlenkt.“* *(…rằng lực hấp dẫn của Mặt Trăng bẻ đường bay của tàu vòng qua phía sau Mặt Trăng.)* |
| ch04: *„Er hat eine Schlaftablette genommen und schläft unruhig.“* | Nhẹ | Chi tiết *„schläft unruhig“* (ngủ không yên) chưa ghi trong F49 (đúng với MR mục 8, nên ghi bổ sung F49). | Giữ nguyên câu tiếng Đức và bổ sung vào F49. |
| ch04: *„Die Crew berichtet den Ärzten über eine nicht öffentliche Verbindung.“* | Nhẹ | *„Verbindung“* đứng một mình hơi trừu tượng; ghép với *Funk-* rõ nghĩa hơn. | *„Die Crew berichtet den Ärzten über eine nicht-öffentliche Funkverbindung.“* *(Tổ bay báo với các bác sĩ qua một kênh liên lạc vô tuyến không công khai.)* |
| ch04 → ch05: cuối ch04 *„Apollo 8 verschwindet hinter dem Mond.“* → đầu ch05 *„Kurz bevor der Funkkontakt abreißt, verabschiedet sich Houston.“* | Nhẹ | Mạch thời gian bị lùi nhẹ ở mối nối chương (cuối ch04 tàu đã khuất sau Mặt Trăng rồi, đầu ch05 mới quay lại lời chào ngay trước khi mất sóng). | Cuối ch04 sửa thành: *„Am 24. Dezember, kurz vor vier Uhr morgens Houstoner Zeit, erreicht Apollo 8 den Mond.“* *(Ngày 24/12, ngay trước 4 giờ sáng giờ Houston, Apollo 8 tới Mặt Trăng.)* |
| ch06: *„In der vierten Runde dreht Borman das Raumschiff.“* | Nhẹ | Chi tiết Borman xoay tàu (đúng theo AFJ / SVS 4129) chưa có dòng tương ứng trong `facts.md` (cần bổ sung vào F21/F22). | Giữ nguyên câu tiếng Đức và cập nhật F21/F22. |
| ch06: *„Anders greift zu einem Farbfilm und drückt ab.“* | Nhẹ | Diễn đạt rút gọn hơi sai thao tác vật lý (không thể „chộp cuộn phim màu rồi bấm chụp“ ngay mà không nạp phim; F73 là Anders xin cuộn phim màu). | *„Anders lässt sich schnell einen Farbfilm reichen, lädt ihn ein und drückt ab.“* *(Anders vội nhờ đưa một cuộn phim màu, nạp vào máy rồi bấm chụp.)* |
| ch06: *„Erst eine Rekonstruktion der NASA aus Bordtonband, Fotos und Mondkarten klärt es.“* | Nhẹ | Kết câu *„klärt es“* nghe hơi cụt trong tiếng Đức. | *„Erst eine Rekonstruktion der NASA aus Bordtonband, Fotos und Mondkarten klärt die Frage.“* *(Chỉ đến khi NASA phục dựng từ băng trên tàu, ảnh và bản đồ Mặt Trăng thì câu hỏi mới ngã ngũ.)* |
| ch06: *„Ein Bekannter der Crew fragt einen Pressesprecher um Rat, Joe Laitin.“* | Nhẹ | Cách đặt đồng vị *„, Joe Laitin“* ở cuối câu hơi gượng khi đọc; F62 chưa ghi chức danh *„Pressesprecher“* (cần bổ sung vào F62). | *„Ein Bekannter der Crew fragt den früheren Pressesprecher Joe Laitin um Rat.“* *(Một người quen của tổ bay hỏi lời khuyên từ cựu phát ngôn viên Joe Laitin.)* |
| ch08: *„Truthahn mit Soße, verpackt in Folie. Dazu kleine Flaschen Brandy, eingepackt von ihrem Chef Deke Slayton.“* | Nhẹ | Lặp gốc từ *verpackt … eingepackt* ở hai câu liền nhau. | *„…verpackt in Folie. Dazu kleine Flaschen Brandy, mitgegeben von ihrem Chef Deke Slayton.“* *(…bọc trong giấy bạc. Kèm theo những chai brandy nhỏ do cấp trên của họ là Deke Slayton gửi kèm.)* |
| ch08: *„Margaret Hamilton, die im September 2026 gestorben ist, hat mit ihrem Team damals einen Fehler aufgefangen, vor dem sie selbst gewarnt hatte.“* | Nhẹ | Câu dài nhất bài (23 chữ); nhét tin bà qua đời vào mệnh đề quan hệ giữa đoạn gỡ lỗi P01 làm gãy nhịp cảm xúc. | *„Margaret Hamilton und ihr Team haben damals einen Fehler aufgefangen, vor dem sie selbst gewarnt hatte. Im September 2026 ist sie im Alter von 90 Jahren gestorben.“* *(Margaret Hamilton và đội của bà khi đó đã đỡ được một lỗi mà chính bà từng cảnh báo. Tháng 9/2026, bà qua đời ở tuổi 90.)* |
| ch09: *„Im April 1970 explodiert auf Apollo 13 ein Sauerstofftank.“* | Nhẹ | Chi tiết *„Sauerstofftank“* (bình oxy) đúng lịch sử nhưng F37 mới chỉ ghi *„sau vụ nổ“* (cần bổ sung F37). Ngoài ra, ý Apollo 13 – tàu đổ bộ làm xuồng cứu sinh xuất hiện 3 lần (ch00, ch02, ch09) hơi dày; nên rút gọn bớt 1 câu ở ch02. | Bổ sung „bình oxy“ vào F37; ở ch02 rút gọn: *„Und Jim Lovell? Im April 1970 wird er Kommandant von Apollo 13.“* *(Còn Jim Lovell? Tháng 4/1970, ông sẽ là chỉ huy của Apollo 13.)* |
| Toàn tập (độ dài) | Nhẹ | `qa/script_check.md` ước ~18,5 phút (2.228 chữ), ngắn hơn mục tiêu 22–26 phút / 2.700 chữ trong `brief.md` (riêng ch04 chỉ 124 chữ ≈ 55 giây). Hợp lệ theo Điều 7 hiến pháp (15–30 phút, không kéo dài giả), nhưng nếu muốn đạt đúng tầm 22 phút thì chỉ nên bổ sung chiều sâu dữ kiện có nguồn (ví dụ chặng bay 3 ngày hoặc bối cảnh áp lực cuộc đua Mặt Trăng), không bôi chữ. | Giữ nhịp hiện tại (~19 phút) nếu chốt theo chất liệu; hoặc mở rộng nhẹ ch04 và ch05 bằng dữ kiện có nguồn trong `MR`. |

---

## 2. Kiểm tra chi tiết 7 tiêu chí vai `qc-script`

1. **Dữ kiện (`facts.md`)**:
   - Toàn bộ con số (110 m, 1.400 km, 384.000 km, 9 tấn, 39.000 km/h, 19 giờ, >4 phút, >30 phút, 10 vòng / ~20 giờ, 3 phút 20 giây, 11 km/s, 97 tuổi), ngày giờ (nhất quán theo giờ Houston CST, tách rõ giờ địa phương Cape Kennedy 7:51 và giờ Trung Âu chiều tối 24/12), tên người và 7 đoạn tiếng gốc (`o01`–`o07` khớp AFJ) đều đúng sự thật.
   - Các chi tiết đúng lịch sử nhưng chưa có chữ tương ứng trong `facts.md` (cần bổ sung vào bảng nguồn để khép chặt truy vết): *„aus Metall“* (ch00 / F10), *„leitet“* ASPO (ch01 / F74), *„Pilot der US-Marine“* (ch02 / F46), *„schläft unruhig“* (ch04 / F49), *„dreht Borman das Raumschiff“* (ch06 / F21–22), *„Pressesprecher“* Joe Laitin (ch06 / F62), *„Sauerstofftank“* Apollo 13 (ch09 / F37).

2. **Lời hứa tiêu đề (`promise.md`)**:
   - Tiêu đề Sếp chốt: *„Apollo 8: Warum zu Weihnachten 1968 kein Rettungsboot mitflog“* (Vì sao Giáng sinh 1968 không có xuồng cứu sinh bay cùng).
   - Con số và từ khóa tiêu đề trong 60 giây đầu: **1968** và **Erster Weihnachtstag** xuất hiện ngay câu 1 (~1–2 giây), **Apollo 8** và **kein Rettungsboot** ở ~30–35 giây, câu hỏi **„Und warum zu Weihnachten?“** ở ~60 giây.
   - Câu trả lời cụ thể trước mốc 75% (trả ngay tại **chương 1, mốc ~8%–25%**):
     - *„Im Kennedy Space Center steht die erste Mondfähre, die Menschen tragen soll. Ihr Name ist LM-3. […] Am Ende stehen mehr als hundert ernste Mängel auf ihrer Liste. Für einen Flug im Jahr 1968 ist die Fähre nicht bereit.“*
     - *„Am 9. August 1968 hat ein Mann in Houston eine andere Idee. […] Wenn die Fähre nicht fertig ist, warum fliegt das Mutterschiff nicht allein?“*
     - *„Damit ist klar, warum kein Rettungsboot mitfliegt. Die Mondfähre ist schlicht nicht fertig. Und die NASA entscheidet, nicht darauf zu warten. Das passende Startfenster liegt im Dezember. So erreicht Apollo 8 den Mond genau an Heiligabend.“*
   - *Ghi chú phòng xa*: nếu sau 48 giờ đăng phải đổi sang tiêu đề dự phòng *„Apollo 8: 20 Stunden zu Weihnachten – drei Leben, ein Triebwerk“*, hiện cụm *„20 Stunden“* chưa nằm trong 60 giây đầu (chỉ xuất hiện ở ch05); với tiêu đề chính đã chốt thì đạt trọn vẹn.

3. **Cấu trúc**:
   - Mở giữa cảnh (*in medias res*) rất gọn và có không khí (0:10 sáng 25/12, phòng điều khiển Houston im phăng phắc, không tín hiệu).
   - Thang câu hỏi 8 bậc theo đúng `brief.md`, chuyển mạch rõ giữa các chương; hai cặp cài trước – trả sau (một động cơ đơn → TEI ở ch07; Lovell ngắm sao ở ch02 → tự căn lại định hướng sau sự cố P01 ở ch08) khớp đẹp.
   - Không lặp chương, không kể một chuyện hai lần (chỉ có 3 điểm lặp ý nhỏ ở LTA-B, Apollo 13 và mối nối ch04→ch05 như bảng trên).

4. **Đạo đức**:
   - Tôn trọng hoàn toàn người đã khuất (Borman 2023, Anders 2024, Lovell 2025, Hamilton 2026; các sự kiện 1968), không có băng tử nạn (`death_audio false`).
   - Không nhắc von Braun / V2 / Peenemünde. Chỉ cần rà kỹ cách viết câu George Low rời Viên năm 1940 cho khán giả DACH.

5. **Tiếng Đức & đề xuất mục cho `core/lexicon.yaml`**:
   - Tiếng Đức tự nhiên, văn phong phim tài liệu chừng mực, đúng giống danh từ (*keins* khớp *Rettungsboot*), Konjunktiv I chuẩn (*stehe*, *seien … gewesen*), thuật ngữ chính xác (*wassert*, *freie Rückkehrbahn*).
   - **Đề xuất thêm/kiểm tra trong `core/lexicon.yaml`** (các từ dễ bị giọng Konrad `eleven_multilingual_v2` đọc sai hoặc lệch giọng):
     - **Nguy cơ cao nhất (bắt buộc khai)**:
       - `Saturn V` → đọc là `Saturn fünf` (TTS rất hay đọc chữ cái `Fau`!)
       - `MIT` → đọc là `Em-I-Te` hoặc `Em-Ei-Ti` (đứng sau `am MIT`, TTS Đức cực hay đọc nhầm thành giới từ `mit`!)
       - `Programm 01` → đọc là `Programm null eins` (tránh đọc `eins` hoặc `null-eins` lúc có lúc không)
       - `LM-3` → đọc là `El-Em drei` (tránh đọc dấu gạch ngang thành `minus`)
       - `LTA-B` → đọc là `El-Te-A-Be`
       - `TLI` → đọc là `Te-El-I`
       - `KI-Illustrationen` → kiểm tra đọc `Ka-I-Illustrationen` (tránh đọc `Ki`)
       - `TIME` → đọc là `Taim` (chữ in hoa dễ bị đánh vần `T-I-M-E`)
       - `Transearth Injection` → đọc theo phiên âm tiếng Anh mượt (hoặc `Träns-örth In-dschek-schen`)
       - `USS Yorktown` → đọc là `U-Es-Es Jorktaun` (tránh đọc `Uss`)
     - **Tên riêng / địa danh tiếng Anh cần khóa nhất quán**:
       - `George Low` (`Dschordsch Lou`, tránh `Ge-org Lof`)
       - `Houston` / `Houstoner` (đặc biệt `Houstoner`, tránh `Hau-stoner`)
       - `Jim Lovell` (`Lawwel`, tránh `Lofell`)
       - `James McDivitt` (`Dscheims Mäk-Diwitt`)
       - `Michael Collins` (`Maikel Kollins`, tránh đọc `Mi-cha-el` kiểu Đức)
       - `Joe Laitin` (`Dscho Leitin`)
       - `Deke Slayton` (`Diek Sleiten`)
       - `Lauren` (`Loren`, tránh `Lau-ren`)
       - `Cape Kennedy` (`Keip Kennedi`)
       - `Mount Marilyn` (`Maunt Merrilin`)
       - `Earthrise` (`Örth-rais`)
     - **Số & giờ cần soát lúc kiểm giọng**: `1.400`, `384.000`, `39.000`, `7 Uhr 51`, `9 Uhr 51`, `Sond 5`.

6. **Điều mới so với video tiếng Đức cùng đề**:
   - Đủ cả 4 trụ cột mới trong `brief.md` (khác Quarks, Stellara, Ingenieurswerk): 7 đoạn băng không–đất & băng trên tàu làm nhân chứng, khối dằn LTA-B 9 tấn, sự cố P01 gắn chuyện máy mô phỏng của Margaret Hamilton (kèm móc thời sự 9/2026 & 8/2025), góc DACH George Low (Viên) và giờ Trung Âu của Earthrise.

7. **Câu nói rõ giọng tổng hợp và ảnh AI (90 giây đầu)**:
   - Kết thúc ở ~85–86 giây (trong giới hạn 90 giây), nối tự nhiên từ câu hỏi mở sang hồi tưởng (*„Bevor wir zurückgehen, ein Hinweis für euch.“*), đủ cả giọng tổng hợp, ảnh AI có nhãn và nguồn lưu trữ; chỉ cần tách dấu phẩy ở câu ảnh AI như bảng mục 1.

---

## 3. Bảng điểm (`docs/qc-checklist.md` — mục Kịch bản)

| Mục | Điểm đạt | Tối đa | Ghi chú ngắn |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 18 | 20 | Không sai sự thật; trừ 2 điểm cho vài chi tiết đúng lịch sử chưa ghi đủ vào `facts.md` và cách diễn đạt nạp phim màu của Anders |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 15 | `1968`/`Weihnachten` ngay câu 1; trả lời hứa cụ thể ở ch01 (~8%–25%) |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 17 | 20 | Cấu trúc chặt, cài–trả đẹp; trừ 3 điểm cho lặp nhẹ LTA-B/Apollo 13 và lùi nhịp ch04→ch05 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Tôn trọng, không băng tử nạn, không nhắc von Braun |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 17 | 20 | Tự nhiên, đúng ngữ pháp; trừ 3 điểm cho *„Sonde Sond“*, phẩy nối câu, vài cụm lặp/cứng và câu 23 chữ ở ch08 |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Đủ 7 băng gốc, LTA-B, P01 + Hamilton (2026), góc DACH George Low & CET |
| Câu nói rõ giọng tổng hợp và ảnh AI tự nhiên | 5 | 5 | Trong 90 giây đầu, chuyển cảnh tự nhiên, rõ ràng |
| **Tổng** | **92** | **100** | **0 lỗi nặng** |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0
