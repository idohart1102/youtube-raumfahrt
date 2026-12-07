Đã xem trọn vẹn [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch00_20261207-100456/video.mp4) (1280×720, 30 fps, 88,5 giây) và nghe trọn vẹn [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch00_20261207-100456/audio.mp3) (48 kHz stereo, 88,5 giây) của chương **ch00** (tập E005).

### Nhận xét tổng quan
- **Nhịp mở đầu & cấu trúc**: Cảnh mở từ cửa sổ tàu Eagle nhìn xuống bề mặt Mặt Trăng có sức hút; lần cắt cảnh đầu ở khoảng **00:06,5–00:07** (đúng luật 5–8 giây). Không có cảnh dưới 1 giây, không có chuỗi cảnh dưới 2 giây. Logo R ở góc phải trên hiện liên tục xuyên suốt 00:00–01:28,5.
- **Tỉ lệ tư liệu thật & khối minh họa**: Tư liệu thật (phim quay hạ cánh Apollo 11, phòng điều khiển Houston, ảnh gốc Steve Bales và ảnh phòng điều khiển cuối chương có chuyển động camera) chiếm khoảng **47,5 s / 88,5 s (~54%)**, bám sát sàn riêng 55% của 6 phút đầu tập E005. Khối minh họa/sa bàn liền nhau (00:56,5–01:22,5) dài khoảng **26 giây** (dưới ngưỡng tối đa 30 giây); có cảnh sa bàn hạ cánh dài ~12 giây (01:11–01:22) trước mốc 2:00.
- **Âm thanh & giọng đọc**: Rất tốt. Giọng Konrad đọc tự nhiên, tròn chữ, khớp hoàn toàn với `qa/lexicon_ok.md` và kịch bản. Nhạc nền nằm gọn dưới giọng, tắt hẳn khi vào tiếng gốc `o01` (00:36–00:40) và lên lại êm sau khoảng nghỉ 0,8 s. Tiếng gốc `o01` rõ, phụ đề tiếng Đức đúng chuẩn (2 dòng, không ngoặc kép, dòng tên `Neil Armstrong · 1969` dễ đọc).
- **Chú thích hình khó hiểu**: Không có, và hình trong chương tự rõ nên đúng là không cần bổ sung. Không có nhãn cấm (`Symbolbild`, báo AI, chữ nguồn/credit).

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:17–00:31 | nhẹ | Ở sơ đồ DSKY, ô chữ nhỏ `PROG` góc trên cùng bên phải màn hình hiển thị (phía trên `NOUN`) bị hơi chồng/nhòe nét; nền trắng phẳng của cả bảng DSKY hơi chói so với nền lưới tối. | Làm sạch lại chữ `PROG` trong file PNG sơ đồ DSKY (hoặc dùng ảnh thật mặt DSKY cắt nền) và giảm nhẹ độ chói nền trắng để đồng bộ màu sắc hơn. |
| 00:49–00:53 | nhẹ | Cắt khỏi ảnh Steve Bales sang đoạn phim cửa sổ tàu Eagle (khá cháy sáng/nhạt màu, lần thứ 4 lặp góc cửa sổ LM trong 53 giây đầu) đúng lúc lời vẫn đang giới thiệu về Bales („Er ist 26 Jahre alt.“). | Dời mốc cắt lùi lại khoảng 1,5–2 giây (giữ ảnh Bales hết câu „Er ist 26 Jahre alt.“), chỉ cắt sang cảnh Mặt Trăng ở câu „Und er hat jetzt Sekunden...“. |
| 00:57–01:03 | nhẹ | Cảnh cutout Steve Bales trên nền lưới tối: (1) cạnh vai/tay phải của Bales (bên trái khung hình) bị cắt thẳng cụt lơ lửng giữa nền tối do ảnh gốc bị xén mép; (2) mép cắt quanh tóc, tai, hàm còn răng cưa và viền xám; (3) lặp lại đúng tấm ảnh Bales cười cầm bằng khen vừa hiện toàn khung 9 giây trước (00:45–00:48) khi lời kể lúc quyết định sai. | Chạy `check_cutout.py --soften` xử lý viền, tạo mặt nạ mờ dần ở cạnh bị xén (hoặc đẩy sát mép trái khung); tốt nhất thay bằng một ảnh khác của Steve Bales (hoặc ảnh phòng điều khiển thời diễn tập) để tránh lặp ảnh sau 9 giây. |
| 01:04–01:06 | nhẹ | Cảnh cutout Jack Garman trên nền lưới tối: cánh tay phải duỗi ra (bên trái khung hình) bị cắt cụt ngang cổ tay/cẳng tay lơ lửng trên nền tối; mép tóc/áo còn nhẹ viền sáng. | Thêm mặt nạ mờ dần ở đoạn cánh tay bị xén hoặc định vị/căn khung lại để vết cắt không lơ lửng giữa màn hình, kèm làm mềm mép cắt bằng `check_cutout.py --soften`. |
| 01:13–01:22 | nhẹ | Trên cảnh sa bàn quỹ đạo hạ cánh: (1) nhãn `1201` màu đỏ mảnh (01:17–01:22) đặt trực tiếp lên nền Mặt Trăng màu xám sáng và sát đường quỹ đạo/vòng tròn đỏ nên độ tương phản thấp, khó đọc ở cỡ điện thoại 480p; (2) chữ trắng `WEST CRATER` (01:18–01:22) trên nền xám hơi chìm; (3) ký hiệu tiếng Anh `PDI` (01:13–01:22) chưa được giải thích ở chương mở đầu. | Đưa nhãn `1201` lên vùng nền trời đen hoặc thêm bóng/hộp nền tối mờ sau `1201` và `WEST CRATER` cho rõ ở 480p; cân nhắc đổi `PDI` sang tiếng Đức dễ hiểu ngay như `ABSTIEG` hoặc `ZÜNDUNG`. |

### Bảng chấm điểm (thang 100 — mục Chương)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 23 | 25 | Rất khớp ở các mốc then chốt (`PROG`, `01202`, `o01`, Houston, sa bàn 5 báo động/West Crater/nhiên liệu); trừ nhẹ điểm mốc cắt 00:49 và lặp ảnh Bales ở 00:57. |
| Âm thanh (nhạc, SFX, tiếng gốc) | 20 | 20 | Nhạc dưới giọng tốt, tắt sạch ở `o01`, SFX tiết chế, tiếng gốc rõ và đồng bộ phụ đề. |
| Chữ trên hình | 12 | 15 | Đúng luật (không nhãn cấm, phụ đề `o01` chuẩn, `ÜBUNG · 5. JULI 1969` rõ); trừ lỗi `1201` khó đọc trên 480p, `WEST CRATER` hơi chìm và `PDI` chưa giải thích. |
| Chuyển động, điểm cắt, không rác tư liệu | 12 | 15 | Cắt đầu ~7 s đúng luật, logo R liên tục, không rác VHS/viền đen; trừ lỗi 2 cảnh cutout bị cụt mép tay/vai lơ lửng + viền răng cưa ở Bales, lỗi nhỏ chữ `PROG` trên DSKY. |
| Đúng thời đại, đúng vật | 15 | 15 | Toàn bộ phim/ảnh tư liệu, DSKY (`V05 N09 01202`), tàu LM Eagle, Bales, Garman đều chuẩn xác thời điểm Apollo 11 (1969). |
| Giọng đọc đúng | 10 | 10 | Phát âm chuẩn và nhất quán với `qa/lexicon_ok.md`, không nuốt chữ, không lặp chữ, không vỡ tiếng. |
| **Tổng** | **92** | **100** | **0 lỗi nặng, 5 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0
