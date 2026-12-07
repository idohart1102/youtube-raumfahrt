Báo cáo kiểm nháp chương **ch03** (*Die falsche Entscheidung*, thời lượng `02:12`) của tập **E005**, kiểm trực tiếp trên [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch03_20261207-100456/video.mp4) (720p) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch03_20261207-100456/audio.mp3).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| `00:15`–`00:23` | nhẹ | Ảnh đen trắng Jack Garman đặt trên nền lưới bị cụt tay ở mép trái và lộ mảng chữ nhật nền tối che mất lưới; ảnh hiện sớm 4 giây trước khi lời nhắc tên Garman (`00:19`). | Dời mốc cắt sang Garman khớp câu nhắc tên (`00:19`), dùng ảnh cắt nền sạch (`check_cutout.py --soften`) hoặc trình bày toàn khung ảnh gốc có chuyển động camera thay vì ghép lên nền lưới. |
| `00:24`–`00:33` | nhẹ | Cảnh đồ họa `SIMULATOR` / `KONTROLLRAUM` lộ đồ họa máy (luật dựng sa bàn từ E005): bên phải là nét dò biên wireframe rối, có vệt nét thừa dựng đứng ở góc phải trên ngay dưới logo R; bên trái là sơ đồ DSKY 2D phẳng. | Thay nét wireframe bằng ảnh thật phòng điều khiển và ảnh thật/cắt nền DSKY (hoặc tư liệu phim phòng điều khiển MOCR) để đúng luật sa bàn và tránh vệt rác ở góc phải trên. |
| `00:34`–`00:41` | nhẹ | Hình là Neil Armstrong trong buồng lái mô phỏng (`Armstrong im LM-Simulator · Juni 1969`), trong khi lời đang kể đối thoại giữa Richard Koos và nhân viên phòng mô phỏng; chỉ khớp bối cảnh chung, chưa sát nhân vật đang nói. (Độ tương phản nửa trái chú thích hơi dịu trên nền áo trắng nhưng vẫn đọc được). | Đổi sang tư liệu kỹ sư/nhân viên phòng điều khiển đang trao đổi nếu còn kho phim, hoặc giữ cảnh này làm cảnh bối cảnh ngắn hơn và tăng nhẹ độ đậm nền mờ sau dòng chú thích. |
| `00:52`–`01:04` | nhẹ | Thẻ chữ `ÜBUNG · 5.7.1969` / `ABBRUCH` / `ALARM HARMLOS` giữ trên nền lưới tối suốt 13 giây (`ABBRUCH` đứng yên ~7 giây), gây hơi chùng nhịp; dòng `ALARM HARMLOS` (`01:03`) hơi lặp trực tiếp câu đọc *"Der Alarm war harmlos"*. | Rút ngắn thẻ chữ xuống ~5–6 giây quanh điểm rơi `ABBRUCH`, rồi cắt sang tư liệu phòng điều khiển/màn hình dữ liệu cho câu giải thích phía sau. |
| `00:55`–`00:57` | nhẹ | Nhạc nền chạy đều qua điểm nhấn *"Und er ruft: Abbruch."* chứ không ngắt/hạ rõ trước cú lật. | Tạo khoảng lặng hoặc hạ nhạc mạnh (`-8` đến `-12 dB`) trong ~1 giây ngay trước từ *"Abbruch"*. |
| `01:05`–`01:14` | nhẹ | Lặp lại đúng sơ đồ DSKY 2D phẳng từ `00:24`, màn hình hiển thị trống trơn trong khi lời đang giải thích *"zwei Hinweise... Beide Computer an Bord zeigten normale Werte"*; chỉ hiện một vòng xanh quanh cả DSKY ở giây cuối (`01:14`). Gộp với thẻ chữ trước tạo chuỗi 23 giây liền đồ họa nền lưới tối. | Đổi thành sơ đồ trực quan thể hiện 2 máy tính / 2 dấu hiệu bình thường (dùng asset PNG cắt nền + nhãn ngắn), hoặc xen tư liệu màn hình dữ liệu phòng điều khiển. |
| `01:25`–`01:28` | nhẹ | Cảnh cận khay bàn điều khiển tối có cặp kính khó nhận ra nội dung, chưa gắn rõ với câu *"Vor allem den Flugdirektor."* | Cắt trực tiếp sang cảnh phim Gene Kranz sớm hơn (từ `01:25`) hoặc dùng cảnh trung các kỹ sư phòng điều khiển căng thẳng. |
| `01:34`–`01:40` | nhẹ | Cắt nối từ phim màu Gene Kranz (`01:29`–`01:33`) thẳng sang ảnh cắt nền đen trắng Kranz trên nền lưới làm đứt mạch thị giác; phần ghế và thân dưới bị cụt abruptly vào nền đen. | Giữ tiếp phim màu MOCR/Kranz hoặc dùng ảnh gốc toàn khung của Kranz có chuyển động camera chậm thay vì ảnh cắt nền bị cụt chân ghế. |
| `01:49`–`01:59` | nhẹ | 11 giây liên tiếp chỉ zoom chậm một trang sơ đồ DSKY đen trắng cắt xén (các đường dẫn chú thích bị cụt ở mép phải) — là lần thứ 4 hình DSKY xuất hiện trong 2 phút, trong khi lời kể nhóm kỹ sư ngồi rà từng mã báo động và ghi chép. | Rút ngắn cảnh sơ đồ này xuống 5–6 giây, xen thêm cảnh phim kỹ sư ghi chép/làm việc tại bàn điều khiển. |
| `02:00`–`02:12` | nhẹ | Cảnh kết chương dài 12 giây chỉ là hình chữ nhật màu vàng vẽ nét ngoằn ngoèo giả chữ viết tay trên nền lưới — lộ đồ họa máy rõ rệt (trái luật sa bàn E005) và đứng nhịp ở cuối chương. | Thay bằng asset PNG ảnh chụp trang giấy ghi chú thật/tài liệu viết tay đúng thời kỳ (hoặc thể hiện mã `1201`/`1202` rõ ràng kiểu tài liệu) kèm hiệu ứng tấm nhựa trong, hoặc rút ngắn và xen cảnh MOCR. |

---

### 2. Soi các mục bắt buộc

- **Chú thích hình khó hiểu (`00:34.2 s072`: `"Armstrong im LM-Simulator · Juni 1969"`)**: **ĐẠT**.
  1. *Đúng sự thật*: Đúng ảnh tư liệu NASA chụp Neil Armstrong trong LM-Simulator tháng 6/1969, khớp bối cảnh chuẩn bị Apollo 11.
  2. *Cần thiết*: Có — giúp khán giả không nhầm đây là cảnh trong tàu thật ngày 20/7 hoặc nhầm là Richard Koos/ngày 5/7.
  3. *Không kiểu slide*: Một dòng Mono ngắn ở góc dưới trái, mờ vào/ra ~3,5 giây, không hộp to, không gạch đầu dòng hay dấu hai chấm.
  4. *Không ngụ ý sai sự kiện*: Ghi rõ `Juni 1969` và `LM-Simulator`, tách bạch với buổi mô phỏng ngày 5/7 đang kể.
- **Tư liệu thật & sàn riêng của E005** (55% cả tập / 6 phút đầu, 50% mỗi đoạn 6 phút sau):
  - Riêng ch03 dài `132 giây`, tỉ lệ tư liệu thật đạt khoảng **42%–49%** (~27 giây video thật MOCR/Kranz + ~28 giây ảnh chụp/trang tài liệu gốc có chuyển động; cộng thêm 9 giây nếu tính ảnh Garman ở `00:15`). Mức này thấp hơn sàn 50% nếu xét riêng chương và tạo cảm giác thiên về nền lưới/đồ họa (>50% thời lượng), dù không có khối minh họa liền vượt 30 giây (dài nhất là `00:52`–`01:14`, ~23 giây). Cần lưu ý bù bằng tư liệu thật ở các chương cùng đoạn 6 phút.
- **Tiếng gốc (O-TON)**: Chương ch03 không có đoạn O-TON.
- **Logo R, nhãn cấm & rác tư liệu**: Logo R góc phải trên hiện liên tục suốt từ `00:00` đến `02:11` (kể cả trên nền sáng `00:34`–`00:41` và `01:49`–`01:59` vẫn thấy rõ nhờ quầng tối nhẹ). Không có nhãn `Symbolbild`, không nhãn AI, không chữ nguồn/credit, không có chữ `"KAPITEL"` hay số chương trên tên chương `Die falsche Entscheidung`. Không khung đen, không viền 4:3, không cảnh dưới 1 giây.
- **Giọng đọc**: Đọc khớp 100% kịch bản `script.de.md`, không lặp chữ, không nuốt chữ, không vỡ tiếng. Các tên riêng (`Apollo 11`, `Garman`, `Richard Koos`, `Koos`, `Bales`, `Gene Kranz`, `Zwölfhundertzwei`, `Zwölfhunderteins`) nhất quán và đúng chuẩn đã duyệt trong `qa/lexicon_ok.md`. Ngữ điệu câu hỏi tự nhiên.

---

### 3. Bảng điểm (thang 100 — mục "Chương")

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 18 | 25 | Nhiều đoạn khớp tốt (Kranz, MOCR, mốc `ABBRUCH`); trừ điểm các chỗ hình chưa sát ý lời (`00:34`, `01:05`, `01:25`) và lặp hình DSKY 4 lần. |
| Âm thanh | 18 | 20 | Nhạc dưới giọng, trộn sạch, SFX tiết chế; trừ nhẹ vì chưa ngắt/hạ nhạc trước cú lật `Abbruch` (`00:55`). |
| Chữ trên hình | 14 | 15 | Tên chương và chú thích `00:34.2` đúng luật, sạch, đọc rõ; trừ nhẹ vì thẻ `00:52`–`01:04` kéo dài 13 giây. |
| Chuyển động, điểm cắt, không rác tư liệu | 9 | 15 | Không rác băng/cắt giật, đủ logo R; trừ điểm do lộ đồ họa máy ở `00:24` (wireframe có vệt thừa) và `02:00` (giấy vẽ nét ngoằn ngoèo), ảnh cắt cụt (`00:15`, `01:34`), và nhịp hơi chùng ở 2 khối đồ họa dài. |
| Đúng thời đại, đúng vật | 15 | 15 | Toàn bộ tư liệu và phần cứng đúng thời kỳ Apollo 11 (1969), không sai vật hay sai thời đại. |
| Giọng đọc đúng | 10 | 10 | Chuẩn kịch bản và `qa/lexicon_ok.md`, ngữ điệu và số/ngày tiếng Đức tự nhiên. |
| **Tổng** | **84** | **100** | **Không có lỗi nặng.** |

KẾT LUẬN: ĐẠT; ĐIỂM: 84; LỖI NẶNG: 0
