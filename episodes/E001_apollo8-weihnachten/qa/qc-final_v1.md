### Báo cáo QC bản cuối (vai `qc-final`, lớp chặn 4) — Tập E001, đoạn 1/3

**Phạm vi kiểm tra:** Đã xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-final_20261205-183713/part_1/video.mp4) (480p, 30 fps) và nghe toàn bộ [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-final_20261205-183713/part_1/audio.mp3), thời lượng `05:56,26` (`00:00` đến giữa câu Chương 3 *„Die Rakete“* — Tên lửa).

**Hạng mục đặc thù đoạn 1/3 & phần chưa có trong đoạn này:**
- **Câu mở đặt người xem vào giữa cảnh (`00:00 – 01:00`):** **ĐẠT.** Mở thẳng vào `Erster Weihnachtstag 1968` (mùng 1 Giáng sinh 1968), 0 giờ 10 tại Houston, phòng điều khiển im lặng, mất tín hiệu, ba người sau lưng Mặt Trăng, chỉ một động cơ, không xuồng cứu sinh; đặt thẳng câu hỏi móc trước khi quay ngược thời gian.
- **Câu minh bạch giọng tổng hợp/ảnh AI (`01:01 – 01:25`):** **ĐẠT.** Nói rõ giọng kể tổng hợp (*„Die Erzählstimme in diesem Film ist synthetisch erzeugt“*), ít ảnh minh họa AI và ảnh giống thật có gắn nhãn (*„fotorealistische Motive sind gekennzeichnet“*), tư liệu từ NASA và Cục Lưu trữ Mỹ (NARA).
- **Mốc chương trong `metadata.md`:** Khớp với bản dựng (`0:00 Prolog`, `1:26 Ein Plan im August`, `4:10 Drei Männer`, `5:36 Die Rakete`).
- **Phần chưa có ở đoạn 1/3 (không chấm/không đoán):**
  - Không có tiếng gốc (`O-TON`) và phụ đề tiếng gốc (`o07` nằm sau mốc `05:56`, thuộc đoạn 2/3).
  - Không có màn hình nguồn và 15–20 giây cuối trống (thuộc đoạn 3/3).
  - Thư mục làm việc không chứa file ảnh thumbnail nên chỉ đối chiếu lời hứa tiêu đề/thumbnail theo văn bản trong `promise.md` và `goi-dang/metadata.md`.

---

### Bảng lỗi chi tiết

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| `00:31–00:37`, `01:33–01:38`, `04:48–04:58`; `00:38–00:44` & `04:39–04:47`; `00:45–00:54` & `03:29–03:42`; `03:23–03:28` & `04:10–04:16` | **Nặng** | Lặp tư liệu dày đặc trong cùng đoạn 1/3 (vi phạm luật cứng mỗi đoạn chỉ dùng một lần): ảnh tàu đổ bộ `LM-3 (Apollo 9)` dùng **3 lần**; ảnh `Jim Lovell in der Mondfähre, Apollo 13` dùng **2 lần**; hoạt cảnh sa bàn tàu CSM + dấu X đỏ dùng **2 lần**; ảnh chân dung 3 phi hành gia (`Foto: November 1968`) dùng **2 lần** cách nhau chỉ 42 giây (rồi cắt cận từ đúng ảnh đó ở `04:17–04:24`). | Giữ mỗi ảnh/đồ họa 1 lần duy nhất trong tập. Thay các lần lặp bằng tư liệu khác: cảnh xưởng kiểm tra LM-3/KSC cho `01:33–01:38`, phim luyện tập tổ bay Apollo 9 (McDivitt) hoặc phim tàu đổ bộ khác cho `04:48–04:58`, ảnh/phim phòng điều khiển hoặc khoang Apollo 13 khác cho `04:39–04:47`, phim họp báo/tập luyện cho `03:23–03:28` hoặc `04:10–04:16`, và dựng đồ họa riêng thể hiện khối kim loại LTA-B cho `03:29–03:42`. |
| `00:00–05:56` (nặng nhất ở Chương 2 `04:10–04:58`) | **Nặng** | Tỷ lệ ảnh tĩnh và đồ họa chiếm khoảng **34,5%** thời lượng đoạn 1/3 (~123 giây / 356 giây; riêng Chương 2 gần 50%), vượt trần ~20% của luật cứng "Video trước, ảnh sau" (video chuyển động phải đạt tối thiểu ~80%). | Khi xử lý lỗi lặp ở trên, ưu tiên thay ảnh tĩnh bằng video tư liệu chuyển động 16mm của NASA (lắp ráp, luyện tập, khoang tàu, bãi phóng, phòng điều khiển) để kéo tỷ lệ video chuyển động lên ≥80%. |
| `01:01–01:25` | Nhẹ | Nhịp hơi chùng ngay sau phần mở đầu: 24 giây đọc lời minh bạch AI/nguồn chỉ chạy liên tiếp các cảnh bề mặt Mặt Trăng khá đơn điệu. | Xen thêm 1–2 cảnh tư liệu đa dạng hơn (phòng điều khiển Houston, cuộn phim lưu trữ/khoang tàu Apollo 8) hoặc cắt gọn nhịp hình mỗi 4–5 giây. |
| `01:26–01:29`, `04:10–04:13`, `05:37–05:40` | Nhẹ | Tiêu đề chương (`KAPITEL 1/2/3`) nằm sát ngay phía trên nhãn tư liệu ở cùng góc dưới trái; lớp phủ tối của thẻ chương làm mờ/chìm nhãn bên dưới, gây chật trên màn hình điện thoại. | Ẩn hoặc trễ hiển thị nhãn tư liệu trong 3 giây thẻ chương xuất hiện, hoặc đẩy nhãn tư liệu sang góc khác trên các cảnh mở chương. |
| `01:26–01:32` | Nhẹ | Hình họp báo trước bảng đen (`Symbolbild / NASA-Pressekonferenz, 1968`) khớp lỏng với lời kể về tàu đổ bộ LM-3 đang nằm tại Kennedy Space Center, Florida. | Thay bằng tư liệu bãi phóng/tòa nhà lắp ráp KSC hoặc kỹ sư kiểm tra tàu vũ trụ tại Florida năm 1968. |
| `01:43–01:48` và `02:51–02:55` | Nhẹ | Mất nhất quán nhãn `Symbolbild` (ảnh minh họa): hai cảnh dùng phim tháng 12/1968 để minh họa sự kiện mùa hè 1968 (kiểm tra LM-3) và tháng 9/1968 (tàu Liên Xô Zond 5), cảnh ngay trước có `Symbolbild` nhưng hai cảnh này bỏ dòng `Symbolbild` (dù vẫn giữ nhãn thời điểm). | Thêm lại dòng `Symbolbild` cho cả hai cảnh trong `edl.json` để nhất quán với cảnh kề trước. |
| `02:04–02:15` | Nhẹ | Ảnh tĩnh chân dung George Low giữ ~12 giây (chạm ngưỡng gây chùng theo mục #17 tờ luật). | Cắt xuống 6–8 giây, phần lời *"Er wächst dort auf und wandert 1940 in die USA aus"* chuyển sang một cảnh tư liệu lưu trữ phụ (ví dụ khung cảnh làm việc tại NASA/Houston). |
| `03:02` và `03:19` | Nhẹ | Rác đầu clip tư liệu: hai khung mờ đặc màu nâu xám kéo dài ~0,5–1 giây ở đầu cảnh phòng điều khiển chưa được cắt sạch trước khi hiện rõ nhân vật (`03:03` và `03:20`). | Cắt bỏ ~0,8–1,0 giây đầu (tăng điểm `in`) của hai clip phòng điều khiển tại `03:02` và `03:19`. |
| `03:29–03:42` | Nhẹ | Cảnh sa bàn `LTA-B` dài ~14 giây, 5–6 giây cuối đứng yên hoàn toàn sau khi thẻ `LTA-B` biến mất; ngoài ra dấu X đỏ trong ô nét đứt chỉ thể hiện "không có tàu đổ bộ", chưa minh họa khối dằn kim loại LTA-B nặng 9 tấn như lời đọc. | Rút gọn độ dài cảnh hoặc chia thành 2 nhịp; hiển thị khối trụ/hình khối kim loại gắn nhãn `LTA-B (~9 t)` thay vì ô trống đánh dấu X khi lời nhắc tới vật thể dằn. |
| `04:10–04:16` và `04:32–04:38` | Nhẹ | Khi giới thiệu Frank Borman (`04:13`) chỉ để ảnh cả 3 người nên khán giả không rõ ai là Borman; khi giới thiệu Bill Anders (`04:32`) dùng cảnh trong khoang tối, mặt ngược/khuất bóng (khác với Jim Lovell có ảnh cận rõ mặt ở `04:17`). | Dùng cảnh/ảnh rõ mặt riêng cho Borman và Anders (tốt nhất là phim tư liệu luyện tập/họp báo NASA có cận mặt từng người). |
| `05:29–05:36` | Nhẹ | Lời kể sáng 21/12 ba phi hành gia lên tên lửa, nhưng hình là tên lửa không người quay qua tán cọ tháng 10/1968 (đã có nhãn `Saturn V AS-503, Oktober 1968` nên không sai thời đại, chỉ hơi lỏng về khớp hình). | Nếu có trong kho tư liệu, ưu tiên cảnh tổ bay bước ra/đi lên tháp phóng ngày 21/12/1968. |

---

### 3 điểm mạnh
1. **Giọng đọc Konrad và phối âm rất sạch:** Phát âm tiếng Đức tự nhiên, chuẩn xác toàn bộ tên riêng (*George Low*, *Frank Borman*, *Jim Lovell*, *William Anders*, *James McDivitt*), số liệu và thuật ngữ (*1.400*, *384.000*, *LM-3*, *LTA-B*, *Saturn V*, *Sond 5*, *Gemini-Kapsel*); nhạc nền lùi gọn dưới giọng, chuyển đoạn êm, SFX tiết chế.
2. **Mở đầu cuốn và trả lời hứa tiêu đề đúng hạn:** Câu mở đặt thẳng người xem vào tình huống sinh tử sau lưng Mặt Trăng; lời hứa *"Warum zu Weihnachten 1968 kein Rettungsboot mitflog"* (Vì sao Giáng sinh 1968 không có xuồng cứu sinh đi cùng) được trả trọn vẹn ngay trong Chương 1 (`01:26–04:09`), đồng thời gieo sớm chi tiết ngắm sao của Lovell (`05:25`) cho nửa sau.
3. **Kỷ luật thời đại và nhãn thời điểm tốt:** Không có vật thể sai thời đại; mọi tư liệu khác mốc thời gian hoặc mô phỏng (*Foto: 1970*, *Simulation: NASA SVS, 2013*, *Gemini 7, Dezember 1965*, *Start Apollo 7*, *Apollo 6*, *Training, 1968* với đúng bộ đồ tập thoát hiểm dưới nước Apollo của Borman và Anders) đều có nhãn rõ ràng.

### 3 điểm yếu
1. **Lặp ảnh và đồ họa quá dày:** Chỉ trong chưa đầy 6 phút đã lặp 4 tư liệu (riêng ảnh `LM-3` xuất hiện 3 lần, ảnh chân dung tổ bay lặp lại sau 42 giây), làm giảm cảm giác phim tài liệu lưu trữ.
2. **Quá nhiều ảnh tĩnh/đồ họa tĩnh (~34,5%):** Vượt đáng kể trần ~20% theo luật cứng "Video trước, ảnh sau", đặc biệt ở Chương 2 nơi ảnh tĩnh chiếm gần một nửa thời lượng, kèm vài cảnh giữ 11–14 giây.
3. **Lỗi cắt ghép và trình bày nhỏ còn sót:** Hai khung đầu clip mờ đục ở `03:02` và `03:19` chưa cắt gọn, và cả 3 lần hiện tiêu đề chương (`01:26`, `04:10`, `05:37`) đều đè nền tối sát lên nhãn tư liệu ở góc dưới trái.

---

### Bảng điểm (`docs/qc-checklist.md` — mục Bản cuối)

| Mục | Điểm tối đa | Điểm | Ghi chú |
|---|---:|---:|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 16 | Mở đầu xuất sắc; trừ nhẹ vì đoạn minh bạch AI 24s hơi đơn điệu và vài cảnh tĩnh dài 11–14s. |
| Hình khớp lời, không lặp cảnh | 20 | 8 | Trừ nặng do lặp 4 tư liệu (LM-3 3 lần), tỷ lệ ảnh tĩnh/đồ họa ~34,5%, 2 khung đầu clip mờ (`03:02`, `03:19`). |
| Âm thanh tổng thể | 15 | 14 | Giọng và nhạc cân bằng tốt, SFX tiết chế; chưa có O-Ton trong đoạn 1/3 để kiểm phần trộn O-Ton. |
| Đúng thời đại, nhãn đúng | 15 | 13 | Đúng thời đại, nhãn ngày đủ; trừ 2 điểm vì nhãn bị mờ/chật dưới tiêu đề chương và thiếu nhất quán `Symbolbild`. |
| Lời hứa của tiêu đề và thumbnail được trả | 15 | 14 | Trả rõ lời hứa tiêu đề ngay ở Chương 1; trừ 1 điểm nhỏ vì đồ họa LTA-B chưa trực quan. |
| Giọng đọc đúng | 10 | 10 | Không phát hiện lỗi phát âm tên, số, năm, ngày hay lỗi kỹ thuật giọng. |
| Màn hình nguồn có; 15-20 giây cuối trống | 5 | *K/A* | Thuộc đoạn 3/3, không kiểm ở đoạn 1/3 (không đoán). |
| **Tổng (quy đổi thang 100 từ 75/95)** | **100** | **79** | **Còn 2 lỗi nặng nên không đạt.** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 2

---

### Báo cáo duyệt bản cuối (`qc-final`) — E001, đoạn 2/3

- **Tệp đã xem và nghe trực tiếp**: [video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-final_20261205-183713/part_2/video.mp4) (854×480, 30 fps, 5 phút 56,25 giây) và [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-final_20261205-183713/part_2/audio.mp3) (48 kHz stereo, 5 phút 56,25 giây).
- **Phạm vi nội dung**: từ cuối chương 3 (*Die Rakete*, khoảng mốc 5:56 của bản đầy đủ) hết chương 4 (*Übelkeit an Bord*), chương 5 (*Funkstille*) tới gần cuối chương 6 (*Heiligabend im Mondorbit*, ngắt ngay trước `O-TON o04`).
- **Khoảng cách mốc chương**: `KAPITEL 4` (01:55) → `KAPITEL 5` (02:49, +54 giây) → `KAPITEL 6` (04:09, +1 phút 20 giây) khớp chính xác với mốc chương trong `goi-dang/metadata.md` (`7:51` → `8:45` → `10:05`).
- **Phần không nằm trong đoạn 2/3 (không chấm/không đoán)**: câu mở đầu và câu minh bạch AI (đoạn 1/3); màn hình nguồn và 15–20 giây trống cuối video (đoạn 3/3).

---

### Bảng lỗi

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 00:05–00:12 | Nhẹ | Cảnh tổ bay Apollo 8 bước ra xe chuyển quân gắn đồng thời `Symbolbild` và `Crew von Apollo 8, Dezember 1968`, gây mâu thuẫn nếu đây là phim thật sáng ngày phóng. | Kiểm lại nguồn clip: nếu là cảnh thật sáng phóng 21/12 thì bỏ `Symbolbild`, đổi thành `Crew von Apollo 8, 21. Dezember 1968`; nếu là cảnh diễn tập ngày khác thì giữ `Symbolbild` và ghi rõ bối cảnh. |
| 00:13–00:32 | Nhẹ | Ở 00:13–00:18, nhãn góc trên trái ghi `Kontrollraum Houston, 21. Dezember 1968` trong khi tiếng gốc `O-TON o07` là phát thanh viên tại `Launch Control, Kennedy Space Center` (hơi vênh địa điểm). Ngoài ra dòng nguồn phụ đề bị rớt riêng chữ `1968` xuống dòng 2. | Thay cảnh 00:13–00:18 bằng cảnh bãi phóng/Firing Room KSC nếu có; rút gọn nhẹ dòng nguồn phụ đề (ví dụ `Startkommentator, NASA (Launch Control, KSC) · 21. Dezember 1968`) để nằm gọn trên 1 dòng. |
| 01:26–01:33, 01:47–01:54, 04:31–04:33, 04:55–05:01 | Nhẹ | Đoạn hoạt họa 3D `Simulation: NASA SVS, 2013` (tàu CSM bay sát bề mặt Mặt Trăng) lặp tới 4 lần trong hơn 3 phút, trong đó 01:27 và 04:55 có bố cục gần trùng nhau; dùng cảnh quỹ đạo thấp quanh Mặt Trăng cho đoạn đang kể hành trình trên đường tới Mặt Trăng (`01:27`, `01:47`) cũng làm giảm độ mới khi vào cảnh Earthrise (`04:31`, `04:55`). Tại 01:26 (`[RẼ]`) nhạc nền không ngắt/hạ nhịp trước câu hỏi chuyển ý. | Đổi cảnh 01:27–01:33 và 01:47–01:54 sang tư liệu tàu/cửa sổ nhìn Trái Đất xa dần hoặc ảnh mô hình CSM riêng, để dành hoạt họa NASA SVS cho chuỗi Earthrise (04:31–05:10). Cho nhạc hạ nhẹ hoặc lặng 0,5 giây ngay trước `Aber was passiert...` (01:26). |
| 01:34–01:43 | Nhẹ | Hình đồ họa quỹ đạo hoàn lưu tự do (hình số 8) đứng yên tuyệt đối 10 giây, không chuyển động máy quay hay chấm mô phỏng tàu, thiếu nhãn chú thích `Erde` / `Mond` — hơi chùng nhịp. | Thêm chuyển động zoom chậm (Ken Burns) hoặc chấm sáng chạy dọc quỹ đạo hình số 8 theo lời đọc, gắn nhãn gọn `Erde` và `Mond`. |
| 01:55–02:00 | Nhẹ | Mở đầu chương 4 (`Übelkeit an Bord`, lời kể Frank Borman bị ốm, ngủ không yên) nhưng hình cho thấy phi hành gia cười tươi, giơ 2 ngón tay chữ V và đùa với đèn pin trôi nổi — lệch sắc thái câu chuyện. | Cắt bỏ 2–3 giây đầu đoạn giơ tay cười ở clip khoang tàu này, hoặc đổi sang cảnh khoang tàu tối/tĩnh hơn (tương tự cảnh 02:01–02:07). |
| 02:27 | Nhẹ | Đoạn giọng câu hỏi thứ ba (*„Oder nur die Anpassung an die Schwerelosigkeit?“*) hạ giọng hơi phẳng ở cuối câu, chưa rõ ngữ điệu hỏi bằng hai câu trước. | Không cần tạo lại nếu không gộp sửa; nếu có lượt tinh chỉnh giọng thì thêm nhẹ ngữ điệu hỏi ở đoạn chương 4 này. |
| 03:28–04:13 và 05:11–05:17 | Nhẹ | Chuỗi 45 giây liên tục (03:28–04:13) chỉ gồm các cảnh mặt trăng quay cận, gây cảm giác đều và dễ chùng; hơn nữa nhiều cảnh dùng cùng góc khung cửa sổ (`03:11–03:18` rất giống `05:11–05:17`; `03:39–03:46`, `03:53–03:56` và `04:09–04:13` cùng một khung chéo góc trên phải) tạo ấn tượng lặp hình. | Cắt bớt độ dài chuỗi mặt trăng 03:28–04:13 bằng cách xen 1–2 cảnh phòng điều khiển Houston hoặc khoang tàu; thay cảnh 05:11–05:17 bằng cảnh khoang tàu/camera TV để không lặp góc khung cửa sổ của 03:11. |
| 04:02–04:08 | Nhẹ | Đang tới câu nhấn căng thẳng về động cơ phải đốt lại sau 20 giờ (*„Dasselbe Triebwerk muss in rund 20 Stunden noch einmal zünden...“*), hình lại giữ 7 giây một mảng tam giác mặt trăng bị cháy sáng trắng qua ô cửa nhỏ, khó nhận diện và kém kịch tính. | Thay cảnh 04:02–04:08 bằng ảnh/mô hình động cơ SPS hoặc góc tối mặt khuất Mặt Trăng/phòng điều khiển để nâng sức nặng cho điểm chuyển ý. |
| 04:12 | Nhẹ | Thẻ thông số `10 Mondumläufe / 20 Std. 11 Min. im Mondorbit` hiện ra khi tên chương `KAPITEL 6 / Heiligabend im Mondorbit` ở góc dưới trái chưa tắt hẳn, khiến hai lớp chữ xuất hiện cùng lúc và mép thẻ gần chạm dòng tên chương. | Lùi thời điểm hiện thẻ `10 Mondumläufe` trễ thêm khoảng 1–1,5 giây (sang 04:13,5) sau khi tiêu đề chương 6 tắt hoàn toàn. |
| 04:48–04:54 | Nhẹ | Ảnh thật kinh điển Earthrise (`Foto: AS08-14-2383, 24. Dezember 1968`) bị khung hình cắt/lia quá cao nên mất gần hết đường chân trời Mặt Trăng (chỉ còn một vệt nhỏ bị che phía sau nhãn góc dưới trái), làm khung hình chủ yếu là nền đen. *(Ghi chú nhỏ về giọng: ở 04:50 và 05:09, tên „Anders“ đọc theo kiểu Mỹ „Änders“ — nhất quán trong đoạn 2/3, cần đối chiếu tính nhất quán với đoạn 1/3 và 3/3.)* | Điều chỉnh khung cắt/zoom của `AS08-14-2383` thấp xuống để thấy rõ vầng Trái Đất nổi trên nền chân trời Mặt Trăng; đẩy nhãn xuống mép dưới phải nếu cần tránh che chi tiết sáng. |
| 05:32–05:38 | Nhẹ | Kể chuyện Joe Laitin và vợ Christine tìm đoạn Kinh Thánh trên Trái Đất nhưng dùng cảnh `Symbolbild / Kontrollraum Houston` — hợp luật nhãn nhưng liên kết nội dung hơi lỏng. | Nếu có ảnh tư liệu văn phòng/bản kế hoạch bay (flight plan) hoặc giữ cảnh mặt trăng đang kể về đoạn Genesis, sẽ tự nhiên hơn cảnh phòng điều khiển Houston. |
| 05:49–05:56 | Nhẹ | Cảnh phát sóng truyền hình khung tròn quay Mặt Trăng gắn nhãn `An Bord von Apollo 8, Dezember 1968` chưa nhất quán với các cảnh mặt trăng khác và dễ hiểu nhầm là cảnh trong khoang tàu. | Đổi nhãn thành `TV-Übertragung, Apollo 8, 24. Dezember 1968` để khớp trực tiếp với nội dung buổi phát sóng đêm Giáng sinh. |

---

### 3 điểm mạnh
1. **Xử lý tiếng gốc (`O-TON`) và trộn âm rất chắc tay**: Cả 4 đoạn tiếng gốc (`o07` phóng tàu, `o01` Michael Collins duyệt TLI, `o02` lời chào trước khi mất sóng, `o03` băng trên tàu lúc Earthrise) đều tắt nhạc nền sạch sẽ, phụ đề tiếng Đức dịch tự nhiên, đúng người nói, không đè nhãn; đặc biệt đoạn `00:49` khớp đúng hình Michael Collins và đoạn `04:39–04:47` khớp nhịp Trái Đất nhô lên với câu cảm thán của Bill Anders.
2. **Giọng đọc Konrad ổn định, chuẩn xác**: Toàn bộ tên riêng, số liệu, ngày tháng, từ viết tắt tiếng Đức (`TLI`, `39.000`, `21. Dezember 1968`, `Michael Collins`, `Frank Borman`, `Lovell`, `Mount Marilyn`, `Earthrise`, `Joe Laitin`) đọc rõ ràng, không vấp, không nuốt chữ; cách nói `Ortszeit Houston` tự nhiên hơn cả bản chữ `Houstoner Zeit`.
3. **Kỷ luật tư liệu và gắn nhãn tốt**: Không có lỗi sai thời đại, không rác băng VHS/viền đen 4:3; mọi cảnh mô phỏng 3D và cảnh minh họa đều có nhãn bắt buộc (`Simulation: NASA SVS, 2013`, `Rekonstruktion: NASA SVS, 2013`, `Symbolbild`, mã ảnh NASA) và tự động dời nhãn lên góc trên trái khi có phụ đề `O-TON`.

### 3 điểm yếu
1. **Lặp hình thái tư liệu ở nửa sau**: Hoạt họa 3D `NASA SVS, 2013` xuất hiện 4 lần và chuỗi 45 giây liên tục toàn mặt trăng (`03:28–04:13`) kèm nhiều cảnh trùng góc khung cửa sổ (`03:11` vs `05:11`, `03:39` vs `03:53` vs `04:09`) làm nhịp thị giác bị chùng.
2. **Vài khung hình then chốt chưa khai thác hết lực kể**: Đồ họa quỹ đạo số 8 đứng tĩnh hoàn toàn 10 giây (`01:34–01:43`), cảnh nhấn rủi ro động cơ (`04:02–04:08`) bị cháy sáng trắng, và ảnh Earthrise thật (`04:48–04:54`) cắt mất gần hết chân trời Mặt Trăng.
3. **Vài va chạm nhỏ về sắc thái/đồ họa**: Phi hành gia cười giơ tay chữ V ngay mở chương *Übelkeit an Bord* (`01:55`), thẻ `10 Mondumläufe` hiện đè thời điểm tên `KAPITEL 6` chưa tắt (`04:12`), và dòng nguồn phụ đề phóng tàu bị rớt số `1968` xuống hàng (`00:13–00:32`).

---

### Bảng điểm (thang 100 điểm — mục „Bản cuối“)

| Mục | Điểm | Ghi chú (đoạn 2/3) |
|---|---|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 16 / 20 | Mở đầu ở đoạn 1/3. Nhịp O-TON tốt; trừ chỗ đồ họa tĩnh 10 giây và chuỗi 45 giây mặt trăng hơi đều. |
| Hình khớp lời, không lặp cảnh | 15 / 20 | Khớp tốt các điểm nhấn chính; trừ lặp mô hình SVS 4 lần, lặp góc cửa sổ mặt trăng, lệch sắc thái ở 01:55, crop ảnh Earthrise cao. |
| Âm thanh tổng thể | 14 / 15 | Nhạc êm dưới giọng, tắt nhạc sạch trước mọi O-TON, ngắt nhạc đắt ở 03:46; trừ nhẹ đoạn `[RẼ]` 01:26 chưa hạ nhạc. |
| Đúng thời đại, nhãn đúng | 13 / 15 | Không sai thời đại, không thiếu nhãn bắt buộc; trừ các lỗi nhẹ ở `00:05`, `00:13`, `04:12`, `05:49`. |
| Lời hứa của tiêu đề và thumbnail được trả | 14 / 15 | Nuôi rõ trục không xuồng cứu sinh, mất quỹ đạo hoàn lưu tự do và phụ thuộc 1 động cơ sau lưng Mặt Trăng; trừ nhẹ hình `04:02` chưa tôn đủ cao trào lời hứa. |
| Giọng đọc đúng | 9 / 10 | Chuẩn tên, số, ngày, từ viết tắt; trừ rất nhẹ ngữ điệu câu hỏi thứ 3 ở `02:27`. |
| Màn hình nguồn có; 15-20 giây cuối trống | 5 / 5 | *Không thuộc đoạn 2/3 (tạm giữ nguyên 5/5 để không trừ oan; đối chiếu thực tế ở đoạn 3/3).* |
| **Tổng** | **86 / 100** | **0 lỗi nặng** (chỉ còn lỗi nhẹ có thể tinh chỉnh). |

KẾT LUẬN: ĐẠT; ĐIỂM: 86; LỖI NẶNG: 0

---

Báo cáo duyệt bản cuối (`qc-final`, lớp chặn 4) cho tập **E001**, **đoạn 3/3** ([video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-final_20261205-183713/part_3/video.mp4), 854×480, 30 fps, dài `05:56,26`; [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-final_20261205-183713/part_3/audio.mp3), 48 kHz stereo, dài `05:56,26`).
*Phạm vi kiểm tra*: đã xem và nghe toàn bộ đoạn 3/3 (từ câu cuối Chương 6 đến hết màn hình kết). Mục mở đầu tập và câu minh bạch giọng tổng hợp/ảnh AI nằm ở đoạn 1/3 nên không đánh giá trong báo cáo này; mốc thời gian tương đối giữa Chương 7 (`00:34`), Chương 8 (`02:05`, +1:31) và Chương 9 (`04:12`, +2:07) khớp chính xác từng giây với `goi-dang/metadata.md`.

### Bảng lỗi ghi nhận

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| `00:27–00:44` | Nhẹ | Một cảnh bề mặt Mặt Trăng tối, ít tương phản chạy liền ~18 giây từ cuối Chương 6 sang đầu Chương 7 (quá ngưỡng 12 giây), gây chùng nhịp ngay đầu chương cao trào *Das Triebwerk*. | Cắt dứt cảnh này ở `00:33` trước chuyển chương, hoặc chuyển sang cảnh phòng điều khiển Houston từ `00:37` khi lời đọc *„kurz nach Mitternacht in Houston“*. |
| `00:28`, `00:55` | Nhẹ | Ngữ điệu hai câu hỏi *„Kommen die drei wieder nach Hause?“* (`00:28`) và *„Was, wenn es nicht zündet?“* (`00:55`) hơi ngang/đi xuống, chưa rõ giọng hỏi. | Không bắt buộc làm lại; nếu có vòng chỉnh giọng thì tạo lại 2 câu này ở cuối Chương 6 và đầu Chương 7 để lên giọng cuối câu. |
| `00:45–00:59` | Nhẹ | Cảnh bề mặt Mặt Trăng sáng kéo dài 15 giây liên tục (vượt ngưỡng 12 giây). | Chuyển sớm sang cảnh sa bàn CSM ở `00:55` (đúng câu *„Was, wenn es nicht zündet?“*) hoặc xen một cảnh ngắn ở `00:53–00:59`. |
| `01:35` | Nhẹ | Rác khung hình: xuất hiện khung lóe trắng/xám mờ (film flash/splice) giữa hai cảnh phòng điều khiển Houston (`01:34` → `01:36`) ngay lúc cao trào chờ tín hiệu TEI. | Cắt bỏ ~0,5–1 giây chứa khung lóe trắng tại mối nối `01:34–01:36` (Chương 7). |
| `01:41–01:47` | Nhẹ | Phụ đề tiếng gốc `o05` dùng hai dấu gạch ngang (*„…Weihnachtsmann.“ – „Bestätigt.“ – „Ihr müsst es am besten wissen.“*), dễ gây hiểu nhầm câu thứ ba là Lovell đáp lại trong khi cả hai câu sau đều do CapCom Ken Mattingly nói. | Sửa phụ đề `o05` thành: *„Bitte zur Kenntnis nehmen: Es gibt einen Weihnachtsmann.“ – „Bestätigt. Ihr müsst es am besten wissen.“* |
| `04:25–04:32` | Nhẹ | Cảnh trong khoang Apollo 8 (phi hành gia không đội mũ với tay lên thanh ngang) gần như lặp lại cùng góc quay/đoạn phim vừa dùng ở `03:35–03:42` (cách 45 giây); đồng thời chuyển từ hai ảnh Apollo 13 (1970) quay về Apollo 8 nhưng thiếu nhãn neo mốc năm. | Đổi cảnh `04:25–04:32` (Chương 9) sang một đoạn tư liệu Apollo 8 khác chưa dùng ở Chương 8 và gắn nhãn *„An Bord von Apollo 8, Dezember 1968“*. |
| `04:44–04:49` | Nhẹ | Lặp lại đúng cảnh quay từ trên không tàu `USS Yorktown` vừa dùng ở `04:05–04:10`; tại `04:45` dính khung rác màu xanh rêu mờ do vật cản che ống kính (vẫn còn vệt cột đen mép trái ở `04:46`); hình tàu chiến cũng không ăn nhập với lời kể về tạp chí TIME. | Thay toàn bộ cảnh `04:44–04:49` (Chương 9) bằng ảnh tổ bay Apollo 8 (như `S68-50265`) hoặc cảnh tư liệu sạch khác kèm nhãn thời điểm. |
| `05:32–05:37` | Nhẹ | Màn hình nguồn bị lặp tiêu đề `QUELLEN` hai lần liên tiếp; cụm *„Bild- und Tonmaterial:“* lặp máy móc 5 dòng (kể cả ảnh chụp `NASA/Dennis Taylor` và mô phỏng `NASA's Scientific Visualization Studio`), thiếu nhất quán dấu `/` và lẫn sở hữu cách tiếng Anh (`NASA's`). | Sửa màn hình nguồn cuối tập: bỏ dòng `QUELLEN` thứ hai; phân dòng gọn (*Bild- und Tonmaterial: NASA, U.S. National Archives, North American Rockwell*; *Simulation: NASA Scientific Visualization Studio*; *Foto: NASA / Dennis Taylor*; *Musik: YouTube Audio Library*). |

### 3 điểm mạnh
1. **Trộn âm và xử lý tiếng gốc xuất sắc**: Nhạc nền luôn nằm dưới giọng, chuyển sắc thái rất mượt theo diễn biến (căng thẳng TEI → lắng nhẹ sau câu *Santa Claus* → gấp gáp ở lỗi P01 → ấm áp ở phần kết), và tắt sạch hoàn toàn trước/trong cả 3 đoạn băng gốc (`o04`, `o05`, `o06`) cũng như khoảng lặng 1,5 giây ở `01:48–01:49`.
2. **Đồ họa giải thích và trả lời hứa chặt chẽ**: Sa bàn CSM (`01:00–01:13`) đánh dấu rõ cụm động cơ nhỏ (dấu X đỏ) và động cơ chính SPS (vòng tròn xanh) khớp từng ý lời đọc; Chương 9 nối thẳng sang hai ảnh tư liệu Apollo 13 (`04:12–04:24`) khóa trọn vòng tròn lời hứa *„Rettungsboot“* của tiêu đề.
3. **Đúng thời đại, nhãn minh bạch và màn hình kết chuẩn**: Không lọt hình sai thời đại hay chữ đè nhau; các ảnh minh họa (`Symbolbild`, `Simulation: NASA SVS, 2013`) đều gắn nhãn đầy đủ; 18,25 giây cuối (`05:38–05:56`) hoàn toàn trống chữ cho màn hình kết YouTube.

### 3 điểm yếu
1. **Còn lọt 2 khung rác tư liệu ở điểm cắt**: Khung lóe trắng tại `01:35` (ngay cao trào TEI) và khung che ống kính màu xanh rêu tại `04:45` làm giảm độ chỉn chu của bản cuối.
2. **Lặp tư liệu ở Chương 9**: Cảnh tàu `USS Yorktown` (`04:44–04:49`) lặp nguyên cảnh ở `04:05–04:10`, và cảnh khoang tàu (`04:25–04:32`) lặp cùng góc quay ở `03:35–03:42`.
3. **Nhịp đầu Chương 7 hơi chùng và lỗi trình bày màn hình nguồn**: Hai cảnh bề mặt Mặt Trăng dài 18 giây (`00:27–00:44`) và 15 giây (`00:45–00:59`) hơi đều tay; màn hình nguồn ở `05:32–05:37` bị lặp tiêu đề `QUELLEN` và lặp dòng cứng nhắc.

### Thang điểm (Bản cuối – 100 điểm)

| Mục | Tối đa | Điểm | Nhận xét ngắn |
|---|---:|---:|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 17 | Nhịp kịch tính tốt; trừ 3 điểm do hai cảnh Mặt Trăng vượt 12 giây (`00:27–00:44`, `00:45–00:59`). |
| Hình khớp lời, không lặp cảnh | 20 | 14 | Trừ 6 điểm do 2 khung rác (`01:35`, `04:45`), lặp cảnh `USS Yorktown` và gần trùng cảnh khoang tàu. |
| Âm thanh tổng thể | 15 | 15 | Cân bằng giọng–nhạc–tiếng gốc sạch, không lấn giọng, tắt nhạc đúng lúc. |
| Đúng thời đại, nhãn đúng | 15 | 14 | Đúng thời đại, nhãn đầy đủ; trừ 1 điểm nhỏ do thiếu nhãn neo Apollo 8 ở `04:25` và dấu gạch ngang phụ đề `o05`. |
| Lời hứa của tiêu đề và thumbnail được trả | 15 | 15 | Trả trọn cao trào TEI sau lưng Mặt Trăng và khóa ý *„Rettungsboot“* ở Chương 9. |
| Giọng đọc đúng | 10 | 9 | Phát âm chuẩn, nhất quán tên riêng, số và năm; trừ 1 điểm nhẹ do ngữ điệu 2 câu hỏi hơi ngang. |
| Màn hình nguồn có; 15-20 giây cuối trống | 5 | 4 | Có màn hình nguồn và 18 giây cuối trống sạch; trừ 1 điểm do lặp chữ `QUELLEN` và lặp cụm từ. |
| **Tổng** | **100** | **88** | **Không có lỗi nặng.** |

KẾT LUẬN: ĐẠT; ĐIỂM: 88; LỖI NẶNG: 0
