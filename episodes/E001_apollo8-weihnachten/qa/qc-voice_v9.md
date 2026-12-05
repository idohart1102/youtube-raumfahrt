Đã nghe trực tiếp toàn bộ 10 file âm thanh từ [ch00.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-voice_20261205-162435/ch00.mp3) đến [ch09.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-voice_20261205-162435/ch09.mp3) (đủ 47 đoạn) và đối chiếu toàn bộ 33 mục trong danh sách nghi của `qa/voice_check.md` với `script.de.md` và `core/lexicon.yaml`.

### 1. Kiểm tra danh sách nghi (33 mục) & đoạn mới tạo lại (`ch08_3`, `ch08_4`)
- **4 mục nghi nặng (`khác ‼`) đều ĐẠT**:
  - `ch04_3` (7,94 s), `ch06_4` (0,72 s), `ch08_5` (9,18 s và 10,76 s): cụm *Houstoner Zeit* (giờ Houston) đều đọc rõ thành *Ortszeit Hiuston* (giờ địa phương Houston) đúng theo `core/lexicon.yaml`, có âm H nhẹ, nhất quán với toàn bộ các lần nhắc *Houston* khác trong tập. Mốc *9 Uhr 51* (9 giờ 51) ở `ch08_5` đọc đúng *neun Uhr einundfünfzig* (Whisper chỉ ghi gộp thành `9.51`).
- **29 mục nghi còn lại đều ĐẠT**: chỉ là khác biệt tách dấu nối, cách viết số hoặc ghi sai chính tả tên nước ngoài của Whisper (*Borman*, *Anders*, *McDivitt*, *Low*, *Laitin*, *Transearth*, *KI-Illustrationen* = minh họa AI, *Bordtonband* = băng ghi âm trên tàu, *Rat* = lời khuyên). Khi nghe trực tiếp đều đọc đúng và nhất quán.
- **Hai đoạn mới tạo (`ch08_3`, `ch08_4`) đều ĐẠT**: *MIT* đọc rõ thành *Em-Ai-Ti* (không còn kiểu Đức *Em-I-Te*), *Margaret Hamilton*, *Lauren*, *Programm 01* (chương trình 01) và chỗ nối *simulierten Flug, Programm Null Eins* (chuyến bay mô phỏng, chương trình 01) đều mượt, không vỡ tiếng.

### 2. Bảng lỗi phát hiện (toàn tập)

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch01_3 | 0,0 s | Nhẹ | Tiếng hít hơi nghe khá rõ ngay trước câu mở đầu *Am 9. August 1968* (Ngày 9 tháng 8 năm 1968) | Cắt nhẹ khoảng 0,2 s đầu đoạn hoặc giảm nhỏ khi trộn âm (không bắt buộc tạo lại đoạn) |
| ch02_4 | 0,0 s | Nhẹ | Tiếng hít hơi nhẹ ngay đầu đoạn trước *Am Morgen des 21. Dezember* (Sáng ngày 21 tháng 12) | Cắt nhẹ khoảng 0,15 s đầu đoạn khi trộn âm (không bắt buộc tạo lại đoạn) |
| ch06_4 | 31,0 s; 39,5 s; 44,5 s | Nhẹ | Có 3 nhịp hít hơi nghe khá rõ ở nửa cuối đoạn dài 47,2 s (trước các câu *Der Text kommt…* = Văn bản được đưa…, *Schätzungen zufolge…* = Theo ước tính…, *Am Ende…* = Cuối cùng…) | Giảm nhẹ tiếng thở (de-breath/fade) ở khâu trộn âm; chỉ cần tạo lại đoạn nếu thấy lộ rõ sau khi nén âm |
| ch06_5 | 12,8 s | Nhẹ | Câu hỏi *Kommen die drei wieder nach Hause?* (Ba người có trở về nhà không?) xuống giọng hơi phẳng ở cuối câu (*nach Hause* = về nhà), gần giống câu kể | Chấp nhận được do sắc thái câu hỏi tu từ; nếu muốn lên giọng hỏi sắc hơn thì tạo lại đoạn |
| ch07_2 | 5,2 s | Nhẹ | Tiếng hít hơi nghe rõ giữa câu *was es ersetzen kann* (thứ có thể thay thế nó) và *Die kleinen Steuerdüsen* (Các động cơ đẩy điều hướng nhỏ) | Giảm nhỏ tiếng hít hơi ở khoảng nghỉ khi trộn âm (không bắt buộc tạo lại đoạn) |
| ch09_3 | 0,0 s | Nhẹ | Tiếng hít hơi nhẹ ngay đầu đoạn trước *Und das Foto vom Erdaufgang* (Và bức ảnh Trái Đất mọc) | Cắt nhẹ đầu đoạn khi trộn âm (không bắt buộc tạo lại đoạn) |

### 3. Bảng điểm theo thang `docs/qc-checklist.md`
| Mục | Điểm | Ghi chú |
|---|---|---|
| Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán | 40/40 | Đọc chuẩn kiểu Đức và nhất quán 100% (*Houston*, *Borman*, *Anders*, *Lovell*, *MIT*, *LM-3*, *LTA-B*, *TLI*, *Sond 5*, *Saturn V*, *TIME*, *Genesis*, *Laitin*, *Slayton*, *McDivitt*, *Hamilton*, *Lauren*, *USS Yorktown*). |
| Không nuốt chữ, lặp chữ, sót câu | 25/25 | Đủ lời theo kịch bản, rõ chữ, không lặp/nuốt chữ, không âm rác hay vỡ tiếng. |
| Âm sắc đều, không tiếng thở gắt, không lạc giọng | 17/20 | Âm sắc đồng đều, không lạc giọng; trừ 3 điểm do vài tiếng hít hơi nghe rõ (mức nhẹ) ở 5 đoạn nêu trên. |
| Ngữ điệu: câu hỏi, câu chốt, liệt kê | 14/15 | Nhịp kể, câu chốt và hầu hết câu hỏi tự nhiên; trừ 1 điểm do câu hỏi ở `ch06_5` hơi phẳng cuối câu. |

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
