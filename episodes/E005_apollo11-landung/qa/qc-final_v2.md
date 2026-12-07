Đã xem toàn bộ hình ảnh [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-184402/part_1/video.mp4) (00:00–07:14, 480p) và nghe toàn bộ âm thanh trộn [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-184402/part_1/audio.mp3) của **E005 – đoạn 1/3** (Prolog, *Der Graben*, *Abstieg*, và phần đầu *Die falsche Entscheidung*), đối chiếu kịch bản, phiếu lời hứa, metadata và sổ phát âm đã duyệt.

### Kiểm tra nhanh các điều kiện bắt buộc (đoạn 1/3)
- **Mở đầu & nhịp cắt**: Đặt thẳng vào giữa cảnh hạ cánh 16mm từ cửa sổ Eagle (00:00), chạm khán giả Đức ngay 00:04 (*„In Deutschland ist es kurz nach neun Uhr abends“*), lần chuyển cảnh đầu ở **00:07** (đạt khung 5–8 s), không cảnh nào dưới 1 s hoặc quá 3 cảnh dưới 2 s liền nhau. Số liệu tiêu đề (*„26 Jahre alt“*) xuất hiện ở 00:50 (trong 60 s đầu). Có sa bàn có chiều sâu trước 2:00 (bảng DSKY 00:17–00:31 và sa bàn quỹ đạo hạ cánh `PDI` / `1202` / `WEST CRATER` / `TREIBSTOFF` ở 01:11–01:22).
- **Sàn tư liệu thật riêng của tập** (6 phút đầu ≥ 55%, mỗi đoạn 6 phút sau ≥ 50%): Ước tính trong 6 phút đầu đạt khoảng **60%** (~216/360 s gồm phim 16mm và ảnh gốc đúng sự kiện có chuyển động camera); đoạn 06:00–07:14 đạt khoảng **53%** (~39/74 s). Đạt sàn riêng.
- **Chú thích hình khó hiểu**: Mục duy nhất thuộc đoạn 1/3 ở **05:32–05:35** (`Armstrong im LM-Simulator · Juni 1969`) hiện đúng sự thật, cần thiết (tránh nhầm với lúc hạ cánh thật), 1 dòng Mono góc dưới trái mờ vào/ra ~3,5 s chuẩn phim tài liệu, đọc rõ ở 480p, không phải hình đứng thay.
- **Minh bạch AI, credit, logo R, mốc chương**: Không có bất kỳ câu/nhãn báo AI, nhãn `Symbolbild`, hay chữ nguồn/credit/giấy phép nào trên hình. Logo R hiện liên tục góc phải trên từ 00:00 đến 07:14. Các mốc chương (*Der Graben* 01:28, *Abstieg* 03:11, *Die falsche Entscheidung* 05:23) khớp chính xác `metadata.md`, không ghi chữ `KAPITEL` hay số chương. Vùng trống 15–20 s cuối kiểm ở đoạn 3/3.
- **Giọng đọc & tiếng gốc**: Mọi tên riêng (Steve Bales, Jack Garman, Gene Kranz, Charlie Duke, Richard Koos, Ottumwa, Iowa, Eagle, GUIDO, Trench, Capcom...) đọc nhất quán và đúng `qa/lexicon_ok.md`; số, ngày, năm tiếng Đức chuẩn; không lỗi nuốt chữ hay âm thanh hỏng. Nhạc nền tắt sạch ở cả 2 đoạn tiếng gốc (`o01` 00:36, `o10` 04:06), phụ đề tối đa 2 dòng, không ngoặc kép, tên người nói đúng luật.

---

### Bảng lỗi

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 01:47–01:56, 02:19–02:28, 05:47–06:04 | Nhẹ | **Lặp ảnh tư liệu 3 lần**: Cùng một bức ảnh bàn điều khiển Mission Control (2 màn hình xanh, lá cờ Mỹ phía sau) được dùng liên tiếp ở 01:47 (toàn màn hình), 02:19 (khung phải `KONTROLLRAUM`, chỉ cách 23 s) và 05:47 (khung phải sơ đồ `SIMULATOR` / `KONTROLLRAUM`). | Thay ảnh bàn điều khiển ở cảnh 02:19–02:28 hoặc 05:47–06:04 bằng một góc quay/ảnh phòng điều khiển khác của Apollo 11; bổ sung đường nối tín hiệu từ ô `NEBENRÄUME` sang `KONTROLLRAUM` ở 02:24–02:28 để khớp lời *„eigene Leitung“*. |
| 04:06–04:08 | Nhẹ | **Tiếng gốc người có tên không thấy người đó**: Đoạn tiếng gốc `o10` của Charlie Duke phát trên nền cảnh cửa sổ tàu Eagle thay vì hình Charlie Duke / phòng điều khiển Houston (theo `visual-policy.md`, trừ khi đã khai lý do). | Nếu chưa khai lý do trong kịch bản/EDL, thay 3 s đầu khối `o10` bằng ảnh Charlie Duke ở bàn Capcom (từ kho tư liệu đã có) hoặc cảnh phòng điều khiển Houston. |
| 04:14–04:35 | Nhẹ | **Đoạn 22 s cắt nhảy lặp cùng một góc cửa sổ**: 5 lần cắt nhảy liên tiếp trong cùng một khung cửa sổ tàu Eagle (04:14, 04:19, 04:24, 04:29, 04:31) gây cảm giác đơn điệu và hơi giật ở điểm nối. | Chèn 1 cảnh chuyển (bản đồ mục tiêu/quãng đường vượt *„rund sechseinhalb Kilometer weiter“* hoặc góc phòng điều khiển) vào khoảng 04:22–04:30 để ngắt chuỗi cắt nhảy cùng khung hình. |
| 04:53–04:55 | Nhẹ | **Lặp đoạn tư liệu**: Cảnh Trái Đất trên đường chân trời Mặt Trăng ở 04:53–04:55 lặp lại đúng đoạn phim vừa dùng ở 03:53–03:57 (cách nhau 1 phút). | Đổi cảnh 04:53–04:55 sang một cảnh phòng điều khiển Houston (*„Ja, kommt die Antwort“*) để vừa tránh lặp clip vừa khớp lời đáp từ mặt đất. |
| 04:57–05:08 | Nhẹ | **Lỗi lớp đồ họa DSKY**: Ở 04:56 bảng DSKY hiện đầy đủ nhãn `CMPTR ACTY`, `VERB`, `PROG`, `NOUN`, nhưng từ 04:57 một khung chữ nhật màu xám đậm đột ngột đè lên che mất toàn bộ các nhãn này ở nửa trên bên phải, khiến `05 09` và `01202` nổi trống trải trên nền xám (kém chỉn chu hơn hẳn bản DSKY ở 00:17–00:31). | Sửa lớp hiển thị số trên cảnh DSKY ở 04:56–05:08 dùng lại đúng mặt nạ hiển thị 7 đoạn gọn gàng như cảnh DSKY đầu tập (00:17–00:31), không để khối xám che mất nhãn `CMPTR ACTY` / `VERB` / `NOUN`. |
| 06:19 | Nhẹ | **Nhỏ – chưa đồng nhất định dạng ngày**: Cảnh thẻ `ÜBUNG · 5.7.1969` viết số tháng (`5.7.1969`), trong khi ở 01:02 và 05:18 viết chữ (`5. JULI 1969`). | Sửa chữ trên cảnh 06:19 thành `ÜBUNG · 5. JULI 1969` cho đồng bộ toàn tập. |
| 06:23–06:37 | Nhẹ | **Chùng nhịp & lặp hình cắt nền lệch tông (15 s)**: Giữ nguyên hình cắt nền Steve Bales cười tươi đứng một mình trên lưới đen suốt 15 giây (lại vừa xuất hiện ngay trước đó ở 06:15–06:17), không có đồ họa bổ trợ trong lúc lời kể cuộc họp kiểm điểm căng thẳng (*„Du hattest zwei Hinweise...“*). | Cắt đôi đoạn 06:23–06:37: sau 3–4 s chuyển sang sơ đồ trực quan 2 chỉ báo máy tính bình thường (*„Beide Computer an Bord zeigten normale Werte“*) hoặc cảnh phòng điều khiển/bảng thông số để giữ nhịp và tránh lệch cảm xúc với ảnh cười. |
| 06:59–07:03 | Nhẹ | **Hụt năng lượng hình ảnh**: Đang là phim màu 16mm cận mặt Gene Kranz rất sống động (06:52–06:58), đến câu mệnh lệnh đinh của ông lại cắt sang hình cắt nền đen trắng đứng yên trên lưới tối không có chữ hay điểm nhấn. | Giữ tiếp cảnh phim 16mm Gene Kranz/phòng điều khiển hoặc thêm điểm nhấn đồ họa nhẹ khi đọc câu trích của Kranz. |
| 07:08–07:09 | Nhẹ | **Khung đồ họa trống cắt sớm**: Trên nền minh họa bàn làm việc, hộp mờ `ALARMCODES` hiện ra với phần thân đen trống hoàn toàn rồi cắt sang sơ đồ DSKY ở 07:10 trước khi có nội dung bên trong. | Điền vài mã báo động chạy nhanh vào trong khung `ALARMCODES` hoặc bỏ khung chữ nhật trống này, chỉ giữ hình bàn tài liệu rồi chuyển thẳng sang sơ đồ 07:10. |

---

### 3 điểm mạnh
1. **Mở đầu kéo người xem cực tốt**: Đặt ngay vào góc nhìn cửa sổ tàu Eagle, có góc chạm DACH ở giây 4, chuyển cảnh đầu đúng giây 7, lồng tiếng gốc báo động 1202 ở giây 36, cài mốc *„26 Jahre alt“* ở giây 50 và sa bàn tổng quan 12 phút hạ cánh rất rõ ở 01:11–01:22.
2. **Trộn âm và giọng đọc rất sạch**: Giọng Konrad phát âm đúng toàn bộ tên riêng và số liệu theo `qa/lexicon_ok.md`; nhạc nền nâng nhịp tốt, không lấn giọng và ngắt sạch ở các đoạn tiếng gốc.
3. **Tuân thủ luật kênh tốt**: Chú thích hình khó hiểu ở 05:32 (`Armstrong im LM-Simulator · Juni 1969`) và phụ đề tiếng gốc (`o01`, `o10`) chuẩn phong cách phim tài liệu; không lọt nhãn AI, credit hay sai thời đại; sơ đồ dây chuyền quyết định (`GARMAN — BALES — KRANZ — DUKE` ở 03:00 và gọi ngược lại ở 05:09) dễ hiểu, thông minh.

### 3 điểm yếu
1. **Một số đoạn đồ họa cắt nền quá dài và lặp**: Đặc biệt là 15 giây hình cắt nền Steve Bales cười đứng trống ở 06:23–06:37 và 18 giây sơ đồ ít chuyển động ở 05:47–06:04 gây chùng nhịp.
2. **Tái sử dụng tư liệu gần nhau**: Lặp ảnh bàn điều khiển Mission Control 3 lần (01:47, 02:19, 05:47), lặp clip Trái Đất mọc (03:53 & 04:53), và 22 giây cắt nhảy trong cùng một khung cửa sổ Eagle (04:14–04:35).
3. **Vài hạt sạn hoàn thiện đồ họa**: Khung xám che mất nhãn `VERB`/`NOUN`/`CMPTR ACTY` trên DSKY ở 04:57–05:08 và hộp `ALARMCODES` trống ở 07:08–07:09.

---

### Bảng điểm (docs/qc-checklist.md – Bản cuối)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 17 | 20 | Mở đầu rất tốt; trừ điểm đoạn chùng 15 s ở 06:23–06:37, 22 s cùng góc cửa sổ 04:14–04:35, sơ đồ thưa 05:47–06:04 |
| Hình khớp lời, không lặp cảnh | 15 | 20 | Đạt sàn tư liệu thật riêng; trừ điểm lỗi lớp xám DSKY (04:57), lặp ảnh bàn điều khiển 3 lần, lặp clip Trái Đất (04:53), O-TON Duke không hiện hình người nói (04:06), hộp `ALARMCODES` trống (07:08) |
| Âm thanh tổng thể | 15 | 15 | Cân bằng tốt, nhạc ngắt sạch ở tiếng gốc, SFX tiết chế |
| Đúng thời đại, nhãn và chú thích đúng | 15 | 15 | Đúng thời đại 1969, chú thích 05:32 và phụ đề O-TON chuẩn luật, logo R liên tục |
| Lời hứa của tiêu đề và thumbnail được trả | 15 | 15 | Khớp chặt tiêu đề (*26-Jährige*, *Alarm*, *Go*) và cả 2 phương án thumbnail |
| Giọng đọc đúng | 10 | 10 | Chuẩn tiếng Đức, khớp hoàn toàn `qa/lexicon_ok.md`, ngữ điệu tự nhiên |
| 15-20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5 | 5 | Sạch credit/nguồn trên hình (phần 15–20 s cuối kiểm ở đoạn 3/3) |
| **Tổng** | **92** | **100** | |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0

---

Đã xem và nghe đầy đủ toàn bộ 07:14 (`434,39 s`, 854×480p, 30 fps) của [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-184402/part_2/video.mp4) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-184402/part_2/audio.mp3) (đoạn 2/3, tương ứng khoảng mốc 07:14–14:29 của cả tập: cuối chương *Die falsche Entscheidung*, trọn *Zwölfhundertzwei*, *Same Type*, *Das Geröllfeld* và nửa đầu *Sechzig Sekunden*). Phần mở đầu 60 giây đầu thuộc đoạn 1/3 và vùng màn hình kết 15–20 giây cuối thuộc đoạn 3/3 nên không đánh giá trong đoạn này.

### Kiểm tra nhanh các luật bắt buộc trong đoạn 2/3
- **Tỉ lệ tư liệu thật**: ước ~68–70% thời lượng đoạn (phim 16mm cửa sổ LM, Saturn V, Mission Control, Trái Đất, ảnh gốc DSKY/Duke/LRO có chuyển động camera; đồ họa/sa bàn/cắt nền ~30%, khối minh họa liền dài nhất ~27 s ở `00:57–01:23` ≤ 30 s) — **ĐẠT** sàn riêng của tập (≥ 50% mỗi đoạn 6 phút sau).
- **Chú thích hình khó hiểu (`11:48.6 s273` → `04:34` trong đoạn)**: `West Crater von oben · 2009` (miệng hố West nhìn từ trên cao · 2009) — đúng sự thật, cần thiết để tách ảnh LRO 2009 với năm kể 1969, kiểu phim tài liệu (một dòng Mono góc dưới trái, mờ vào/ra ~3,5 s), không giống slide — **ĐẠT**.
- **Logo R**: hiện liên tục ở góc phải trên xuyên suốt từ `00:00` tới `07:14`, không bị chữ đè — **ĐẠT**.
- **Không nhãn AI, không chữ nguồn/credit/giấy phép, không chữ "KAPITEL"**: sạch hoàn toàn ở mọi khung — **ĐẠT**.
- **Tiếng gốc & phụ đề (`o02`–`o06`)**: nhạc cắt sạch trước/trong mọi tiếng gốc; phụ đề tối đa 2 dòng, không ngoặc kép, dịch chuẩn (quy đổi hệ mét hợp lý ở `o06`), tên người nói + năm đọc rõ ở 480p và đúng luật xuất hiện lại — **ĐẠT**.
- **Giọng đọc Konrad**: rõ, đều, ngữ điệu tự nhiên; mọi tên riêng và cụm đã duyệt trong `qa/lexicon_ok.md` (gồm cả `Nun hat Armstrong einen Platz` ở `06:49`, `Same type`, `West Crater`, `MIT`, `Margaret Hamilton`, `Bales`, `Garman`, `Aldrin`, `Duke`) đều khớp — **ĐẠT**.

### Bảng lỗi phát hiện

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| `01:46–01:50` | Nhẹ | Ảnh nhóm 5 kiểm soát viên cười, tạo dáng nhìn thẳng máy ảnh đặt dưới câu căng thẳng *"Die übrigen Daten sehen gut aus. Die Fähre fliegt stabil."* (Các dữ liệu còn lại trông ổn. Tàu bay ổn định) làm lệch không khí trực chiến trong phòng điều khiển. | Đổi cảnh ảnh này (chương *Zwölfhundertzwei*, đoạn trước khi Bales hô Go) sang phim/ảnh kiểm soát viên đang tập trung theo dõi màn hình dữ liệu tại bảng điều khiển. |
| `02:58–03:02` & `03:34–03:46` | Nhẹ | Trùng lặp khoảnh khắc quay vòng (pitch-over) trên phim 16mm cửa sổ LM giữa `02:58–03:02` và `03:37–03:41`; đồng thời cảnh `03:34–03:46` dài ~13 s (vượt ngưỡng 12 s) với khoảng 7 s đầu khung hình phần lớn là khoảng tối đen. | Thay clip `02:58–03:02` (đoạn giảm lực đẩy động cơ ở phút 6:25) bằng phân đoạn phim 16mm bề mặt sáng khác hoặc cảnh phòng điều khiển; cắt bớt ~3–4 s đầu tối đen của clip `03:34–03:46` hoặc xen thêm 1 cảnh chuyển. |
| `04:34–04:42` & `05:44–05:47` | Nhẹ | Ảnh vệ tinh LRO (2009) xóa nhãn gốc chưa sạch: lộ vết bôi mờ chữ nhật khá rõ ở góc trên trái ngay phía trên chữ `EAGLE` (`05:44–05:47`) và hai mảng xám mờ ở góc dưới phải (`04:34–04:42`). | Dùng ảnh LRO gốc không nhãn (bản clean của NASA/ASU) hoặc chấm sửa (inpaint) lại vùng vết mờ ở góc trên trái và góc dưới phải trước khi gắn lớp đồ họa `EAGLE` / `WEST CRATER`. |
| `04:58–05:15` (trong chuỗi `04:43–05:43`) | Nhẹ | Một cảnh phim 16mm liên tục kéo dài ~18 s (`04:58–05:15`, vượt mốc 12 s gây chùng) trên nền mặt trăng sáng lóa ít chi tiết, nằm trong chuỗi tròn 60 giây (`04:43–05:43`) chỉ dùng duy nhất một góc máy cửa sổ LM khi lời kể chuyển từ bãi đá West Crater sang việc Armstrong giành lái tay và bay 64 km/h. | Tách cảnh `04:58–05:15` thành 2–3 cú cắt ngắn hơn (≤ 10 s); xen 1 cảnh minh họa/sa bàn ngắn thể hiện tư thế giữ thẳng tàu vượt miệng hố (64 km/h) hoặc cảnh Armstrong/phòng điều khiển để phá nhịp đơn điệu trong chuỗi 1 phút này. |
| `05:48–06:04` | Nhẹ | Đồ họa bảng DSKY đứng trên màn hình ~16–17 s với các ô số hiển thị tối đen hoàn toàn ngay khi lời kể nhấn mạnh Aldrin đọc liên tục các con số như máy đếm nhịp (*Höhe, Sinkrate, Vorwärtsgeschwindigkeit* — độ cao, tốc độ hạ, tốc độ tiến); 7 s cuối (`05:58–06:04`) hình đứng im không biến đổi. | Cho các ô số trên DSKY nhảy số giả lập theo nhịp đếm hoặc rút ngắn cảnh đồ họa xuống ~8–10 s rồi cắt sớm sang cảnh phòng điều khiển / cửa sổ LM ở câu *"Lass sie sanft runter"*. |
| `06:05–06:09` | Nhẹ | Phim màu Mission Control tỉ lệ 4:3 chưa phóng cắt kín khung 16:9, để lộ hai dải nền lưới tối dọc hai bên mép trái và phải khung hình. | Phóng/cắt (scale/crop) cảnh phim màu Mission Control `06:05–06:09` lấp đầy khung 16:9 để bỏ hai dải viền dọc hai mép. |

### 3 điểm mạnh
1. **Đồ họa giải thích kỹ thuật xuất sắc**: Khối minh họa bộ nhớ lõi (`00:57–01:23`, `KEIN FACH FREI` → `NEUSTART`), nhịp tính `1,0 s` so với `1,5 s` (`02:45–02:50`), chuỗi lệnh `GARMAN → BALES → KRANZ → DUKE` và tín hiệu `HOUSTON → EAGLE` (`04:05–04:09`) biến cơ chế báo động 1202/1201 thành hình ảnh trực quan, dễ hiểu ngay lập tức.
2. **Trộn âm và xử lý tiếng gốc mẫu mực**: Nhạc nền giữ mức vừa phải dưới giọng Konrad, đẩy kịch tính rất khéo từ *Das Geröllfeld* sang *Sechzig Sekunden*, ngắt hoàn toàn và mượt ở cả 5 đoạn tiếng gốc (`o02`–`o06`) kèm phụ đề 2 dòng chuẩn xác, dễ đọc ở 480p.
3. **Kỷ luật luật kênh và giọng đọc rất cao**: Giọng Konrad ổn định, chuẩn xác tuyệt đối theo danh sách tên đã duyệt; chú thích thời điểm `West Crater von oben · 2009` đúng chuẩn phim tài liệu; sạch hoàn toàn nhãn AI, chữ nguồn/credit và logo R giữ đều mọi khung.

### 3 điểm yếu
1. **Chùng nhịp hình ở giữa *Das Geröllfeld***: Đoạn `04:43–05:43` kéo dài trọn 1 phút chỉ với một góc máy 16mm cửa sổ LM, trong đó riêng cảnh `04:58–05:15` kéo dài 18 s sáng lóa, dễ gây mỏi mắt.
2. **Lỗi hoàn thiện kỹ thuật nhỏ trên hình tư liệu**: Phim màu 4:3 phòng điều khiển (`06:05–06:09`) còn dải nền tối dọc hai mép; ảnh LRO (`05:44–05:47`, `04:34`) còn lộ vết bôi mờ chữ gốc; clip pitch-over hơi lặp giữa `02:58` và `03:37`.
3. **Một vài khung tĩnh kéo dài hoặc hơi lệch sắc thái**: Đồ họa DSKY (`05:48–06:04`) dài ~16 s nhưng không chạy số trên màn hình hiển thị; ảnh 5 kiểm soát viên cười tạo dáng (`01:46–01:50`) hơi phá không khí căng thẳng của ca hạ cánh.

### Chấm điểm (Thang `docs/qc-checklist.md` – Bản cuối)
| Mục | Điểm |
|---|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 16 / 20 |
| Hình khớp lời, không lặp cảnh | 16 / 20 |
| Âm thanh tổng thể | 15 / 15 |
| Đúng thời đại, nhãn và chú thích đúng | 15 / 15 |
| Lời hứa của tiêu đề và thumbnail được trả | 15 / 15 |
| Giọng đọc đúng | 10 / 10 |
| 15-20 giây cuối trống (thuộc đoạn 3/3); không chữ nguồn, credit, giấy phép trên hình | 5 / 5 |
| **Tổng** | **92 / 100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0

---

### Báo cáo duyệt bản cuối (`qc-final`) – E005, đoạn 3/3 (`video.mp4` 480p & `audio.mp3`, 07:14)

**Xác nhận xem/nghe trực tiếp:** Đã xem toàn bộ 07:14 của `video.mp4` (854×480, 30 fps; tương ứng mốc ~14:29–21:43 của cả tập) và nghe toàn bộ 07:14 của `audio.mp3`. Các mốc chương khớp `goi-dang/metadata.md` (`Der Schalter` ở 01:38 ≈ 16:07, `Der Nebenraum` ở 04:04 ≈ 18:32, `Stop, Wait, Go` ở 05:23 ≈ 19:51). Logo R hiện liên tục từ khung đầu đến khung cuối; 20 giây cuối (`06:54–07:14`) trống chữ hoàn toàn; không có nhãn báo AI, không có chữ nguồn/credit/giấy phép, không có chữ `KAPITEL`. Tỉ lệ tư liệu thật trong đoạn đạt khoảng ~58–60%, vượt sàn riêng 50% của tập E005; khối đồ họa/minh họa dài nhất ~24 giây (`01:14–01:37`, trong giới hạn 30 giây).

---

### Bảng lỗi phát hiện

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 05:45–05:49 (mốc tập 20:14, `s239`) | Nhẹ | Chú thích `Steve Bales · August 1969` dùng màu chữ xám rất tối trên nền lưới đen, gần như không đọc được ở 480p trên điện thoại; đồng thời bị dư thừa (không phải hình khó hiểu hay lần xuất hiện đầu vì ảnh Steve Bales này đã hiện ở 04:20 và ngay trước đó ở 05:37). | Gỡ chú thích khỏi cảnh `s239`; nếu vẫn muốn giữ để báo mốc tháng 8/1969 thì đổi sang chữ trắng có nền mờ tối đồng bộ với `s379` (06:25). |
| 03:17–03:20 (mốc tập 17:46, `s069`) | Nhẹ | Chú thích `Training der Apollo-11-Crew · Juni 1969` dùng chữ đen không có nền/bóng đổ tối, khiến đoạn `Apollo-11-Crew` cắt qua vùng tối giữa Collins và Armstrong bị chìm, độ tương phản kém ở 480p (nội dung sự thật đúng). | Đổi kiểu chữ chú thích cảnh `s069` sang chữ trắng kèm nền/bóng tối mảnh giống `s379` (06:25) để đọc rõ toàn dòng. |
| 05:37–05:41 & 05:45–05:50 | Nhẹ | Lặp cùng một ảnh chân dung Steve Bales trong vòng 4 giây (bản đầy khung ở 05:37 rồi bản vignette tối ở 05:45, chưa kể đã dùng ở 04:20); riêng bản ở 05:37–05:41 bị cháy sáng gắt và lộ các mảng đốm đen loang trên nền trắng. | Thay cảnh `05:37–05:41` (đoạn „Dann holt er Steve Bales nach vorn…“) bằng cảnh phòng điều khiển/đội ngũ NASA khác, hoặc xử lý sạch nền trắng của ảnh Bales và đổi cảnh `05:45–05:50` để tránh lặp sát nhau. |
| 00:38–00:48, 01:09–01:13 & 03:37–03:41 | Nhẹ | Lặp cùng một ảnh đen trắng Charlie Duke (S69-39593) 3 lần trong đoạn 3/3, trong đó hai lần nguyên khung (`00:38–00:48` và `01:09–01:13`) chỉ cách nhau 21 giây (ngoài ra ảnh vignette Jack Garman cũng lặp 3 lần ở `01:51`, `04:15`, `06:21`). | Ở `01:09–01:13` (đoạn „Houston prüft die Daten. Dann kommt Dukes Ansage“), thay bằng clip tư liệu các điều phối viên kiểm tra màn hình dữ liệu tại Houston để tránh lặp ảnh Duke quá gần. |
| 00:16–00:24 & 01:18–01:37 | Nhẹ | Nhịp hình hơi tĩnh ở hai đoạn đồ họa: thẻ giờ `20:17 UTC · 21:17 MEZ` giữ tĩnh ~9 giây (`00:16–00:24`); cảnh sa bàn mô-đun LM `GEFRORENER TREIBSTOFF / DRUCK ↑` (`01:18–01:37`, ~20 giây) dùng lại đúng góc LM vừa hiện ở `00:59–01:08` và ít chuyển động. | Rút thẻ giờ `00:16–00:24` xuống 4–5 giây rồi cắt sang ảnh bề mặt Mặt Trăng/phòng điều khiển; ở `01:18–01:37` thêm một nhịp đẩy máy vào cụm đường ống hoặc xen 1 clip ngắn phòng điều khiển ở câu „Fast eine Stunde lang sorgen sich die Leute am Boden“. |
| 01:43–01:45 | Nhẹ | Hình khớp lời hơi lỏng: lời hỏi „im Kontrollzentrum will jetzt jeder wissen: Was war mit dem Computer los?“ nhưng hình cắt sang cảnh cửa sổ tàu nhìn Mặt Trăng (góc quay 16mm cửa sổ LM cũng xuất hiện khá dày trong đoạn 3/3). | Đổi cảnh `01:43–01:45` sang cảnh phòng điều khiển Houston hoặc cận bàn phím DSKY/màn hình dữ liệu. |
| 05:23–05:36 | Nhẹ | Đồ họa mở chương `Stop, Wait, Go` (bàn tiệc vẽ nét hình học tối giản) hơi trừu tượng khi tên chương hiện lên và giữ tĩnh suốt 14 giây. | Rút ngắn đoạn đồ họa bàn tiệc còn ~7–8 giây hoặc làm rõ chi tiết hơn, sau đó cắt sớm sang tư liệu tổ bay/phòng điều khiển. |

---

### 3 điểm mạnh
1. **Âm thanh, giọng đọc và tiếng gốc (O-TON) rất mượt:** Giọng Konrad phát âm tiếng Đức tự nhiên, chuẩn số/giờ (`20 Uhr 17`, `21 Uhr 17`, `6400`, `400.000`) và khớp hoàn toàn `qa/lexicon_ok.md` (`Duke`, `Steve Bales`, `Garman`, `Richard Koos`, `Lynn Dunseith`, `Margaret Hamilton`). Nhạc nền nằm gọn dưới giọng, cắt sạch khi vào 3 đoạn O-TON (`Kontaktlicht`, `Tranquility Base`, `Roger, Twan…`) và dâng cảm xúc tốt ở đoạn kết; phụ đề tuân thủ đúng luật (≤ 2 dòng, không ngoặc kép, không lặp tên người nói ở khối 2).
2. **Giải thích kỹ thuật và gỡ huyền thoại cực kỳ sáng rõ:** Các đồ họa về lệch pha sóng sin `800 Hertz` (`02:22–02:36`), mũi tên quay trên đĩa `Rendezvous-Radar` (`02:42–02:47`), thanh `13 % Rechenzeit` (`02:48–02:57`), thanh nhiên liệu `≈ 45 Sekunden übrig / Reserve Abbruch` (`03:53–03:58`) và hộp `Kontrollraum – Nebenraum / Tonband` (`05:06–05:15`) giúp người xem hiểu ngay nguyên nhân gốc rễ và trả trọn lời hứa của tiêu đề lẫn cả 2 phương án thumbnail.
3. **Tư liệu đúng thời đại, cái kết giàu cảm xúc và đúng chuẩn kỹ thuật cuối tập:** Ảnh `LM-1` (1967), ảnh mô-đun bộ nhớ AGC, ảnh `Margaret Hamilton · MIT, 1969` (chú thích rõ nét, đúng kiểu phim tài liệu), cảnh bước chân trên thang của Armstrong và 20 giây cuối (`06:54–07:14`) trống chữ hoàn toàn, sạch nguồn/credit/AI, giữ liên tục logo R.

### 3 điểm yếu
1. **Lỗi độ tương phản trên 2/3 chú thích hình khó hiểu:** Chú thích `Steve Bales · August 1969` (`05:45`) bị chữ xám tối trên nền đen gần như không đọc được ở 480p (lại đặt ở lần lặp thứ 3 của ảnh); chú thích `Training der Apollo-11-Crew · Juni 1969` (`03:17`) dùng chữ đen không nền bị chìm ở đoạn giữa.
2. **Lặp ảnh chân dung khá dày:** Ảnh Charlie Duke (`00:38`, `01:09`, `03:37`), ảnh Steve Bales (`04:20`, `05:37`, `05:45` — trong đó bản `05:37` cháy sáng và có vết đốm nền) và ảnh Jack Garman (`01:51`, `04:15`, `06:21`) lặp lại nhiều lần trong 7 phút cuối.
3. **Một vài cảnh đồ họa kéo hơi dài và tĩnh:** Thẻ giờ `20:17 UTC` (9 giây), sơ đồ `GEFRORENER TREIBSTOFF` (20 giây, dùng lại góc LM ngay sau `NOTSTART`) và sơ đồ bàn tiệc mở chương `Stop, Wait, Go` (14 giây) tạo vài nhịp hơi chùng nhẹ.

---

### Bảng điểm chi tiết (thang `docs/qc-checklist.md` – Bản cuối)

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 17 | Cao trào và kết mạnh; trừ nhẹ 3 đoạn đồ họa hơi tĩnh (`00:16`, `01:18`, `05:23`). |
| Hình khớp lời, không lặp cảnh | 20 | 15 | Khớp kỹ thuật tốt; trừ điểm lặp ảnh Duke/Bales/Garman gần nhau, nền bẩn ảnh Bales `05:37` và cảnh `01:43` hơi lỏng. |
| Âm thanh tổng thể | 15 | 15 | Trộn cân bằng, nhạc tránh O-TON sạch, SFX tiết chế, kết mượt. |
| Đúng thời đại, nhãn và chú thích đúng | 15 | 12 | Tư liệu đúng thời đại, phụ đề & logo chuẩn; trừ điểm độ tương phản kém ở chú thích `s239` (05:45) và `s069` (03:17), chú thích `s239` dư. |
| Lời hứa của tiêu đề và thumbnail được trả | 15 | 15 | Trả trọn câu chuyện người 26 tuổi nói „Go“, nguyên nhân 1202, nỗ lực tập thể phòng sau và trích dẫn Nixon. |
| Giọng đọc đúng | 10 | 10 | Không lỗi đọc tên, số, năm hay vỡ tiếng; khớp `qa/lexicon_ok.md`. |
| 15-20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5 | 5 | 20 giây cuối (`06:54–07:14`) trống chữ hoàn toàn; không chữ nguồn/credit/AI. |
| **Tổng cộng** | **100** | **89** | **0 lỗi nặng** |

KẾT LUẬN: ĐẠT; ĐIỂM: 89; LỖI NẶNG: 0
