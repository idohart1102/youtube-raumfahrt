Báo cáo duyệt bản cuối (**qc-final**, đoạn **1/3**: `00:00–05:08`, đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-final_20261207-004540/part_1/video.mp4) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-final_20261207-004540/part_1/audio.mp3)).

### Kiểm tra nhanh các điều kiện bắt buộc đoạn 1/3
- **Mở đầu & nhịp cắt**: Câu mở đặt người xem ngay giữa cảnh tháng 12/1993 (*„Dezember 1993, fast 600 Kilometer über der Erde…“*); cảnh mở là tấm pin mặt trời trên nền Trái Đất xanh nổi bật; lần chuyển cảnh đầu ở ~`00:05` (đúng khung 5–8 giây); không thấy chuỗi quá 3 cảnh dưới 2 giây liên tiếp.
- **Tỷ lệ tư liệu thật**: Tư liệu thật chiếm ~77,5–81% thời lượng đoạn 1/3 (đạt mức ≥ 75%); khối minh họa liền dài nhất ~24 giây (`04:05–04:29`, dưới ngưỡng 30 giây).
- **Logo R, chữ nguồn & AI**: Logo R góc phải trên hiện liên tục từ `00:00` tới `05:08`, không bị chữ đè. Không có chữ nguồn, credit, giấy phép, nhãn `Symbolbild`, `KAPITEL` hay bất kỳ câu/nhãn báo AI nào trong hình và lời.
- **Chú thích hình khó hiểu trong đoạn 1/3**:
  - `03:11` (`p036`): *„Licht vom Spiegelrand trifft neben dem Brennpunkt der Mitte“* — đúng sự thật, đúng kiểu phim tài liệu 1 dòng Mono góc dưới trái, mờ vào/ra gọn, không đè thanh số liệu `70 % / 15 %`; tuy nhiên gần lặp lại lời đang đọc trên cảnh sơ đồ đã tự rõ (ghi lỗi nhẹ bên dưới).
  - `04:05` (`p149`): *„Prüfgerät für Hubbles Hauptspiegel, Perkin-Elmer 1981“* — **ĐẠT** (đúng sự thật, cần thiết để neo bối cảnh 1981 cho sơ đồ máy đo, không kiểu slide).
- **Mốc chương & metadata**: `0:00 Prolog`, `1:05 Erstes Licht`, `3:36 Ein Fleck schwarzer Farbe` khớp chính xác từng giây với `goi-dang/metadata.md`. (Vùng trống 15–20 giây cuối thuộc đoạn 3/3, không nằm trong phạm vi đoạn 1/3).

---

### Bảng lỗi

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| `03:23–03:25` | Nhẹ | **Lặp cảnh tư liệu và khớp lời yếu**: Đoạn Hubble trên tay máy ở `03:23–03:25` trùng nguyên đoạn tư liệu đã dùng ở `02:28–02:31` (cách chưa đầy 1 phút, lỗi lặp đoạn #16). Đồng thời lời lúc này đang nói *„Der Rest bildet einen Lichthof drumherum“* (quầng sáng bao quanh sao) nhưng hình lại là thân tàu Hubble. | Thay cảnh `03:23–03:25` bằng ảnh tư liệu thật về ngôi sao nhòe có quầng sáng do Hubble chụp năm 1990 (hoặc nối tiếp 2–3 giây minh họa quầng sáng từ sa bàn `p036`). |
| `02:37–03:01` | Nhẹ | **Nhịp chùng trước tiếng gốc `o01`**: Suốt 24 giây (tổng 33 giây nếu tính cả `o01` tới `03:10`), hình chỉ cắt qua lại 5 lần giữa hai cảnh người nói câm trên nền xanh buổi họp báo. Đoạn lời mô tả hình ảnh *„Um jeden Stern liegt ein matter Schleier… aber der Schleier bleibt“* (`02:45–02:56`) thiếu hình minh họa sao nhòe. | Chèn 1–2 cảnh ảnh tư liệu thật về sao mờ của Hubble năm 1990 vào khoảng `02:45–02:56`, sau đó mới cắt về Douglas Broome ở `02:57` để dẫn vào tiếng gốc `o01`. |
| `03:10` | Nhẹ | **Đuôi tiếng gốc `o01` bị cắt hơi cụt**: Cuối câu tiếng Anh của Douglas Broome (*„…in the optical telescope system optics“*) bị cắt ngay giữa từ cuối (*„op–“*), nghe hơi gấp khi chuyển sang sa bàn `03:11`. | Nới đuôi clip tiếng gốc `o01` thêm ~0,3–0,5 giây để trọn từ *„optics“* (hoặc cắt gọn sau *„present in the optics“* kèm fade-out ngắn 50–100 ms). |
| `03:11–03:14` | Nhẹ | **Chú thích `p036` gần lặp lời đang đọc trên cảnh sơ đồ tự rõ**: Dòng *„Licht vom Spiegelrand trifft neben dem Brennpunkt der Mitte“* trùng sát ý câu thuyết minh ngay lúc đó (*„trifft das Licht vom Rand des Spiegels an einer anderen Stelle zusammen als das Licht aus der Mitte“*), trong khi các tia sáng đỏ/xanh trên sa bàn đã tự giải thích rõ. | Bỏ chú thích ở `p036` (hoặc đổi sang nhãn thuật ngữ cực ngắn không lặp lời như *„Sphärische Aberration · Hauptspiegel“* nếu muốn neo khái niệm vừa nghe ở `o01`). |
| `01:56` | Nhẹ | **Cảnh chuyển rất ngắn (~1 giây) gây giật nhẹ**: Giữa cảnh phòng sạch (`01:51–01:55`) và cảnh cận tấm pin mặt trời (`01:57–02:00`) có một đoạn rất ngắn (~1 giây) hiện viền Trái Đất trên nền đen không gắn rõ ý câu đang chuyển sang ESA. | Cắt bỏ đoạn đường chân trời tối ở `01:56`, nối trực tiếp cảnh phòng sạch sang cảnh tấm pin mặt trời của ESA (hoặc nới một trong hai cảnh kề bên thêm ~1 giây). |
| `00:49–00:56` & `04:22–04:29` | Nhẹ | **Minh họa trước 2:00 chưa có chiều sâu sa bàn; đuôi sơ đồ `p149` tĩnh hơi lâu**: Cảnh `00:49–00:56` (8 giây, trước mốc 2:00) mới là sơ đồ nét phẳng 2D (sa bàn có ảnh gương thật tách nền chỉ xuất hiện từ `03:11`). Ngoài ra, `04:22–04:29` đứng hình hoàn toàn ~7 giây cuối trong lúc lời nói thêm về miếng chêm (*„Unterlegscheiben“*). | Ở `00:49–00:56` có thể nâng cấp bằng asset gương thật cắt nền như `p036` để đạt độ sâu ngay trước 2:00; ở `04:26–04:29` thêm hoạt họa nhỏ cho chi tiết *Unterlegscheiben* hoặc cắt sớm 2–3 giây sang tư liệu phòng sạch mài gương. |

---

### 3 điểm mạnh
1. **Giọng đọc Konrad và trộn âm rất chắc tay**: Toàn bộ tên riêng, số thập phân và mốc năm theo tiếng Đức (*Loren Shriver, Nancy Grace Roman, ESA, Douglas Broome, Perkin-Elmer, Danbury, Connecticut, Lew Allen, Kodak, 2,2 Mikrometer, 1,3 Millimeter*) đều đọc chuẩn, nhất quán theo `qa/lexicon_ok.md`. Nhạc nền giữ nhịp tài liệu tốt, tắt sạch ở tiếng gốc `o01` (`03:02–03:10`) và ở điểm rẽ (`04:28–04:30`).
2. **Mở đầu cuốn hút, trả lời hứa tiêu đề sớm và trung thực**: Đưa khán giả vào ngay giữa cảnh thả cánh pin tháng 12/1993, làm rõ ngay trong 60 giây đầu rằng „blind“ (mù) nghĩa là ảnh sao bị nhòe chứ không mù hẳn, đồng thời gieo gọn hai con số cốt lõi `2,2 µm` và `1,3 mm`.
3. **Sa bàn quang học `03:11–03:22` chính xác và sạch mắt**: Dùng ảnh thật gương chính Hubble tách nền gọn (mép cắt sạch, không viền), vẽ đúng vật lý quang học của lỗi mép gương phẳng (tia sáng ở rìa hội tụ xa gương hơn tia ở tâm), thanh so sánh `geplant 70 %` / `erreicht 15 %` rõ nét ở độ phân giải 480p.

### 3 điểm yếu
1. **Lặp nguyên đoạn clip ở `03:23–03:25`** (trùng `02:28–02:31`) đúng chỗ cần minh họa quầng sáng sao (*Lichthof*), làm giảm hiệu quả thị giác ngay sau đoạn sa bàn hay.
2. **Đoạn dẫn trước tiếng gốc `o01` (`02:37–03:01`) hơi chùng** do cắt đi cắt lại quá lâu giữa hai người nói câm tại buổi họp báo mà không chèn ảnh tư liệu sao nhòe thực tế của Hubble năm 1990.
3. **Một vài điểm cắt và đồ họa nhỏ còn có thể trau chuốt hơn**: đuôi tiếng gốc `o01` (`03:10`) cắt hơi gấp giữa từ cuối, cảnh chuyển `01:56` lướt qua hơi đột ngột, và phần cuối sơ đồ `p149` (`04:22–04:29`) đứng hình tĩnh khoảng 7 giây.

---

### Bảng điểm (theo `docs/qc-checklist.md` — Bản cuối)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 17 / 20 | Mở đầu giữa cảnh rất tốt; trừ nhịp chùng ở `02:37–03:01`, đuôi `p149` tĩnh ~7s, nháy cảnh `01:56`. |
| Hình khớp lời, không lặp cảnh | 15 / 20 | Phần lớn khớp sát lời và giàu tư liệu gốc; trừ lỗi lặp clip `03:23–03:25`, thiếu ảnh sao mờ thật, minh họa trước 2:00 mới là 2D phẳng. |
| Âm thanh tổng thể | 14 / 15 | Nhạc nền và SFX cân đối, ngắt sạch cho O-Ton và điểm rẽ; trừ đuôi `o01` (`03:10`) cắt hơi cụt. |
| Đúng thời đại, nhãn và chú thích đúng | 14 / 15 | Đúng thời đại hoàn toàn, phụ đề `o01` và chú thích `p149` chuẩn; trừ chú thích `p036` hơi lặp lời trên sơ đồ đã tự rõ. |
| Lời hứa của tiêu đề và thumbnail được trả | 14 / 15 | Trả lời rõ „blind“, `2,2 µm`, cơ chế `1,3 mm` và gương Kodak; ghi chú nhỏ là tỷ lệ `70 % / 15 %` sang `03:17` (muộn hơn dự kiến trước `02:00` trong `promise.md`, nhưng bản chất „blind“ đã giải thích rõ ở `00:30`). |
| Giọng đọc đúng | 10 / 10 | Chuẩn xác, tự nhiên, không lỗi phát âm hay vỡ tiếng. |
| 15–20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5 / 5 | Sạch hoàn toàn chữ nguồn/credit/AI trên hình; logo R đúng chuẩn (mục 15–20 giây cuối kiểm ở đoạn 3/3). |
| **Tổng** | **89 / 100** | Không có lỗi nặng. |

KẾT LUẬN: ĐẠT; ĐIỂM: 89; LỖI NẶNG: 0

---

Đã xem và nghe trọn vẹn đoạn 2/3 ([video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-final_20261207-004540/part_2/video.mp4) và [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-final_20261207-004540/part_2/audio.mp3), thời lượng `05:08.65`, tương ứng mốc cả tập khoảng `05:08–10:17`, từ câu cuối chương *Ein Fleck schwarzer Farbe* qua *Die Lachnummer*, *Eine Brille aus der Dusche*, *Der Griff* tới đầu *Fünf Ausstiege*). Đoạn này không chứa 60 giây đầu tập và 15–20 giây cuối tập (thuộc đoạn 1/3 và 3/3).

### Bảng lỗi phát hiện (đoạn 2/3)

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| `02:06–02:08` | Nhẹ | **Lặp cảnh**: cảnh Hubble nằm trong khoang tàu con thoi (góc máy đen trắng từ buồng lái nhìn xuống đĩa ăng-ten đen và đường chân trời Trái Đất bên phải) lặp lại đúng đoạn tư liệu đã dùng ở `00:51–00:55`, chỉ cách 75 giây. | Ở câu *"Das Teleskoprohr ist zu eng, um hineinzuklettern."*, thay bằng một góc máy cận khác về thân/cửa khoang thiết bị chật của Hubble trong phòng sạch hoặc bản vẽ mặt cắt khoang thiết bị. |
| `04:02–04:18` | Nhẹ | **Cảnh tư liệu quá dài (>12 s) và trệch trọng tâm nửa sau**: cảnh phi hành đoàn đi bộ trong hành lang kéo dài ~16,5 giây; từ `04:11–04:18` các phi hành gia đã đi khuất qua cửa, khung hình chỉ còn lưng nhân viên hậu cần mặc vest/đồ bảo hộ trắng trong khi lời đang kể riêng về năng lực của Claude Nicollier. | Cắt gọn cảnh hành lang xuống `04:02–04:08` (~6 s); phần `04:09–04:18` (từ *"Er war Pilot bei der Schweizer Luftwaffe..."* đến *"und er hat ruhige Hände."*) cắt sang ảnh/clip cận Nicollier huấn luyện hoặc thao tác tay máy. |
| `01:27–01:38` | Nhẹ | **Hơi chùng nhịp / tĩnh hình**: khối đồ họa mở chương *Eine Brille aus der Dusche* dài ~23 giây (`01:15–01:38`), trong đó 11 giây cuối (`01:27–01:38`) khung hình gần như đứng yên ở chữ `2,2 µm` trong khi lời chuyển sang ẩn dụ mắt cận thị và thấu kính bù ngược (*"Wie bei einem kurzsichtigen Auge..."*). | Thêm nhịp hoạt họa ở `01:31–01:38` minh họa thấu kính bù ngược/hội tụ lại tia sáng hoặc cắt sớm sang cảnh kỹ sư quang học kiểm tra thiết bị. |
| `00:08–00:12` | Nhẹ | **Hình đứng thay yếu ngữ cảnh**: cảnh đen trắng trong buồng lái nhìn ra ngoài ở câu *"Ein Projekt, für das die NASA bis zum Start Milliarden ausgegeben hat, sieht unscharf."* không ăn nhập rõ với ý "nhìn mờ / tốn hàng tỷ USD", đồng thời cắt từ cảnh buồng lái màu (`00:04–00:07`) sang buồng lái đen trắng hơi gượng. | Thay bằng tư liệu Hubble trên quỹ đạo hoặc ảnh sao nhòe đầu tiên / phòng điều khiển xem ảnh năm 1990. |
| `00:21–00:28` | Nhẹ | **Đồ họa minh họa hơi sơ sài**: ba khung tranh *Hubble / Titanic / Hindenburg* chỉ vẽ bằng vài nét hình học tối giản và đứng yên ~7 giây, độ hoàn thiện thấp hơn mặt bằng đồ họa khác của tập (như bản đồ Đức hay mô hình vòi sen). | Dùng hình bóng (silhouette/asset PNG) sắc nét hơn trong ba khung tranh và thêm chuyển động zoom chậm nhẹ. |
| `01:39–01:51` | Nhẹ | **Cảnh tư liệu hơi kéo dài (>12 s)**: cảnh phòng sạch `s073` (WFPC2 trên cần trục) chạy ~13 giây; từ `01:46–01:51` lời chuyển sang các gương nhỏ bên trong WFPC2 nhưng hình vẫn lia chậm theo cần trục bên ngoài. | Rút gọn `s073` còn ~8–9 giây rồi chuyển sang góc cận mặt quang học/gương của WFPC2 cho câu *"Ihre kleinen inneren Spiegel..."*. |

### Kiểm tra chi tiết các hạng mục bắt buộc
- **Chú thích trên hình (E003)**:
  - `01:39–01:41` (`06:47.2 s073`): `"Die neue Kamera WFPC2 im Reinraum, 1993"` — **Đạt** (đúng sự thật, cần thiết vì thiết bị trên cần trục khó tự nhận ra, một dòng Mono góc dưới trái kiểu tài liệu, mờ vào/ra mượt, đọc rõ ở 480p, không phải hình đứng thay).
  - `02:39–02:41` (`07:47.1 s080`): `"Spiegelarme von COSTAR"` — **Đạt** (đúng sự thật, rất cần thiết để giải thích hoạt họa CGI 1993 đa sắc, chuẩn phong cách tài liệu, đọc rõ ở 480p).
- **Tiếng gốc (`O-TON o02`, `04:38–04:42`)**: Tiếng bộ đàm Richard Covey rõ, nhạc nền ngắt hoàn toàn dưới tiếng gốc; phụ đề 2 dòng không ngoặc kép, kèm `Richard Covey · 1993` đọc rõ ở 480p.
- **Giọng đọc & từ điển phát âm**: Khớp hoàn toàn `qa/lexicon_ok.md` và nhất quán qua các lần lặp (`WFPC2`, `Dornier`, `Friedrichshafen`, `ESA`, `James Crocker`, `COSTAR`, `Endeavour`, `STS-61`, `Richard Covey` / `Covey`, `Tom Akers` / `Akers`, `Claude Nicollier` / `Nicollier`, `Lausanne`, `Genf`, `Houston`, ngày giờ và số tiếng Đức). Không nuốt chữ, không vỡ tiếng.
- **Luật hình & nhãn**: Logo R hiện liên tục từ `00:00` tới `05:08`; 4 tên chương (*Die Lachnummer*, *Eine Brille aus der Dusche*, *Der Griff*, *Fünf Ausstiege*) đều không có chữ "KAPITEL" hay số và khớp mốc trong `goi-dang/metadata.md`; không có chữ nguồn/credit/giấy phép, không nhãn AI, không "Symbolbild", không viền đen 4:3, không phô cảnh thảm họa Challenger.

### 3 điểm mạnh
1. **Trộn âm và xử lý O-Ton rất gọn**: Giọng Konrad rõ, nhạc nền chuyển tông hợp lý theo bước ngoặt kịch bản, SFX phóng đêm Endeavour (`03:37–03:44`) tiết chế, nhạc ngắt sạch ở O-Ton o02 (`04:38–04:42`).
2. **Mạch kể và cao trào STS-61 cuốn hút**: Cú chuyển từ ý tưởng vòi sen khách sạn ở Đức (`02:22–02:32`, đồ họa mô hình trắng trên lưới tối kết hợp mũi tên `hoch · kippen · klappen` rất trực quan) tới phóng đêm và chuỗi bắt Hubble qua kính ngắm tay máy (`04:24–04:49`) khớp hình–lời chặt chẽ.
3. **Tuân thủ kỷ luật nhãn/chú thích và phát âm nghiêm túc**: Hai chú thích `s073` và `s080` đặt đúng chỗ khó hiểu, đọc rõ ở 480p; toàn bộ tên riêng Anh/Pháp/Đức/Thụy Sĩ đọc chuẩn và nhất quán theo `qa/lexicon_ok.md`.

### 3 điểm yếu
1. **Còn 1 chỗ lặp cảnh rõ**: Cảnh khoang tàu ở `02:06–02:08` dùng lại đúng tư liệu của `00:51–00:55`.
2. **Vài cảnh kéo dài quá 12 giây gây chùng cục bộ**: Đáng chú ý nhất là cảnh hành lang `04:02–04:18` (16,5 s, nửa sau chỉ thấy lưng nhân viên hậu cần) và 11 giây tĩnh hình cuối khối đồ họa `01:27–01:38`.
3. **Chất lượng đồ họa 2D chưa đồng đều ở một vài cảnh nhỏ**: Ba khung tranh *Hubble / Titanic / Hindenburg* (`00:21–00:28`) còn quá tối giản so với mặt bằng chung của tập.

### Chấm điểm (Thang "Bản cuối" – `docs/qc-checklist.md`)
| Mục | Điểm | Nhận xét ngắn |
|---|---|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 16/20 | Mạch kể cuốn, trừ nhẹ 3 chỗ hơi tĩnh/kéo dài (`01:27–01:38`, `01:39–01:51`, `04:02–04:18`). |
| Hình khớp lời, không lặp cảnh | 15/20 | Phần lớn khớp tốt, trừ lặp cảnh `02:06–02:08`, nửa sau `04:11–04:18`, hình đứng thay yếu `00:08–00:12`, nét vẽ `00:21–00:28`. |
| Âm thanh tổng thể | 15/15 | Cân bằng tốt, nhạc không lấn giọng, ngắt sạch khi vào O-Ton o02, SFX vừa phải. |
| Đúng thời đại, nhãn và chú thích đúng | 15/15 | Đúng thời đại, logo R liên tục, chú thích `s073` & `s080` và phụ đề O-Ton chuẩn xác. |
| Lời hứa của tiêu đề và thumbnail được trả | 14/15 | Giải thích rõ cơ chế sửa lỗi `2,2 µm` bằng WFPC2/COSTAR, móc DACH rõ, khớp lời hứa. |
| Giọng đọc đúng | 10/10 | Tự nhiên, chuẩn mọi tên riêng và số theo `qa/lexicon_ok.md`. |
| 15–20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5/5 | Không chữ nguồn/credit/nhãn AI trên toàn đoạn 2/3 (15–20 s cuối thuộc đoạn 3/3). |
| **Tổng** | **90/100** | **0 lỗi nặng**, 6 lỗi nhẹ. |

KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0

---

Báo cáo duyệt bản cuối (**qc-final**, đoạn 3/3) cho tập **E003** từ hai file [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-final_20261207-004540/part_3/video.mp4) (854×480, 30 fps, thời lượng `05:08.63`) và [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-final_20261207-004540/part_3/audio.mp3) (`05:08.64`). Đã xem trọn hình và nghe trọn tiếng; mốc chương khớp `metadata.md` (`Das Bild` tại 02:07 ↔ 12:24; `Ein neuer Spiegel` tại 03:32 ↔ 13:49); logo R hiện liên tục từ 00:00 đến khung cuối 05:08; vùng end screen trống kéo dài **18,6 giây** (04:50–05:08.6), không có nhãn AI hay chữ nguồn/credit trên hình.

### Bảng lỗi

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 01:40 | Nhẹ | Cắt chèn rất ngắn (~1 s) gây giật hình giữa hai phần của cùng cú máy EVA-5 (01:34–01:39 và 01:41–01:46), đồng thời lặp lại đúng cảnh 2 phi hành gia bên cửa Hubble đã dùng ở 01:24–01:26. | Bỏ cảnh chèn ở 01:40 (để cảnh EVA-5 chạy liền hoặc thay bằng một cú máy EVA-5 khác chưa dùng dài ít nhất 2–3 s dưới câu *„…für ein Messinstrument.“*). |
| 02:07–02:17 | Nhẹ | Hình đi trước lời: nhóm thiên văn học tại Baltimore đã vỗ tay, ăn mừng ngay từ 02:07–02:11 trong khi lời đọc 02:12–02:17 mới kể họ đang chờ ảnh thử đầu tiên xuất hiện. | Đổi sang phần đầu clip lúc mọi người còn đang chăm chú nhìn màn hình cho 02:07–02:18, hoặc đẩy cảnh vỗ tay ăn mừng sang sau 02:22 (sau khi chấm sao sắc nét hiện ra). |
| 02:28–02:37 | Nhẹ | Ảnh so sánh M100 (`p116`) chưa cắt sạch viền trắng và còn sót nửa dòng chữ tiếng Anh gốc ở sát mép dưới (*„Wide Field Planetary Camera 1 / 2“*); dòng chú thích tiếng Đức *„Galaxie M100 vor und nach der Reparatur, 1993“* (đúng năm chụp, đúng sự thật) ở 02:29–02:32 hơi đè lên chữ xanh mờ trong ảnh gốc trái và chữ số `3` chạm vào dải trắng ngăn giữa hai ảnh. | Phóng/cắt sâu hơn vào hai khung ảnh M100 để loại hẳn viền trắng và hai dòng chữ tiếng Anh ở mép dưới; đặt chú thích gọn trong khung ảnh trái trên dải tối nhẹ. |
| 03:16–03:21 | Nhẹ | Mô hình 3D Hubble xoay trên nền trắng sáng chói tạo cú nhảy tương phản gắt giữa hai cảnh vũ trụ tối (03:15 và 03:22), lệch tông nền tối của tập và chưa minh họa sát ý *„Spätere Instrumente haben die Korrektur gleich eingebaut“*. | Thay bằng tư liệu thật của thiết bị/nhiệm vụ bảo trì đời sau hoặc đổi nền mô hình 3D sang nền tối đồng bộ. |
| 03:41–03:49 | Nhẹ | Ba cảnh kính Roman bọc giấy bạc trong phòng sạch nối gần nhau (03:32–03:35, 03:41–03:45, 03:46–03:49) hơi lặp ý; đoạn 03:41–03:45 lời nhắc NASA công bố ảnh đầu tiên nhưng hình vẫn quay lớp vỏ bạc. | Đổi cảnh 03:41–03:45 sang hình quang học/gương hoặc hình công bố hợp pháp của Roman để tránh lặp ba cảnh phòng sạch sát nhau. |
| 03:57–04:10 | Nhẹ | Chùng nhịp: đồ họa so sánh đường kính hai gương đứng gần 14 giây, trong đó ~7 giây cuối (04:03–04:10) tĩnh hoàn toàn khi lời chuyển sang chi tiết cơ quan tình báo NRO bàn giao hai bộ quang học năm 2012. | Rút đồ họa so sánh xuống 6–8 s, sau đó chuyển sang cảnh gương/phòng thử hoặc thêm lớp chuyển động minh họa mốc `2012 · NRO` cho đoạn 04:04–04:10. |
| 04:11–04:28 | Nhẹ | Hai cảnh mô hình 3D Roman trên nền trắng sáng chói (04:11–04:16 và 04:24–04:28) tiếp tục gây nhảy độ sáng gắt với cảnh phóng đêm 04:17–04:23; chưa trực quan hóa ý *„Bildfeld … hundertmal so groß“* và khoảng cách 1,5 triệu km. | Đổi sang đồ họa nền lưới tối so sánh trường nhìn 1× vs 100× ở 04:11–04:16 và khoảng cách 1,5 triệu km ở 04:24–04:28 (hoặc ít nhất chuyển nền 3D sang nền tối). |
| 04:40–04:43 | Nhẹ | Lặp cảnh: dùng lại nguyên đoạn clip thả Hubble (hai cánh pin vàng, tia lóe sáng xanh góc trên phải) đã xuất hiện ở 01:55–01:58; hơn nữa đây là Hubble *sau khi đã sửa xong* (STS-61), đặt dưới câu *„…das am Anfang nur verschwommen sah“* chưa thật đắt. | Thay 04:40–04:43 bằng một cú máy Hubble 1990 chưa dùng hoặc ảnh sao nhòe năm 1990 để dẫn mượt sang đồ họa `2,2 µm` ở 04:44. |

### 3 điểm mạnh
1. **Âm thanh và tiếng gốc (O-TON) chuẩn mực**: Giọng Konrad rõ, phát âm chuẩn 100% các tên riêng, số và năm theo `qa/lexicon_ok.md` (*WFPC2*, *Nicollier*, *COSTAR*, *Endeavour*, *M100*, *Mikulski*, *Roman*, *NRO*); nhạc nền đổi màu cảm xúc hợp lý và tắt hẳn đúng nhịp cho tiếng gốc Barbara Mikulski (02:53–03:04) kèm phụ đề 2 dòng dễ đọc, đúng luật tên người nói (`Barbara Mikulski · 1994` chỉ ở khối đầu).
2. **Tư liệu then chốt rất đắt và đúng sự kiện**: Loạt cảnh EVA-1 đến EVA-4 (thả cánh pin mặt trời trôi dần trên nền Trái Đất, rút WFPC1, ôm khối COSTAR, phòng điều khiển 1993), màn hình chấm sao sắc nét tại Baltimore, biểu cảm của Barbara Mikulski và ảnh STS-125 năm 2009 hạ COSTAR về đều khớp sát kịch bản và đúng thời đại.
3. **Khép vòng cung lời hứa gọn và sạch luật**: Trả trọn câu hỏi sửa kính trước mốc 75%, cao trào M100 rõ rệt, nối tự nhiên sang Nancy Grace Roman 2026 rồi chốt về đồ họa `2,2 µm` khớp tiêu đề; 18,6 giây cuối (04:50–05:08.6) trống hoàn toàn cho màn hình kết, không chữ nguồn/credit/AI.

### 3 điểm yếu
1. **Còn hai chỗ lặp cảnh**: Cảnh chèn ngắn 01:40 lặp góc 01:24–01:26 và cảnh 04:40–04:43 dùng lại nguyên đoạn clip thả Hubble ở 01:55–01:58.
2. **Ba cảnh mô hình 3D nền trắng chói làm gãy tông tối**: Các cảnh ở 03:16–03:21, 04:11–04:16 và 04:24–04:28 gây nhảy độ sáng đột ngột giữa nền vũ trụ đen và chưa tận dụng để trực quan hóa trường nhìn 100× hay khoảng cách 1,5 triệu km.
3. **Sót viền/chữ gốc ở cảnh M100 và chùng nhịp nhẹ đoạn đồ họa gương**: Cảnh 02:28–02:37 còn lộ nửa dòng chữ tiếng Anh ở mép dưới và viền trắng; đồ họa 03:57–04:10 đứng tĩnh quá lâu (14 s).

### Thang điểm (`docs/qc-checklist.md` – Bản cuối)

| Mục | Điểm tối đa | Điểm đạt |
|---|---:|---:|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 17 |
| Hình khớp lời, không lặp cảnh | 20 | 15 |
| Âm thanh tổng thể | 15 | 15 |
| Đúng thời đại, nhãn và chú thích đúng | 15 | 13 |
| Lời hứa của tiêu đề và thumbnail được trả | 15 | 15 |
| Giọng đọc đúng | 10 | 10 |
| 15-20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5 | 5 |
| **Tổng** | **100** | **90** |

KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0
