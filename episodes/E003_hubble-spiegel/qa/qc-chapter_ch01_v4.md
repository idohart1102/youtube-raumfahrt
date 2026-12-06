Đã xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch01_20261206-222345/video.mp4) (1280×720, 30 fps, 151,1 giây) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch01_20261206-222345/audio.mp3) (151,1 giây) của chương `ch01` (*Erstes Licht*, tập E003). Lưu ý: xem hình theo nhịp lấy khung 1 khung/giây nên không đo chính xác tới phần mười giây ở các điểm cắt rất ngắn (đã ghi rõ ở mốc `00:51`, không đoán).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:51 | Nhẹ | Giữa cảnh phòng sạch (`00:46–00:50`) và cảnh cận cánh pin mặt trời (`00:52–00:55`) xuất hiện một đoạn tối rất ngắn (~1 giây) lộ vệt chân trời Trái Đất, nhìn giống đầu clip nguồn chưa cắt sạch hoặc cảnh cắt quá gấp (chưa đo được chính xác có dưới 1,0 giây hay không; nếu dưới 1,0 giây sẽ phạm luật cảnh dưới 1 giây). | Kiểm tra độ dài thực trong `edl.json`; cắt bỏ phần đầu tối ở `00:51` để chuyển thẳng từ phòng sạch sang cảnh cánh pin mặt trời (`00:52`), hoặc kéo dài cảnh trước/sau thêm ~1 giây. |
| 01:40–01:51 | Nhẹ | Trong 35 giây liên tục (`01:31–02:05`), hình chỉ cắt qua lại giữa hai người phát biểu câm trên nền xanh họp báo rồi vào tiếng gốc. Riêng đoạn `01:40–01:51` lời đang tả ảnh chụp đầu tiên có quầng mờ quanh từng ngôi sao (*„Um jeden Stern liegt ein matter Schleier“*) nhưng không có hình minh họa ảnh sao mờ, gây chùng nhịp và giảm độ khớp lời. | Chèn 1–2 cảnh ảnh chụp sao mờ „First Light“ năm 1990 (phạm vi công cộng NASA) hoặc hình kỹ sư kiểm tra ảnh trong đoạn `01:40–01:51` để ngắt chuỗi 35 giây nền xanh họp báo. |
| 01:56–01:57 | Nhẹ | Nhảy hình (jump cut): cảnh câm của Douglas Broome (`01:52–01:56`) cắt thẳng sang đúng cùng góc máy của Douglas Broome khi bắt đầu tiếng gốc `O-TON o01` (`01:57–02:05`). | Dùng cảnh khác (phòng họp báo góc rộng, kỹ sư hoặc ảnh sao mờ) cho câu dẫn `01:52–01:56`, hoặc ghép nối liền mạch một đoạn video liên tục của Broome trước khi mở tiếng gốc thay vì cắt nhảy hai đoạn rời cùng cỡ cảnh. |
| 02:05 | Nhẹ | Đuôi tiếng gốc `O-TON o01` bị cắt cụt giữa từ tiếng Anh (*„...in the optical telescope system op-“*, mất đuôi *„-tics“*) ngay trước khi giọng đọc vào lại. Ngoài ra, khối phụ đề cuối cùng ở `02:05` chỉ còn lẻ 1 từ (`vorliegt.`) hiện rất ngắn. | Nới `dur` của `o01` thêm ~0,3–0,4 giây để Broome nói hết từ *„optics“*, hoặc cắt gọn sớm hơn ngay sau cụm *„present in the optics“* (~`02:03`) để bỏ hẳn đoạn ông nói vấp lặp lại; cân lại ngắt dòng phụ đề để tránh khối 1 từ lẻ. |
| 02:06–02:09 | Nhẹ | Chú thích `p036` (*„Licht vom Spiegelrand trifft neben dem Brennpunkt der Mitte“*) đúng sự thật và đúng kiểu 1 dòng Mono, nhưng gần như chép lại nguyên ý câu lời đọc đang phát đồng thời (`02:06–02:11`) và tắt ở `02:10` ngay trước khi hai tiêu điểm đỏ/xanh kịp hiện đủ (`02:10–02:11`). | Có thể bỏ chú thích câu dài này (vì sa bàn quang học đã được lời đọc giải thích trực tiếp) và gắn nhãn ngắn 1–2 từ ngay trên tia/tiêu điểm (`Rand` / `Mitte`), hoặc dời thời điểm hiện chú thích sang `02:08–02:12` đúng lúc hai tiêu điểm lộ rõ. |
| 02:18–02:20 | Nhẹ | Dùng lại đúng đoạn tư liệu Hubble trên tay máy robot đã chiếu ở `01:23–01:26` (lỗi lặp tư liệu trong tập). Đồng thời câu lời lúc này đang nói về quầng sáng mờ (*„Der Rest bildet einen Lichthof drumherum“*) nên hình Hubble trên tay máy không khớp ý. | Thay đoạn `02:18–02:20` bằng ảnh chụp sao mờ có quầng sáng (ảnh First Light 1990 của NASA) hoặc kéo dài sa bàn `p036` thêm 3 giây để minh họa quầng mờ quanh lõi sáng. |

### 2. Soi chi tiết chú thích trên hình và các hạng mục bắt buộc

- **Chú thích `02:06.1 p036`** (*„Licht vom Spiegelrand trifft neben dem Brennpunkt der Mitte“*):
  1. *Đúng sự thật với hình và kịch bản*: **Đạt** — quang học trên sa bàn chính xác (rìa gương phẳng hơn nên tia đỏ hội tụ xa gương hơn so với tiêu điểm xanh ở tâm), khớp hoàn toàn lời kể năm 1990.
  2. *Có cần thiết không*: **Hơi thừa / lệch nhịp nhẹ** — lặp lại sát câu lời đọc đang nói cùng lúc và mờ tắt ở `02:10` trước khi cả hai tiêu điểm kịp xuất hiện (`02:10–02:11`).
  3. *Có giống slide không*: **Không** — 1 dòng chữ Mono góc dưới trái, gọn, không khung hộp to, không gạch đầu dòng, không tiêu đề hay icon.
  4. *Hình đứng thay*: Không áp dụng (đây là sa bàn quang học dùng ảnh cắt nền gương tổ ong Hubble thật, mép cắt sạch).
- **Chữ trên hình & Logo R**: Tên chương `Erstes Licht` đúng luật (không có „KAPITEL“ hay số chương), đọc rõ. Phụ đề `O-TON o01` tối đa 2 dòng, không ngoặc kép, dòng `Douglas Broome · 1990` chỉ hiện ở khối đầu tiên, rõ ở cỡ điện thoại. Không có nhãn „Symbolbild“, nhãn AI, chữ nguồn/credit/giấy phép hay logo đài khác. Logo R góc phải trên hiện liên tục từ `00:00` tới `02:31` (vùng mây sáng `00:26–00:31` giảm tương phản nhưng vẫn thấy rõ, không lỗi).
- **Âm thanh & Giọng đọc**: Nhạc nền dưới giọng, không lấn, tắt sạch trong suốt `O-TON o01` (`01:57–02:05`), SFX tiết chế. Giọng Konrad đọc rõ, đều, không nuốt/lặp chữ; mọi tên riêng, số và năm (`Kennedy Space Center`, `Florida`, `Discovery`, `Loren Shriver`, `Hubble`, `Nancy Grace Roman`, `ESA`, `Douglas Broome`, các mốc ngày và phần trăm) đều chuẩn và nhất quán với `qa/lexicon_ok.md`.
- **Thời đại & Vật thể**: Toàn bộ tư liệu khớp đúng năm 1990 (STS-31 Discovery, cánh pin mềm nguyên bản của ESA, họp báo 27/06/1990, ảnh tư liệu thập niên 1960 của Nancy Grace Roman, gương chính 2,4 m của Hubble). Không lọt thiết bị hiện đại hay rác tư liệu (không khung đen, nhiễu VHS, viền 4:3).

### 3. Bảng điểm (thang Chương – 100 điểm)

| Mục | Điểm tối đa | Điểm chấm | Ghi chú ngắn |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 20 | Tốt ở nửa đầu và sa bàn; trừ đoạn họp báo 35s thiếu hình sao mờ (`01:40–01:51`) và `02:18–02:20` chưa khớp ý *„Lichthof“*. |
| Âm thanh (nhạc, tắt đúng chỗ, SFX, tiếng gốc) | 20 | 18 | Cân bằng nhạc/giọng và tắt nhạc khi có O-Ton rất tốt; trừ đuôi O-Ton `02:05` cắt cụt giữa từ *„op-“*. |
| Chữ trên hình | 15 | 13 | Đúng luật chữ/phụ đề/nhãn; trừ chú thích `p036` lặp ý lời & tắt hơi sớm, khối phụ đề cuối lẻ 1 từ. |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 11 | Không rác tư liệu, logo R đủ, sa bàn mượt; trừ lặp clip `02:18–02:20`, jump cut `01:56–01:57`, đoạn tối ~1s ở `00:51`. |
| Đúng thời đại, đúng vật | 15 | 15 | Toàn bộ tư liệu và sa bàn chuẩn thời điểm, chuẩn vật thể. |
| Giọng đọc đúng | 10 | 10 | Đọc chuẩn, sạch, khớp `qa/lexicon_ok.md`. |
| **Tổng** | **100** | **87** | **0 lỗi nặng, 6 lỗi nhẹ**. |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
