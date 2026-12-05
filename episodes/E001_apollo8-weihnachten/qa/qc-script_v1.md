# Báo cáo QC kịch bản (`qc-script`) — Tập E001 (Apollo 8)

## 1. Đánh giá tổng quan theo 7 tiêu chí

1. **Dữ kiện khớp `facts.md` (11/20):** Phần khung sự kiện chính bám khá sát `facts.md`, nhưng còn **4 lỗi nặng** về dữ kiện/mốc thời gian (vi phạm trực tiếp F41 ở ch07, đặt nhầm bữa tối Giáng sinh F63 sang ngày 4 trước TEI ở ch06, đếm sai „ein drittes Mal“ — *lần thứ ba* — ở ch07, và lệch mốc tháng 11/1968 với „vier Monate“ — *bốn tháng* — ở ch01–ch02). Ngoài ra có một số chi tiết lịch sử đúng nhưng chưa có dòng căn cứ trong `facts.md` (liệt kê ở bảng lỗi và mục 2).
2. **Lời hứa tiêu đề & 60 giây đầu (14/15):**
   - Tiêu đề chốt: *„Apollo 8: Warum zu Weihnachten 1968 kein Rettungsboot mitflog“* (*Apollo 8: Vì sao Giáng sinh 1968 không có xuồng cứu sinh đi cùng*).
   - Các mốc/số trong tiêu đề (`1968`, `Erster Weihnachtstag` — *ngày Giáng sinh thứ nhất*, `Apollo 8`, `Weihnachten` — *Giáng sinh*) xuất hiện gọn trong ~50 giây đầu.
   - Lời hứa chính được trả cụ thể ở **chương 1 (`Ein Plan im August`, khoảng mốc 8–24% kịch bản, sớm hơn nhiều mốc 75%)** qua các câu:
     - *„Am Ende stehen mehr als hundert ernste Mängel auf ihrer Liste. Für einen Flug im Jahr 1968 ist die Fähre nicht bereit.“* (*Cuối cùng có hơn trăm lỗi nghiêm trọng trong danh sách. Cho chuyến bay năm 1968, tàu đổ bộ chưa sẵn sàng.*)
     - *„Damit ist die Frage beantwortet, warum kein Rettungsboot mitfliegt. Es ist schlicht nicht fertig. Und die NASA entscheidet, nicht darauf zu warten.“* (*Như vậy câu hỏi vì sao không có xuồng cứu sinh đi cùng đã có lời đáp. Nó đơn giản là chưa xong. Và NASA quyết định không chờ.*)
3. **Cấu trúc (17/20):** Mở giữa cảnh căng thẳng (đêm TEI sau lưng Mặt Trăng) và khép vòng đẹp ở ch09. Thang 8 câu hỏi bám đúng `brief.md`, không lặp chương; 2 nút cài-trả (một động cơ → TEI; Lovell ngắm sao → sửa P01) ăn khớp. Tuy nhiên đoạn bữa tối gà tây & brandy đặt nhầm ở cuối ch06 làm tụt căng thẳng ngay trước đỉnh ch07; cụm *„anderthalb Jahre später“* (*một năm rưỡi sau*) về Apollo 13 lặp nguyên xi giữa ch00 và ch02. Lưu ý phụ: `script_check.md` ước tính 18,3 phút lời đọc + ~1,3 phút O-Ton + nghỉ ≈ 20 phút (vẫn trong khung 15–30 phút của hiến pháp, ngắn hơn mục tiêu 22–26 phút trong `brief.md` khoảng 2–3 phút).
4. **Đạo đức (10/10):** Tôn trọng các phi hành gia đã khuất (Borman, Anders, Lovell) và Margaret Hamilton; không có băng tử nạn; không nhắc von Braun/Quốc xã. (Lưu ý nhỏ: câu George Low *„muss er Österreich verlassen“* — *phải rời Áo* — ở ch01 gợi tới việc chạy trốn Quốc xã năm 1938 nhưng bỏ lửng và chưa có trong F06).
5. **Tiếng Đức & nhịp đọc thành tiếng (16/20):** Nhịp câu ngắn, đều, ngữ pháp và giống danh từ vững, không có câu quá dài. Tuy vậy còn một số cụm diễn đạt chưa thật tự nhiên với tai người Đức (chi tiết ở bảng lỗi) và cần bổ sung danh sách tên/viết tắt vào [core/lexicon.yaml](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/core/lexicon.yaml).
6. **Điều mới (10/10):** Rõ nét so với các video tiếng Đức cùng đề theo `brief.md`: 7 đoạn O-Ton làm nhân chứng, khối dằn LTA-B 9 tấn, góc DACH George Low sinh ở Viên và giờ Trung Âu lúc Earthrise, cú lật cuối P01 kèm câu chuyện Margaret Hamilton (mốc thời sự mất tháng 9/2026).
7. **Câu nói rõ giọng tổng hợp & ảnh AI (4/5):** Nằm ở cuối ch00 (~giây 55–80, trong 90 giây đầu), tự nhiên, minh bạch, không gượng. Trừ nhẹ vì câu *„Alles andere kommt aus den Archiven der NASA und des US-Nationalarchivs“* (*Mọi thứ còn lại đến từ kho lưu trữ NASA và Cục Lưu trữ Mỹ*) hơi tuyệt đối nếu video có dùng tư liệu MIT, Zond 5 hay TIME.

---

## 2. Bảng lỗi chi tiết và cách sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| **ch07**, đoạn 2: *„Was, wenn es nicht zündet? … Eine Mondfähre mit eigenem Antrieb und eigenem Sauerstoff gibt es nicht.“* (*Chuyện gì nếu nó không nổ? … Không có tàu đổ bộ có động cơ riêng và oxy riêng.*) | **Nặng** | **Vi phạm trực tiếp F41 (`facts.md`):** đặt câu „tàu đổ bộ có động cơ riêng“ ngay sau câu hỏi „nếu SPS không nổ lúc TEI thì sao“ trực tiếp ngụ ý tàu đổ bộ có thể thay SPS cho lần đốt TEI. | Xóa câu nhắc tàu đổ bộ ở đây, sửa thành: *„Was, wenn es nicht zündet? Dann gibt es an Bord nichts, was es ersetzen kann. Die kleinen Steuerdüsen sind viel zu schwach. Ohne neuen Schub bliebe das Schiff in der Mondumlaufbahn gefangen. Alles hängt an diesem einen Triebwerk.“* (*Không có lực đẩy mới, tàu sẽ mắc kẹt trên quỹ đạo Mặt Trăng.*) |
| **ch06**, đoạn cuối: *„Die zehnte Runde beginnt. Es ist die letzte. Vorher wartet noch eine Überraschung. In einem Vorratsbeutel finden die drei ein Weihnachtsessen… Dazu kleine Flaschen Brandy…“* (*Vòng 10 bắt đầu… Trước đó có bất ngờ: bữa tối Giáng sinh… chai brandy…*) | **Nặng** | **Sai mốc lịch sử (trái F63 `[AFJ] ngày 5`) & hỏng nhịp cao trào:** bữa tối gà tây và brandy diễn ra vào ngày 25/12 (ngày 5), **sau TEI** trên đường về Trái Đất, không phải đêm 24/12 trước vòng 10. Chèn vào cuối ch06 cũng làm xẹp căng thẳng trước ch07. | Xóa đoạn này khỏi ch06; dời sang **đầu ch08** (sau TEI, ngày 25/12): *„Am ersten Weihnachtstag finden die drei in einem Vorratsbeutel eine Überraschung: Truthahn mit Soße in Folie und kleine Flaschen Brandy, eingepackt von ihrem Chef Deke Slayton. Die Flaschen bleiben zu – niemand will bei der Rückkehr etwas riskieren. Doch am Nachmittag passiert es trotzdem.“* (*Ngày Giáng sinh đầu tiên, cả ba thấy bất ngờ… Nhưng buổi chiều chuyện vẫn xảy ra.*) |
| **ch07**, đoạn 1: *„Jetzt muss das Triebwerk ein drittes Mal zünden, diesmal für den Heimweg.“* (*Giờ động cơ phải nổ lần thứ ba, lần này cho đường về.*) | **Nặng** | **Sai số lần nổ & mâu thuẫn nội tại:** kịch bản và `facts.md` mới chỉ kể 1 lần đốt SPS ở ch05 (LOI-1) và ch05 nói *„muss in rund 20 Stunden noch einmal zünden“* (*phải nổ thêm một lần nữa*). Chưa từng nhắc LOI-2; nếu tính nhầm TLI ở ch03 thì sai kỹ thuật (TLI là tầng 3 S-IVB, không phải SPS). | *„Jetzt muss das Haupttriebwerk noch einmal zünden, diesmal für den Heimweg.“* (*Giờ động cơ chính phải nổ một lần nữa, lần này cho đường về.*) |
| **ch01** (cuối) → **ch02** (đoạn 2): *„Am 12. November macht die NASA es offiziell… Für diese Reise braucht sie jetzt eine Crew, die in wenigen Monaten bereit ist.“* → *„Bormans Crew rückt nach vorn. Der Crew bleiben ungefähr vier Monate…“* (*12/11 NASA công bố… giờ cần tổ bay sẵn sàng trong vài tháng… Tổ Borman lên thay, còn khoảng bốn tháng…*) | **Nặng** | **Mâu thuẫn mốc thời gian (trái F09):** từ 12/11 đến 21/12 chỉ còn hơn 5 tuần, không thể „jetzt“ (*lúc này*) còn „vier Monate“ (*4 tháng*). Thực tế việc đổi tổ bay diễn ra từ **tháng 8/1968** (F09). | Cuối ch01: *„Für diese Reise hat die NASA schon im August eine Crew ausgewählt, die in wenigen Monaten bereit sein muss.“* Đầu ch02: *„Bormans Crew rückt schon im August nach vorn. Ihnen bleiben ungefähr vier Monate, um sich auf den Mond vorzubereiten.“* (*Tổ Borman đã lên thay ngay từ tháng 8. Họ còn khoảng bốn tháng…*) |
| **ch00**, đoạn 2: *„Zündet es nicht, gibt es keinen zweiten Weg nach Hause… Und es gibt kein Rettungsboot. Keine Mondfähre…“* (*Không nổ thì không có đường về thứ hai… Và không có xuồng cứu sinh. Không tàu đổ bộ…*) | Nhẹ | Đặt „không tàu đổ bộ“ nối thẳng sau „nếu SPS không nổ“ hơi dễ gây hiểu nhầm gần với lỗi F41. | Tách ý nhẹ để rõ tàu đổ bộ là dự phòng sinh tồn chứ không thay SPS: *„Und anders als spätere Missionen hat Apollo 8 kein Rettungsboot dabei – keine Mondfähre, in die die Crew bei einem Notfall unterwegs umsteigen könnte.“* (*Khác các chuyến sau, Apollo 8 không có xuồng cứu sinh – không tàu đổ bộ để chuyển sang khi gặp sự cố dọc đường.*) |
| **ch00**, đoạn 3: *„An ihrer Stelle fliegt ein Block aus Metall mit.“* (*Thay chỗ nó là một khối kim loại.*) | Nhẹ | LTA-B (F10) là khung vỏ thử nghiệm có dằn ballast, không phải khối kim loại đặc; gọi `Block` lệch nhẹ với `Testkörper` ở ch01. | *„An ihrer Stelle fliegt ein schwerer Testkörper aus Metall mit.“* (*Một khối thử nghiệm nặng bằng kim loại.*) |
| **ch00**, đoạn 4: *„Alles andere kommt aus den Archiven der NASA und des US-Nationalarchivs.“* (*Mọi thứ khác đến từ NASA và Cục Lưu trữ Mỹ.*) | Nhẹ | Nói quá tuyệt đối nếu tập có tư liệu ngoài NASA/NARA (ảnh MIT, Zond 5, bìa TIME). | *„Alles andere stammt aus historischen Archiven, vor allem von der NASA und dem US-Nationalarchiv.“* (*Mọi thứ khác từ kho lưu trữ lịch sử, chủ yếu là NASA và Cục Lưu trữ Mỹ.*) |
| **ch01**, đoạn 3: *„Als Jugendlicher muss er Österreich verlassen, 1940 kommt er in die USA. Jetzt leitet er das Programmbüro für die Apollo-Raumschiffe.“* (*Thời niên thiếu ông phải rời Áo… Nay ông đứng đầu văn phòng chương trình tàu Apollo.*) | Nhẹ | Hai chi tiết „phải rời Áo“ và chức vụ chưa có trong `facts.md` (F05–F06); ngoài ra „muss verlassen“ bỏ lửng lý do rời Áo năm 1938. | Bổ sung nguồn vào `facts.md` (F06: chạy trốn chế độ Quốc xã năm 1938, chức danh Manager ASPO) hoặc rút gọn theo F06: *„Er wächst dort auf und wandert 1940 in die USA aus. In Houston leitet er das Programmbüro für die Apollo-Raumschiffe.“* |
| **ch01**, đoạn 4: *„Sie heißt Zond 5.“* (*Nó tên là Zond 5.*) | Nhẹ | Chuyển tự tiếng Đức chuẩn là *Sond 5* (lexicon đã chuyển `Zond: Sond` cho giọng đọc, nhưng chữ viết trên kịch bản/thẻ nên theo chuẩn Đức nếu đồng bộ). | *„Sie heißt Sond 5.“* (hoặc giữ `Zond 5` nếu thống nhất với tên tiếng Anh của NASA, nhưng cần nhất quán với thẻ hình). |
| **ch01**, đoạn cuối: *„Damit ist die Frage beantwortet, warum kein Rettungsboot mitfliegt.“* (*Như vậy câu hỏi đã được trả lời…*) | Nhẹ | Giọng văn hơi khô, lộ công thức trả lời tiêu đề. | *„Damit ist klar, warum kein Rettungsboot mitfliegt.“* (*Như vậy đã rõ vì sao không có xuồng cứu sinh đi cùng.*) |
| **ch02**, đoạn 1: *„Oberst der Luftwaffe… Pilot der Marine.“* (*Đại tá Không quân… Phi công Hải quân.*) | Nhẹ | Với người Đức, *Luftwaffe/Marine* không kèm *US-* dễ hiểu nhầm thành quân đội Đức; thêm cụm *anderthalb Jahre später* lặp nguyên ch00. | *„Oberst der US-Luftwaffe… Pilot der US-Marine.“* Và đổi câu Lovell: *„Im April 1970 wird er Kommandant von Apollo 13…“* |
| **ch02**, đoạn 2: *„Bormans Crew rückt nach vorn. Der Crew bleiben…“* (*Tổ Borman tiến lên. Tổ bay còn…*) | Nhẹ | Lặp từ *Crew* ở hai câu liền kề. | *„Ihnen bleiben ungefähr vier Monate…“* (*Họ còn khoảng bốn tháng…*) |
| **ch03**, đoạn 3: *„Go for TLI.“* | Nhẹ | Lẫn tiếng Anh ngay sau `[O-TON o01]` (đã có phụ đề tiếng Đức); giọng Konrad dễ đọc lơ lớ. | *„Freigabe für TLI.“* (*Cho phép đốt TLI.*) hoặc thêm `Go for` vào `lexicon.yaml`. |
| **ch03**, đoạn 3: *„Bald passt sie ganz in eine Scheibe.“* (*Chẳng mấy chốc nó nằm gọn trong một tấm kính/đĩa.*) | Nhẹ | *Scheibe* (kính cửa sổ / cái đĩa) đứng sát *ganze Kugel* (*cả quả cầu*) dễ gây liên tưởng buồn cười „Trái Đất phẳng“. | *„Bald passt sie ganz in ein Fenster.“* (*Chẳng mấy chốc nó nằm gọn trong một khung cửa sổ.*) |
| **ch03**, đoạn 4: *„dass der Mond das Schiff um sich herumschwingt.“* (*rằng Mặt Trăng vung con tàu vòng quanh mình.*) | Nhẹ | *herumschwingen* dùng dạng ngoại động từ không tự nhiên trong tiếng Đức. | *„dass die Schwerkraft des Mondes das Schiff um ihn herumlenkt.“* (*rằng trọng lực Mặt Trăng bẻ con tàu vòng quanh nó.*) |
| **ch04**, đoạn 3: *„Drei Tage lang fallen sie dem Mond entgegen.“* (*Suốt ba ngày họ rơi về phía Mặt Trăng.*) | Nhẹ | Không chuẩn vật lý (phần lớn 3 ngày tàu đang leo ngược lực hút Trái Đất, chỉ ~14 giờ cuối mới rơi về phía Mặt Trăng). | *„Drei Tage lang fliegen sie dem Mond entgegen.“* (*Suốt ba ngày họ bay về phía Mặt Trăng.*) |
| **ch05**, đoạn 3: *„Lovell beschreibt die Oberfläche nach unten.“* (*Lovell mô tả bề mặt xuống dưới.*) | Nhẹ | *nach unten beschreiben* không tự nhiên (dịch sát từ tiếng Anh). | *„Lovell beschreibt die Oberfläche über Funk für Houston.“* (*Lovell mô tả bề mặt qua sóng vô tuyến cho Houston.*) |
| **ch06**, đoạn 1: *„Lovell gibt einem kleinen Berg am Rand eines Kraters einen Namen.“* (*Lovell đặt tên cho một ngọn núi nhỏ ở rìa miệng hố.*) | Nhẹ | F60 không ghi „rìa miệng hố“ (thực tế Mount Marilyn là đỉnh núi ven Biển Tĩnh Lặng / dãy Secchi, không phải rìa miệng hố cụ thể). | *„Lovell gibt einem markanten Berg auf dem Mond einen Namen.“* (*Một ngọn núi nổi bật trên Mặt Trăng.*) |
| **ch08**, đoạn 4: *„Um 9 Uhr 51 Houstoner Zeit landet die Kapsel im Pazifik.“* (*Khoang tàu đáp xuống Thái Bình Dương.*) | Nhẹ | Đáp xuống biển trong tiếng Đức chuẩn dùng *wassern* (*hạ thủy/đáp mặt nước*) thay vì *landen* (*hạ cánh mặt đất*). | *„Um 9 Uhr 51 Houstoner Zeit wassert die Kapsel im Pazifik.“* |
| **ch09**, đoạn 4: *„Frank Borman ist 2023 gestorben, Bill Anders 2024. Jim Lovell starb im August 2025…“* (*Borman đã mất năm 2023… Lovell mất tháng 8/2025…*) | Nhẹ | Đổi thì đột ngột từ Perfekt (*ist gestorben*) sang Präteritum (*starb*) với cùng một động từ ở hai câu liền nhau. | *„Frank Borman starb 2023, Bill Anders 2024. Jim Lovell starb im August 2025, mit 97 Jahren.“* |

### Các chi tiết lịch sử đúng nhưng chưa có dòng căn cứ trong `facts.md` (cần bổ sung nguồn vào `facts.md` hoặc lược bớt)
- **ch01:** LM-3 là *„erste Mondfähre, die Menschen tragen soll“* (*tàu đổ bộ đầu tiên chở người*, F04 chưa ghi); rùa trên Zond 5 *„überleben die Reise“* (*sống sót*) và nỗi lo Mỹ sợ Liên Xô phóng phi hành gia (F07 chưa ghi); *„rund 1.400 Kilometer“* (F44 là 1.370 km → nên đổi thành *„knapp 1.400 Kilometer“* — *gần 1.400 km* cho chính xác hướng làm tròn).
- **ch02:** Anders phụ trách *„die Systeme und um die Kameras“* (*hệ thống và máy ảnh*, F02 chưa ghi); *„durch einen Sextanten“* (*qua kính lục phân*, F33 chỉ ghi ngắm sao).
- **ch03:** Saturn V đã bay *„zweimal … ohne Besatzung“* (*hai lần không người*, F03/F42/F48 chưa ghi số lần); *„Nach zwei Runden um die Erde“* (*sau hai vòng quanh Trái Đất*) và *„Die dritte Stufe“* (*tầng ba*, F12–F13 chưa ghi).
- **ch04:** *„Ein Grippevirus? Oder nur die Anpassung an die Schwerelosigkeit?“* (*Virus cúm hay thích nghi không trọng lực*, F15 chưa ghi).
- **ch05:** *„Über eine halbe Stunde lang wartet der Kontrollraum“* (*hơn nửa giờ mất liên lạc*, F16 mới ghi mốc mất tín hiệu 068:58, chưa ghi mốc nối lại 069:33).
- **ch06:** *„greift zu einem Farbfilm“* (*lấy phim màu*, F21/F23 chưa ghi); *„Laitin sucht nächtelang nach Worten“* (*tìm chữ suốt nhiều đêm*, F62 chưa ghi — nên đổi thành *„sucht lange nach den richtigen Worten“*).

---

## 3. Đề xuất bổ sung cho `core/lexicon.yaml`

Đối chiếu với [core/lexicon.yaml](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/core/lexicon.yaml) (đã có `TLI`, `LM-3`, `LTA-B`, `MIT`, `TIME`, `Borman`, `Anders`, `Laitin`, `Slayton`, `Yorktown`, `Mount Marilyn`, `Earthrise`, `Transearth Injection`, `Zond`, `Saturn V`), cần bổ sung các mục dễ bị giọng Konrad Đức hóa hoặc đọc sai:

```yaml
  # Đề xuất bổ sung cho E001 (chưa thử)
  KI-Illustrationen: Ka-I-Illustrationen
  George Low: Dschordsch Loh
  James McDivitt: Dscheims Mäk-Diwitt
  Kennedy Space Center: Kennedi Speis Senter
  Cape Kennedy: Keip Kennedi
  Michael Collins: Maikel Kollins
  Deke: Diek
  Lauren: Loren
  Margaret Hamilton: Margret Hämilton
  USS: U-S-S
  Programm 01: Programm Null Eins
  Houstoner: Hjustoner
  # Nếu vẫn giữ câu "Go for TLI." trong ch03:
  Go for: Goh fohr
```

---

## 4. Bảng chấm điểm (`docs/qc-checklist.md` — mục Kịch bản)

| Mục | Điểm đạt | Tối đa |
|---|---:|---:|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 11 | 20 |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 14 | 15 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 17 | 20 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 16 | 20 |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 |
| Câu nói rõ giọng tổng hợp và ảnh AI tự nhiên | 4 | 5 |
| **Tổng** | **82** | **100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 82; LỖI NẶNG: 4
