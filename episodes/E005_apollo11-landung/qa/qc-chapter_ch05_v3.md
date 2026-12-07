Đã xem toàn bộ hình của [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch05_20261207-101506/video.mp4) (720p, 01:56) và nghe toàn bộ tiếng của [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch05_20261207-101506/audio.mp3) (01:56) cho chương **ch05 – Same Type** (tập E005).

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:56 | nhẹ | 56 giây liên tiếp chỉ cắt đi cắt lại cùng một góc máy cửa sổ tàu Eagle (8 cú cắt nối tiếp: 00:05, 00:09, 00:19, 00:23, 00:33, 00:37, 00:48, 00:53) gây nhảy hình (jump-cut) liên tục giữa đoạn sáng mờ và tối sắc nét; hình không khớp nội dung lời ở đoạn nói về quy tắc của Garman / máy tính chạy chậm 1s → 1,5s (00:00–00:22) và đoạn Duke đọc lệnh „Go für die Landung“ từ Houston (00:37–00:47). Chương hiện dùng ~72% tư liệu thật, còn nhiều dư địa so với sàn riêng 50–55% của tập. | Chèn 1–2 cảnh minh họa/sa bàn đúng nghĩa (ví dụ sơ đồ nhịp tính 1,0 s → 1,5 s ở 00:09–00:22) hoặc ảnh gốc phòng điều khiển Houston / bảng điều khiển AGC ở 00:37–00:47 để cắt mạch đơn điệu và bám sát lời đọc. |
| 00:09–00:12 | nhẹ | Lặp lại chính xác đoạn phim 16mm cửa sổ Eagle đã dùng ngay trước đó ở 00:00–00:04 (cùng hố dài/rãnh cong ở đáy khung và cụm hố nhỏ phía trên; lỗi vặt #16). | Thay đoạn 00:09–00:12 bằng cảnh minh họa máy tính dọn bộ nhớ hoặc đoạn tư liệu chưa dùng. |
| 00:59–01:06 | nhẹ | Cảnh minh họa tờ giấy `1201 GO` / `1202 GO` đứng yên hoàn toàn khoảng 8 giây sau khi chữ hiện xong ở 00:58, hơi chùng nhịp. | Thêm chuyển động camera chậm (push-in nhẹ) hoặc nhấn sáng/gạch chân lần lượt `1201 GO` và `1202 GO` khớp nhịp lời. |
| 01:07–01:11 | nhẹ | Cắt về lại đoạn phim 16mm cửa sổ Eagle khi lời đang giải thích bộ nhớ máy tính („Ein anderer Bereich im Speicher ist voll“), đồng thời **lặp nguyên đoạn rãnh ngang + hố tối** đã dùng ở 00:42–00:46 (01:09–01:11). | Giữ tiếp hoặc chuyển sang minh họa ô nhớ đầy cho câu 01:07–01:11, không cắt lại đoạn rãnh đã dùng. |
| 01:12–01:21 | nhẹ | Cảnh sơ đồ chuỗi `GARMAN → BALES → KRANZ → DUKE`: (1) nền nét viền xanh (edge-detect) sáng và rối đè trực tiếp lên chữ `GARMAN` (01:13–01:21), khó đọc trên điện thoại; (2) nét vẽ nền màu xanh tràn sát/chạm ngay cạnh trái logo R ở góc phải trên; (3) `KRANZ` và `DUKE` chỉ mới hiện ở giây 01:21 (dưới 1 giây trước khi cắt sang tiếng gốc ở 01:22), người xem không kịp đọc. | Hạ mạnh độ sáng/mờ nền (khai `role: "bg"`, dọn sạch góc phải trên quanh logo R hoặc dùng ảnh phòng điều khiển làm tối/mờ sạch), và dời nhịp hiện `KRANZ` và `DUKE` sớm hơn (khoảng 01:19–01:20) để hiện đủ ≥ 1,5–2 giây. |
| 01:22–01:29 | nhẹ | Nửa đầu tiếng gốc `o04` (01:22–01:26) nền hình quá tối (~60% khung là bóng đen nghiêng), rồi cắt ngang giữa câu tiếng gốc ở 01:27 sang **chính đoạn rãnh ngang đã dùng ở 00:42–00:46 và 01:09–01:11**. | Dùng một đoạn tư liệu sáng rõ hơn (hoặc giữ 1 cú máy liền mạch chưa lặp) cho trọn 7,6 giây của `o04`. |
| 01:39–01:40 | nhẹ | Trong sa bàn Trái Đất – Eagle, nhãn `HOUSTON` ở bên trái bị **mép dưới quả Trái Đất đè che mất phần đầu** (chữ `H`, `O` và đầu `U`, `S` nằm sau ảnh Trái Đất). | Khai ảnh Trái Đất là `role: "bg"` và hạ tọa độ Y của chữ `HOUSTON` xuống dưới hẳn mép Trái Đất (cân chỉnh lại độ cao đồng đều với `EAGLE` ở bên phải). |
| 01:46–01:55 | nhẹ | Cắt nhảy độ phơi sáng/tương phản giữa 3 đoạn cùng góc máy cửa sổ Eagle (01:41–01:45 tối → 01:46–01:50 sáng xám → 01:51–01:55 tối gắt). | Chọn đoạn chuyển độ sáng liền mạch hơn hoặc chèn 1 cú hình/đồ họa tổng kết „5 Alarme“ cho đoạn 01:41–01:50, giữ đoạn bề mặt tối nhiều hố ở 01:51–01:55 để dẫn sang ch06. |

### Đánh giá nhanh các mục đạt tốt
- **Âm thanh**: Nhạc nền êm dưới giọng, không lấn Konrad; nhạc tắt sạch trước và trong toàn bộ tiếng gốc `o04` (01:22–01:29) rồi vào lại mượt ở 01:30; SFX tiết chế; tiếng gốc rõ, khớp phụ đề và đúng người nói (`Aldrin, Armstrong, Duke · 1969`).
- **Giọng đọc**: Rõ ràng, tự nhiên, không lặp/nuốt chữ hay vỡ tiếng; mọi tên riêng (`Garmans`, `Aldrin`, `Duke`, `Eagle`, `Zwölfhunderteins`, `Garman`, `Same type`, `Bales`, `Houston`, `Zwölfhundertzwei`, `Neil Armstrong`) khớp danh sách đã duyệt ở `qa/lexicon_ok.md`.
- **Luật chữ & logo**: Tên chương `Same Type` đúng luật (không chữ „KAPITEL“ hay số); phụ đề `o04` 2 dòng, không ngoặc kép, cỡ chữ đọc được trên điện thoại; không có nhãn cấm („Symbolbild“, „KI-Illustration“, chữ nguồn/credit); logo R hiện liên tục ở mọi khung.
- **Thời đại & vật**: Phim 16mm cửa sổ Eagle là tư liệu thật đúng sứ mệnh Apollo 11; mô hình tàu Eagle ở 01:30–01:40 đúng chi tiết LM Apollo 11.

### Bảng điểm (thang 100 – mục „Chương“)
| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 16 / 25 | 56 giây đầu lặp góc máy cửa sổ Eagle không bám nội dung Garman/máy tính/Duke; 01:07–01:11 lệch lời; `KRANZ`/`DUKE` hiện trễ |
| Âm thanh | 19 / 20 | Trộn sạch, nhạc tắt đúng lúc có tiếng gốc, SFX tiết chế (00:53–00:56 có thể hạ nhẹ nhạc tạo điểm nhấn cú báo động mới) |
| Chữ trên hình | 9 / 15 | `HOUSTON` bị Trái Đất đè mất chữ; `GARMAN` bị nền nét xanh đè rối; `KRANZ`/`DUKE` hiện < 1 s; nét nền sát logo R |
| Chuyển động, điểm cắt, không rác tư liệu | 7 / 15 | 8 cú jump-cut liên tiếp cùng góc máy; lặp nguyên đoạn phim 16mm 2–3 lần trong chương; cảnh tờ giấy tĩnh 8 s |
| Đúng thời đại, đúng vật | 14 / 15 | Tư liệu gốc Apollo 11 và mô hình LM chuẩn xác; trừ nhẹ do đảo độ cao/ánh sáng phim hạ cánh không thuận chiều |
| Giọng đọc đúng | 10 / 10 | Chuẩn kịch bản và `lexicon_ok.md`, không lỗi |
| **Tổng** | **75 / 100** | Cần 1 vòng sửa các lỗi đè chữ, sơ đồ chuỗi, lặp tư liệu và mạch 56 giây đơn điệu |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 75; LỖI NẶNG: 0
