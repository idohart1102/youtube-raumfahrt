# Gói phiên Opus: chot · E007
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **16,666 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 188 |  |
| Trạng thái cổng | 1,185 |  |
| Bản cuối Neon High (dòng lỗi) | 5,556 |  |
| So kênh mẫu (dòng lỗi) | 2,937 |  |
| Điều 9 (phần máy điền) | 0 | chưa có |
| Ảnh xem trước + khung | 6,800 |  |

## Đề đã duyệt
- topic: Luca Parmitano – EVA-23 am 16. Juli 2013: Wasser im Raumanzug an der ISS
- angle: Echtzeit-Notfall im Weltall: 1,5 Liter Kühlwasser im Helm bei Schwerelosigkeit, Blindflug im Schatten der Erde und die übersehene Warnung von EVA-22 (NASA MIB 2014)
- length_group: 22-26
- skin: raumzeugen
- title_approved: An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser
- title_approved_by: Sếp, 2026-12-08, qua MrBeast (ngoại lệ ngoài bảng K1-K10, tiền lệ E003/E006)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Trạng thái cổng
E007_parmitano-eva23: bước 6-ban-cuoi, bộ áo raumzeugen, can_sep=False 
| Cổng | Kết quả | Vòng/trần | Điểm | Người chấm | Ghi chú |
|---|---|---|---|---|---|
| promise | ĐẠT: ĐẠT | 1/- | 93.0 | gemini-4-neon-medium | lỗi nặng 0 |
| facts | ĐẠT: ĐẠT | 2/- | 94.0 | gemini-4-neon-medium | lỗi nặng 0 |
| script-machine | ĐẠT: ĐẠT | 2/- |  | script_check.py | 0 lỗi |
| script | ĐẠT: ĐẠT | 2/3 | 94.0 | gemini-4-neon-high | lỗi nặng 0 |
| voice-machine | ĐẠT: ĐẠT | 6/- | 99.5 | voice.py | 4 nghi nặng |
| voice | ĐẠT: ĐẠT | 5/2 | 96.0 | gemini-4-neon-high | lỗi nặng 0 |
| plan-lint | ĐẠT: ĐẠT | 83/- |  | plan_lint.py | 0 lỗi |
| sheet | ĐẠT: mọi cảnh đã duyệt | /2 |  |  |  |
| audio-master | ĐẠT: ĐẠT | 2/- |  | mix_audio.py | -14.0 LUFS, đỉnh -1.5 dBTP |
| render-check | ĐẠT: ĐẠT | 2/- |  | render.py | 1325.7 s |
| final | ĐẠT: ĐẠT | 2/3 | 87.0 | gemini-4-neon-high | lỗi nặng 0 |
| meta | ĐẠT: ĐẠT | 3/- |  | meta_check.py | 0 lỗi |
| package | ĐẠT: ĐẠT | 2/- | 88.0 | gemini-4-neon-medium | lỗi nặng 0 |
| thumbnail | ĐẠT: ĐẠT | 4/3 | 93.0 | gemini-4-carbon-medium | lỗi nặng 0 |
| thumbnail-gpt | ĐẠT: mọi thumbnail ĐẠT | 10/- |  | cx/gpt-6.2-sol | chưa ĐẠT: không |
| thumbnail-vidiq | ĐẠT: ĐẠT | 7/- | 84 | vidIQ (Sonnet) | {'PA1-parmitano-wasser-im-helm-vidiq91.jpg': 91, 'PA2-raumanzug-warnung-ignoriert.jpg': 84} |
| chapter:ch00 | ĐẠT: ĐẠT | 2/3 | 93.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch01 | ĐẠT: ĐẠT | 2/3 | 89.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch02 | ĐẠT: ĐẠT | 4/3 | 89.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch03 | ĐẠT: ĐẠT | 5/3 | 92.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch04 | ĐẠT: ĐẠT | 2/3 | 87.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch05 | ĐẠT: ĐẠT | 5/3 | 89.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch06 | ĐẠT: ĐẠT | 3/3 | 87.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch07 | ĐẠT: ĐẠT | 2/3 | 86.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch08 | ĐẠT: ĐẠT | 2/3 | 85.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch09 | ĐẠT: ĐẠT | 3/3 | 92.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch10 | ĐẠT: ĐẠT | 3/3 | 88.0 | gemini-4-neon-high | lỗi nặng 0 |
| frame-check:ch00 | ĐẠT: ĐẠT | 2/- |  | frame_check.py | 6 cảnh |
| frame-check:ch01 | ĐẠT: ĐẠT | 2/- |  | frame_check.py | 7 cảnh |
| frame-check:ch02 | ĐẠT: ĐẠT | 4/- |  | frame_check.py | 16 cảnh |
| frame-check:ch03 | ĐẠT: ĐẠT | 5/- |  | frame_check.py | 24 cảnh |
| frame-check:ch04 | ĐẠT: ĐẠT | 2/- |  | frame_check.py | 13 cảnh |
| frame-check:ch05 | ĐẠT: ĐẠT | 5/- |  | frame_check.py | 21 cảnh |
| frame-check:ch06 | ĐẠT: ĐẠT | 3/- |  | frame_check.py | 15 cảnh |
| frame-check:ch07 | ĐẠT: ĐẠT | 2/- |  | frame_check.py | 12 cảnh |
| frame-check:ch08 | ĐẠT: ĐẠT | 2/- |  | frame_check.py | 15 cảnh |
| frame-check:ch09 | ĐẠT: ĐẠT | 3/- |  | frame_check.py | 28 cảnh |
| frame-check:ch10 | ĐẠT: ĐẠT | 3/- |  | frame_check.py | 27 cảnh |
| asset | ĐẠT: mọi ảnh AI ĐẠT | 13/- |  | cx/gpt-6.2-sol | chưa ĐẠT: không |

tư liệu thật 0.761 (video thuần 0.19, ảnh/tài liệu gốc 0.571), 239 cảnh, thẻ 0, ảnh AI {'ki': 0, 'illustration': 0}, điểm cuối 87.0, chi phí {'tts_chars': 36029, 'images': 73, 'vidiq_calls': 7, 'gpt_calls': 55, 'gemini_calls': 65}
Còn thiếu để chốt: không
Thumbnail (v5.4, 2 phương án): đã trình 2 phương án: giao kho cả 2, Sếp chọn khi đăng

## Bản cuối Neon High (dòng lỗi)
(trích 45 dòng từ qc-final_v2.md)
| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
| 01:05–01:13 | Nhẹ | Hình trang báo cáo MIB (`Figure 1-1` kèm đoạn chữ tiếng Anh dài về sự cố máy hút bụi sau EVA) kéo dài ~8 s trong khi lời đang giải thích trọng lực trên Trái Đất và không có chiều „xuống“ trong vi trọng lực → lệch ý lời đọc, nền trắng tinh cũng làm thanh dòng thời gian bị chìm. | Cắt ngắn hoặc thay bằng cảnh tư liệu nước lơ lửng/sinh hoạt vi trọng lực trên ISS (hoặc vào sớm hơn cảnh chuyển sang sa bàn giọt nước) cho lời „Auf der Erde wäre so ein Leck lästig…“. |
| 02:14–02:21 | Nhẹ | Chuỗi ảnh dọc thời thơ ấu và chân dung Parmitano có dải đen dọc (pillarbox) rất dày hai bên chiếm ~50% khung hình trong 8 giây liền. | Phóng cắt nhẹ (crop/fill) hoặc đặt nền mờ đồng bộ (blurred backdrop/dark canvas) cho đoạn ảnh dọc trong tư liệu hồ sơ Parmitano để bỏ dải đen trơ hai bên. |
| 02:29–02:41 & 02:46–02:58 | Nhẹ | Hai cảnh tĩnh dài liên tiếp (~12–13 s ảnh tập thể 6 người ESA và ~13 s minh họa bể tập `ESA-Trainingsbecken · Köln` không có diễn biến đồ họa), tạo cảm giác chùng nhịp giữa chương 2. | Chia đôi bằng 1 cảnh chuyển (ví dụ cận mặt Parmitano/Gerst trên ảnh tập thể hoặc cảnh tập bể NBL/huấn luyện ESA) hoặc thêm hoạt họa đơn giản (đường quỹ đạo tập/chú thích ngắn) trong cảnh bể tập. |
| 02:42–02:45 | Nhẹ | Chú thích `s402_b` (`„Alexander Gerst · 2013“`) chữ trắng đặt thẳng lên bộ đồ vũ trụ trắng ở góc dưới trái khiến phần `„Gerst · 2013“` gần như mất hẳn, rất khó đọc ở 480p; đồng thời lời đang đọc thẳng *„Einer von ihnen ist Alexander Gerst“* nên chân dung không phải hình khó hiểu. | Thêm nền dải bóng tối (gradient scrim) góc dưới trái để chữ đọc rõ ở 480p (nếu giữ làm nhãn năm 2013), hoặc bỏ hẳn chú thích vì ảnh tự rõ theo lời. |
| 03:44–03:48 | Nhẹ | Thẻ thông tin `c02_16` (`„Chris Cassidy · NASA-Astronaut, 43“`) lặp nguyên vẹn thông tin lời đang đọc cùng lúc (*„Chris Cassidy von der NASA, 43 Jahre alt“*), không mang thông tin mới; phần `„, 43“` rơi vào sọc trắng cờ Mỹ bị mờ ở 480p. | Đổi nội dung mang thông tin mới từ `facts.md` (ví dụ `„Chris Cassidy · EV1, roter Streifen“` – EV1, sọc đỏ, hoặc `„Chris Cassidy · 2. Raumflug, STS-127“`) và thêm bóng tối nhẹ góc dưới trái. |
| 05:11–05:15, 05:21–05:27, 05:34–05:37, 07:08–07:10 | Nhẹ | Lặp lại nguyên xi 4 đoạn tư liệu đã dùng ở phần mở đầu Hook (05:11 lặp 00:37; 05:21 lặp 00:41; 05:34 lặp 00:24; 07:08 lặp 00:49). | Thay bằng các đoạn cắt khác từ băng EVA-23 (`F01`), ảnh EVA-23 và các góc máy khác của phòng điều khiển Houston để tránh cảm giác lặp cảnh. |
| 05:38–05:50 | Nhẹ | Ở cảnh đồ họa mũ `05:49–05:50`, chữ `„Beutel geleert“` (đã hút cạn túi) màu xanh nhạt đặt đè lên viền mũ trắng rất khó đọc; hai dòng tiêu đề căn giữa phía trên `„Cassidy prüft das Visier“` (05:38) và `„Verdacht: Trinkbeutel“` (05:47) mang hơi hướng slide và lặp ý lời đọc. | Dịch nhãn `„Beutel geleert“` ra vùng nền xanh tối bên phải hoặc tăng tương phản; bỏ/thu gọn hai dòng tiêu đề kiểu slide phía trên. |
| 07:01–07:03 | Nhẹ | Trong tiếng gốc `o05` của Luca Parmitano (*„Aber woher kommt es dann? Es ist zu viel.“* – Nhưng vậy thì nó từ đâu ra? Nhiều quá rồi.), phụ đề không ghi tên người nói (theo luật dưới 60 s) trong khi hình cắt thẳng sang ảnh 2 nhân viên mặt đất Houston đeo tai nghe → dễ khiến người xem hiểu nhầm người ở Houston đang nói câu này. | Đổi hình đoạn `07:01–07:03` sang băng camera mũ/cảnh EVA ngoài trạm của Parmitano (hoặc hiển thị lại tên `Luca Parmitano` trên phụ đề nếu giữ ảnh phòng điều khiển). |
| 07:07–07:10 | Nhẹ | Thẻ thông tin `ch03_s35` (`„13:05 UTC · Entscheidung in Houston“`) gần như lặp lại lời đọc cùng lúc (*„Um 13:05 Uhr fällt in Houston eine Entscheidung“*), chỉ bổ sung `UTC`. | Có thể rút gọn thành mốc mới hơn (ví dụ `„13:05 UTC · PET 01:08 · Houston“`) hoặc giữ nguyên nếu muốn nhấn mốc đồng hồ. |
*(Lưu ý: đoạn cắt ở 07:21,86 ngay chữ „Shane Kim…“ là điểm chia tự động giữa đoạn 1/3 và 2/3, không tính lỗi.)*
3. **Vài điểm hụt nhịp / dễ hiểu nhầm người nói**: Hai cảnh tĩnh ~12–13 s liên tiếp ở 02:29–02:58 làm chùng nhẹ nhịp Chương 2, và cảnh 2 nhân viên đeo tai nghe ở Houston dưới tiếng gốc không gắn tên của Parmitano (`o05`, 07:01–07:03) dễ gây nhầm người nói.
KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0
- **Logo R góc phải trên**: có mặt liên tục từ 00:00 đến 07:21 (có quầng tối nhẹ nên vẫn thấy trên trang PDF trắng). Không có nhãn AI, không có „Symbolbild“, không có chữ nguồn/credit/giấy phép, không có chữ „KAPITEL“ trên tên chương.
- **Giọng đọc (Konrad) & O-Ton**: sạch lỗi phát âm; toàn bộ tên riêng và thuật ngữ (`Capcom`, `ISS`, `Houston`, `Z1`, `Quest`, `Pawel Winogradow`, `Fjodor Jurtschichin`, `Karen Nyberg`, `3011`, `EVA-22`, `Fan-Pump-Separator`, `FPS`, `innere Luke`, `Rettungsmanöver, sondern das Ende`) khớp `qa/lexicon_ok.md`, ngữ điệu tự nhiên. Tiếng gốc `o06` (00:04–00:14, Shane Kimbrough) rõ, nhạc tắt sạch dưới tiếng gốc, phụ đề 2 dòng không ngoặc kép, tên + ngày chỉ ở khối đầu và đọc rõ ở 480p.
| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
| 00:08–00:14, 00:39–00:43, 07:21 | Nhẹ | **Lặp cảnh mạnh và lệch nội dung**: cùng một góc quay tổ bay bên trong ISS trước cửa chốt gió Quest (áo xanh dương lưng lưới đen, ống thông gió đỏ) bị dùng lại tới **6 lần** trong đoạn 2/3 (đúng chỗ ở 04:34, 04:41, 04:55, nhưng lạc cảnh ở 00:08 khi Kimbrough mới ra lệnh quay về, 00:39 khi hỏi vì sao Parmitano về một mình, và đặc biệt ở **07:21** giữa chương 8 đang giải thích nước tràn trong cụm FPS ở phòng thí nghiệm). | Thay cảnh 00:08–00:14 bằng hình phòng điều khiển Houston/EVA ngoài trạm; thay 00:39–00:43 bằng hình Parmitano/Cassidy ngoài ISS; thay
| 00:47–00:51 | Nhẹ | **Sa bàn lộ đồ họa máy**: khung `Unity` và `Z1-Segment · Cassidy` vẽ bằng 2 hình chữ nhật nét trắng đơn sơ trên nền Trái Đất, trong khi ngay giây 00:52 đã có sẵn mô hình 3D/PNG ISS hoàn chỉnh (vi phạm luật dựng sa bàn mục 7). | Dùng chung asset mô hình ISS của cảnh 00:52 cho cảnh 00:47–00:51, đánh dấu vị trí `Unity` và giàn `Z1` trực tiếp trên mô hình đó. |
| 01:34–01:35 | Nhẹ | **Chữ thừa khó đọc cạnh tên chương**: dòng chữ xám tối `ISS im Erdschatten · 2013` hiện cạnh tên chương `Blindflug` ngay trên mô hình 3D tối màu — gần như không đọc được ở 480p, không nằm trong danh sách chú thích/thẻ thông tin của kế hoạch cảnh, và gắn năm lên mô hình đồ họa. | Bỏ dòng chữ `ISS im Erdschatten · 2013` ở cảnh mở đầu chương `Blindflug` (chỉ giữ tên chương `Blindflug`). |
| 02:05–02:10, 02:33–02:38, 04:23–04:27, 04:51–04:54, 05:13–05:35, 05:55–06:16, 06:33–06:43, 07:14–07:20 | Nhẹ | **Thanh dòng thời gian chương mờ và đè chữ trên trang PDF trắng**: khi chiếu các trang báo cáo MIB nền trắng, chữ trắng/xám nhạt của thanh dòng thời gian sát mép dưới gần như tàng hình và chồng trực tiếp lên dòng chữ đen của tài liệu. | Thêm dải mờ tối mỏng (gradient chân khung) ở mép dưới màn hình cho mọi cảnh chiếu trang tài liệu trắng để thanh dòng thời gian luôn rõ và tách khỏi chữ tài liệu. |
| 02:15–02:22 & 02:27–02:29 | Nhẹ | **Lặp ảnh và lệch ánh sáng bối cảnh**: dùng lại gần như cùng một ảnh chân dung Parmitano trong bộ EMU dưới ánh nắng gắt cách nhau 5 giây (chỉ đổi khung cắt cao hơn) ngay lúc lời kể đang tả bóng tối mịt mùng trong bóng Trái Đất (`Blindflug`). | Giữ tối đa 1 lần dùng hoặc thay 02:15–02:22 / 02:27–02:29 bằng cảnh EVA quay trong bóng tối hoặc cận cảnh mũ/giọt nước tối hơn để hợp không khí mất tầm nhìn. |
| 02:39–02:42 & 05:06–05:12 | Nhẹ | **Lặp cùng một clip EVA cho 2 ngày khác nhau**: đoạn video EVA ám tím (tay phi hành gia cầm hộp dụng cụ ngoài trạm) dùng ở 02:39–02:42 cho sự kiện **16/07 (EVA-23)** rồi bị lặp y nguyên làm nền tên chương `Eine Woche vorher` ở 05:06–05:12 cho sự kiện **09/07 (EVA-22)**. | Thay clip nền tên chương `Eine Woche vorher` (05:06–05:12) bằng tư liệu thật của chính **EVA-22 ngày 09/07** (ví dụ băng F03 hoặc ảnh I05–I07). |
| 04:05–04:08 & 04:12–04:16 | Nhẹ | **Đồ họa kiểu slide đơn điệu**: 04:05–04:08 chỉ có nền xanh tối với chữ `Quest-Schleuse · Funkstille`; 04:12–04:16 dùng 2 vòng tròn trắng nối bằng 1 đoạn thẳng (`Handschuhdruck als Signal`, lộ đồ họa máy mục 7). Xen giữa là 04:09–04:11 cắt sang phòng điều khiển sáng trưng khi lời đang tả Parmitano thở nông trong chốt gió chật hẹp. | Thay 04:05–04:08 bằng ảnh chốt gió Quest/mũ kín; thay 04:12–04:16 bằng asset găng tay EMU hoặc ảnh thật 2 phi hành gia trong chốt gió thay cho 2 vòng tròn máy vẽ. |
| 05:13–05:35 & 05:55–06:16 | Nhẹ | **Chùng nhịp rõ rệt ở chương 7 (`Eine Woche vorher`)**: trong 87 giây của chương 7 có tới **45 giây chiếu liên tiếp các trang PDF tiếng Anh chữ đặc** (23 giây liền ở 05:13–05:35, 22 giây liền ở 05:55–06:16), dễ gây chán/muốn tua với khán giả tiếng Đức. | Xen kẽ băng/ảnh thật của EVA-22 (F03, F06 phỏng vấn sau EVA-22, ảnh EMU 3011 trong Quest) và phóng cận (zoom highlight) đúng 1–2 câu then chốt trên trang PDF thay vì để nguyên trang chữ dày quá 5–6 giây. |
| 05:20–05:23 | Nhẹ | **Thẻ thông tin đặt chưa đúng vật và ít thông tin mới**: thẻ `EMU 3011 · 0,5 bis 1 Liter` đặt lên trang PDF toàn chữ (không phải hình bộ đồ EMU 3011, luật soi hình mục 14) và lặp lại đúng con số `"Einen halben bis einen ganzen Liter"` mà lời đọc vừa đọc ngay giây đó. | Chuyển thẻ sang một cảnh có hình bộ đồ EMU 3011 (ví dụ ảnh chốt gió/bộ đồ thật) hoặc đổi nội dung thẻ bổ sung thông tin mới hơn. |
| 05:31–05:35 & 07:14–07:20 | Nhẹ | **Lặp y nguyên một trang PDF và lộ sớm kết luận**: trang Executive Summary của báo cáo MIB (`In summary, the causes for this mishap evolved from (1) inorganic materials causing blockage of the drum holes...`) bị dùng 2 lần; ở 05:31–05:35 lời đang kể giả thuyết sai về van cắn túi nước nhưng hình lại chiếu đoạn lộ nguyên nhân tắc lỗ trống của chương 8. | Ở 05:31–05:35 thay bằng phóng cận hình `Figure 3-16` (phần `Bite-valve`) hoặc ảnh thật Parmitano trong chốt gió, giữ trang Executive Summary cho đúng chỗ 07:14–07:20 ở chương 8. |
| 05:36–05:41 | Nhẹ | **Lệch sắc thái hình với lời**: ảnh hai nhân viên điều khiển Houston cười tươi rói trong khi lời đang nhắc lại cuộc gọi radio đầy lo lắng của Parmitano (`„Ich glaube nicht, dass es aus dem Trinkbeutel kommt.“`). | Đổi sang khung hình phòng điều khiển nghiêm túc hoặc cảnh Parmitano đang làm việc ngoài trạm ở EVA-23. |
| 05:44–05:46 | Nhẹ | **Chữ trong minh họa khó đọc ở 480p**: dòng `Wasser kommt weiter` màu xanh lam nhạt đặt chồng trực tiếp lên phần mũ/cổ màu trắng sáng, độ tương phản rất thấp. | Đổi vị trí dòng chữ ra vùng nền tối bên phải/dưới hoặc thêm nền tối mờ phía sau chữ. |
| 06:33–06:35 | Nhẹ | **Tên chương đè chữ trên nền sáng**: tên chương màu trắng `Acht verstopfte Löcher` đặt trực tiếp lên trang PDF nền trắng có chữ đen dày đặc (`Figure 3-2`), làm chữ tên chương chồng lên chữ tài liệu (lỗi vặt mục 18). | Đặt tên chương `Acht verstopfte Löcher` lên nền tối (ví dụ phần mở đầu của sa bàn FPS hoặc ảnh bộ đồ EMU nền tối) thay vì đặt lên trang PDF trắng. |
| 07:05–07:06 | Nhẹ | **Nhảy hình nhẹ (jump cut) ở sa bàn trống tách nước**: cắt từ đồ họa trống tách nước ghi `8 Löcher · 0,7 mm` góc phải sang đúng hình trống đó nhưng đổi chữ thành `8 Bohrungen · Ø 0,7 mm` ở chính giữa, gây cảm giác giật thừa. | Gộp thành một cảnh sa bàn liên tục mượt mà (chỉ hiện nhãn một lần, tiếp nối bằng hiệu ứng 8 lỗ bị bít dần bởi silicat). |
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 15 | Nhịp ch04–06, ch08 rất tốt; trừ điểm chỗ chùng nặng 45 s PDF ở ch07 và 2 cảnh slide đơn điệu ở ch06. |
| Giọng đọc đúng | 10 | 10 | Không có lỗi phát âm, khớp `lexicon_ok.md`, ngữ điệu tự nhiên. |
| **Tổng** | **100** | **84** | **0 lỗi nặng**, toàn bộ là lỗi nhẹ có thể gom chỉnh gọn (ưu tiên sửa 07:21, 06:33, 05:06 và nền mờ dưới thanh thời gian trên PDF). |
KẾT LUẬN: ĐẠT; ĐIỂM: 84; LỖI NẶNG: 0
| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
| 00:40–00:42 | Nhẹ | Lặp ảnh tài liệu: trang thư ký báo cáo MIB (`1.2 Transmittal Letter`, ngày 20.12.2013, chữ ký Chris Hansen) bị dùng trước ở đây (cắt gần) khi lời nói về bộ lọc chuẩn bị dưới mặt đất, rồi dùng lại y hệt ở `01:08–01:16` (nơi khớp lời hơn). | Đổi cảnh `00:40–00:42` (câu *"Er kam aus einem Filter, vorbereitet auf der Erde"*) sang ảnh/tư liệu phòng thí nghiệm hoặc cơ sở mặt đất / trang báo cáo phần ALCLR thay vì trang thư ký ngày 20.12.2013. |
| 00:50–00:53 | Nhẹ | Chữ tên chương `"Ein Schnorchel im Helm"` màu trắng đặt vắt ngang nền giấy trắng và dòng chữ đen của trang PDF báo cáo MIB (`1.4 Executive Summary`), khiến nửa sau `"im Helm"` rất khó đọc (lỗi #18). | Thêm lớp phủ tối (gradient/scrim) sau tên chương ở góc dưới trái hoặc dùng cảnh nền tối hơn cho 3–4 giây mở đầu Ch09. |
| 02:21–02:25 | Nhẹ | Sắc thái hình hơi lệch lời: lời nói về *"früheren Katastrophen"* (các thảm họa trước đây của NASA) nhưng hình trong chốt gió cho thấy Karen Nyberg đang cười tươi khi xử lý bộ đồ (đồng thời cùng góc máy với cảnh `00:00–00:03`). | Thay bằng ảnh/tư liệu nghiêm túc hơn (ví dụ phòng điều khiển Houston, khung ISS tối hoặc trang báo cáo MIB). |
| 04:14–04:27 | Nhẹ | Hai vấn đề trên sa bàn mũ Tim Kopra 2016: (1) chữ `"Tim Kopra"` (`04:16–04:20`) và `"4 h 43 min · Abbruch"` (`04:22–04:27`) màu xanh nhạt đặt đè trực tiếp lên phần mũ/tai nghe màu xám sáng, tương phản rất kém và khó đọc ở cỡ điện thoại 480p; (2) dùng mẫu mũ cắt cũ năm 2013 (không có miếng thấm HAP và ống thở) đúng lúc lời đọc *"Das Polster ist feucht"* (`04:19–04:20`). | Dùng lại lớp mũ cắt đã có HAP + Schnorchel (như ở `02:38`/`03:50`) cho cảnh Kopra 2016; đưa chữ `"Tim Kopra"` và `"4 h 43 min · Abbruch"` ra vùng nền xanh đậm bên trái/trên bằng chữ trắng rõ nét. |
| 04:28–04:33 | Nhẹ | Lặp nguyên vẹn đoạn video EVA-23 của Parmitano đã phát ở `02:08–02:12` (cờ Ý trên tay áo, góc nhìn chấm tròn đen trên tấm trắng). Ngoài ra, cảnh mở đúng câu *"Kopras Anzug trägt die Nummer 3011"* dễ khiến người xem nhầm là EVA năm 2016 của Kopra (người Mỹ) trước khi nghe câu sau *"Es ist derselbe Anzug wie 2013"*. | Thay bằng một đoạn cắt khác của EMU 3011 (ưu tiên ảnh/clip trong chốt gió hoặc một đoạn khác chưa dùng của EVA-23/EVA-22), tránh lặp y hệt `02:08–02:12`. |
| 05:44–05:50 | Nhẹ | Thẻ chữ toàn màn hình `"Juli 2021 / Start des Moduls Nauka / Russisches ISS-Forschungsmodul"` trên nền xanh trơn kéo dài 7 giây, kiểu giống slide và lặp gần nguyên ý lời đọc (*"Nauka, das russische Modul, startete erst am 21. Juli 2021"*). | Thay bằng ảnh/clip tư liệu thật về Nauka (phóng Proton-M hoặc ghép nối 2021), nếu cần mốc ngày chỉ dùng thẻ thông tin 1 dòng góc dưới trái. |
| 06:00–06:04 | Nhẹ | Lặp nguyên cùng một bức ảnh Parmitano đi EVA năm 2019 (bên hộp thiết bị trắng) với cảnh `06:12–06:19` ngay sau đó (chỉ cách nhau 7 giây). | Giữ ảnh này cho `06:12–06:19` (đoạn nói đi EVA 4 lần sửa AMS-02); đổi `06:00–06:04` (câu *"2019 fliegt er ein zweites Mal, Mission Beyond"*) sang ảnh khác của Mission Beyond (ví dụ lễ phóng Sojus MS-13 hoặc ảnh chân dung Expedition 60/61). |
| 06:43–06:58 | Nhẹ | Một ảnh tĩnh (phi hành gia bên lớp bọc bạc ngoài ISS) giữ nguyên suốt 16 giây (vượt mức 12 giây trong tờ luật #17), gây hơi tĩnh ở đoạn đọc trích dẫn cuối. | Chia đoạn trích dẫn `06:43–06:58` thành 2 cảnh (mỗi cảnh ~7–8 giây, ví dụ nối sang 1 toàn cảnh ISS trên nền Trái Đất/bóng tối). |
| 07:04–07:21 | Nhẹ | Chữ `"Raumzeugen"` màu xanh nhạt hiện ở chính giữa màn hình suốt 18 giây cuối (vùng end screen). Luật đoạn 3/3 yêu cầu 15–20 giây cuối để trống hoàn toàn không có chữ (chỉ nền tối + logo R ở góc phải trên; lỗi #20) để tránh đè lên thẻ end screen của YouTube. | Bỏ dòng chữ `"Raumzeugen"` ở màn hình kết `07:04–07:21`, giữ nền tối trống và logo R góc phải trên. |
KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0

## So kênh mẫu (dòng lỗi)
(trích 34 dòng từ vs-reference_v1.md)
- **Điểm trừ nhẹ so với kênh mẫu**: Kênh mẫu (*Spinne*, *Opportunity*) thường chốt câu hỏi treo tường minh ngay trong 45–50 giây đầu. Ở E007, phần câu hỏi hai vế đầy đủ — nhất là cú móc rất mạnh về việc bộ đồ đã *„eine Woche vorher schon angekündigt“* (báo trước đúng lỗi này từ một tuần trước) — lại đặt ở `01:45–01:57`, sau đoạn giải thích vật lý (`01:00–01:44`).
- `05:03–06:35`: Chuỗi điều tra dồn dập mỗi 30–50 giây: câu nói có sức nặng về sau (`05:16`), kiểm chứng uống cạn túi nước 1 lít nhưng nước vẫn tăng (`05:47–05:57`), Cassidy nghi mồ hôi/nước tiểu (`05:58`), manh mối vị lạ và lạnh dẫn tới áo làm mát *„Kühlunterwäsche“* (`06:05–06:35`).
- **So với kênh mẫu**: Chương 1 và chương 3 giữ nhịp điều tra tốt ngang hoặc sắc hơn chuẩn 1–1,5 phút/cú rẽ của Sternenakte; chỉ chương 2 (`02:09–04:16`) bị dàn trải nhẹ.
- **Tỉ lệ tư liệu thật cao (~84%)**: Phần minh họa/thẻ đồ họa chỉ chiếm khoảng 69 giây/442 giây (`00:33–00:36`, `01:14–01:39`, `02:46–02:58`, `03:08–03:18`, `03:36–03:43`, `05:38–05:43`, `05:47–05:50`, `06:57–06:59`, `07:20–07:21`). Vượt xa Sternenakte (~43% tư liệu NASA ở *Spinne*) và tránh hoàn toàn lỗi ảnh AI sai lịch sử của Kosmos Archiv.
- **Tiếng gốc & hiệu ứng**: Nhạc hạ mượt mỗi khi vào 5 đoạn bộ đàm (`00:41`, `05:16`, `05:58`, `06:42`, `07:00`), tiếng bíp/nhiễu vô tuyến (`05:27`, `05:58`, `06:04`, `06:42`) tạo cảm giác tài liệu thật. Các cú chuyển chương (`01:00`, `02:09`, `04:36`, `07:16`) có tiếng trầm nhẹ gọn gàng.
- **Điểm có thể nâng thêm**: Hiệu ứng không gian nền (tiếng quạt tuần hoàn trong mũ ở đoạn minh họa `01:14–01:39`, tiếng nước/bể lặn nhẹ ở `02:46–03:18`, tiếng phòng điều khiển ở `07:08`) còn mỏng; nếu thêm vài nhịp ngắt nhạc dứt khoát trước câu đắt (như `05:55` *„und das Wasser am Hinterkopf wird trotzdem mehr“* – nước sau gáy vẫn nhiều thêm) sẽ tăng độ căng rõ hơn.
- *Chỗ kênh mẫu hơn*: Sternenakte (*Spinne* `0:00–0:47`, *Opportunity* `0:00–0:45`) khóa chặt toàn bộ câu hỏi trung tâm trước khi sang đoạn giải thích nền. E007 để câu hỏi thứ hai (*bộ đồ đã báo trước lỗi từ 1 tuần trước*) sang tận `01:45–01:57`.
3. **Sức nặng kể chuyện của góc Đức (DACH)**:
KẾT LUẬN: ĐẠT; ĐIỂM: 80; LỖI NẶNG: 0.
- **Điểm trừ nhẹ:** 00:00–00:04 mở bằng khung thẻ tên tĩnh trên nền tối (do nối đoạn), và ảnh **00:17–00:22** (Parmitano cười nhẹ lúc mặc đồ trước chuyến bay) làm chùng nhẹ độ căng thẳng ngay sau lệnh hủy EVA.
- Chốt luận điểm điều tra rất gọn và đanh (*Fehldiagnose* — chẩn đoán sai ở **05:52**; câu trích báo cáo rằng sự cố hoàn toàn có thể ngăn chặn được ở **06:13–06:22**).
- Tỉ lệ tư liệu thật (video EVA ngoài không gian, video thật bên trong ISS lúc tháo mũ hứng quả cầu nước ở **04:34–04:50**, ảnh kính mũ đọng giọt nước ở **02:11–02:14** và **02:30–02:32**, ảnh tập bể bơi khi nhắc Köln/Houston ở **03:01–03:07**, ảnh nhìn qua ô cửa khoang Quest ở **03:12–03:18**, ảnh phòng điều khiển Houston ở **03:43–04:04**, trang tài liệu gốc NASA/ESA) chiếm rất cao (~75–80% đoạn), vượt xa mức ~43% tư liệu thật của *„Spinne ins All“* và tránh hoàn toàn lỗi ảnh AI sai thời đại mà kênh Kosmos Archiv bị khán giả chê.
- **Lệch tông cảm xúc ở 3 ảnh thật:** **00:17–00:22** (Parmitano cười nhẹ lúc mặc đồ), **01:14–01:16** (Parmitano mặc áo phông vàng trong khoang giữa lúc đang kể mất liên lạc ngoài không gian), và rõ nhất là **05:36–05:41** (hai nhân viên Mission Control cười tươi nhìn ống kính đúng lúc giọng đọc đang nhắc lời kêu cứu về túi nước và chẩn đoán sai).
- **Lặp góc quay & tài liệu:** Cùng góc quay cửa khoang trong ISS (có ống đỏ trên trần) xuất hiện dày ở **00:08–00:14**, **00:39–00:43**, **04:34–04:59**, **07:21**; trang báo cáo MIB ở **05:31–05:35** lặp lại ở **07:14–07:20**; đoạn **05:55–06:16** (21 giây liền toàn văn bản PDF chữ nhỏ) khá nặng mắt trên màn hình điện thoại; khung **04:05–04:08** và **04:12–04:16** (chữ đơn và hai vòng tròn sơ đồ) hơi trống so với mặt bằng đồ họa chung.
- **Mixing tốt hơn kênh mẫu:** Nhạc nền phim tài liệu đổi sắc thái rõ theo từng chương (**00:15**, **01:33**, **03:26**, **05:06**, **06:33**), âm lượng nằm gọn dưới giọng đọc Konrad, tuyệt đối không bị lấn tiếng như lỗi khán giả từng chê ở các video *Opportunity* và *Psyche* của Sternenakte.
- **Thiếu SFX kể chuyện:** Suốt 7 phút 21 giây hầu như chỉ có giọng + nhạc nền đều và tiếng chuyển rất nhẹ đầu chương; thiếu điểm nhấn âm thanh vật lý cực khẽ ở các mốc giàu cảm giác như nhiễu bộ đàm (**01:03–01:13**), bóng tối ập xuống (**01:29–01:36**), khí nạp cân bằng áp suất (**03:43**), hay tiếng cơ khí mảnh khi trục quay 19.000 vòng/phút (**06:44**).
2. **Kỷ luật tông cảm xúc của hình ảnh:** Kênh mẫu giữ không khí hình khớp chặt trạng thái câu chuyện, tránh đưa ảnh PR cười tươi vào đoạn báo động/phanh phui sai sót như ở **00:17–00:22** và **05:36–05:41**.
3. **Sức nặng của móc nối Đức–Áo–Thụy Sĩ (DACH):** Đoạn 2/3 có một điểm chạm Đức tự nhiên ở **03:04** (*„in Köln und später in Houston“* — tập dưới nước ở Köln rồi Houston), nhưng chỉ lướt qua 2 chữ địa danh; trong khi cả Sternenakte lẫn Kosmos Archiv đều biến góc DACH thành một chi tiết/nhân vật có độ nặng đáng nhớ hơn (vẫn giữ đúng sự thật).
2. **Rà soát „tông biểu cảm“ khi chọn ảnh tư liệu:** Thêm bước kiểm nhanh biểu cảm nhân vật trong ảnh tĩnh trước khi khóa EDL; loại ảnh cười/tạo dáng sự kiện khỏi các đoạn đang mô tả nguy hiểm hoặc lỗi quy trình.
KẾT LUẬN: ĐẠT; ĐIỂM: 78; LỖI NẶNG: 0.
- *Điểm trừ nhẹ*: Do điểm cắt chia 3 phần nên **00:00** vào giữa câu, và ngay sau tiêu đề chương (**00:58–01:01**) lại rơi sang cảnh Trái Đất quay từ quỹ đạo hơi chung chung.
- **00:14–00:39**: Lật nguồn lỗi — không từ vũ trụ mà từ bộ lọc chuẩn bị trên mặt đất.
- **00:50–01:45**: Từ lỗi kỹ thuật rẽ sang lỗi văn hóa an toàn `Normalisierung von Abweichungen` (bình thường hóa sai lệch), kèm phép so sánh đời thường sắc nét ở **01:40** (`wie eine Warnleuchte im Auto` — như đèn cảnh báo trên ô tô sáng hàng tuần tới khi không ai để ý), tiệm cận tốt tay nghề so sánh đời thường của Sternenakte và Kosmos Archiv.
- **02:02–02:19**: Thêm bằng chứng bị bỏ qua ở phút 38 (cảm biến CO2 lỗi do ẩm).
- **02:33–03:03**: Hé lộ hai món sửa đổi trực quan trong mũ (`Saugpolster` — miếng đệm thấm hút HAP và `Schnorchel` — ống thở).
- **05:53–06:27**: Nhánh hậu chuyện giàu cảm xúc — Parmitano trở lại năm 2019 làm chỉ huy người Ý đầu tiên của ISS, ra ngoài 4 lần sửa máy dò AMS-02 (góc Đức lần 3: RWTH Aachen và KIT Karlsruhe ở **06:21–06:26**).
- *Điểm trừ nhẹ*: Đoạn rẽ sang mô-đun Nauka (**05:33–05:52**) hơi loãng cảm xúc ngay trước cao trào trở lại của Parmitano.
- **Tỉ lệ tư liệu thật cao (~85% thời lượng nội dung, không tính thẻ kết)**: Phần lớn là ảnh thật NASA/ESA, video thật trên ISS/Mission Control và trang báo cáo gốc NASA MIB. Đồ họa mặt cắt mũ (**00:04–00:13**, **02:38–03:03**, **03:50–03:57**, **04:14–04:27**, **05:25–05:29**) và sơ đồ đường về cửa xả áp (**06:28–06:37**) sạch, tách bạch rõ là minh họa, hoàn toàn tránh được lỗi ảnh AI sai lịch sử mà Kosmos Archiv bị khán giả chê nặng. Hình Gerst (**03:25–03:49**), Maurer (**04:34–05:24**) và Parmitano 2019/AMS-02 (**05:53–06:27**) khớp lời rất chắc.
- **Các lỗi hình ảnh cụ thể cần lưu ý**:
2. **SFX quá thưa**: Hầu như không có lớp âm thanh vi mô (tiếng giấy/hồ sơ rất nhẹ khi mở trang MIB ở **00:17**, **00:40**, **01:02**; âm nhấn nhẹ khi bật nhãn minh họa mũ ở **00:04**, **02:38**, **04:14**; tín hiệu đo từ xa rất khẽ ở **02:02**).
- Độ trung thực tư liệu vượt hẳn Kosmos Archiv (không có ảnh AI sai lịch sử bị khán giả bắt lỗi) và tỉ lệ tư liệu thật (~85%) cao hơn nhiều so với *Spinne ins All* của Sternenakte (~43% NASA).
3. **Khắc phục lỗi chữ chìm trên đồ họa**: Ở **04:16–04:27**, chữ xanh đè nền mũ sáng làm giảm độ rõ trên di động (nơi kênh mẫu luôn giữ độ tương phản cực cao).
4. **Đuôi nhạc và câu gợi suy ngẫm trước màn hình kết**: Thay vì tắt nhạc ở **07:05** rồi im lặng 17 giây trên thẻ `Raumzeugen`, hãy cho nhạc nền dịu chảy tiếp 12–15 giây trong ô màn hình kết (YouTube End Screen) rồi tắt dần, và trước khi dứt lời có thể mở nhẹ một câu gợi thảo luận tự nhiên (giữ chất điềm đạm của Raumzeugen, không hô hào đăng ký trong video) để kích thích bình luận tương tự cách các video 30–40 phút thành công tạo tranh luận ở phần bình luận.
KẾT LUẬN: ĐẠT; ĐIỂM: 77; LỖI NẶNG: 0.

## Ảnh xem trước + khung (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/goi-dang/preview.png` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/preview/F01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/preview/F03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/preview/F04.jpg` (~1,700 token)
