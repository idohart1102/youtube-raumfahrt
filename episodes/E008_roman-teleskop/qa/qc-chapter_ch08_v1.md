### Báo cáo QC chương `ch08` ("Sieben Bilder") – Tập `E008`

Đã xem toàn bộ hình (`video.mp4`, 116,97 s) và nghe toàn bộ tiếng (`audio.mp3`, 116,95 s), đối chiếu với kịch bản chương `ch08`, `oton.yaml`, `facts.md` và `qa/lexicon_ok.md`.

#### Bảng lỗi chi tiết

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:03.5–00:06.7 | nhẹ | Thẻ thông tin `San Francisco · 99 Tage nach dem Start` (ch08_s01) không mang thông tin mới: lặp nguyên văn lời đọc (00:00 và 00:04–00:06) và trùng chữ `San Francisco` đang hiện ngay bên dưới trên thanh dòng thời gian (`AGU · San Francisco`). | Đổi nội dung thẻ sang thông tin mới khớp `facts.md` (vd. ngày/sự kiện bổ sung như `AGU · 7 erste Bilder`) hoặc bỏ thẻ này vì thanh chương đã có đủ mốc và địa điểm. |
| 00:07–00:09 | nhẹ | Khung hình ch08_s02 cắt lỡ cỡ: nửa dưới khung đen đặc kèm chữ/logo sân khấu AGU xanh bị xén góc trôi ngang, nửa trên chỉ là dải sao mờ trên màn hình chiếu. | Thay bằng toàn cảnh sân khấu hội trường có màn chiếu rõ chủ thể hoặc chuyển sớm sang ảnh đầu tiên của Roman. |
| 00:43–00:46 | nhẹ | Ảnh Fornax A (ch08_s09) còn sót hai góc khuyết màu đen ở mép trên trái và mép trên phải (ngay sau logo R) do chưa cắt gọn biên khung ghép WFI. | Phóng nhẹ ~5–8% để đẩy hai góc đen ra ngoài khung 16:9. |
| 00:56–01:21 | nhẹ | Ba cảnh liền nhau (00:56–01:01, `o07` 01:02–01:15, 01:16–01:21) đều dùng cùng một bức ảnh khảm tâm Ngân Hà gây nhảy hình (jump cut) ở điểm cắt 01:01→01:02 và 01:15→01:16; đoạn 01:19–01:21 lộ thêm viền đen răng cưa hai mép. | Đổi 00:56–01:01 sang cảnh hội trường/sân khấu AGU chuẩn bị công bố để không lộ ảnh trước `o07`; đoạn 01:16–01:21 phóng cận hơn hoặc nối thẳng vào cảnh zoom cận dày đặc sao (giống 01:22–01:26) để tránh nhảy hình và hết viền đen mép. |
| 01:02–01:07 | nhẹ | Phụ đề khối 1 của `o07` ngắt dòng rơi một từ đơn lẻ ở dòng 2 (`...nicht eines, nicht` / `vier,`). | Chỉnh điểm ngắt dòng gọn hơn (vd. `Und dieses Bild ist ein Monster:` / `nicht eines, nicht vier,`). |
| 01:33–01:35 & 01:40–01:41 | nhẹ | Lặp hình tinh vân Carina tới 3 lần trong một chương dài chưa đầy 2 phút (00:10–00:15, 01:33–01:35, và lặp lại ngay 4 giây sau ở 01:40–01:41); riêng đoạn 01:33–01:35 còn sót dải đen dọc răng cưa khá rộng ở toàn bộ mép phải khung hình. | Thay 01:33–01:35 và/hoặc 01:40–01:41 bằng cảnh cận khác trong bộ 7 ảnh (Orion, Đám mây Magellan Lớn, Fornax A) và phóng cắt sạch dải đen mép phải nếu giữ lại Carina. |

---

#### Kiểm tra nhanh các hạng mục đạt yêu cầu
- **Hình khớp lời & Đúng vật/thời đại**: Toàn bộ 7 ảnh đầu tiên của Roman (Carina-Nebel, Große Magellansche Wolke, Orionnebel, Abell 3128, Fornax A, Beta Carinae với hiệu ứng tắt ánh sao đúng nhịp lời `Der Stern ist ausgeblendet`, tâm Ngân Hà) cùng người thật trên sân khấu AGU (Jared Isaacman, Nicky Fox, diễn giả sân khấu) đều đúng hoàn toàn và đổi hình đúng nhịp từ khóa.
- **Âm thanh**: Giọng Konrad rõ, ấm, nhạc nền luôn nằm dưới giọng; nhạc nền của kênh tắt sạch khi vào tiếng gốc `o07` (01:01.5–01:15.5, nhạc nền nghe trong đoạn này là âm thanh gốc đi kèm clip NASA AGU, giọng tiếng Anh nghe rõ) rồi mở lại êm ở 01:16.
- **Chữ trên hình & luật v5.9**:
  - Tên chương `Sieben Bilder` (00:00–00:02) sạch, không `KAPITEL`, không số chương.
  - Thẻ `Abell 3128 · 800 Mio. Lichtjahre` (00:39.0, 3,77 s) đúng `facts.md` (F61), mang thông tin mới (khoảng cách không có trong lời đọc), không đè chủ thể.
  - Thanh dòng thời gian `07.12.2026 → AGU · San Francisco` mảnh, gọn, sát đáy đúng chuẩn, không đè phụ đề hay thẻ.
  - Phụ đề `o07` tối đa 2 dòng, không ngoặc kép, dòng vai trò + nguồn + năm (`Moderation, NASA-Übertragung · 2026`) chỉ hiện ở khối đầu, đọc rõ cỡ điện thoại.
  - Không có nhãn AI, không chữ nguồn/credit, không `Symbolbild`. Logo R góc phải trên hiện liên tục từ 00:00 đến 01:56.
- **Giọng đọc**: Đọc đúng tên riêng, số và đơn vị tiếng Đức (`2,5 Terabyte`, `Abell einunddreißig achtundzwanzig`, `Beta Karihnä`, `Rohmen`, `Jared Isaacman`, `Nicky Fox` khớp `qa/lexicon_ok.md`), không lặp/nuốt chữ, ngữ điệu câu hỏi kết chương tự nhiên.

---

#### Bảng điểm (100 điểm)
| Mục | Điểm đạt / Tối đa | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 24 / 25 | Rất khớp ở mọi thiên thể và nhân vật; trừ nhẹ 00:56–01:01 lộ ảnh tâm Ngân Hà trước `o07`. |
| Âm thanh | 20 / 20 | Trộn cân bằng, tắt nhạc chuẩn khi vào `o07`, tiếng gốc rõ, phụ đề khớp. |
| Chữ trên hình | 14 / 15 | Đúng luật v5.9; trừ nhẹ thẻ 00:03.5 lặp thông tin lời đọc/thanh chương và ngắt dòng khối 1 `o07`. |
| Chuyển động, điểm cắt, không rác tư liệu | 11 / 15 | Trừ lặp ảnh Carina 3 lần, jump cut 3 cảnh tâm Ngân Hà liên tiếp, sót mép đen biên khảm (00:43, 01:19, 01:33) và khung 00:07 cắt lỡ cỡ. |
| Đúng thời đại, đúng vật | 15 / 15 | Chính xác tuyệt đối tư liệu Roman và sự kiện AGU 12/2026. |
| Giọng đọc đúng | 10 / 10 | Chuẩn, tự nhiên, khớp `qa/lexicon_ok.md`. |
| **Tổng** | **94 / 100** | **0 lỗi nặng**, 6 lỗi nhẹ. |

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
