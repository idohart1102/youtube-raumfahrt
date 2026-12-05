Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch05_20261205-225835/video.mp4) (123,07 s, 1280×720, 30 fps) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch05_20261205-225835/audio.mp3) (123,05 s, 48 kHz) của chương **ch05 – Telstar** (tập E002) theo luật lượt chấm lại có phạm vi.

### 1. Rà soát các lỗi lượt trước (lượt 1)
- `0:21` (nhẹ – cận cảnh pin mặt trời quá ngắn & trùng với 1:21–1:24): **đã hết** (đoạn cận cảnh pin mặt trời nay đủ ~2 giây và đoạn 1:21–1:24 đã thay; nhưng đuôi cảnh `s150` phát sinh lỗi cắt chớp mới ở `0:23`, ghi trong bảng dưới).
- `0:40–0:42` (nhẹ – Telstar trượt khỏi mép phải, để trống mây tối): **còn lỗi** (đưa vào bảng).
- `0:43` (nhẹ – cảnh cắt chớp ~1 giây quả địa cầu vòm Andover): **còn lỗi** (đưa vào bảng).
- `0:54` (nhẹ – cảnh cắt chớp quả địa cầu xoay đọng nhãn `Telstar-Testbild, Juli 1962`): **đã hết**.
- `0:55–1:05` (nhẹ – nhãn `Kennedy, Pressekonferenz 23. Juli 1962` lệch mốc): **còn lỗi** (đưa vào bảng).
- `1:06–1:13` (nặng – lặp hoạt hình sóng Andover ở cú lật `[RẼ]`): **đã hết** (đã thay bằng hoạt hình đường sức từ/hạt bức xạ quanh Trái Đất từ 1:07–1:13; nhưng đầu cảnh `s161a` bị lọt ~1 giây hình `100 km` ở `1:06`, ghi mức nhẹ trong bảng dưới).
- `1:17–1:20` (nhẹ – lặp khung thép ăng-ten Andover): **đã hết**.
- `1:21–1:24` (nhẹ – trùng đoạn hai ngón tay chạm pin mặt trời 0:21): **đã hết**.
- `1:25–1:30` (nặng – sai vật vệ tinh hình trụ màu thập niên 70–80 và rác chữ tiếng Anh): **đã hết lỗi cũ**, nhưng cảnh thay thế `s166` **phát sinh lỗi nặng mới** (dùng lại hoạt hình sóng Andover nối sang châu Âu, trái ngược hoàn toàn với lời báo bộ phát tắt vĩnh viễn; đưa vào bảng).
- `1:31–1:35` (nặng – biểu đồ tiếng Anh `SIGNAL AMPLITUDE / RANGE` cắt mép): **đã hết** (đã thay bằng ảnh màu 1962 sạch của Telstar).
- `1:36–1:45` (nặng – lặp cảnh vệ tinh hình trụ + biểu đồ tiếng Anh): **đã hết** (đã thay bằng tranh minh họa đen trắng năm 1961 sạch, đúng thời đại về hai vệ tinh tách nhau trên quỹ đạo).
- `1:50–1:54` (nhẹ – giữ nguyên ảnh `Ariel 1` khi đọc `TRAAC und Transit 4B`): **đã hết** (đã cắt sang minh họa `Transit 4B und TRAAC, 1961` có nhãn rõ ràng).

---

### 2. Bảng lỗi hiện tại (lỗi cũ còn lại + lỗi ở cảnh đã đổi/kề)

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 0:23 (`s150`, cảnh đã đổi) | nhẹ | Ở cuối cảnh `s150` (~0:22.8–0:23.6) bị lọt vào một cảnh cắt chớp dưới 1 giây quay hai kỹ sư áo blouse trắng bên quả cầu Telstar (do nới đuôi clip gốc), đồng thời đúng đoạn kỹ sư này đã chiếu ở `0:10–0:11`. | Cắt sớm điểm ra (`out`) của `s150` trước nhát cắt gốc sang cảnh kỹ sư (~0,8 giây), giữ trọn khung cận cảnh tấm pin mặt trời (có thể làm chậm nhẹ ~10–15% hoặc nới đầu clip để lấp đủ `0:20.8–0:23.6`). |
| 0:40–0:42 (`s154`, cảnh đã đổi – lỗi cũ còn) | nhẹ | Quả cầu Telstar vẫn mờ dần và trượt khỏi mép phải ở `0:41`, để lại nền mây tối trống trơn suốt `0:42` khi lời vẫn đang nói tiếp ý về *„diese Kugel“* (quả cầu này). | Dời điểm vào/cắt chọn đoạn Telstar nằm trọn trong khung hình (hoặc thay bằng đoạn tư liệu Telstar quay trên nền tối không trượt khỏi khung) cho toàn bộ `0:40–0:43`. |
| 0:43 (`s154`, cảnh đã đổi – lỗi cũ còn) | nhẹ | Vẫn còn nguyên cảnh cắt chớp ~1 giây quả địa cầu có vòm Andover phát tia sóng ở cuối `s154` (kẹp giữa mây tối `0:42` và màn hình TV `0:44`), gây giật và trùng với chuỗi hoạt hình sóng đã dùng ở `0:28–0:32`. | Bỏ hẳn đoạn cắt chớp `0:43` (cắt sớm `s154` trước nhát chuyển sang quả địa cầu và nới cảnh Telstar hoặc cảnh TV `s155` lên lấp chỗ trống). |
| 0:55–1:05 (`s158–s160` – lỗi cũ còn) | nhẹ | Nhãn `Kennedy, Pressekonferenz 23. Juli 1962` (Kennedy, họp báo 23/7/1962) vẫn đặt lệch mốc như lượt 1: hiện suốt đoạn quay phòng điều khiển/kỹ thuật viên (`0:55–1:00`) rồi biến mất đúng lúc Tổng thống Kennedy xuất hiện trên bục phát biểu (`1:01–1:05`). | Dời nhãn `Kennedy, Pressekonferenz 23. Juli 1962` sang hiển thị đúng ở `1:01–1:05`; bỏ nhãn này ở đoạn `0:55–1:00` (hoặc đổi sang nhãn trung tính về trạm phát/phòng kỹ thuật ngày 23/7/1962 nếu cần). |
| 1:06 (`s161a`, cảnh đã đổi) | nhẹ | Ngay đầu cảnh cú lật `[RẼ]` (`1:06`) lọt ~1 giây hình sơ đồ có hai đám mây nổ, tia sét và thước ghi chữ **`100 km`** rồi cắt đột ngột sang cảnh đường sức từ ở `1:07`; vừa là cảnh cắt chớp dưới 1,5 giây vừa gây nhiễu con số (vụ nổ ở 400 km, quỹ đạo Telstar cao hơn nhiều). | Cắt bỏ ~1,2 giây đầu của clip `s161a` để vào thẳng khung hình đường sức từ/dòng hạt bức xạ (`1:07–1:13`) ngay tại nhịp `1:06`, đồng thời crop nhẹ viền tối mỏng ở mép phải khung hình. |
| 1:20 (`s163`, cảnh đã đổi) | nhẹ | Ở giây cuối (`1:20`), điểm sáng Telstar bất ngờ mất nét và lóe trắng xóa cả khung hình trước khi cắt cứng sang `1:21`, gây chói mắt. | Cắt sớm điểm ra (`out`) của `s163` khoảng 1 giây (trước pha mất nét lóe trắng) và kéo nhẹ tốc độ hoặc nới điểm vào để đủ thời lượng đến `1:20.9`. |
| 1:25–1:30 (`s166`, cảnh đã đổi) | **nặng** | **Hình trái ngược lời ở chỗ then chốt và lặp lại tư liệu**: lời đọc *„Doch am 21. Februar 1963 fällt der Sender endgültig aus“* (Nhưng ngày 21/2/1963, bộ phát hỏng vĩnh viễn), nhưng hình lại lặp lại đúng đoạn hoạt hình đen trắng trạm Andover phát xung sóng vươn lên trời (`1:25–1:28`) rồi **kết nối thông suốt sang tận châu Âu** (`1:29–1:30`, trùng y nguyên đoạn `0:28–0:32` và `0:43`). | Loại bỏ đoạn hoạt hình sóng vô tuyến đang phát sáng kết nối này; thay `s166` bằng tư liệu chưa dùng của Telstar/ăng-ten Andover đứng tĩnh, phòng điều khiển tắt/lặng, hoặc cận cảnh kỹ thuật Telstar không trùng lặp và không có tia sóng đang hoạt động. |

*(Không có lỗi nhẹ-hoãn mới ở các cảnh không đổi. Không có nhãn `Symbolbild` hay chữ/câu báo AI trong toàn chương.)*

---

### 3. Đánh giá âm thanh & giọng đọc
- **Âm thanh (20/20)**: Nhạc nền nằm gọn dưới giọng Konrad, không lấn lời; tại cú lật `[RẼ]` (`1:05–1:06`), nhạc nền tiết tấu cũ tắt gọn trước câu *„Was niemand ahnt:“* (Điều không ai ngờ tới) rồi mới chuyển sang nền trầm tối giản, rất đạt nhịp cảm xúc. Không có SFX lạm dụng.
- **Giọng đọc (10/10)**: Rõ, mượt, không nuốt chữ, không lặp chữ, đọc đúng số và ngày tháng kiểu Đức. Các tên riêng đã duyệt trong `qa/lexicon_ok.md` (`Cape Canaveral`, `Florida`, `Telstar`, `AT&T`, `Andover`, `Maine`, `John F. Kennedy`, `Starfish Prime`, `Ariel 1`, `TRAAC` đọc „Träck“, `Transit 4B` đọc „Transit vier B“) đều khớp chuẩn đã duyệt.

---

### 4. Bảng điểm hiện tại (thang 100 – mục "Chương")
- Hình khớp lời, đúng lúc: **18 / 25** *(trừ nặng vì `1:25–1:30` hình sóng đang nối sang châu Âu ngược hẳn lời báo tắt bộ phát; trừ nhẹ `0:40–0:42`)*
- Âm thanh (nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế): **20 / 20**
- Chữ trên hình (tên chương, nhãn đúng luật, đọc được): **12 / 15** *(nhãn `Kennedy, Pressekonferenz 23. Juli 1962` vẫn lệch mốc ở `0:55–1:00`)*
- Chuyển động, điểm cắt, không rác tư liệu: **9 / 15** *(cắt chớp `<1,5s` ở `0:23`, `0:43`, `1:06`; lóe trắng cuối cảnh `1:20`; lặp hoạt hình `1:25–1:30`)*
- Đúng thời đại, đúng vật: **14 / 15** *(đã sạch lỗi sai vật thập niên 70–80; trừ nhẹ vì lọt hình `100 km` ở `1:06`)*
- Giọng đọc đúng: **10 / 10**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 83; LỖI NẶNG: 1
