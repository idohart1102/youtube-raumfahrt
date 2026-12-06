Báo cáo kiểm nháp chương **ch02** (*Ein Fleck schwarzer Farbe*, thời lượng 96,6 giây) của tập **E003** từ xem trực tiếp [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch02_20261206-200047/video.mp4) và nghe trực tiếp [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch02_20261206-200047/audio.mp3).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:03 | nhẹ | Nền tên chương khá tối, các thanh giàn kim loại cắt chéo che phần lớn khung khiến người xem khó nhận ra ngay chủ thể ở giây đầu; đồng thời góc quay này nối gần như cùng cảnh ở 00:11–00:17. | Thay cảnh nền tên chương bằng một góc sáng, rõ chủ thể gương/xưởng Perkin-Elmer hơn (nhưng vẫn đủ độ tương phản cho chữ trắng). |
| 00:07–00:10 | nhẹ | Cảnh đồ họa 3D kính Hubble hoàn chỉnh đặt trên nền trắng xám rất sáng, tạo độ chớp sáng gắt giữa hai cảnh tối (00:06 và 00:11) và lệch phong cách nền tối có lưới của các cảnh minh họa khác; hình chỉ vị trí gương trong kính hoàn chỉnh thay vì thể hiện kích thước 2,4 m hay quá trình mài tới 1981. | Đổi sang tư liệu mài/đo gương hoặc minh họa nền tối có lưới thể hiện kích thước 2,4 m để mượt chuyển sáng và bám lời hơn. |
| 00:22 | nhẹ | Cảnh toàn cảnh gương Hubble dựng đứng (kèm thang nhôm và 3 kỹ sư đồ trắng) cắt quá ngắn, chỉ lóe lên ~1 giây gây cảm giác vội/giật nhịp, và bị dùng lại gần như y hệt ở 01:13–01:14. | Kiểm tra độ dài cảnh trong `edl.json` (đảm bảo không dưới 1 s; nên ≥ 2–3 s) hoặc bỏ hẳn đoạn chèn 00:22, kéo dài cảnh 00:18–00:21 nối thẳng sang 00:23 để tránh vừa ngắn vừa lặp. |
| 00:52.5–00:53.5 | nhẹ | Tại mốc cú rẽ `[RẼ]` ngay trước câu „Und dann wurde perfekt geschliffen“, nhạc nền chỉ dịu nhẹ chứ không tắt hẳn trước cú lật theo tờ luật. | Cắt/hạ hẳn nhạc nền (fade out 0,3–0,5 s về im lặng) tại 00:52.5 rồi mới vào lại sau câu chốt hoặc vào nhịp mới ở 00:54. |
| 01:02 | nhẹ | Cảnh cận kỹ sư đeo kính bảo hộ soi sát mặt kính/gương lóe lên rất ngắn (~1 giây) giữa 01:01 và 01:03, gây gấp nhịp. | Kéo dài thêm 1,5–2 giây (lấy bớt từ 00:58–01:01 hoặc 01:03–01:04) hoặc thay cảnh khác. |
| 01:13–01:14 | nhẹ | Lặp lại đoạn tư liệu gương Hubble dựng đứng cạnh thang nhôm và 3 kỹ sư đồ trắng đã xuất hiện ở 00:22 (lỗi vặt #16). | Đổi sang đoạn tư liệu khác (ví dụ cảnh tài liệu/kiểm tra quang học khác trong xưởng) hoặc bỏ cảnh 00:22 như gợi ý trên. |
| 01:15 | nhẹ | Vừa lặp lại đúng đoạn tư liệu nhóm kỹ sư mặc đồ bảo hộ màu be/nâu dưới trục máy ống dẫn xám đã dùng ở 00:23–00:28, vừa cắt siêu ngắn (~1 giây) gây giật trước khi sang 01:16. | Bỏ hoàn toàn cảnh chèn 01:15, cho cảnh trước đó nối thẳng sang 01:16 hoặc thay bằng tư liệu mới đủ 2–3 giây. |
| 01:16–01:21 | nhẹ | Hình thân kính Hubble dựng đứng có chữ NASA hơi mờ và gần như đứng yên suốt 6 giây trong khi lời nói về kết luận của ủy ban rằng *thiết bị đo* (Null-Korrektor) chưa bao giờ được kiểm tra lại; hơi chùng nhịp và chưa bám sát vật được nhắc. | Đổi sang tư liệu thiết bị đo/xưởng kiểm tra hoặc tài liệu báo cáo Ủy ban Allen, hoặc thêm chuyển động nhẹ/cắt đôi cảnh để tránh đứng hình 6 giây. |
| 01:31–01:36 | nhẹ | Sơ đồ so sánh đường cong Perkin-Elmer và Kodak giữ đứng yên hoàn toàn ~5,5 giây cuối khi lời đã chuyển sang chuyện gương dự phòng nằm đến hôm nay trong bảo tàng ở Washington, khiến kết chương hơi chùng. | Cắt sang ảnh tư liệu thật của gương dự phòng Kodak tại bảo tàng Smithsonian (Washington) ở khoảng 01:31–01:36 để trả hình đúng lời. |

### 2. Soi các mục bắt buộc khác
- **Chú thích hình khó hiểu (`00:28.8 p044`: `"Prüfgerät für Hubbles Hauptspiegel, Perkin-Elmer 1981"`)**: **ĐẠT**.
  - *Đúng sự thật*: khớp hình (sơ đồ Null-Korrektor kiểm tra gương chính Hubble) và mốc lắp ráp năm 1981 tại Perkin-Elmer trong kịch bản (không gây nhầm với mốc điều tra năm 1990).
  - *Cần thiết*: có — sơ đồ tối giản dạng nét hình học không có nhãn bộ phận nên cần 1 dòng định danh bối cảnh.
  - *Không giống slide*: đúng — 1 dòng font Mono nhỏ ở góc dưới trái, mờ vào/ra ~3 giây (00:29–00:31), không hộp nền, không gạch đầu dòng, không dấu hai chấm, đọc rõ.
  - *Hình đứng thay*: không phải hình đứng thay; không có nhãn loại hình hay credit.
- **Tên chương & chữ trên hình**: `Ein Fleck schwarzer Farbe` (00:00–00:03) chỉ ghi tên chương (không „KAPITEL“/số chương), dễ đọc. Không có nhãn „Symbolbild“, không nhãn/câu báo AI, không chữ nguồn/credit/giấy phép, không dấu FALSCH/X đỏ.
- **Logo R**: hiện liên tục ở góc phải trên từ 00:00 đến 01:36 (kể cả trên nền sáng 00:07–00:10 vẫn thấy rõ nhờ quầng tối nhẹ), không bị chữ nào đè.
- **Tiếng gốc (O-Ton)**: chương ch02 không có O-Ton trong kịch bản.
- **Giọng đọc (Konrad)**: rõ ràng, mạch lạc, không nuốt chữ, không lặp chữ, không vỡ tiếng; mọi số/năm (`2,4`, `1981`, `1990`, `1,3`) và tên riêng (`Perkin-Elmer`, `Danbury`, `Connecticut`, `Lew Allen`, `Kodak`, `Washington`) khớp hoàn toàn danh sách đã duyệt ở `qa/lexicon_ok.md`.

### 3. Chấm điểm theo `docs/qc-checklist.md` (Chương)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 21 | 25 | Hai khối minh họa 00:29–00:53 và 01:22–01:36 khớp rất tốt; trừ nhẹ 00:07–00:10, 01:16–01:21 và 01:31–01:36 đứng hình. |
| Âm thanh | 18 | 20 | Nhạc êm không lấn giọng, SFX tiết chế; trừ nhẹ nhạc chưa tắt hẳn trước `[RẼ]` (00:53). |
| Chữ trên hình | 14 | 15 | Tên chương và chú thích `p044` chuẩn luật; trừ nhẹ nền tên chương 00:00–00:03 hơi tối, khó nhận ra chủ thể ngay. |
| Chuyển động, điểm cắt, không rác tư liệu | 10 | 15 | Logo R liên tục, sạch rác; trừ lỗi lặp 2 đoạn tư liệu (00:22 / 01:13–01:14 và 00:23–00:28 / 01:15) và 3 cảnh lóe ngắn ~1 s (00:22, 01:02, 01:15). |
| Đúng thời đại, đúng vật | 14 | 15 | Không lỗi sai thời đại/sai vật nặng; trừ rất nhẹ cảnh 01:16–01:21 và 00:07–00:10 hơi lệch trọng tâm câu. |
| Giọng đọc đúng | 10 | 10 | Chuẩn xác, khớp hoàn toàn `qa/lexicon_ok.md`. |
| **Tổng** | **87** | **100** | **0 lỗi nặng** |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
