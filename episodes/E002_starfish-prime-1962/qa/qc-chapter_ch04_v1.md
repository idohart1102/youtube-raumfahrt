Báo cáo kiểm nháp chương **ch04** (*Das unsichtbare Echo* – Tiếng vang vô hình) của tập **E002**, chấm trực tiếp trên [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch04_20261205-220615/video.mp4) (720p, 126,9 giây) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch04_20261205-220615/audio.mp3) (126,9 giây).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:02 | nhẹ | Chữ tiêu đề phụ `KAPITEL 4` (Chương 4) hơi nhạt và độ tương phản thấp trên nền trời xám sáng, dễ khó đọc trên màn hình điện thoại (chữ trắng `Das unsichtbare Echo` – Tiếng vang vô hình – vẫn đọc được nhờ bóng tối góc trái). | Tăng nhẹ bóng nền (gradient tối) góc trái dưới hoặc tăng độ đậm/trắng cho dòng `KAPITEL 4`. |
| 00:00–00:04, 01:03–01:04, 01:44–01:46, 01:56–02:00 | nhẹ | Còn viền đen dọc mỏng ở mép phải khung hình (cắt viền phim 4:3 chưa sạch). | Tăng zoom/crop thêm ~2–3% ở các đoạn tư liệu này để loại hẳn viền đen mép phải. |
| 00:09 | **nặng** | Lọt đoạn cắt ngắn ~1 giây (< 1,5 giây) cảnh khói nổ/bệ phóng tên lửa ngay giữa mạch hình thiết bị đo (giữa máy ghi giấy 00:05–00:08 và máy băng từ 00:10–00:13), trong lúc lời đang giới thiệu vợ chồng Samuel và Ruth Neff tại trạm đo quang kế (*Fotometer* – quang kế) ở Christchurch. Vừa sai hẳn ngữ cảnh, vừa gây giật hình do cắt sót rác tư liệu. | Cắt bỏ hẳn đoạn 00:09; nối dài cảnh máy ghi giấy (00:05–00:08) hoặc đẩy sớm cảnh máy băng từ (00:10) để bù 1 giây. |
| 00:16–00:22 | nhẹ | Hình là sơ đồ độ cao khí quyển (`50 km`, `100 km`, `200 km`), chưa minh họa đúng ý lời nói về khoảng cách địa lý rất xa tới Christchurch (*„Christchurch liegt viel zu weit weg“* – Christchurch nằm quá xa). | Thay bằng cảnh trạm đo/bản đồ khoảng cách Thái Bình Dương – New Zealand hoặc tư liệu bầu trời đêm/đài quan sát. |
| 00:23 | nhẹ | Lọt đoạn cắt ngắn ~1 giây (< 1,5 giây) hình đường sức từ đứt nét xen giữa sơ đồ độ cao (00:22) và nền trời mờ (00:24), gây giật hình ở mối nối. | Cắt bỏ 1 giây rác ở 00:23; dời điểm cắt sang thẳng cảnh bầu trời có ánh sáng bùng lên. |
| 00:24–00:26 | nhẹ | Hình trễ lời ~2–3 giây: lời đang mô tả tia sáng trắng bốc lên trên bầu trời (*„steigen weiße Strahlen am Himmel auf“* – các tia sáng trắng dâng lên trên bầu trời) nhưng suốt 3 giây màn hình chỉ là nền xám mờ trống, tới 00:27 mới thấy vệt sáng. | Dời mốc vào (in-point) của đoạn tư liệu vệt sáng/ánh sáng bầu trời sớm hơn ~2–3 giây để khớp đúng câu lời. |
| 00:27 và 00:30–00:33 | nhẹ | Lặp gần như cùng một khung hình cầu sáng xanh (cùng đường chân trời và hai cụm mây nhỏ) chỉ cách nhau 2 giây (xen giữa là cảnh trời đỏ 00:28–00:29). | Đổi một trong hai đoạn (00:27 hoặc 00:30–00:33) sang góc quay/đoạn tư liệu ánh sáng cực quang hoặc bầu trời đêm khác. |
| 00:37–00:42 | **nặng** | Sai vật / sai lực lượng: lời nói rõ *„Die neuseeländische Luftwaffe nutzt das Licht sogar für eine Übung zur U-Boot-Jagd“* (Không quân New Zealand thậm chí dùng ánh sáng này cho một cuộc diễn tập săn tàu ngầm), nhưng hình chiếu máy bay phản lực quân sự Mỹ có **phù hiệu ngôi sao-vạch của quân đội Mỹ (US star-and-bar)** lộ rõ trên thân sau. | Đổi sang tư liệu máy bay tuần tra biển/không quân New Zealand thời 1962 (hoặc tư liệu biển đêm/trinh sát không lộ phù hiệu Mỹ nếu dùng hình đứng thay có khai `stand_in`). |
| 01:01–01:02 | nhẹ | Để nguyên bảng tên phim gốc nền đen chữ tiếng Anh lớn `STAR FISH / SAMOA` suốt 2 giây (rác bảng chữ đầu đoạn phim tư liệu gốc, lại viết tách hai từ `STAR FISH` lệch với tên *Starfish Prime*). | Cắt bỏ bảng chữ gốc `STAR FISH / SAMOA`, vào thẳng cảnh ánh sáng bầu trời tại Samoa (01:03–01:04) và kéo dài cảnh này thêm ~2 giây (có thể gắn nhãn địa điểm tiếng Đức sạch nếu cần). |
| 01:11–01:17 | nhẹ | Đồ thị tư liệu bị cắt cụt dòng chữ trục ngang tiếng Anh ở sát mép dưới (`HORIZONTAL DISTANCE FROM BURST ~ KM`) và chữ `TIME` ở góc trên phải do crop 16:9. | Điều chỉnh khung crop/tỷ lệ (hoặc dùng đoạn đồ thị/tư liệu khác) để không bị cắt dở dòng chữ ở mép khung hình. |
| 01:17–01:18 | nhẹ | Nhạc nền chạy đều xuyên qua điểm chuyển `[RẼ]` (*„Aber ein anderer Teil kommt nie herunter“* – Nhưng một phần khác không bao giờ rơi xuống), chưa hạ/tắt nhẹ trước cú lật theo luật âm thanh (trong khi đoạn `[PAUSE 1.0s]` ở 01:42–01:44 xử lý hạ nhạc tốt). | Hạ/tắt nhạc ~1–1,5 giây ngay trước mốc 01:17–01:18 rồi vào lại nhạc nền mới cho nửa sau về vành đai bức xạ. |
| 01:18–01:22 | **nặng** | Hình ngược nghĩa lời ở ngay chỗ then chốt `[RẼ]`: lời nói *„Aber ein anderer Teil kommt nie herunter. Unzählige Elektronen bleiben im Magnetfeld gefangen“* (Nhưng một phần khác không bao giờ rơi xuống. Vô số electron bị giam trong từ trường), nhưng đoạn 01:20–01:22 lại chiếu sơ đồ ghi rõ **`DEPOSITION REGION / 25 KM / 30 KM`** (vùng hạt rơi lắng xuống khí quyển thấp ở độ cao 25–30 km). | Cắt bỏ đoạn `DEPOSITION REGION` (01:20–01:22); thay bằng cảnh đường sức từ toàn cầu (như kiểu 00:48–00:54) hoặc kéo sớm đoạn hoạt họa electron xoắn ốc bị giam theo đường sức từ (đang bắt đầu ở 01:23). |
| 01:28–01:39 | nhẹ | Khung hình đứng yên hoàn toàn suốt **12 giây** trên một sơ đồ chữ tiếng Anh dày đặc (`BETA TRAPPING / LONG-LIVED TRAPPED BETAS / NON-TRAPPED BETA ZONE`, chữ `JOHNSTON ISLAND 17°` sát mép dưới), gây chùng nhịp ngay đoạn giải thích vành đai Van Allen (*Van-Allen-Gürtel* – vành đai bức xạ Van Allen). | Tách đoạn 12 giây này thành 2–3 cảnh (thêm chuyển động chậm Ken Burns/zoom nhẹ, hoặc xen cảnh hoạt họa Trái Đất/vành đai bức xạ/quỹ đạo vệ tinh để giữ nhịp dưới 6–8 giây/cảnh). |
| 01:56 | nhẹ | Lọt đoạn cắt ngắn ~1 giây (< 1,5 giây) cảnh đường chân trời sáng có vệt đen/bóng máy bay ngay trước khi cắt sang cảnh mây sáng 01:57–02:00. | Cắt bỏ đoạn 1 giây ở 01:56; giữ cảnh cột ăng-ten (01:51–01:55) thêm 1 giây rồi cắt thẳng sang cảnh bầu trời sáng 01:57. |

### 2. Nhận xét thêm về các mục đạt tốt
- **Giọng đọc (10/10)**: Toàn bộ giọng Konrad rõ, mượt, ngắt nghỉ tự nhiên, ngữ điệu câu hỏi ở 00:43–00:47 tốt; các số và đơn vị tiếng Đức (*neun Uhr abends*, *zwölf Minuten*, *eintausendfünfhundert Kilometer* – 1.500 km) đọc đúng; các tên đã duyệt trong `qa/lexicon_ok.md` (*Christchurch*, *Samuel und Ruth Neff*, *Samoa*, *Tonga*, *Van-Allen-Gürtel*) khớp cách đọc đã duyệt, không vỡ tiếng hay lặp/nuốt chữ.
- **Nhãn cấm (ĐẠT)**: Không xuất hiện nhãn `Symbolbild` (ảnh minh họa), `KI-Illustration` (minh họa AI) hay bất kỳ chữ/câu báo AI nào.
- **Âm lượng trộn**: Giọng luôn nổi rõ trên nhạc nền, SFX tiết chế; chương này không có tiếng gốc (`[O-TON]`). Nhịp nghỉ `[PAUSE 1.0s]` ở 01:42–01:44 hạ nhạc tốt.

### 3. Bảng điểm chi tiết (thang 100)

| Mục | Điểm đạt / Tối đa | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 15 / 25 | Dính 2 lỗi nặng ngược/sai ngữ cảnh (00:09, 01:18–01:22) và 2 chỗ trễ/lệch nhẹ (00:16–00:22, 00:24–00:26). |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 18 / 20 | Trộn cân bằng tốt; chỉ thiếu hạ/tắt nhạc trước `[RẼ]` ở 01:17–01:18. |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 11 / 15 | Đúng luật không nhãn AI/Symbolbild; trừ bảng chữ phim gốc `STAR FISH / SAMOA` (01:01), chữ trục đồ thị bị cắt cụt (01:11), `KAPITEL 4` hơi nhạt (00:00). |
| Chuyển động, điểm cắt, không rác tư liệu | 7 / 15 | 3 đoạn cắt rác ~1 giây (00:09, 00:23, 01:56), đứng hình 12 giây (01:28–01:39), viền đen mép phải ở 4 đoạn, lặp hình 00:27/00:30. |
| Đúng thời đại, đúng vật | 9 / 15 | Đúng thời đại 1962, nhưng sai vật/sai lực lượng rõ ở 00:37–00:42 (máy bay mang phù hiệu Mỹ khi nói Không quân New Zealand). |
| Giọng đọc đúng | 10 / 10 | Không có lỗi đọc. |
| **Tổng cộng** | **70 / 100** | Có 3 lỗi nặng nên chưa đạt cổng. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 70; LỖI NẶNG: 3
