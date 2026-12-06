### Báo cáo kiểm nháp chương `ch08` („Der Schalter“) — Tập E005
Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch08_20261207-050143/video.mp4) (1280×720, 30 fps, 02:25,3) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch08_20261207-050143/audio.mp3) (02:25,3).

#### 1. Bảng lỗi chi tiết
| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| `01:53–02:02` | **Nặng** | Đồ họa gỡ huyền thoại nhiên liệu bị lỗi/chưa hoàn thiện ở điểm then chốt: 8 giây đầu (`01:53–02:00`) chỉ là một khung chữ nhật rỗng viền trắng trên nền lưới tối không chuyển động; sang `02:01–02:02` vệt xanh lam hiện ra lấp ~65% thanh nhưng **không có bất kỳ nhãn chữ hay con số nào** (người xem không hiểu thanh biểu thị gì), rồi cắt mất ngay ở `02:03` trước khi lời kịp nói sang số liệu 350 kg / 45 giây. | Bổ sung đầy đủ nhãn và số liệu tiếng Đức cho đồ họa (ví dụ tiêu đề `TREIBSTOFF-RESERVE`, mốc huyền thoại `„wenige Sekunden“` đối chiếu thực tế `~45 SEKUNDEN / ~350 KG`), kích hoạt chuyển động từ ~`01:55` khớp câu „wenigen Sekunden“ → phản biện „Das stimmt so nicht“ (`01:59`), và kéo dài hiển thị qua phần 350 kg / 45 giây thay vì cắt ngang ở `02:03`. |
| `00:05–00:16` | Nhẹ | Hình chưa khớp lời và nhảy hình nhẹ: câu mở vừa nói „Die Fähre steht“ rồi chuyển sang „Am Boden weiß es zunächst niemand. Für die Computerspezialisten...“, nhưng màn hình chiếu 3 đoạn liên tiếp từ cửa sổ tàu Eagle nhìn ra Mặt Trăng (`00:05–00:06`, `00:07–00:11` đang bay hạ cánh, `00:12–00:16` loa phụt RCS); điểm cắt `00:06→00:07` bị nhảy giữa hai đoạn cùng góc cửa sổ LM. | Thay ít nhất đoạn `00:07–00:16` bằng tư liệu phòng điều khiển Houston, kỹ sư máy tính hoặc băng dữ liệu để khớp „Am Boden“ và „Computerspezialisten“, bỏ cú cắt nối hai cảnh cửa sổ LM ở `00:06→00:07`. |
| `00:17–00:19` | Nhẹ | Nền lưới tối đứng trống hoàn toàn ~2,5–3 giây (chưa có chữ hay hình) trước khi dòng `MIT INSTRUMENTATION LAB` hiện ra ở `00:20`. | Dời điểm cắt sang nền lưới vào `00:19` (giữ tư liệu ở `00:17–00:18`), hoặc cho chữ hiện ngay từ `00:17`; tốt hơn là thay bằng ảnh tư liệu phòng lab MIT / máy tính AGC có chuyển động camera. |
| `01:04–01:19` | Nhẹ | Đồ họa thanh `RECHENZEIT DES BORDCOMPUTERS` cắt vào quá sớm khi lời còn đang kể „6400 Zählimpulse pro Sekunde – pro Achse. Für eine Antenne, die stillsteht“, làm thanh rỗng đứng yên 7 giây (`01:04–01:10`), sau khi chạy vệt đỏ `13 %` ở `01:11` lại đứng tĩnh thêm 8 giây (`01:12–01:19`) gây chùng nhịp. | Giữ cảnh tàu Eagle (hoặc minh họa xung radar 6400 Hz) đến `01:09`, cắt sang thanh `RECHENZEIT` ngay trước câu „13 Prozent“ (`01:10`), và cắt ra cảnh hạ cánh sớm hơn quanh `01:16–01:17` khi lời nhắc „im Landeanflug“. |
| `01:09–01:11` & `01:58–02:00` | Nhẹ | Nhạc nền không tắt/hạ nhịp trước mốc rẽ `[RẼ]` (`01:10` „Das frisst etwa 13 Prozent...“) và trước cú phản biện huyền thoại (`01:59` „Das stimmt so nicht“), mà chạy liền và dày tiếng hơn ngay qua mốc rẽ. | Tạo khoảng lặng hoặc hạ nhạc nền 6–8 dB trong khoảng 1–1,5 giây ngay trước `01:10` và `01:59` để tạo điểm nhấn cho cú rẽ. |
| `01:39–01:42` | Nhẹ | Chú thích `Training der Apollo-11-Crew · Juni 1969` (s069) dùng chữ trắng với bóng đổ rất nhẹ đặt đè ngang bộ đồ phi hành gia màu trắng sáng của Collins và Armstrong, độ tương phản thấp, khó đọc ở cỡ điện thoại. | Thêm dải nền tối mờ (gradient/scrim góc dưới trái) phía sau dòng chữ chú thích hoặc tăng đậm bóng đổ/viền tối để chữ nổi rõ trên nền đồ trắng. |
| `02:03–02:24` | Nhẹ | 4 cảnh liên tiếp (22 giây: `02:03–02:07`, `02:08–02:12`, `02:13–02:17`, `02:18–02:24`) cắt từ cùng một góc phim 16mm cửa sổ LM nhìn xuống Mặt Trăng, tạo 3 cú nhảy hình (jump-cut) rõ rệt ở `02:08`, `02:13`, `02:18` và gây chùng nhịp khi lời đang kể phân tích nhiên liệu sau chuyến bay; ngoài ra `02:03–02:06` rất gần góc/ánh sáng với `00:05–00:06`. | Giữ lại tối đa 1 đoạn cửa sổ LM (~5–6 giây), phần còn lại xen kẽ đồ họa so sánh nhiên liệu (từ `01:53` kéo dài sang phần 350 kg / 45 giây) và tư liệu Houston / tàu Eagle trên bề mặt Mặt Trăng. |
| `02:02` | Nhẹ | Phát âm tên `Duke` trong cụm nối nhanh „die Duke ansagt“ bị rút ngắn nguyên âm nghe gần giống `"Juck"` (`/dʒʊk/`). *(Lưu ý: `Duke → "Djuk"` đã có trong `qa/lexicon_ok.md` nên không chê lại lựa chọn từ điển; chỉ ghi nhận thực tế câu nối này bị ngắn âm rõ rệt).* | Nếu cần sửa khi dựng lại đoạn này, thử chỉnh cách đọc thành `"Djuuk"`/`"Djuhk"` để kéo dài nguyên âm `/uː/`; nếu giống hệt các chương trước đã qua cổng giọng thì có thể giữ nguyên. |

#### 2. Kiểm tra riêng các hạng mục bắt buộc
- **Chú thích trên hình (`01:38.9` s069 — `Training der Apollo-11-Crew · Juni 1969`)**:
  - Đúng sự thật với hình và kịch bản: **Đạt** (ảnh thật tổ bay Apollo 11 huấn luyện tháng 6/1969, khớp lời „Die Crew wurde genau so ausgebildet“).
  - Cần thiết: **Đạt** (làm rõ mốc thời gian huấn luyện trước chuyến bay).
  - Không giống slide: **Đạt** (1 dòng ngắn Mono góc dưới trái, mờ vào/ra ~3,5 giây, không hộp to/gạch đầu dòng).
  - Không ngụ ý hình đứng thay là chính sự kiện: **Đạt**.
  - Ghi nhận duy nhất lỗi nhẹ về **độ tương phản/khả năng đọc trên điện thoại** như đã nêu ở bảng trên.
- **Tên chương, nhãn, logo R, rác tư liệu**: Tên chương `"Der Schalter"` (`00:00–00:02`) đúng luật (không có "KAPITEL"/số chương), rõ dễ đọc. Không có chữ nguồn/credit, nhãn AI, nhãn `Symbolbild`, dấu `FALSCH`/X đỏ, khung đen hay viền 4:3. Logo R có mặt liên tục từ đầu tới cuối chương (trên nền sáng s069 vẫn nhìn thấy, không lỗi). Không có cảnh dưới 1 giây hay chuỗi hơn 3 cảnh dưới 2 giây. Không có tiếng gốc (`O-TON`) trong chương này.
- **Tỉ lệ tư liệu thật (theo sàn riêng E005: đoạn ≥ 50%)**: Tư liệu thật (video + ảnh thật có chuyển động camera) đạt khoảng **93 s / 145 s (~64%)** (video thuần ~38%), khối minh họa liền dài nhất ~16,5 s (≤ 30 s) — **Đạt sàn E005**.
- **Đúng thời đại, đúng vật**: Các ảnh/phim tư liệu (Gene Kranz tại Houston 1969, Eagle trên quỹ đạo, Trái Đất mọc sau Eagle, ảnh giàn thử/lắp ráp LM-1, Armstrong trong khoang mô phỏng, tổ bay huấn luyện 6/1969, phim 16mm cửa sổ LM) và sơ đồ sóng 800 Hz lệch pha đều đúng thời đại và đúng vật.

#### 3. Bảng điểm (thang 100 — mục „Chương“)
| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 14 / 25 | Trừ nặng lỗi đồ họa nhiên liệu trống/câm ở `01:53–02:02`; trừ nhẹ `01:04–01:10`, `00:05–00:16`, `00:17–00:19`. |
| Âm thanh | 18 / 20 | Nhạc dưới giọng tốt, không lấn lời; trừ nhẹ nhạc không tắt/hạ trước `[RẼ]` (`01:10`) và phản biện (`01:59`). |
| Chữ trên hình | 10 / 15 | Tên chương đúng luật, không chữ cấm; trừ thiếu toàn bộ nhãn ở đồ họa `01:53–02:02` và chú thích `01:39` tương phản thấp trên đồ trắng. |
| Chuyển động, điểm cắt, không rác tư liệu | 11 / 15 | Không rác tư liệu/khung đen, logo R liên tục; trừ 4 cảnh cửa sổ LM cắt jump-cut liên tiếp 22 s (`02:03–02:24`) và lặp góc nhiều lần. |
| Đúng thời đại, đúng vật | 15 / 15 | Đúng sự kiện, đúng tàu/thiết bị và năm 1968–1969; sơ đồ 800 Hz đúng kỹ thuật. |
| Giọng đọc đúng | 9 / 10 | Số liệu, thuật ngữ đọc chuẩn, không lặp/nuốt chữ; trừ nhẹ `Duke` ở `02:02` bị ngắn âm. |
| **Tổng** | **77 / 100** | Còn 1 lỗi nặng ở `01:53–02:02`. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 77; LỖI NẶNG: 1
