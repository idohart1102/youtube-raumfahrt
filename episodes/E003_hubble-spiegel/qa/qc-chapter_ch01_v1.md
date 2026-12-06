### Đánh giá chương `ch01` (*Erstes Licht*) – Tập `E003`

Đã xem trực tiếp toàn bộ `video.mp4` (1280×720, 30 fps, 151,1 giây) và nghe toàn bộ `audio.mp3` (151,1 giây).

#### Bảng lỗi theo mốc thời gian

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:06–00:07 | nhẹ | Thiếu hoàn toàn logo R ở góc phải trên trong cảnh đánh lửa động cơ tàu con thoi (không phải do tương phản thấp; cảnh 00:34 nền trắng tinh logo vẫn hiện rất rõ, đến 00:08 logo mới hiện lại). | Render lại cảnh 00:06–00:07 có bật lớp `LogoBug` (đậm 80%). |
| 00:43–00:45 | nhẹ | Hình lệch lời và lệch thời điểm: lời vẫn đang kết đoạn thập niên 1960 về Nancy Grace Roman (*„Ihren Namen sollte man sich merken.“*), nhưng hình đã cắt sang cảnh đen trắng phía sau phi hành gia trong khoang tàu con thoi (1990). | Kéo dài ảnh Nancy Grace Roman thêm ~2,5 giây cho hết câu *„Ihren Namen sollte man sich merken.“*, bỏ đoạn khoang tàu ở 00:43–00:45. |
| 00:46–00:51 | nhẹ | Cảnh quá tối, khó nhận ra chủ thể (chỉ thấy lờ mờ một thanh kim loại trong bóng tối) kéo dài ~6 giây, đồng thời không khớp lời đang nói việc NASA và ESA cùng chế tạo Hubble. | Đổi sang tư liệu lắp ráp/kiểm tra Hubble trong phòng sạch (hoặc cảnh NASA/ESA chế tạo kính) rõ chủ thể. |
| 01:27–01:30 | nhẹ | Hình không khớp hành động lời đang kể: lời nói *„Der Arm lässt los. Hubble fliegt allein.“* (cánh tay thả ra, Hubble bay một mình), nhưng hình lại cắt về phòng điều khiển Mission Control (bàn CAPCOM). | Dời cảnh phòng điều khiển lên câu *„Dann schaltet die Bodenkontrolle eine Überwachungssoftware ab“* (01:22–01:25), còn mốc 01:27–01:30 thay bằng cảnh cánh tay rô-bốt thả Hubble (đang bị đặt trễ ở 02:21–02:30 hoặc một góc thả kính khác). |
| 01:40–01:51 | nhẹ | Nhịp hình chùng và đơn điệu: cắt qua lại đúng 2 góc cận mặt người phát biểu họp báo trên phông xanh suốt 26 giây liền (01:31–01:56) trước khi vào O-Ton cũng là đúng góc quay đó (tổng ~35 giây); đoạn 01:40–01:51 lời đang tả ảnh sao mờ có quầng (*„Um jeden Stern liegt ein matter Schleier.“*) nhưng không có hình ảnh minh chứng. | Chèn 1–2 cảnh tư liệu ảnh sao chụp mờ đầu tiên của Hubble năm 1990 (hoặc ảnh bảng so sánh ảnh mờ tại họp báo) vào đoạn 01:40–01:51 để giữ nhịp và khớp lời. |
| 02:05 | nhẹ | Tiếng gốc `o01` (Douglas Broome) bị cắt cụt đột ngột giữa từ cuối *„optics“* (nghe thành *„…optical telescope system op-“*). | Kéo dài `dur` của `o01` trong `oton.yaml` thêm ~0,4–0,5 giây để trọn chữ *„optics“*, hoặc cắt gọn sớm hơn ngay sau cụm *„present in the optics“*. |
| 02:09–02:12 | **nặng** | Sơ đồ quang học (`p036`) sai sự thật vật lý quang học của tập: tập E003 kể rìa gương Hubble bị mài **quá phẳng** (*„zu flach geschliffen“*), nên về quang học tia từ rìa (màu đỏ) phải bị bẻ ít hơn và hội tụ **xa gương hơn** (bên trái tiêu điểm tâm màu xanh). Trong hình, tia đỏ từ rìa lại hội tụ **gần gương hơn** (bên phải chấm xanh — tức là rìa quá cong, ngược chiều thực tế). | Sửa code minh họa `p036`: cho chùm tia xanh từ tâm hội tụ gần gương hơn (bên phải) và chùm tia đỏ từ rìa hội tụ xa gương hơn (bên trái). |
| 02:18–02:20 | nhẹ | Hai lỗi gộp: (1) Hình không khớp lời — lời đang giải thích quang học *„Der Rest bildet einen Lichthof drumherum.“* (quầng sáng bao quanh sao), nhưng hình cắt sang phòng điều khiển Mission Control; (2) Dùng lại chính đoạn lia máy bàn CAPCOM đã xuất hiện ở 01:27–01:30. | Thay đoạn 02:18–02:20 bằng tư liệu ảnh sao có quầng sáng mờ của Hubble (1990) hoặc giữ tiếp cảnh đồ họa thể hiện quầng sáng (*Lichthof*) bao quanh tâm sáng. |

---

#### Kiểm tra riêng các hạng mục bắt buộc

- **Chú thích trên hình `p036` (02:06.1)** — `Licht vom Spiegelrand trifft neben dem Brennpunkt der Mitte`:
  1. *Đúng sự thật với hình và kịch bản*: Đúng với lời đang đọc và phản ánh đúng việc hai tiêu điểm tách rời (chỉ cần sửa lại chiều vị trí hai tiêu điểm trong hình vẽ như đã nêu ở bảng lỗi).
  2. *Cần thiết*: Có ích vì sơ đồ quang học lúc đầu (02:06–02:09) chỉ có cung trắng và các tia xanh/đỏ không gắn nhãn chữ.
  3. *Kiểu slide*: Không — một dòng Mono gọn ở góc dưới trái, không khung hộp, không gạch đầu dòng, không tiêu đề, mờ ra gọn lúc ~02:09.5 trước khi biểu đồ cột `geplant 70 %` / `erreicht 15 %` xuất hiện ở 02:13.
  4. *Hình đứng thay*: Không áp dụng (sơ đồ dựng bằng code).
- **Chữ trên hình & phụ đề `o01` (01:57–02:05)**:
  - Tên chương `Erstes Licht` (00:00–00:02): đúng luật mới (chỉ ghi tên chương, không có `KAPITEL` hay số chương), đọc rõ.
  - Không có nhãn `Symbolbild`, không nhãn loại hình, không chữ báo AI, không chữ nguồn/credit/giấy phép, không dấu `FALSCH` / X đỏ.
  - Phụ đề `o01` dịch đúng tiếng Anh, tối đa 2 dòng, không ngoặc kép; tên + năm `Douglas Broome · 1990` chỉ hiện ở khối đầu (01:57–01:58), không lặp ở khối 2–3, cỡ chữ rõ ở màn hình điện thoại; nhân vật xuất hiện rõ ngay 3 giây đầu.
- **Giọng đọc & hòa âm**:
  - Giọng Konrad đọc chuẩn xác toàn bộ tên riêng (`Loren Shriver`, `Nancy Grace Roman` → "Rohmen", `ESA` → "E-S-A", `Douglas Broome`, `Kennedy Space Center`, `Florida`, `Discovery`, `Hubble`), số liệu và ngày tháng tiếng Đức; khớp hoàn toàn `qa/lexicon_ok.md`, không nuốt chữ, không lặp chữ.
  - Nhạc nền nằm dưới giọng, tắt sạch trước và trong suốt `o01`, SFX tiết chế.

---

#### Bảng điểm chi tiết (Thang 100 – mục *Chương*)

| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 16/25 | Lệch ở 00:43–00:45, 00:46–00:51, 01:27–01:30, 01:40–01:51, 02:18–02:20 |
| Âm thanh | 17/20 | Mix nhạc/giọng và SFX tốt; trừ lỗi cắt cụt nửa từ cuối `o01` ở 02:05 |
| Chữ trên hình | 15/15 | Tên chương, phụ đề `o01`, tên người nói, chú thích `p036` và biểu đồ cột đều đúng luật |
| Chuyển động, điểm cắt, không rác tư liệu | 10/15 | Mượt, sạch rác tư liệu; trừ thiếu logo R (00:06–00:07) và lặp cảnh CAPCOM (02:18–02:20) |
| Đúng thời đại, đúng vật | 11/15 | Tư liệu lưu trữ chuẩn; trừ lỗi nặng đảo chiều hội tụ trên sơ đồ `p036` (02:09–02:12) |
| Giọng đọc đúng | 10/10 | Đọc chuẩn xác, tự nhiên, nhất quán |
| **Tổng** | **79/100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 1
