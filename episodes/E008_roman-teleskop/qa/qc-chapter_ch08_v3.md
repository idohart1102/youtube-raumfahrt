Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch08_20261211-003211/video.mp4) (116,97 s, 720p) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch08_20261211-003211/audio.mp3) (116,95 s) của chương **ch08 – Sieben Bilder** (Bảy bức ảnh), đối chiếu với kịch bản, `oton.yaml`, [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/facts.md) và `qa/lexicon_ok.md`.

### Bảng lỗi

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:03.5–00:06.7 | nhẹ | Thẻ thông tin `San Francisco · 99 Tage nach dem Start` đúng dữ kiện (`facts.md` F55, F65) và đúng vị trí v5.9, nhưng lặp nguyên thông tin lời đọc ở 00:00–00:06 và trùng địa danh `San Francisco` đã có sẵn trên thanh dòng thời gian chương ngay bên dưới (`AGU · San Francisco`), chưa mang thông tin mới. | Đổi nội dung thẻ sang thông tin bổ sung từ `facts.md` (hoặc bỏ thẻ này vì thanh chương đã neo mốc và địa điểm). |
| 00:07–00:09 | nhẹ | Cảnh màn hình sân khấu AGU bị chia đôi mất cân đối: nửa dưới khung (~50%) là nền đen với logo/chữ xanh lớn `AGU` chạy ngang bị cắt mép, trong khi lời đọc đang giới thiệu 7 bức ảnh của Roman. | Phóng cắt (`scale`/anchor) lên nửa trên chứa dải sao trên màn hình chiếu, hoặc đổi sang góc toàn cảnh sân khấu/bộ ảnh đầu của Roman. |
| 00:43–00:46, 01:16–01:21, 01:33–01:35 | nhẹ | Sót viền/góc đen của đường biên khảm ảnh (mosaic footprint): rõ nhất ở `01:33–01:35` (dải đen dọc chiếm ~10–12% mép phải khung và viền mảnh mép trái), nhẹ hơn ở `00:43–00:46` (hai góc đen nhỏ trên cùng của ảnh Fornax A) và `01:16–01:21` (viền răng cưa đen mảnh mép trái). *(Đoạn `o07` 01:01–01:15 cố ý thu nhỏ để lộ hình dáng khảm 28 trường nhìn nên hợp lệ.)* | Phóng nhẹ thêm ~8–12% (chỉnh `scale`/crop trong `edl.json`) ở ba cảnh này để ảnh phủ kín khung 16:9. |
| 01:01–01:07 | nhẹ | Đầu tiếng gốc `o07` (01:01) cắt hơi sát từ đầu câu *"And"* (nghe thành *"as images go…"* trong khi phụ đề bắt đầu bằng *"Und dieses Bild…"*); khối phụ đề đầu (`01:02–01:07`) bị rớt lẻ một chữ `vier,` sang dòng thứ hai. | Nới mốc `in` của `o07` sớm thêm ~0,15–0,2 s nếu băng gốc sạch; ngắt dòng lại cho cân (`Und dieses Bild ist ein Monster:` / `nicht eines, nicht vier,`). |
| 01:33–01:35, 01:40–01:41 | nhẹ | Lặp cùng một ảnh Tinh vân Carina tới 3 lần trong một chương dưới 2 phút (`00:10–00:15`, `01:33–01:35` và chỉ 4 giây sau lại hiện tiếp ở `01:40–01:41` trong ~2 s). Ngoài ra điểm cắt `01:15 → 01:16` nhảy nhẹ giữa hai khung gần giống nhau của cùng bức ảnh Tâm Ngân Hà. | Thay `01:33–01:35` hoặc `01:40–01:41` bằng bức ảnh khác trong bộ 7 ảnh (Orionnebel, Große Magellansche Wolke hoặc cận cảnh vùng khác); ở `01:16–01:21` dùng góc cận khác của Tâm Ngân Hà. |

### Ghi nhận kiểm tra các mục đạt tốt
- **Hình khớp lời & đúng vật**: Tất cả 7 bức ảnh thật của Roman (Carina-Nebel, Große Magellansche Wolke, Orionnebel, Abell 3128, Fornax A, Beta Carinae với hiệu ứng tắt ánh sao khớp đúng câu *"Der Stern ist ausgeblendet"*, Tâm Ngân Hà 28 trường nhìn) cùng hình Jared Isaacman (`01:27–01:32`) và Nicky Fox (`01:36–01:39`) đều đúng người, đúng thiên thể, đúng sự kiện 07.12.2026.
- **Chữ trên hình & v5.9**: Tên chương `Sieben Bilder` sạch (không có "KAPITEL"/số chương); thanh chương `07.12.2026 → AGU · San Francisco` mảnh, gọn; thẻ `Abell 3128 · 800 Mio. Lichtjahre` (`00:39–00:42.8`) khớp `facts.md` F61 và bổ sung khoảng cách mới; phụ đề `o07` tối đa 2 dòng, không ngoặc kép, có dòng vai trò + nguồn + năm `Moderation, NASA-Übertragung · 2026` chỉ ở khối đầu và đọc rõ; không chữ đè chủ thể, không nhãn cấm/nguồn/AI. Logo R hiện liên tục ở mọi khung từ 00:00 đến 01:56.
- **Âm thanh & giọng đọc**: Nhạc nền cân bằng dưới giọng, tắt đúng chỗ khi vào `o07` (nhạc giao hưởng trong `01:01–01:15` thuộc băng gốc NASA). Giọng Konrad tự nhiên, không nuốt/lặp chữ, phát âm các tên riêng (`Roman`, `Abell 3128`, `Beta Carinae`, `Fornax A`, `Jared Isaacman`, `Nicky Fox`…) đúng theo `qa/lexicon_ok.md`.

### Bảng điểm (thang 100, `docs/qc-checklist.md` mục Chương)
| Mục | Điểm đạt | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 24 / 25 | Khớp nhịp rất tốt; trừ 1 điểm khung nửa đen chữ AGU ở 00:07–00:09 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 19 / 20 | Trộn sạch, tắt nhạc chuẩn ở `o07`; trừ 1 điểm đầu `o07` cắt sát âm "And" |
| Chữ trên hình | 13 / 15 | Đúng luật v5.9 và `facts.md`; trừ 2 điểm thẻ 00:03.5 lặp lời/thanh chương và ngắt dòng lẻ `vier,` |
| Chuyển động, điểm cắt, không rác tư liệu | 12 / 15 | Chuyển động mượt, không cảnh < 1 s, đủ logo R; trừ 3 điểm lặp ảnh Carina-Nebel 3 lần và viền đen mép ảnh khảm |
| Đúng thời đại, đúng vật | 15 / 15 | Chính xác hoàn toàn |
| Giọng đọc đúng | 10 / 10 | Đọc chuẩn, tự nhiên, khớp `lexicon_ok.md` |
| **Tổng** | **93 / 100** | **0 lỗi nặng, 5 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
