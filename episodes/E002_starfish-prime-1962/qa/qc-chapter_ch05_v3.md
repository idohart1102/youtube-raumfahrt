Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch05_20261205-232512/video.mp4) (`1280×720`, `30 fps`, `123,07 s`) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch05_20261205-232512/audio.mp3) (`48 kHz`, stereo, `123,05 s`) của chương `ch05` (*Telstar*).

### 1. Đối chiếu bảng lỗi lượt trước (lượt 2)
- `0:23` (`s150`, nhẹ): **còn lỗi** — cuối cảnh vẫn lọt ~0,8 giây hình hai kỹ sư áo blouse trắng trùng `0:10–0:11`.
- `0:40–0:42` (`s154`, nhẹ): **còn lỗi** — quả cầu Telstar vẫn trượt khỏi mép phải ở `0:41`, để nền mây trống suốt `0:42`.
- `0:43` (`s154`, nhẹ): **còn lỗi** — vẫn còn cảnh cắt chớp ~1 giây quả địa cầu/vòm Andover phát tia sóng.
- `0:55–1:05` (`s158–s160`, nhẹ): **còn lỗi** — nhãn `Kennedy, Pressekonferenz 23. Juli 1962` (Kennedy, họp báo 23/7/1962) vẫn hiện ở cảnh phòng kỹ thuật (`0:55–1:00`) và biến mất đúng lúc Kennedy xuất hiện (`1:01–1:05`).
- `1:06` (`s161a`, nhẹ): **còn lỗi** — đầu cú lật `[RẼ]` vẫn lọt ~1 giây sơ đồ hai đám mây nổ có thước `100 km`.
- `1:20` (`s163`, cảnh kề, nhẹ): **còn lỗi** — giây cuối vẫn bị mất nét và lóe trắng xóa cả khung hình trước nhát cắt `1:21`.
- `1:25–1:30` (`s166` cũ, nặng): **đã hết** (không đưa vào bảng) — đã bỏ đoạn hoạt hình lặp lại cảnh sóng vô tuyến nối sang châu Âu. Tuy nhiên, cảnh thay thế `s165` (`1:20.9–1:30.8`) phát sinh **1 lỗi nặng mới** (ghi trong bảng dưới).

### 2. Kiểm tra cảnh đã đổi và cảnh kề
- `s163` (`01:13.9–01:20.9`, cảnh kề): còn lỗi nhẹ cũ ở `1:20`, không phát sinh lỗi mới.
- `s165` (`01:20.9–01:30.8`, cảnh đã đổi): **phát sinh lỗi nặng mới** — dùng hình phi hành đoàn quân sự đội mũ bay phi công và đeo dây đai dù đang thao tác thiết bị quang học trong khoang máy bay để minh họa cho lời kể về các kỹ sư Telstar (Bell Labs/AT&T) sửa mạch lệnh tháng 12 và bộ phát Telstar hỏng vĩnh viễn ngày 21/2/1963.
- `s167t` (`01:30.8–01:35.8`, cảnh kề): đạt — ảnh cận cảnh màu của Telstar đúng vật, đúng thời đại, chuyển động mượt, không nhãn cấm, khớp lời *„Nach nur rund sieben Monaten ist der Star des Sommers verstummt“* (Sau chỉ khoảng bảy tháng, ngôi sao của mùa hè đã im bặt).

### 3. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 0:23 (`s150`, lỗi cũ còn) | nhẹ | Cuối `s150` (~`0:22.8–0:23.6`) vẫn lọt cảnh cắt chớp dưới 1 giây quay hai kỹ sư áo blouse trắng bên quả cầu Telstar, đồng thời trùng đúng đoạn đã dùng ở `0:10–0:11`. | Cắt sớm điểm ra (`out`) của `s150` khoảng 0,8–1 giây trước nhát cắt gốc sang cảnh kỹ sư; làm chậm nhẹ hoặc nới điểm vào đoạn cận cảnh tấm pin mặt trời để đủ thời lượng. |
| 0:40–0:42 (`s154`, lỗi cũ còn) | nhẹ | Quả cầu Telstar mờ dần và trượt khỏi mép phải ở `0:41`, để nền mây tối trống trơn suốt `0:42` khi lời đang nối ý về *„diese Kugel“* (quả cầu này). | Dời điểm vào/chọn đoạn Telstar nằm trọn trong khung hình (hoặc thay tư liệu Telstar quay trên nền tối không trượt ra ngoài) cho toàn bộ `0:40–0:43`. |
| 0:43 (`s154`, lỗi cũ còn) | nhẹ | Vẫn còn cảnh cắt chớp ~1 giây quả địa cầu có vòm Andover phát tia sóng (kẹp giữa mây tối `0:42` và màn hình TV `0:44`), gây giật và trùng chuỗi hoạt hình ở `0:28–0:32`. | Cắt bỏ hoàn toàn đoạn `0:43` ở đuôi `s154` và nới cảnh Telstar hoặc kéo sớm cảnh màn hình TV `s155` lên lấp chỗ trống. |
| 0:55–1:05 (`s158–s160`, lỗi cũ còn) | nhẹ | Nhãn `Kennedy, Pressekonferenz 23. Juli 1962` (Kennedy, họp báo 23/7/1962) vẫn đặt lệch mốc: hiện suốt đoạn phòng kỹ thuật/điều khiển (`0:55–1:00`) rồi biến mất đúng lúc Tổng thống Kennedy đứng trên bục phát biểu (`1:01–1:05`). | Dời nhãn `Kennedy, Pressekonferenz 23. Juli 1962` sang hiển thị đúng ở `1:01–1:05`; bỏ nhãn này ở `0:55–1:00`. |
| 1:06 (`s161a`, lỗi cũ còn) | nhẹ | Ngay đầu cú lật `[RẼ]` (`1:06`) vẫn lọt ~1 giây hình sơ đồ có hai đám mây nổ, tia sét và thước ghi `100 km`, cắt gấp sang cảnh đường sức từ ở `1:07` (vừa là cảnh cắt chớp <1,5 giây vừa gây nhiễu độ cao so với vụ nổ 400 km). Ngoài ra mép phải khung hình `1:07–1:13` còn viền tối mảnh. | Cắt bỏ ~1,2 giây đầu của `s161a` để vào thẳng cảnh đường sức từ ngay tại `1:06`, đồng thời crop nhẹ viền tối mảnh ở mép phải. |
| 1:20 (`s163`, cảnh kề – lỗi cũ còn) | nhẹ | Ở giây cuối (`1:20`), điểm sáng Telstar vẫn bị mất nét và lóe trắng xóa phủ rộng khung hình ngay trước nhát cắt cứng sang `1:21`. | Cắt sớm điểm ra (`out`) của `s163` khoảng 1 giây trước pha mất nét lóe trắng, nới điểm vào hoặc giảm tốc nhẹ để giữ đủ mốc đến `1:20.9`. |
| 1:21–1:30 (`s165`, cảnh đã đổi – lỗi mới) | **nặng** | **Sai người/sai vật và hình không khớp lời ở chỗ then chốt**: lời đọc *„Die Ingenieure bekommen ihn im Dezember noch einmal zum Laufen. Doch am 21. Februar 1963 fällt der Sender endgültig aus“* (Các kỹ sư làm nó chạy lại một lần nữa vào tháng 12. Nhưng ngày 21/2/1963, bộ phát hỏng vĩnh viễn), nhưng toàn bộ `s165` lại là cảnh phi hành đoàn quân sự mặc đồ bay, đeo dây đai dù và đội mũ bay phi công (flight helmet có kính che) đang chỉnh thiết bị quang học trong khoang chật (như máy bay đo đạc quân sự), hoàn toàn không phải kỹ sư viễn thông/vệ tinh Telstar (AT&T / Bell Labs) và không khớp ngữ cảnh bộ phát hỏng vĩnh viễn. | Thay `s165` bằng tư liệu đúng bối cảnh kỹ sư phòng thí nghiệm/trạm mặt đất Telstar (mặc áo sơ mi/blouse làm việc bên bảng mạch, thiết bị đo, hoặc trạm Andover đứng yên) và tách/kết hợp cảnh tĩnh hơn (ví dụ ăng-ten Andover tĩnh hoặc cận cảnh bảng điều khiển/vệ tinh Telstar chưa dùng) ở nửa sau `1:25–1:30` cho câu bộ phát hỏng vĩnh viễn. |

### 4. Điểm theo thang 100 (`docs/qc-checklist.md` mục Chương)
- **Hình khớp lời, đúng lúc**: `18/25` (trừ nặng ở `s165` `1:21–1:30`; trừ nhẹ ở `0:40–0:42` và `1:06`).
- **Âm thanh**: `20/20` (nhạc nền dưới giọng rõ ràng, dừng sạch đúng nhịp `[RẼ]` tại `1:05–1:06`, nhạc trầm vào mượt, không SFX lố).
- **Chữ trên hình**: `12/15` (tên chương và các nhãn khác đúng luật, không có nhãn cấm `Symbolbild`/`KI-Illustration`; trừ điểm nhãn Kennedy đặt lệch mốc `0:55–1:00`).
- **Chuyển động, điểm cắt, không rác tư liệu**: `10/15` (trừ 3 cảnh cắt chớp ở `0:23`, `0:43`, `1:06` và pha lóe trắng `1:20`).
- **Đúng thời đại, đúng vật**: `11/15` (các cảnh Telstar, Andover, Ariel 1, Transit 4B/TRAAC chuẩn; trừ điểm nặng vì `s165` dùng phi hành đoàn máy bay quân sự đội mũ bay cho kỹ sư Telstar).
- **Giọng đọc đúng**: `10/10` (phát âm tên riêng, số, ngày tháng chuẩn xác và khớp `qa/lexicon_ok.md`, gồm *TRAAC* và *Transit 4B*, không lặp hay nuốt chữ).
- **Lỗi nhẹ-hoãn (cảnh không đổi)**: `0`.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 81; LỖI NẶNG: 1
