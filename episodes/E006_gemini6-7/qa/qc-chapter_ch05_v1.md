### Báo cáo chấm nháp chương `ch05` ("Dreißig Zentimeter") — Tập E006

Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch05_20261208-225744/video.mp4) (720p, 30 fps, 03:18.5) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch05_20261208-225744/audio.mp3) (03:18.5), đối chiếu với kịch bản `ch05`, [facts.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/facts.md), `oton.yaml` và `qa/lexicon_ok.md`.

---

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:12–00:21 | **nặng** | Hình không khớp lời ở đoạn then chốt (cắt trễ ~9 s): lời đã chuyển lên quỹ đạo (*„Im Orbit liegt Gemini 6A rund 2.000 Kilometer hinter Gemini 7. Um aufzuholen, fliegt Schirra eine niedrigere Bahn.“*), nhưng hình vẫn giữ nguyên cảnh tên lửa Titan II đang rời tháp phóng ở mặt đất. Khiến cảnh phóng kéo dài ~15 s (vượt ngưỡng 12 s) và chữ `~2.000 km` trên sa bàn xuất hiện trễ tận 00:22. | Cắt cảnh phóng Titan II ngay sau câu *„Diesmal hebt die Titan II ab.“* (~00:11.5); dời sa bàn quỹ đạo rượt đuổi lên sớm ở 00:12 để khớp mốc `~2.000 km` và kéo dài/phân nhịp lại sa bàn đến 00:29. |
| 00:30–00:36 | **nặng** | Hình mâu thuẫn trực tiếp với lời: lời kể sau hơn 3 giờ radar mới bắt được mục tiêu ở cự ly **400 km** (*„erfasst das Radar von Gemini 6A das Ziel. Aus rund 400 Kilometern.“*), nhưng hình lại chiếu cận cảnh tàu Gemini 7 lơ lửng ngay sát ngoài cửa sổ (chỉ cách vài mét), phá hỏng mạch tăng tiến tiếp cận (400 km radar → 100 km chấm sáng → 40 m). | Đổi đoạn 00:30–00:36 sang sơ đồ/sa bàn radar bắt tín hiệu ở cự ly ~400 km, hoặc cảnh buồng lái/bảng đồng hồ radar Gemini (không lộ thân tàu Gemini 7 cận cảnh). |
| 00:41–00:51 | **nặng** | Hình mâu thuẫn trực tiếp với lời: lời kể ở cự ly **100 km**, tàu chỉ là chấm sáng khiến Stafford đoán là sao Sirius (*„Stafford tippt auf Sirius. Es ist Gemini 7, die Kapsel spiegelt die Sonne, aus rund hundert Kilometern.“*), nhưng hình lại là cận cảnh thân tàu sáng lóa choán gần nửa màn hình ngay sát cửa sổ (khác hẳn chấm sáng ở 00:37–00:40). | Thay 00:41–00:51 bằng cảnh chấm sáng nhỏ trên nền vũ trụ đen (kéo dài/chọn đoạn chấm sáng xa tương tự 00:37–00:40 hoặc sa bàn thu hẹp khoảng cách từ ~100 km), giữ cảnh cận tàu cho đoạn từ 00:52 trở đi khi đã vào cự ly gần. |
| 00:04–03:18 | nhẹ | Thanh dòng thời gian chương trộn hai múi giờ không thống nhất: đầu trái `8:37 Uhr` (giờ Florida EST không ghi múi giờ) → đầu phải `19:33 UTC`, dễ khiến người xem hiểu nhầm thời gian tiếp cận là ~11 giờ thay vì ~6 giờ; chữ đầu trái hơi chìm ở các cảnh nền trắng (`00:52–00:54`, `02:19–02:23`). | Thống nhất một múi giờ hai đầu (vd `15. Dez. 1965 · 8:37 Uhr → 14:33 Uhr · Rendezvous` khớp với lời *„halb drei nachmittags Florida-Zeit“*, hoặc ghi rõ `8:37 EST`); tăng nhẹ dải gradient tối sát mép dưới. |
| 01:12–01:17 | nhẹ | Cảnh ngược sáng chói cam quá tối và khó nhận ra chủ thể tàu vũ trụ kéo dài ~6 s (quá ngưỡng 4 s cho cảnh nhòe/khó nhận diện). | Rút ngắn xuống ≤ 3 s hoặc thay bằng một cảnh quay tàu Gemini 7 rõ nét hơn trong quỹ đạo. |
| 01:23–01:44 | nhẹ | Sa bàn so sánh Wostok 3/4 và Gemini: quả địa cầu vẽ phẳng kiểu vector/hoạt hình, lộ đồ họa máy (lệch phong cách với Trái Đất có khí quyển ở sa bàn 00:22–00:29); 7 giây đầu (`01:23–01:29`) khung hình đứng yên hoàn toàn chỉ có quả địa cầu trống trước khi quỹ đạo xuất hiện ở 01:30. | Thay quả địa cầu bằng asset ảnh/3D NASA có mây và chiều sâu đồng bộ với 00:22; bắt đầu vẽ quỹ đạo/chuyển động sớm hơn ngay từ 01:25 để không bị chùng. |
| 02:03–02:07 | nhẹ | Lặp đoạn tư liệu trong cùng chương: cảnh nền O-TON `o02` (Gemini 7 đối diện + mép mũi Gemini 6A góc trên phải) trùng với đoạn `01:45–01:49` chỉ cách 14 s trước đó. | Đổi một trong hai đoạn (`01:45–01:49` hoặc `02:03–02:07`) sang góc quay khác chưa dùng của Gemini 7 nhìn từ cửa sổ Gemini 6A. |
| 02:08–02:10 | nhẹ | Lặp đoạn tư liệu trong cùng chương: cảnh tàu sáng lóa xanh-trắng trùng đoạn `00:48–00:51`. | Thay bằng đoạn tư liệu cận tàu khác (hoặc sau khi đã đổi 00:41–00:51 theo lỗi nặng trên thì giữ 02:08–02:10 hoặc đổi sang cảnh rõ nét hơn). |
| 02:19–02:23 | nhẹ | Góc quay cận thân Gemini 7 (khoang trắng bên trái, cửa sổ bên phải) rất gần/trùng cú máy với đoạn `01:54–02:02` chỉ cách 17 s. | Chọn một đoạn quay khác góc của Gemini 7 trong chuỗi bay vòng để tránh cảm giác lặp hình. |
| 02:20.4–02:23.9 | nhẹ | Thẻ thông tin `s033` (`Gemini 6A · Gemini 7 · Abstand bis 0,3 m`): chữ trắng đặt ngay trên vùng vỏ tàu trắng chói nắng ở góc dưới trái khiến nửa đầu thẻ (`Gemini 6A · Gemini`) rất khó đọc ở cỡ điện thoại; nội dung `0,3 m` lặp lại trực tiếp lời đọc *„rund 30 Zentimeter“* ngay lúc đó, ít thông tin mới. | Tăng độ tối hộp nền mờ dưới thẻ (hoặc đổi sang cảnh có góc dưới trái tối hơn); cân nhắc bổ sung/đổi nội dung mang thông tin mới (hoặc lược thẻ nếu chỉ lặp lời). |
| 02:48–02:57 | nhẹ | Dùng tư liệu thu hồi tàu ngày **18/12/1965** (Borman và Lovell râu dài 14 ngày bước khỏi trực thăng chữ vàng `RESCUE` lên boong tàu sân bay) chen giữa mạch bay quỹ đạo ngày **15/12/1965** mà **không có nhãn thời điểm**, dễ gây hiểu nhầm đã hạ cánh và lộ trước cảnh thu hồi của chương sau. | Đổi sang tư liệu chân dung/huấn luyện của Borman và tổ bay trước chuyến bay (cùng năm 1965, không có bối cảnh trực thăng cứu hộ), hoặc nếu giữ thì gắn nhãn thời điểm rõ (`18. Dezember 1965`). |
| 03:00–03:08 | nhẹ | Sơ đồ hồi tưởng ghế phóng (`12. DEZEMBER 1965 · SCHLEUDERSITZ`) đứng yên hoàn toàn suốt ~9 s, thiếu chuyển động nhẹ hoặc điểm nhấn thị giác (vòng D / khung đẩy zoom nhẹ). | Thêm chuyển động máy chậm (push-in nhẹ) hoặc hoạt họa làm nổi bật vị trí vòng D/ghế phóng đúng lúc lời nhắc *„an einem Ring im Cockpit“*. |

---

### Soi chi tiết từng hạng mục bắt buộc

- **Thẻ thông tin & thanh dòng thời gian chương**:
  - `00:03.5 s_ch05_01` (`15. Dezember 1965 · 8:37 Uhr · Rampe 19`): Đúng `facts.md` (F43), bổ sung thông tin nơi phóng (`Rampe 19`), gọn 1 dòng góc dưới trái, dễ đọc, hợp lệ trong 8 s đầu. **ĐẠT.**
  - `00:55.6 s_ch05_09` (`19:33 UTC · erstes bemanntes Rendezvous`): Đúng `facts.md` (F47), mang thông tin mới (mốc UTC chính xác + xác định lần hội ngộ có người lái đầu tiên), rõ nét, không đè phụ đề/logo. **ĐẠT.**
  - `02:20.4 s033` (`Gemini 6A · Gemini 7 · Abstand bis 0,3 m`): Đúng `facts.md` (F50), nhưng **khó đọc** do chữ trắng đè nền trắng chói và **lặp lời** (đã ghi bảng lỗi).
  - Thanh dòng thời gian chương (`15. Dez. 1965 · 8:37 Uhr → 19:33 UTC · Rendezvous`): Mảnh, gọn, không kiểu slide; lưu ý lỗi nhẹ trộn 2 múi giờ EST/UTC và độ tương phản đầu trái ở vài cảnh sáng.
- **Chú thích hình khó hiểu**: Không có; các hình tư liệu còn lại tự rõ nên đúng luật không cần thêm.
- **Tiếng gốc (`o02`, 02:03–02:07)**: Nhạc tắt hoàn toàn trước khi tiếng gốc vào và vào lại mượt sau khi dứt; giọng Jim Lovell rõ; phụ đề 2 dòng không ngoặc kép + dòng tên/ngày (`Jim Lovell · 15. Dezember 1965`) chính xác, đọc rõ cỡ điện thoại, không đè thanh thời gian. (Chỉ bị lỗi nhẹ lặp cảnh nền với 01:45–01:49.)
- **Tên chương, logo R, chữ cấm**: Tên chương `Dreißig Zentimeter` (00:00–00:02.8) đúng luật (không có "KAPITEL"/số chương), rõ. Logo R có mặt liên tục suốt 100% khung hình. Không có `Symbolbild`, không có nhãn/chữ báo AI, không có credit/nguồn trên hình.
- **Giọng đọc**: Rõ ràng, ngữ điệu tự nhiên, không nuốt chữ/lặp chữ/vỡ tiếng; các tên riêng đã duyệt trong `qa/lexicon_ok.md` (`Gemini 6A`, `Gemini 7`, `Schirra`, `Stafford`, `Houston`, `Chris Kraft`, `Wostok 3`, `Jim Lovell`, `Borman`, `BEAT ARMY`, `West Point`) đọc chuẩn, nhất quán.

---

### Chấm điểm theo `docs/qc-checklist.md` (Chương — 100 điểm)

| Mục | Điểm đạt / Tối đa | Nhận xét ngắn |
|---|---|---|
| Hình khớp lời, đúng lúc | 11 / 25 | 3 lỗi nặng ở nửa đầu (00:12–00:21, 00:30–00:36, 00:41–00:51); nửa sau khớp tốt. |
| Âm thanh (nhạc, SFX, tiếng gốc) | 20 / 20 | Nhạc dưới giọng tốt, tắt hẳn sạch ở O-TON `o02`, tiếng gốc rõ, chuyển cảm xúc mượt. |
| Chữ trên hình | 11 / 15 | Tên chương, phụ đề O-TON, thẻ 1 & 2 đạt; trừ thẻ 3 khó đọc + lặp lời và thanh thời gian trộn múi giờ. |
| Chuyển động, điểm cắt, không rác tư liệu | 9 / 15 | Không rác tư liệu, logo R liên tục; trừ lặp cảnh (3 chỗ), cảnh phóng 15 s, sa bàn phẳng/tĩnh đầu, cảnh tối chói 6 s, sơ đồ tĩnh 9 s. |
| Đúng thời đại, đúng vật | 13 / 15 | Đúng tư liệu Gemini 1965 và MOCR; trừ đoạn trực thăng cứu hộ ngày 18/12 không nhãn thời điểm. |
| Giọng đọc đúng | 10 / 10 | Chuẩn tên riêng, số, năm và ngữ điệu toàn chương. |
| **Tổng** | **74 / 100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 74; LỖI NẶNG: 3
