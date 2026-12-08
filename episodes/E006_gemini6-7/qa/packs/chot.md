# Gói phiên Opus: chot · E006
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **17,913 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 232 |  |
| Trạng thái cổng | 1,049 |  |
| Bản cuối Neon High (dòng lỗi) | 5,469 |  |
| So kênh mẫu (dòng lỗi) | 1,974 |  |
| Điều 9 (phần máy điền) | 689 |  |
| Ảnh xem trước + khung | 8,500 |  |

## Đề đã duyệt
- topic: Gemini 6A và 7 (12-16/12/1965): động cơ Titan II tắt trên bệ sau đánh lửa, Wally Schirra không kéo ghế phóng; nắp nhựa bỏ quên; 3 ngày sau gặp Gemini 7 cách 30 cm; Borman và Lovell 14 ngày trong khoang
- angle: Tắt máy trên bệ 1,2 giây, quyết định không kéo ghế phóng, nắp nhựa bỏ quên và cuộc gặp 30 cm trên quỹ đạo
- length_group: 15-20
- skin: raumzeugen
- title_approved: Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet
- title_approved_by: Sếp, 2026-12-08, duyệt trực tiếp PA3 (vidIQ 81, ngoại lệ ngoài bảng K & không tên sứ mệnh; đưa Gemini 6 vào thumbnail/mô tả/thẻ)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Trạng thái cổng
E006_gemini6-7: bước 6-ban-cuoi, bộ áo raumzeugen, can_sep=False 
| Cổng | Kết quả | Vòng/trần | Điểm | Người chấm | Ghi chú |
|---|---|---|---|---|---|
| promise | ĐẠT: ĐẠT | 1/- | 88.0 | gemini-4-neon-medium | lỗi nặng 0 |
| facts | ĐẠT: ĐẠT | 2/- | 96.0 | gemini-4-neon-medium | lỗi nặng 0 |
| script-machine | ĐẠT: ĐẠT | 8/- |  | script_check.py | 0 lỗi |
| script | ĐẠT: ĐẠT | 2/3 | 95.0 | gemini-4-neon-high | lỗi nặng 0 |
| voice-machine | ĐẠT: ĐẠT | 4/- | 98.6 | voice.py | 19 nghi nặng |
| voice | ĐẠT: ĐẠT | 4/2 | 98.0 | gemini-4-neon-high | lỗi nặng 0 |
| plan-lint | ĐẠT: ĐẠT | 52/- |  | plan_lint.py | 0 lỗi |
| sheet | ĐẠT: mọi cảnh đã duyệt | /2 |  |  |  |
| audio-master | ĐẠT: ĐẠT | 1/- |  | mix_audio.py | -14.1 LUFS, đỉnh -1.5 dBTP |
| render-check | ĐẠT: ĐẠT | 1/- |  | render.py | 1127.0 s |
| final | ĐẠT: ĐẠT | 1/3 | 89.3 | gemini-4-neon-high | lỗi nặng 0 |
| meta | ĐẠT: ĐẠT | 4/- |  | meta_check.py | 0 lỗi |
| package | ĐẠT: ĐẠT | 2/- | 96.0 | gemini-4-neon-medium | lỗi nặng 0 |
| thumbnail | ĐẠT: ĐẠT | 2/3 | 94.0 | gemini-4-carbon-medium | lỗi nặng 0 |
| thumbnail-gpt | ĐẠT: mọi thumbnail ĐẠT | 3/- |  | cx/gpt-6.2-sol | chưa ĐẠT: không |
| thumbnail-vidiq | ĐẠT: ĐẠT | 4/- | 98 | vidIQ (Sonnet) | {'PA1-schirra-titan-vidiq100.jpg': 100, 'PA2-orbit-jagt.jpg': 98} |
| chapter:ch00 | ĐẠT: ĐẠT | 3/3 | 93.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch01 | ĐẠT: ĐẠT | 1/3 | 87.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch02 | ĐẠT: ĐẠT | 3/3 | 92.0 | gemini-4-neon-high | lỗi nặng 0; xác nhận toàn chương (không tính trần) |
| chapter:ch03 | ĐẠT: ĐẠT | 4/3 | 86.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch04 | ĐẠT: ĐẠT | 1/3 | 86.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch05 | ĐẠT: ĐẠT | 3/3 | 91.0 | gemini-4-neon-high | lỗi nặng 0; xác nhận toàn chương (không tính trần) |
| chapter:ch06 | ĐẠT: ĐẠT | 4/3 | 92.0 | gemini-4-neon-high | lỗi nặng 0 |
| chapter:ch07 | ĐẠT: ĐẠT | 1/3 | 90.0 | gemini-4-neon-high | lỗi nặng 0 |
| frame-check:ch00 | ĐẠT: ĐẠT | 5/- |  | frame_check.py | 10 cảnh |
| frame-check:ch01 | ĐẠT: ĐẠT | 1/- |  | frame_check.py | 8 cảnh |
| frame-check:ch02 | ĐẠT: ĐẠT | 2/- |  | frame_check.py | 4 cảnh |
| frame-check:ch03 | ĐẠT: ĐẠT | 6/- |  | frame_check.py | 13 cảnh |
| frame-check:ch04 | ĐẠT: ĐẠT | 2/- |  | frame_check.py | 11 cảnh |
| frame-check:ch05 | ĐẠT: ĐẠT | 2/- |  | frame_check.py | 10 cảnh |
| frame-check:ch06 | ĐẠT: ĐẠT | 4/- |  | frame_check.py | 11 cảnh |
| frame-check:ch07 | ĐẠT: ĐẠT | 1/- |  | frame_check.py | 6 cảnh |
| asset | ĐẠT: mọi ảnh AI ĐẠT | 12/- |  | cx/gpt-6.2-sol | chưa ĐẠT: không |

tư liệu thật 0.751 (video thuần 0.456, ảnh/tài liệu gốc 0.295), 164 cảnh, thẻ 0, ảnh AI {'ki': 0, 'illustration': 0}, điểm cuối 89.3, chi phí {'tts_chars': 23305, 'images': 58, 'vidiq_calls': 4, 'gpt_calls': 31, 'gemini_calls': 53}
Còn thiếu để chốt: không
Thumbnail (v5.4, 2 phương án): đã trình 2 phương án: giao kho cả 2, Sếp chọn khi đăng

## Bản cuối Neon High (dòng lỗi)
(trích 57 dòng từ qc-final_v1.md)
| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
| `00:43 – 00:45` | Nhẹ | Bản vẽ quy trình phóng ghế NASA chứa nhiều khối chữ tiếng Anh dày đặc (>15% khung hình trong ~3 s khi lời không đọc các mốc giây đó), chữ *EJECTION* và *SURVIVAL* bị cắt cụt ở mép dưới. | Phóng gọn vào phần sơ đồ ghế phóng để bỏ bớt chữ tiếng Anh sát mép, hoặc thay bằng đồ họa giải thích ngắn gọn bằng tiếng Đức. |
| `01:29 – 01:37` | Nhẹ | Ảnh cận mặt Guenter Wendt độ phân giải thấp/mờ hạt kéo dài 9 s (vượt giới hạn 4 s cho khung nhòe). | Rút cảnh ảnh cận mặt Wendt còn 3–4 s, sau `01:33` cắt sang ảnh/phim đội kỹ thuật phòng trắng hoặc ảnh Wendt sắc nét hơn. |
| `02:27 – 02:31` | Nhẹ | (1) `02:27–02:28` dùng cảnh Borman & Lovell râu dài đi trên boong tàu sân bay sau khi hạ cánh (18/12) cho câu kể ngày 25/10 (*„soll ohnehin bald starten“*) mà không có nhãn thời điểm; (2) `02:29` lọt ~0,5–1 s khung chuyển tối đen từ phim nguồn; (3) `02:30–02:31` lộ chữ tiêu đề phim nguồn `GEMINI VII` rất lớn ở mép dưới (sát thanh dòng thời gian) và trùng phần đầu clip dùng lại ở `03:22–03:23`. | Cắt bỏ khung tối `02:29`; thay `02:27–02:31` bằng cảnh Borman & Lovell tập huấn/trước phóng (không râu) và bỏ đoạn xe van có chữ `GEMINI VII` (hoặc phóng cắt chữ dưới mép). |
| `02:32 – 02:36` | Nhẹ | Lặp lại nguyên bức ảnh màu Schirra & Stafford bước trên cầu bệ phóng vừa chiếu cách đó 15 giây (`02:11–02:17`). | Thay cảnh `02:32–02:36` bằng một khung tư liệu khác của Gemini 6 hoặc tổ bay Schirra/Stafford để tránh lặp trực tiếp trong cùng chương. |
| `03:22 – 03:23` | Nhẹ | Chữ tiêu đề phim nguồn `GEMINI VII` kích thước lớn đè sát thanh dòng thời gian chương ở mép dưới (và lặp phần mở đầu đoạn xe van ở `02:30–02:31`). | Cắt vào sau khi chữ `GEMINI VII` biến mất (từ khoảng `03:24` khi mở cửa xe) hoặc phóng nhẹ để đẩy dòng chữ phim nguồn ra ngoài khung. |
| `04:36 – 04:44` | Nhẹ | Cảnh nhìn sau lưng hai kỹ thuật viên áo *MCDONNELL* kéo dài 9 s và lặp lại đúng góc quay vừa dùng ở `04:27–04:30` (khi lời đang dẫn câu nói đắt giá *„Oh Mann, ihr seid verrückt!“*), tạo cảm giác lặp và chùng mắt. | Rút ngắn còn 3–4 s rồi chuyển sang cảnh toàn bệ phóng/đội kỹ thuật làm việc khẩn trương trên tháp LC-19. |
| `05:03 – 05:16` | Nhẹ | Ảnh tĩnh đen trắng phòng điều khiển giữ liền 14 s (vượt ngưỡng 12 s) trong khi lời đang kể cao trào đánh lửa hai động cơ và phích cắm tuột ra sau 1,2 s. | Chẻ cảnh lúc ~`05:08`, xen phim/ảnh cận động cơ hoặc đẩy sa bàn `05:17` vào sớm hơn vài giây để giữ nhịp kịch tính. |
| `05:21 – 05:32` | Nhẹ | Dùng lại đúng bức ảnh toàn cảnh mở đầu (`00:00–00:06`) và giữ tĩnh/zoom chậm suốt 12 s liền ở cao trào tắt máy. | Thu gọn còn 6–7 s hoặc đổi khung hình (đẩy cận hơn vào thân Titan II và đám khói) kết hợp xen 1 góc máy khác trên bệ trước khoảnh khắc lặng tiếng `05:30`. |
| `05:39 – 05:41` | Nhẹ | Ảnh cận mặt Al Bean cười rất tươi hơi lệch sắc thái với không khí căng thẳng ngay sau khi tên lửa tắt máy trên bệ đầy nhiên liệu. | Thay bằng ảnh chân dung Al Bean vẻ mặt nghiêm túc/tập trung hơn, hoặc cắt sớm hơn sang sa bàn màn hình phòng điều khiển (`05:42`). |
| Giọng đọc đúng | 10 / 10 | Chuẩn phát âm, tự nhiên, khớp `qa/lexicon_ok.md`, không lỗi đọc tên/số/năm. |
| **Tổng** | **91 / 100** | **0 lỗi nặng**, 9 lỗi nhẹ. |
KẾT LUẬN: ĐẠT; ĐIỂM: 91; LỖI NẶNG: 0
| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
| `00:05`–`00:07` | Nhẹ | Đoạn giọng ch03 đọc từ „gesackt“ („zurück auf die Rampe gesackt wären“) kéo dài nguyên âm „a“, nghe gần giống „gesagt“ (nói) thay vì „gesackt“ (rơi tụt xuống). | Nếu có tạo lại câu giọng đoạn ch03 này, thêm nhấn ngắn hoặc thay bằng „zurückgesackt“ / „zurückgefallen“ để tránh nghe nhầm. |
| `00:28`–`00:33` | Nhẹ | Cảnh tư liệu cận cảnh cơ cấu cửa khoang/ghế phóng hơi mờ, quang sai màu, khó nhận rõ chủ thể kéo dài ~6 giây (vượt mức tối đa 4 giây cho cảnh nhòe). | Cắt gọn cảnh ch03 này xuống ≤ 3–4 giây hoặc thay bằng khung hình rõ nét hơn của buổi thử nghiệm/khoang Gemini. |
| `01:16`–`01:19` | Nhẹ | Thẻ thông tin `Gemini 7 · Landung am 18. Dezember` hiện khi màn hình chỉ mới là đường chân trời Trái Đất trống, phải tới `01:19` lúc thẻ sắp tắt thì tàu Gemini 7 mới trôi vào khung. | Lùi thời điểm hiện thẻ (`s_ch03_19`) muộn thêm ~2–3 giây hoặc cắt bỏ đoạn đầu clip để tàu Gemini 7 xuất hiện ngay khi thẻ bật. |
| `01:37`–`01:42` | Nhẹ | Cảnh kỹ thuật viên NASA cúi vào 2 cửa khoang mở gần như trùng góc máy và bố cục với cảnh vừa dùng ở `01:10`–`01:15` (cách nhau 22 giây). | Đổi cảnh `01:37`–`01:42` sang góc quay khác của bệ phóng/phòng họp hoặc cắt trực tiếp sang tư liệu đội McDonnell sớm hơn. |
| `01:53`–`02:02` | Nhẹ | Chuỗi đồ họa tĩnh 10 giây gồm sơ đồ `LUKEN GEÖFFNET` (3 giây) nối liền thẻ toàn màn hình `11:33 UHR / AUSSTIEG · RAMPE 19` đứng yên 7 giây, chép lại đúng lời đang đọc và lặp mốc đã có ở thanh dòng thời gian bên dưới (`11:33 Uhr · Ausstieg`), tạo cảm giác slide và làm chùng nhịp. | Rút hoặc bỏ thẻ toàn màn hình `11:33 UHR`, thay bằng tư liệu thật cảnh phi hành gia rời bệ/cởi đồ hoặc cảnh phòng điều khiển (cũng giúp nâng tỉ lệ tư liệu thật của đoạn này vượt chắc ngưỡng 70%). |
| `02:33`–`02:36` | Nhẹ | Sa bàn bơm/bộ phận động cơ (`s_ch04_03`) đặt vật thể 3D trắng xám lơ lửng giữa không trung trong xưởng mà không có bàn đỡ hay bóng đổ. | Đặt mô hình lên bàn kỹ thuật có bóng tiếp xúc (giống phong cách cảnh `03:18`) để đồng bộ không gian. |
| `02:40`–`02:41` | Nhẹ | Lặp cảnh tư liệu: dùng lại đúng đoạn hình hai miệng loa động cơ Titan II bọc nắp vàng trong giàn phóng cam vừa xuất hiện 8 giây trước (`02:26`–`02:32`). | Thay 2 giây `02:40`–`02:41` bằng cảnh kỹ thuật viên kiểm tra động cơ ban đêm hoặc góc quay khác của giàn phóng. |
| `02:55`–`03:10` | Nhẹ | Nhãn chữ trong sa bàn động cơ khó đọc ở 480p: `GASGENERATOR` (`02:55`–`02:58`) đè lên ống trắng phía trên; `BRENNKAMMER` (`02:58`) chữ xanh nhạt đặt trên đế trắng gần như chìm hẳn; nhãn màu xanh nhạt trên tuabin bên phải (`03:04`–`03:10`) đè lên thân trắng nên không đọc rõ chữ. | Đặt lại vị trí các nhãn ra vùng nền xanh tối kèm đường dẫn mảnh, hoặc thêm nền tối mờ sau chữ để đọc rõ trên điện thoại. |
| `03:16`–`03:17` | Nhẹ | Trên bản đồ sa bàn bờ Đông nước Mỹ, 4 chữ đầu của `BALTIMORE` (`BALT`) màu sáng đặt trên phần đất liền màu be sáng nên hơi chìm. | Dịch toàn bộ chữ `BALTIMORE` sang vùng biển tối bên phải kèm nét nối về chấm thành phố. |
| `03:59`–`04:02` | Nhẹ | Chú thích `Gemini 6A nach der Landung am 16. Dezember 1965` (`s030`) đặt chữ trắng trực tiếp lên vùng đồ bay/boong tàu sáng màu không có dải nền tối mờ, hơi giảm độ tương phản ở 480p. | Thêm lớp nền tối mờ đồng bộ như các thẻ thông tin ở `02:33`, `04:47`, `05:15` để chữ sắc nét hơn. |
| `04:05`–`04:34` | Nhẹ | Chỗ chùng/dễ muốn tua lớn nhất đoạn: 30 giây liên tiếp chỉ chiếu 2 trang tài liệu tiếng Anh đặc chữ (`04:05`–`04:22` kéo dài 18 giây, vượt mốc cảnh tư liệu 12 giây; nối tiếp `04:23`–`04:34` thêm 12 giây), không tô sáng câu trích dẫn trọng tâm nên khán giả tiếng Đức khó theo dõi ở 480p. | Chia nhỏ bằng 1–2 cảnh cắt tư liệu thật (bệ phóng/phòng họp/động cơ) xen giữa; đồng thời phóng to và tô sáng đúng dòng „shutdown about 1 second later…“ ở trang đầu. |
| `04:52`–`04:57` | Nhẹ | Lặp cảnh tư liệu lần 2 trong chương 4: dùng lại đúng đoạn máy đẩy dọc phần thân dưới và khung giàn ống động cơ Titan II giữa đèn giàn cam đã xuất hiện ở `03:31`–`03:35`. | Đổi `04:52`–`04:57` sang góc quay khác của giàn phóng LC-19 hoặc cảnh kỹ thuật viên thao tác trên tên lửa. |
| `05:15`–`05:18` | Nhẹ | Thẻ thông tin `15. Dezember 1965 · 8:37 Uhr · Rampe 19` (`s_ch05_01`) lặp gần trọn lời vừa đọc (`Mittwoch, 15. Dezember 1965. Acht Uhr siebenunddreißig`) và trùng với mốc trái của thanh dòng thời gian ngay dưới (`15. Dez. 1965 · 8:37 EST`), ít thông tin mới. | Đổi nội dung thẻ sang thông tin mới (ví dụ góc phóng/tên tàu `GLV-6 · 3. Startversuch`) hoặc lược bỏ để tránh lặp thanh dòng thời gian. |
| `05:24`–`05:27` | Nhẹ | Trong sa bàn quỹ đạo đuổi bắt, ảnh cắt nền tàu `Gemini 6A` bên trái còn dính một mảng tròn trắng sáng ở phần mũi trông như lỗi tách nền, và khi chuyển sang góc cận `05:28` tàu đổi hẳn hướng/dáng ảnh khác. | Làm sạch mép cắt PNG tàu `Gemini 6A` (xóa mảng trắng dính ở mũi) và giữ nhất quán tạo hình tàu giữa hai nhịp của sa bàn. |
| `05:53`–`06:02` | Nhẹ | Đồ họa bầu trời sao hiện dòng `GEMINI 7 · 100 KM` ngay từ `05:53` trong khi lời mới đang đặt câu hỏi treo („Ein Stern oder Gemini 7? Stafford tippt auf Sirius“), làm lộ đáp án sớm ~5 giây và giữ khung gần như tĩnh suốt 10 giây. | Ẩn chữ `GEMINI 7 · 100 KM` ở 5 giây đầu (chỉ để chấm sáng nhấp nháy), chỉ bật vòng ngắm và dòng chữ ở `05:58` đúng lúc lời đọc „Es ist Gemini 7“. |
- **Thẻ thông tin (6 thẻ trong đoạn)**: Cả 6 thẻ (`01:16`, `02:33`, `04:47`, `05:05`, `05:15`, `06:07`) đều đúng tên, ngày, giờ, con số so với kịch bản; gọn một dòng góc dưới trái, không kiểu slide, không va logo hay đè thanh dòng thời gian (ghi nhận 2 lỗi nhẹ về nhịp xuất hiện ở `01:16` và lặp thông tin ở `05:15`).
- **Tư liệu thật**: Ước tính trong đoạn 2/3 khoảng ~69% là tư liệu thật (video + ảnh gốc + 2 trang tài liệu gốc có đẩy máy) và ~31% đồ họa/sa bàn (2 khối minh họa dài nhất chạm trần 30 giây ở `00:40`–`01:09` và `02:42`–`03:11`). Tỉ lệ ở sát biên dưới 70%, nên sửa 2 chỗ tĩnh (`01:53`–`02:02` và `05:53`–`06:02`) sẽ đẩy tỉ lệ lên an toàn hơn.
1. **Trả lời hứa tiêu đề và cấu trúc kể chuyện xuất sắc**: Phần „Erstens / Zweitens / Drittens“ ở chương 3 giải thích trọn vẹn, thuyết phục vì sao một cú giật vòng D có thể làm hỏng cuộc gặp đầu tiên (lực 20g, nguy cơ cháy oxy nguyên chất „zwei Römische Lichter“, tàu hỏng mất cơ hội gặp Gemini 7), còn chương 4 lật nút lỗi kép (phích cắm + nắp nhựa Baltimore) rất chặt chẽ.
2. **Trộn âm và giọng đọc mượt, tự nhiên**: Nhạc nền đặt dưới giọng vừa vặn, ngắt nghỉ sạch ở các điểm rẽ (`00:13`, `02:17`, `03:41`, `05:10`), không lấn tiếng; toàn bộ tên riêng tiếng Anh/Đức trong `lexicon_ok.md`, mốc giờ, ngày tháng và con số đều đọc chuẩn, nhất quán.
| Hình khớp lời, không lặp cảnh | 15/20 | Trừ 2 lần lặp clip ở ch04, nhãn sa bàn khó đọc (`02:55`–`03:10`), cảnh mờ 6s (`00:28`–`00:33`), lỗi cắt nền `05:24` và vật thể lơ lửng `02:33` |
| Giọng đọc đúng | 9/10 | Tên, số, ngày, năm chuẩn `lexicon_ok.md`; trừ 1 lỗi nhẹ „gesackt“ nghe hơi giống „gesagt“ ở `00:06` |
| **Tổng** | **87/100** | **0 lỗi nặng** |
KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
| `01:44–01:52` (và `04:28–04:29`, `04:41–04:47`) | Nhẹ | **Lặp tư liệu và lệch mốc ngày chưa ghi chú**: cảnh Borman và Lovell (để râu sau 14 ngày bay) bước ra từ trực thăng cứu hộ `RESCUE` ngày 18/12 được dùng ở chương 5 (đang kể ngày 15/12 trên quỹ đạo, đoạn nhắc West Point) mà không có mốc ngày, sau đó lặp lại chính cảnh bước khỏi trực thăng ở `04:28–04:29` và cảnh bắt tay ngay cạnh trực thăng ở `04:41–04:47` (còn khiến mạch hình ở `04:41` bị lùi ngược lại từ cảnh đi dọc boong tàu ở `04:35–04:37`). | Đổi cảnh `01:44–01:52` sang ảnh/phim tư liệu Borman – Lovell trước chuyến bay hoặc lúc huấn
| `02:14–02:30` | Nhẹ | **Cảnh tư liệu đơn dài quá 12 giây (17 giây)**: một ảnh chụp Trái Đất từ quỹ đạo kéo dài suốt phần mở chương 6 và toàn bộ lời báo vật thể lạ của Schirra, hơi chùng nhịp. | Chẻ đôi cảnh khoảng `02:22` (sau khi thẻ mốc biến mất) bằng một góc quay quỹ đạo khác hoặc cảnh buồng lái/kiểm soát mặt đất để giữ nhịp ≤ 12 giây/cảnh. |
| `02:18–02:21` | Nhẹ | **Thẻ thông tin lặp, không mang thông tin mới**: thẻ `16. Dezember 1965 · Gemini 6A` (`s_ch06_02`) lặp y nguyên chữ màn chuyển cảnh `FUNKSPRUCH · GEMINI 6A / 16. DEZEMBER 1965` vừa hiện 5 giây trước (`02:08–02:13`), lặp lời đọc (`02:14–02:19`) và lặp luôn mốc đầu thanh chương ngay bên dưới (`16. Dezember 1965`). | Bỏ thẻ `s_ch06_02` hoặc đổi sang thông tin mới có trong `facts.md` (ví dụ giờ phát bản tin đùa sáng 16/12). |
| `03:14–03:20` | Nhẹ | **Lặp lại đồ họa và thiếu chi tiết so với lời**: dùng lại nền cửa sổ khoang + ảnh cắt kèn harmonica giống hệt sa bàn `02:36–02:50`, nhưng bỏ mất chùm chuông dù lời đọc nêu cả *„Mundharmonika und Glöckchen“*. | Thêm lại vật thể chùm chuông (hoặc đổi góc/cận trưng bày hai hiện vật Smithsonian) để khớp đủ hai nhạc cụ trong lời. |
| `03:48–04:01` | Nhẹ | **Cảnh đơn hơi dài (14 giây > 12 giây)**: cảnh cận tàu Gemini 7 trôi trên quỹ đạo giữ 14 giây liên tiếp (tuy tàu có chuyển động ngang nên chưa quá chùng). | Cắt xen một cảnh ngắn khoảng 4–5 giây ở đoạn *„Die Brennstoffzellen schwächeln...“* (`03:54`) để nhịp gọn hơn. |
| `04:14–04:16` | Nhẹ | **Mở đầu tiếng gốc `o03` có ~2,5 giây nhiễu tĩnh và phụ đề vào sớm**: phụ đề *„Mark – ihr habt soeben...“* hiện từ `04:14`, nhưng phải đến `04:17` giọng kiểm soát viên Houston mới bắt đầu nói *„Mark“* (ở `04:14` còn vướng một âm tiết cụt trong nền tĩnh). | Cắt gọn ~2 giây đầu file `o03` (hoặc đẩy mốc hiện phụ đề sát về `04:17`) để chữ khớp đúng lúc lời bắt đầu. |
| `05:10–05:16` | Nhẹ | **Hình dễ gây nhầm chương trình**: ngay sau câu kể Schirra chỉ huy Apollo 7 (1968), cảnh đóng cửa khoang hiện rõ chữ `MCDONNELL` sau lưng đội mặt đất (đây là đội đóng khoang Gemini, không phải Apollo 7 của North American). Dù lời chỉ nói *„wieder ein bestimmter Mann die Luke schließt“* (hồi tưởng vai trò Wendt), hình vẫn hơi lệch mạch Apollo 7. | Nếu có ảnh/tư liệu Guenter Wendt bên khoang Apollo 7 thì thay vào `05:10–05:16`; nếu không, giữ ngắn hoặc mở thẳng sang ảnh chân dung Wendt (`05:17`). |
| `05:45–05:48` | Nhẹ | **Lặp nguyên đoạn clip đã dùng**: 4 giây cảnh tàu Gemini 7 có góc tàu Gemini 6A ở mép phải trên trùng khớp hoàn toàn với `00:41–00:44`. | Đổi sang một đoạn cắt khác trong kho phim cuộc gặp Gemini 6A/7 chưa dùng để tránh lặp y nguyên. |
- **Logo R góc phải trên**: xuất hiện liên tục từ `00:00` tới `06:15` (cả trên tên chương, tiếng gốc, đồ họa và màn hình kết), không bị chữ hay đồ họa đè. (Ở `01:20–01:24` nền mũi tàu sáng làm giảm tương phản nhẹ, vẫn thấy logo — hợp lệ).
- `02:18` `16. Dezember 1965 · Gemini 6A`: đúng dữ kiện, gọn, nhưng lặp thông tin cũ (đã ghi bảng lỗi).
- `05:21` `Apollo 10 · zweiter bemannter Flug zum Mond`: đúng sự thật, mang thông tin mới (bổ sung cho lời *„Generalprobe“*), đặt trên chân dung Apollo 10 của Stafford; độ tương phản trên vai áo trắng hơi giảm nhẹ nhưng vẫn đọc rõ.
1. **Lặp tư liệu thu hồi Gemini 7 và chèn sai mạch ngày**: cảnh Borman – Lovell rời trực thăng ngày 18/12 vừa lộ sớm ở chương 5 (`01:44–01:52`, đang kể ngày 15/12) vừa lặp lại ở `04:28` và `04:41`, kèm thêm 4 giây lặp cảnh quỹ đạo ở `05:45–05:48`.
3. **Một thẻ thông tin bị thừa và một cảnh đồ họa lặp thiếu chi tiết**: thẻ `16. Dezember 1965 · Gemini 6A` (`02:18`) lặp thông tin vừa chiếu 5 giây trước; đồ họa `03:14–03:20` thiếu chùm chuông khi lời nhắc cả hai nhạc cụ.
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 18 | Mạch kể cuốn hút, kết đẹp; trừ nhẹ cảnh 17 s (`02:14`) và 14 s (`03:48`). |
| Hình khớp lời, không lặp cảnh | 20 | 15 | Nhiều cảnh khớp lời xuất sắc; trừ lỗi lặp cảnh thu hồi (`01:44`/`04:28`/`04:41`), lặp clip `05:45` và lặp đồ họa thiếu chuông `03:14`. |
| Âm thanh tổng thể | 15 | 14 | Trộn nhạc – lời – tiếng gốc mượt; trừ nhẹ ~2,5 s nhiễu tĩnh đầu `o03`. |
| Giọng đọc đúng | 10 | 10 | Phát âm tiếng Đức, số liệu, ngày giờ và tên riêng chuẩn xác, không lỗi. |
| **Tổng** | **100** | **90** | **0 lỗi nặng, 8 lỗi nhẹ.** |
KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0

## So kênh mẫu (dòng lỗi)
(trích 20 dòng từ vs-reference_v1.md)
- **Điểm mạnh:** Tỉ lệ tư liệu thật NASA đạt khoảng **80–85%** đoạn 1/3, vượt xa *Sternenakte* („Spinne ins All“ chỉ ~43% tư liệu NASA) và khắc phục triệt để điểm yếu ảnh AI sai thời đại của *Kosmos Archiv*. Các cảnh đồ họa/sa bàn (`00:20–00:33`, `00:59–01:01`, `02:02–02:10`, `02:18–02:26`, `02:41–02:57`, `05:17–05:20`, `05:42–05:54`) sạch, có mục đích giải thích rõ ràng (đặc biệt khung màn hình giám sát `RAMPE 19` của Al Bean tại `05:42–05:54`). Hình nhìn chung khớp lời tốt (ví dụ bộ đồ bay nhẹ có mũ vải thay mũ cứng ở `04:01–04:05`, khoang lái chật ở `03:52–03:55`).
- **Điểm mạnh:** Giọng Konrad đều, rõ, nhịp tài liệu nghiêm túc. Nhạc nền chuyển tông khớp theo từng chương và **giữ mức êm dưới giọng đọc**, tốt hơn rõ rệt so với lỗi „nhạc to át giọng“ bị khán giả chê ở *Sternenakte* (video Opportunity, Psyche) hay nhạc violin khó chịu của *Kosmos Archiv*. Hai cú cắt nhạc tạo khoảng lặng tại `00:53–00:54` và `05:30–05:32` (*„Es wird still auf Rampe 19.“*) rất hiệu quả. Đoạn tiếng gốc `03:27–03:37` vào/ra mượt, giữ được uy lực tiếng động cơ.
- **Điểm yếu:** Lớp **SFX (hiệu ứng âm thanh)** còn mỏng: các cảnh phóng không có tiếng gốc (`01:44–01:53`, `03:02–03:08`, `04:31–04:35`), đồ họa phích cắm rơi/đồng hồ chạy (`00:20–00:33`, `05:17–05:20`), bản đồ radar/Carnarvon (`02:02–02:10`) và chuyển chương thiếu tiếng động nền tinh tế (tiếng rền xa, tín hiệu/nhịp tích tắc nhẹ) nên đôi chỗ nghe chỉ có „giọng + nhạc nền“. Ngoài ra, thiếu tiếng bộ đàm gốc ở `05:33–05:38` khi lời đọc trực tiếp nhắc tới âm thanh trên sóng radio.
2. **Sức nặng của tiếng gốc đúng thời điểm cao trào:** Khi lời đọc đã gợi tới tiếng bộ đàm (*„Im Funk ist Schirras Stimme zu hören“*, `05:33`), việc không đưa tiếng gốc làm giảm hẳn lợi thế „nhân chứng sống“ vốn là thế mạnh riêng của Raumzeugen so với đối thủ.
3. **Sàng lọc kỹ hình tư liệu & SFX bề mặt:** Tránh lặp nguyên một tấm ảnh trong vòng 15 giây (`02:11` & `02:32`), không kéo phóng ảnh độ phân giải thấp lâu 8 giây (`01:29–01:37`, có thể đặt trong khung tài liệu/nền mờ để giảm lộ vỡ nét), thay sơ đồ nhiều chữ tiếng Anh (`00:43–00:45`) bằng bản đồ họa tiếng Đức sạch, và bổ sung lớp SFX tài liệu nhẹ (âm bệ phóng, đồng hồ, sóng radio) ở các cảnh đồ họa/phóng tàu không có `O-Ton`.
KẾT LUẬN: ĐẠT; ĐIỂM: 77; LỖI NẶNG: 0
- Điểm trừ rất nhẹ: đoạn rời khoang và họp báo (`01:43–02:11`) hơi chùng nhịp nhẹ trước cú rẽ ở `02:12`.
- **Tỉ lệ tư liệu thật:** Trong 375 giây, phần minh họa/đồ họa/thẻ chữ chiếm khoảng ~110 giây (`00:11–00:13`, `00:40–01:09`, `01:53–02:02`, `02:33–02:36`, `02:42–03:11`, `03:14–03:30`, `03:36–03:41`, `05:24–05:30`, `05:53–06:02`), tức **tư liệu thật (phim 16mm, ảnh lịch sử, trang báo cáo NASA) đạt khoảng 71%** — cao hơn rất nhiều so với 43% tư liệu NASA ở *Spinne ins All* và hoàn toàn sạch lỗi ảnh AI sai thời đại mà Kosmos Archiv bị khán giả chê nặng.
- **Lỗi nhỏ quan sát thấy:**
- **Nhãn trên sa bàn bị đè/kém tương phản:** `02:55` nhãn `GASGENERATOR` (bộ sinh khí) chạm nhẹ mép ống sáng; `02:58` nhãn `BRENNKAMMER` (buồng đốt) xanh nhạt trên nền xanh xám rất mờ; `03:04–03:08` nhãn `PUMPEN` (bơm) đè trực tiếp lên thân máy trắng; `03:16` nhãn `BALTIMORE` bị chấm mốc xanh đè lên đầu chữ.
- **Giọng đọc & nhạc nền:** Giọng Konrad rõ ràng, điềm tĩnh, tốc độ vừa tai (~130–135 từ/phút). Nhạc nền chuyển đúng cung bậc từng hồi (căng thẳng `00:00–01:30` → lắng `01:31–02:18` → điều tra `02:19–05:10` → dồn lực phóng `05:11–06:05` → xúc động gặp nhau `06:06–06:15`) và được trộn gọn dưới giọng — làm tốt hơn hẳn lỗi "nhạc quá to" mà khán giả phàn nàn ở *Opportunity* và *Psyche* của Sternenakte.
- **SFX mỏng và nhạc chạy gần như kín mít:** Ngoại trừ tiếng rền phóng nhẹ ở `05:15–05:23` và vài âm chuyển nhỏ ở đồ họa, hầu như không có lớp âm thanh hiện trường/tư liệu (tiếng rè radio, tiếng gõ/giấy telemetry ở `02:12`, độ nặng động cơ Titan II ở `05:19`) hay khoảng lặng 1,5–2 giây trước cú rẽ để tăng độ "nổi da gà".
4. **Sức nặng âm thanh tại khoảnh khắc lịch sử (O-Ton + SFX + khoảng lặng):**
KẾT LUẬN: ĐẠT; ĐIỂM: 75; LỖI NẶNG: 0.
- **Nhận xét so kênh mẫu**: Vì đây là đoạn 3/3 (mở tập gốc trên bệ phóng 19 nằm ở đoạn 1/3 và được nhắc vọng lại rất tốt ở `01:56–02:04` và `05:27–05:44`), 60 giây đầu của đoạn 3 mở giữa cảnh gọn và rõ giá trị sự kiện. Điểm trừ nhẹ: 60 giây đầu thiên về giải nghĩa thành tựu vừa đạt được, còn vòng mở mới kéo khán giả của đoạn 3 (vật thể lạ trên quỹ đạo cực) tới `02:08` mới xuất hiện.
- `01:56–02:04`: Nhắc ngược lại khoảnh khắc sinh tử ngày 12/12 với chiếc vòng ghế phóng (*Schleudersitz* — ghế phóng) để tăng sức nặng cảm xúc.
- Tỉ lệ tư liệu thật NASA (phim 16mm màu, ảnh chụp quỹ đạo, ảnh tàu sân bay USS Wasp, phim cứu hộ, chân dung tổ bay, phim trắng đen Günter Wendt) chiếm áp đảo (~80%+ thời lượng đoạn 3), vượt xa mức ~43% tư liệu thật của Sternenakte (*„Spinne ins All“*) và bỏ xa ảnh AI sai thời đại của Kosmos Archiv.
- **Điểm mạnh**: Giọng Konrad tự nhiên, rõ chữ, không bị cảm giác máy móc như giọng bị chê ở Kosmos Archiv; nhạc nền nằm dưới giọng rất dễ chịu (khắc phục lỗi nhạc quá to của Sternenakte ở video *Opportunity* và *Psyche*); nhạc hạ sạch mỗi khi vào tiếng gốc (`00:58`, `04:14`) và đổi sắc thái hợp lý theo từng chương (`02:08` chuyển sang hơi bí ẩn/nhẹ nhàng, `04:48` chuyển sang trầm lắng).
- Thiếu SFX nhẹ kiểu phim tài liệu ở các điểm chuyển cảnh/đồ họa (ví dụ thẻ *„FUNKSPRUCH · GEMINI 6A“* — điện đàm · Gemini 6A ở `02:08`, đường quỹ đạo vẽ ra ở `00:25–00:36`) và thiếu tiếng gốc *„Jingle Bells“* ở `02:36`.
KẾT LUẬN: ĐẠT; ĐIỂM: 80; LỖI NẶNG: 0.

## Điều 9 (phần máy điền)
# Bảng kiểm hiến pháp Điều 9 (E006)
Opus điền "Có", "Không" hoặc "Không áp dụng", kèm căn cứ (file, cổng, mốc giây).

| # | Câu hỏi | Có/Không | Căn cứ |
|---|---|---|---|
| 1 | Mọi con số, ngày tháng, lời trích đều có nguồn trong `facts.md`? |  |  |
| 2 | Mọi tư liệu đều có giấy phép ghi trong bảng nguồn? |  |  |
| 3 | Tư liệu thật chiếm từ khoảng 75% thời lượng, cả tập và 6 phút đầu? Có sa bàn hoặc minh họa có chiều sâu trước 2:00? (E001-E002: luật 80% cũ) |  |  |
| 4 | Không có chữ nguồn, credit, giấy phép nào trên hình (từ E003)? Người soi hình (GPT 6.2 sol) và người duyệt bản cuối (Gemini 4 Neon High) không còn lỗi sai thời đại chưa sửa? Hình đứng thay đã khai stand_in và lời không khẳng định đó là chính sự kiện (từ E002 không nhãn Symbolbild trên hình)? Từ E003: chú thích trên hình đúng sự thật, chỉ ở hình khó hiểu, không kiểu slide, hình đứng thay không bị chú thích ngụ ý là chính sự kiện; người nói không rõ tên có vai trò + nguồn + năm? |  |  |
| 5 | Không phô cảnh cái chết, không phát âm thanh lúc tổ bay tử nạn? Từ E007: thumbnail không tông sốc/chết chóc, mặt người chỉ khi là chuyện (ảnh thật)? |  |  |
| 6 | Đề dính Quốc xã có phê phán rõ? (ghi "không áp dụng" nếu không dính) |  |  |
| 7 | Tiêu đề và thumbnail hứa gì, video đã trả đúng? |  |  |
| 8 | Không có câu, khuôn câu, hình, bảng màu chép của đối thủ? |  |  |
| 9 | Mô tả có dòng minh bạch AI (giọng tổng hợp, ảnh AI nếu có)? Từ E002: lời, chữ và nhãn trên hình không có câu hay nhãn nào báo AI (kể cả "KI-Illustration")? Ô nhãn nội dung tổng hợp YouTube đã ghi cho người đăng? |  |  |
| 10 | Tập này khác tập trước, và có ít nhất một góc kể, nhân chứng hoặc tư liệu khác với các video tiếng Đức dẫn đầu cùng đề (ghi trong nhật ký)? |  |  |
| 11 | Gói đăng đủ (video, thumbnail, metadata trung lập kênh, bảng nguồn, phụ đề; từ E008 thêm gói sau đăng: bình luận ghim Đức + Việt, gợi ý end screen, danh sách phát) và đã ghi vào sổ kho? |  |  |


## Ảnh xem trước + khung (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/goi-dang/preview.png` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/preview/F01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/preview/F02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/preview/F03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/preview/F04.jpg` (~1,700 token)
