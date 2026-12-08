Báo cáo kiểm nháp chương **ch04 („Terminate“ — Kết thúc có trật tự)** của tập **E007 (`parmitano-eva23`)** dựa trên việc xem trực tiếp [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch04_20261208-215052/video.mp4) (720p, 99,2 giây) và nghe trực tiếp [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch04_20261208-215052/audio.mp3).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:03–00:09 | nhẹ | Thẻ chữ toàn màn hình kiểu slide (`Houston · Capcom` / `Shane Kimbrough` / `EVA-Abbruch`) kéo dài ~6 giây, lặp lại nội dung lời đọc („Capcom“, „Shane Kimbrough“); chữ `EVA-Abbruch` (hủy chuyến ra ngoài) hơi vênh với ý giải thích ngay sau đó rằng lệnh là `Terminate` chứ không phải `Abort` (hủy khẩn cấp). | Thay bằng tư liệu phòng điều khiển Houston (bàn Capcom) hoặc ảnh thật của Shane Kimbrough; nếu cần giới thiệu tên thì dùng thẻ thông tin 1 dòng nhỏ góc dưới trái theo luật thẻ (`Shane Kimbrough · Capcom, Houston`, 3–4 s) thay cho slide toàn màn hình. |
| 00:10 | nặng | Tiếng gốc `o06` bị cắt cụt mất 2 âm tiết đầu của từ khóa **`Terminate`**, chỉ nghe thấy `„...nate EVA case for EV2“`. Đây là từ khóa tên chương và là trọng tâm câu giải thích ngay ở 00:23. | Dời điểm cắt vào (`in`) của `o06` trong `oton.yaml` sớm hơn khoảng 0,5–1,0 giây (kiểm tra file nguồn `F01` quanh mốc 362,5–363,5 s) để nghe trọn vẹn từ `„Terminate“`, sau đó cập nhật lại nhịp cắt hình/phụ đề tương ứng. |
| 00:28–00:32 | nhẹ | Hình ảnh chụp đồng ruộng và mây trên Trái Đất từ quỹ đạo không ăn nhập với lời giải thích quy trình khẩn cấp (`„Abort heißt: alles liegen lassen, beide sofort zurück in die Schleuse“` — bỏ lại mọi thứ, cả hai về chốt gió ngay). | Đổi sang tư liệu EVA ngoài trạm (hai phi hành gia hoặc đường về chốt gió Quest) hay sa bàn minh họa 2 người cùng rút về chốt gió. |
| 00:39–00:44 | nhẹ | Ảnh Parmitano đeo tai nghe trong trạm mặc áo có chữ `MKC 37` (Chuyến 37, sau EVA-23 thuộc Chuyến 36 khoảng 2 tháng) và không bám sát câu so sánh dọn dụng cụ ngoài trạm (`„...räumt man vorher noch das Werkzeug weg“`). | Đổi sang tư liệu EVA cảnh phi hành gia thu dọn dụng cụ/dây cáp ngoài trạm (hoặc tư liệu đúng Chuyến 36). |
| 00:53–00:57 | nhẹ | Sa bàn dùng hình khối vector máy vẽ thô sơ (đường thẳng trắng, hình vuông rỗng `Unity`, vòng tròn nét đứt `Z1-Träger · Cassidy`) làm chủ thể (lộ đồ họa máy, trái luật dựng sa bàn), đồng thời lệch thẩm mỹ rõ rệt với mô hình 3D ISS ngay cảnh sau ở 00:58. | Dùng ngay asset mô hình ISS PNG giống cảnh 00:58–01:00 để đặt nhãn `Unity` và `Z1-Träger · Cassidy` trực tiếp lên đúng bộ phận, nối chuyển động mượt sang cảnh 00:58. |
| 01:05–01:07 | nhẹ | Hình đổi quá sớm ~3 giây: khung chữ `13:08 UTC` + đường đứt đoạn + `Funk gestört` (mất liên lạc) đã hiện lên ngay từ 01:05 trong khi lời đọc 01:05–01:07,5 vẫn đang nói về dây an toàn (`„Eine Sicherungsleine verbindet ihn mit der Station“`); đến 01:08 lời mới nhắc mốc `13:08 Uhr` và mất sóng. Khung 01:05–01:10 cũng mang dạng slide chữ lặp lại lời đọc. | Kéo dài cảnh EVA ngoài trạm (tốt nhất là đoạn thấy rõ dây an toàn `Sicherungsleine`) tới hết 01:07,5; chỉ chuyển sang hình/đồ họa nhiễu sóng đúng mốc 01:08. |
| 01:11–01:15 | nặng | Hình mâu thuẫn trực tiếp với trạng thái/thời điểm đang kể: lời đang kể mốc **13:08 UTC ngoài không gian**, nước trong mũ đã chạm tai nghe và micro trên mũ vải (`Stoffhaube`), nhưng hình lại chiếu cảnh video **bên trong chốt gió ISS**, Parmitano **đã tháo mũ bảo hiểm**, có Karen Nyberg và Pavel Vinogradov đứng quanh hỗ trợ (gây hiểu nhầm đã vào trong an toàn và làm lẫn mạch thời gian với chương 6). | Thay bằng cảnh tư liệu EVA ngoài trạm (góc camera mũ bảo hiểm hoặc phi hành gia đang lần theo tay vịn) hoặc sa bàn cắt lớp mũ bảo hiểm thể hiện nước chạm phần tai nghe/micro khi vẫn đang ở ngoài không gian. |
| 01:20–01:22 | nhẹ | Ảnh Parmitano mặc áo phông vàng-xanh kiểm tra bộ đồ vũ trụ trống trong trạm không ăn khớp với câu dẫn sang yếu tố quỹ đạo/mặt trời lặn (`„Dazu kommt etwas, das sich nicht verschieben lässt“`). | Đổi sang tư liệu góc nhìn không gian / thân ISS phía trên đường chân trời Trái Đất để dẫn vào nhịp quỹ đạo ở 01:23. |
| 01:23–01:28 | nhẹ | Sắc thái hình ảnh ngược hẳn không khí sống còn: giữa cao trào khẩn cấp (nhạc dâng, sắp mất ánh sáng ngoài vũ trụ), hình lại là ảnh Parmitano mặc áo phông đỏ, đi tất trắng bay tạo dáng **cười tươi đùa nghịch** cạnh tấm biển hài hước `„SPEED LIMIT 17500“`. | Thay bằng tư liệu thật cảnh ISS bay lướt nhanh trên nền Trái Đất từ quỹ đạo để thể hiện tốc độ ~28.000 km/h đúng sắc thái căng thẳng. |
| 01:29–01:34 | nặng | Hình hoàn toàn không khớp lời ở đoạn then chốt cuối chương **và** dính rác chữ đài truyền hình nước ngoài: lời đang kể chu kỳ quỹ đạo 90 phút và vùng bóng tối Trái Đất (`„Eine Runde dauert etwa 90 Minuten, und ein großer Teil davon liegt im Erdschatten“`), nhưng suốt 6 giây màn hình lại chiếu cảnh họp báo NASA TV quay ông **Kenneth Todd** nói im lặng kèm bảng chữ tiếng Anh lớn góc dưới trái (`Kenneth Todd / ISS Mission Management Team Chairman` — nhân vật hoàn toàn không có trong kịch bản) nằm sát trên thanh dòng thời gian. | Bỏ hoàn toàn đoạn clip Kenneth Todd; thay bằng tư liệu thật đường ranh giới ngày–đêm trên Trái Đất nhìn từ ISS (orbital terminator) hoặc mở rộng sa bàn quỹ đạo bóng tối Trái Đất nối thẳng sang cảnh 01:35. |

---

### 2. Nhận xét các hạng mục đạt chuẩn
- **Giọng đọc (Konrad)**: Đọc rõ, tự nhiên, khớp hoàn toàn kịch bản `ch04` và danh sách tên đã duyệt trong `qa/lexicon_ok.md` (`David Korth`, `Shane Kimbrough`, `Capcom`, `Terminate`, `Abort`, `Z1`, `Houston`, `ISS`, các mốc giờ tiếng Đức). Không nuốt chữ, không lặp chữ, không vỡ tiếng.
- **Trộn âm nhạc & SFX**: Nhạc nền đặt dưới giọng vừa phải, không lấn lời; tắt sạch trong toàn bộ đoạn tiếng gốc `o06` (00:10–00:20); không lạm dụng SFX kiểu trailer.
- **Tên chương, phụ đề `o06`, thanh dòng thời gian & Logo R**:
  - Tên chương `Terminate` (00:00–00:02) gọn, dễ đọc, không có chữ `KAPITEL` hay số chương; khung mở David Korth khớp lời.
  - Phụ đề `o06` tối đa 2 dòng, không ngoặc kép, tên người nói + ngày (`Shane Kimbrough · 16. Juli 2013`) chỉ xuất hiện ở khối 1 và không lặp ở khối 2, cỡ chữ rõ, không đè thanh thời gian.
  - Thanh dòng thời gian chương `13:05 UTC → 13:09 UTC` (00:04–01:38) mảnh, gọn, đúng mốc.
  - Không có nhãn AI, nhãn `Symbolbild` hay dòng nguồn/credit. Logo **R** hiện đầy đủ xuyên suốt từ 00:00 đến 01:38, không bị chữ đè.
- **Nhịp cắt & kỹ thuật**: Độ dài các cảnh đều 2–7 giây (không cảnh dưới 1 giây, không cảnh kéo dài quá 12 giây), không khung đen, không viền 4:3, không nhiễu băng VHS. Sa bàn `13:06 UTC · Rückweg` (00:58–01:00) và `13:09 UTC · Erdschatten` (01:35–01:38) đẹp, dùng asset mô hình rõ ràng, đúng lời.

---

### 3. Bảng điểm (theo `docs/qc-checklist.md` — mục Chương)

| Mục | Điểm đạt | Điểm tối đa |
|---|---|---|
| Hình khớp lời, đúng lúc | 11 | 25 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 14 | 20 |
| Chữ trên hình (tên chương, phụ đề, thẻ, thanh dòng thời gian, không rác chữ) | 9 | 15 |
| Chuyển động, điểm cắt, không rác tư liệu | 11 | 15 |
| Đúng thời đại, đúng vật | 9 | 15 |
| Giọng đọc đúng | 10 | 10 |
| **Tổng** | **64** | **100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 64; LỖI NẶNG: 3
