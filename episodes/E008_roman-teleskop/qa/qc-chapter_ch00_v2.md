### Kiểm tra lượt chấm lại có phạm vi — Chương `ch00` (tập E008)

Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch00_20261210-231308/video.mp4) (720p, 102,83 s) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch00_20261210-231308/audio.mp3).

#### 1. Đối chiếu bảng lỗi lượt trước (6 lỗi)
- `00:38–00:43` (slide PowerPoint chữ tiếng Anh): **đã hết** — đã thay bằng tư liệu phòng sạch (`s004`, `s004b`), tuy nhiên `s004` lại dùng trùng clip với `01:37–01:38` (ghi vào bảng bên dưới).
- `00:44–00:48` (chữ `Goddard SPACE FLIGHT CENTER` dưới logo `R`): **đã hết** — cảnh mới `s005` cận gương chính 2,4 m, vùng dưới logo `R` sạch chữ.
- `00:49–00:52` (sa bàn 3 vòng tròn phẳng 2D do máy vẽ ở `s006`): **còn lỗi** (`s006` không đổi, giữ mức `nhẹ`).
- `00:55–00:58` (lỗi nặng ngược lời/sai vật ở hook): **đã hết** — `ch00_s16`–`ch00_s17` (00:55–01:00) đã chuyển sang hình khung/kết cấu rỗng trong phòng thử/phòng sạch (khớp „ohne Aufgabe. Es fehlen Detektoren, Elektronik und Sternsensoren“), còn cận cảnh hộp điện tử/dây cáp và lắp ráp thân kính đã dời sang `ch00_s18`–`ch00_s18b` (01:00–01:04, khớp „Den Rest muss die NASA selbst bauen“).
- `01:06–01:07 & 01:37–01:38` (lặp clip cụm mô-đun hai chỏm bạc trước tường HEPA): mốc `01:06–01:07` (`ch00_s19b`) **đã đổi** sang cảnh đẩy khối phần cứng bọc giấy bạc vào cửa buồng thử hình vòm, **nhưng** chính đoạn clip tường HEPA đó lại được đưa lên cảnh mới `s004` (`00:38–00:41`), nên lỗi lặp nguyên xi cùng một đoạn tư liệu trong cùng chương vẫn tồn tại ở cặp mốc `00:38–00:41 & 01:37–01:38`.
- `01:29–01:30` (đuôi tiếng gốc `o01` cắt hơi gấp, còn mẩu âm dư ~0,1 s sau „NASA team“): **còn lỗi** (giữ mức `nhẹ`).

#### 2. Kiểm tra cảnh đã đổi, cảnh kề và toàn chương
- Không phát sinh lỗi nặng mới ở bất kỳ mốc nào trong chương.
- Mở đầu (ảnh trung tâm Ngân Hà), lần chuyển cảnh đầu ở ~5,5 s, thẻ hook Cấp 1 (`07.12.2026 · SAN FRANCISCO / 300 MILLIONEN STERNE / Zehn Milliarden Pixel`) bật ~6,2 s, hiện ~5 s, không đè chủ thể, không chạm dải 40 px đáy (đạt chuẩn v5.9).
- Logo `R` hiện liên tục ở mọi khung; phụ đề `o01` gọn 2 dòng, không ngoặc kép, dòng tên `Jared Isaacman · 2026` chỉ ở khối đầu và đọc rõ.
- Giọng đọc Konrad tự nhiên, đúng tên/số/năm theo `qa/lexicon_ok.md`, nhạc nền cân bằng và tắt sạch trong `o01`.

#### 3. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:38–00:41 & 01:37–01:38 | nhẹ | Lặp nguyên xi cùng một đoạn tư liệu phòng sạch hai lần trong cùng chương: cảnh đã đổi `s004` (00:38–00:41) dùng lại đúng góc quay từ sau lưng hai kỹ thuật viên nhìn cần cẩu treo cụm mô-đun hai chỏm bạc trước tường lọc HEPA (biển vàng `CAUTION`, xe nâng đỏ `JLG 4069`) đã có ở 01:37–01:38. | Đổi `s004` (00:38–00:41) sang một đoạn tư liệu phòng sạch/thân kính chưa dùng (ưu tiên cảnh khung kính trống khớp câu „kein fertiges Teleskop“), hoặc đổi mốc 01:37–01:38 sang một cú máy phòng sạch khác. |
| 00:49–00:52 | nhẹ | Còn từ lượt trước (`s006` chưa sửa): cảnh sa bàn dùng 3 vòng tròn phẳng 2D do máy vẽ làm chủ thể gương (lộ đồ họa máy), hai vòng nhỏ lơ lửng gần trần kho, thiếu đồng bộ về phối cảnh và ánh sáng với asset thùng hàng 3D bên phải. (Đường gập 45° và nhãn `3. HAUPTSPIEGEL`, `TEILE / 3. Gerät` đúng chuẩn v5.9, không đè vật). | Thay 3 vòng tròn 2D bằng asset PNG gương thật cắt nền / mô hình 3D NASA / asset 9router có phối cảnh, ánh sáng và độ nét đồng bộ với thùng hàng và nền kho. |
| 01:29–01:30 | nhẹ | Còn từ lượt trước: đuôi tiếng gốc `o01` bị cắt hơi gấp ngay sau từ „NASA team“, vẫn lọt một mẩu âm dư rất ngắn (~0,1 s) trước khi giọng dẫn vào „Eine Chance“ ở 01:30. | Rút ngắn `dur` của `o01` khoảng 0,1–0,15 s (hoặc thêm fade-out ~0,08 s ở cuối đoạn tiếng gốc). |

#### 4. Chấm điểm (thang 100 — mục Chương)
- **Hình khớp lời, đúng lúc**: 23 / 25 (hết hoàn toàn lỗi ngược lời ở 00:55–00:58; `s004` 00:38–00:41 chỉ ở mức minh họa chung phòng sạch).
- **Âm thanh**: 19 / 20 (nhạc dưới giọng, tắt đúng khi có `o01`; trừ 1 điểm cho mẩu âm dư ~0,1 s cuối `o01`).
- **Chữ trên hình**: 15 / 15 (hết lỗi slide tiếng Anh và chữ dưới logo `R`; thẻ hook Cấp 1, nhãn sa bàn và phụ đề `o01` đạt chuẩn).
- **Chuyển động, điểm cắt, không rác tư liệu**: 11 / 15 (nhịp cắt tốt, không cảnh < 1 s; trừ 4 điểm cho lặp clip `00:38–00:41` / `01:37–01:38` và sa bàn 2D lộ đồ họa máy ở `00:49–00:52`).
- **Đúng thời đại, đúng vật**: 15 / 15 (đúng thời đại, đúng chủ thể toàn chương).
- **Giọng đọc đúng**: 10 / 10 (rõ, mượt, chuẩn theo `qa/lexicon_ok.md`).

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
