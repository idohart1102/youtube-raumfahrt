Đã xem toàn bộ hình (`video.mp4`, 1280×720, 122,67 giây) và nghe toàn bộ tiếng đã trộn (`audio.mp3`, 122,67 giây) của chương `ch02` (*Drei Anläufe* – Ba lần thử).

### 1. Tình trạng các lỗi từ lượt 1
- **`01:15–01:17` (nặng – tên lửa `US ARMY`)**: **Đã hết.** Đã bỏ cảnh tên lửa Redstone và thay bằng cảnh sĩ quan vận hành bảng điều khiển (`01:16–01:17`), tiếp nối cảnh kỹ thuật viên chuẩn bị tên lửa Thor ở `01:18–01:21`.
- **`01:26–01:32` (nặng – hình không khớp lời ở điểm then chốt & ngược trình tự)**: **Vẫn còn nguyên.** Cảnh `s070` chưa đổi; đúng đoạn *"Dann setzt das Triebwerk aus. Die Rakete beginnt zu zerbrechen, in rund zehn Kilometern Höhe."* (Động cơ tắt. Tên lửa bắt đầu vỡ ở độ cao khoảng 10 km), hình vẫn cắt ngược về cảnh tên lửa phóng rời mặt đất sau lùm cây/dây điện rồi bay thẳng lên nguyên vẹn với luồng lửa sáng rực.
- **`00:03` (nhẹ – cảnh quá ngắn `< 1,5 s` & lệch địa điểm `HEADQUARTERS`)**: **Đã hết.** Toàn bộ `00:00–00:03` giữ cảnh quay đảo Johnston từ trên cao, cắt gọn sang tên lửa Thor (`USAF`) ở `00:04`.
- **`00:00–00:02` (nhẹ – nhãn `Johnston-Atoll, 1962` tối/mờ khó đọc)**: **Vẫn còn.** Trong 3 giây đầu khi hiện cùng tiêu đề chương `KAPITEL 2 / Drei Anläufe`, chữ nhãn vẫn bị tối xám, tương phản rất thấp trên nền xám mờ; sang `00:03` khi tiêu đề chương tắt mới sáng trắng rõ.
- **`00:58–01:15` (nhẹ – viền đen mép phải & cú máy dài clip `F04`)**: **Vẫn còn.** Dải viền đen dọc mảnh (~2%) ở sát mép phải khung hình vẫn hiện suốt đoạn `00:58–01:15` (rõ nhất ở `01:10–01:15`); cú máy vẫn kéo dài ~17 giây và để dư ~1 giây khung mờ trống ở `01:15` trước khi cắt sang `01:16`.
- **`01:33–01:35` (nhẹ – lặp góc máy người điều khiển ở bảng cong)**: **Đã hết.** Đã thay bằng góc rộng phòng điều khiển với nhiều kỹ thuật viên (`01:33–01:34`), không còn lặp cảnh `00:49–00:50`.

### 2. Lỗi mới phát hiện (cảnh đã đổi / cảnh kề và kiểm quét toàn chương)
- **Mối nối `s074`–`s076` (`01:35`, mức `nhẹ`)**: Xuất hiện một cú cắt rất ngắn (~1 giây, `< 1,5 s`) quay bãi biển đá có rừng dừa/cây rậm trên đồi và vật thể mái vòm trắng ngay giữa cảnh phòng điều khiển (`01:33–01:34`) và cảnh bãi cát trơ trụi có biển cảnh báo phóng xạ trên đảo Johnston (`01:36–01:39`), gây giật hình và lệch địa hình đảo san hô Johnston.
- Cảnh `s054` (`00:14–00:18`, đã đổi) và các cảnh kề còn lại (`s051`, `s053`, `s055`, `s069`): khớp lời, sạch hình, không phát sinh lỗi.
- Không có lỗi nặng mới ở các cảnh không đổi; không có lỗi `nhẹ-hoãn` đáng kể mới.
- **Âm thanh & giọng đọc**: Nhạc nằm dưới giọng tốt, tắt sạch trong tiếng gốc `o05` (`00:58–01:10`), phụ đề tiếng Đức đúng chuẩn `oton.yaml`, SFX tiết chế. Giọng Konrad đọc rõ, đúng số/năm (`1962`, `59`, `10`, `250`) và khớp các tên đã duyệt trong `qa/lexicon_ok.md`. Không có nhãn cấm (`Symbolbild`, nhãn báo AI).

### 3. Bảng lỗi cần xử lý

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| `01:26–01:32` | nặng | **Hình không khớp lời ở điểm then chốt & ngược trình tự (lỗi cũ từ lượt 1, cảnh `s070` chưa sửa)**: Ngay câu *"Dann setzt das Triebwerk aus. Die Rakete beginnt zu zerbrechen, in rund zehn Kilometern Höhe."* (Động cơ tắt, tên lửa bắt đầu vỡ ở độ cao ~10 km), ở `01:26–01:27` hình vẫn cắt ngược về cảnh tên lửa mới phóng rời mặt đất sau lùm cây/dây điện với lửa động cơ cháy sáng, rồi `01:28–01:32` tên lửa tiếp tục bay thẳng nguyên vẹn với luồng lửa mạnh — ngược trình tự với cảnh động cơ khởi động rời bệ ở `01:22–01:25`. | Đưa cảnh phóng đêm toàn cảnh (`01:26–01:30`) lên khớp câu *"Die Thor steigt. Neunundfünfzig Sekunden lang läuft alles normal."* (`01:22–01:25`); đổi đoạn `01:26–01:32` (động cơ tắt, tên lửa vỡ ở 10 km) sang cảnh theo dõi điểm sáng mờ trên nền trời đêm hoặc cảnh radar/đài theo dõi trước khi cắt sang phòng điều khiển ở `01:33`. |
| `00:00–00:02` | nhẹ | **Chữ trên hình khó đọc (lỗi cũ từ lượt 1)**: Nhãn `Johnston-Atoll, 1962` ở góc dưới trái trong 3 giây đầu bị tối/mờ, tương phản rất thấp trên hộp xám bán trong suốt do nằm dưới lớp phủ tối của tiêu đề chương `KAPITEL 2 / Drei Anläufe`, chỉ sáng rõ ở `00:03` khi tiêu đề chương tắt. | Dời thời điểm hiện nhãn `Johnston-Atoll, 1962` sang sau khi tiêu đề chương biến mất (`00:03`), hoặc đưa lớp nhãn lên trên lớp phủ tối của tiêu đề chương để chữ trắng đủ tương phản từ `00:00`. |
| `00:58–01:15` | nhẹ | **Rác mép khung hình & đuôi cảnh hơi chùng (lỗi cũ từ lượt 1)**: Clip `F04` vẫn còn dải viền đen dọc mảnh (~2%) ở sát mép phải suốt đoạn `00:58–01:15` (rõ nhất ở `01:10–01:15`); cuối cú máy kéo dài ~17 giây để lộ ~1 giây khung mờ trống ở `01:15`. | Phóng nhẹ (~103–104%) hoặc cắt mép phải clip `F04` để loại bỏ viền đen; cắt điểm ra sớm hơn ~0,8–1 giây (trước khi quầng khói tan hết ở `01:15`) và đẩy cảnh sĩ quan điều khiển (`01:16`) lên sớm tương ứng. |
| `01:35` | nhẹ | **Cảnh quá ngắn (`< 1,5 s`) & lệch địa hình (lỗi mới ở mối nối `s074`/`s076`)**: Lọt một cú cắt dài ~1 giây quay bờ biển đá có hàng dừa/cây cối rậm rạp trên đồi và vật thể mái vòm trắng ngay giữa phòng điều khiển (`01:33–01:34`) và bãi cát trơ trụi có biển cảnh báo phóng xạ trên đảo Johnston (`01:36–01:39`). | Cắt bỏ hoàn toàn đoạn bờ biển cây rậm ~1 giây ở cuối `s074` hoặc đầu `s076` (kéo dài phòng điều khiển thêm ~0,5 s hoặc đẩy cảnh biển cảnh báo phóng xạ `01:36` sớm lên ~1 s). |

### 4. Điểm chi tiết (thang 100)
- **Hình khớp lời, đúng lúc**: 17/25 *(trừ 8 điểm do lỗi nặng ở `01:26–01:32` chưa sửa)*
- **Âm thanh (nhạc, SFX, tiếng gốc)**: 20/20
- **Chữ trên hình**: 13/15 *(trừ 2 điểm do nhãn `Johnston-Atoll, 1962` tối mờ ở `00:00–00:02`)*
- **Chuyển động, điểm cắt, không rác tư liệu**: 11/15 *(trừ 2 điểm viền đen `F04` + khung trống `01:15`; trừ 2 điểm cú cắt ~1 giây ở `01:35`)*
- **Đúng thời đại, đúng vật**: 14/15 *(đã hết lỗi tên lửa `US ARMY`; trừ 1 điểm cú cắt lệch địa hình ở `01:35`)*
- **Giọng đọc đúng**: 10/10

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 85; LỖI NẶNG: 1
