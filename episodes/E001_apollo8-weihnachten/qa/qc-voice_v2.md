Đã nghe trực tiếp trọn bộ 10 file âm thanh (`ch00.mp3` đến `ch09.mp3`, tổng cộng 47 đoạn) và đối chiếu từng mốc trong danh sách nghi của `qa/voice_check.md` cùng `script.de.md` và `core/lexicon.yaml`.

### 1. Bảng lỗi theo đoạn

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---|---|---|---|
| ch04_3 | 7,8 s | Nặng | Từ "Houstoner" (thuộc Houston) bị đọc thành "Justoner" (mất hẳn âm H, nghe thành "Justona"), sai tên riêng và lệch với cách đọc "Houston" có âm H trong cả tập (do `lexicon.yaml` đang để `Houstoner: Justoner`). | Sửa trong lexicon: `"Houstoner" → "Hjustoner"` (hoặc `"Hjustener"`), sau đó tạo lại đoạn `ch04_3`. |
| ch06_4 | 0,7 s | Nặng | Từ "Houstoner" bị đọc thành "Justoner" (mất âm H, không nhất quán với "Houston"). | Sửa trong lexicon: `"Houstoner" → "Hjustoner"`, sau đó tạo lại đoạn `ch06_4`. |
| ch06_4 | ~17,0 s | Nhẹ | Tên sách Kinh Thánh "Genesis" (Sáng Thế Ký) trong câu "aus dem Buch Genesis" bị đọc kiểu tiếng Anh ("Dschenesis") thay vì phát âm chuẩn tiếng Đức có âm G cứng ("Ge-ne-sis"). | Thêm vào lexicon: `"Genesis" → "Gehnesis"`, tạo lại cùng đợt với `ch06_4`. |
| ch06_4 | ~24,5 s & ~25,5 s | Nặng | Họ "Laitin" (Joe Laitin) bị đọc cứng thành âm e dài kiểu Đức ("Joe Lehtin. Lehtin…") thay vì nguyên âm đôi tiếng Anh `/ˈleɪtɪn/` (do `lexicon.yaml` đang để `Laitin: Lehtin`). | Sửa trong lexicon: `"Laitin" → "Leytin"` (hoặc `"Laytin"`), tạo lại cùng đợt với `ch06_4`. |
| ch07_1 | 15,1 s | Nặng | Thuật ngữ "Transearth" (trong "Transearth Injection" – cú đốt quay về Trái Đất) bị đọc thừa âm H rõ rệt thành "Trans-Hörth / Trans-Hearth Injection". | Thêm vào lexicon: `"Transearth" → "Trans-Earth"`, sau đó tạo lại đoạn `ch07_1`. |
| ch08_1 | 10,7 s | Nặng | Tên riêng "Deke Slayton" bị đọc dính chữ và cứng âm e dài kiểu Đức thành "Dieksleten" thay vì `/diːk ˈsleɪtən/` (do `lexicon.yaml` đang để `Slayton: Slehten`). | Sửa trong lexicon: `"Slayton" → "Sleyton"` (hoặc `"Slayten"`), sau đó tạo lại đoạn `ch08_1`. |
| ch08_5 | 10,7 s | Nặng | Từ "Houstoner" bị đọc thành "Justoner" (mất âm H, nghe thành "Justona", không nhất quán với "Houston"). | Sửa trong lexicon: `"Houstoner" → "Hjustoner"`, sau đó tạo lại đoạn `ch08_5`. |
| ch06_5 | ~13,5 s | Nhẹ | Câu hỏi "Kommen die drei wieder nach Hause?" (Ba người họ có trở về nhà được không?) có ngữ điệu hơi phẳng và hạ nhẹ ở cuối, chưa rõ sắc thái câu hỏi có/không. | Tùy chọn: tạo lại đoạn `ch06_5` nếu muốn câu hỏi nhấn rõ hơn (không bắt buộc). |
| ch07_2 | ~5,0 s | Nhẹ | Có một tiếng lấy hơi nghe khá rõ giữa câu "…ersetzen kann." và "Die kleinen Steuerdüsen…", mức nhẹ, không quá gắt. | Không cần tạo lại nếu cắt/giảm nhẹ tiếng thở khi trộn âm; hoặc tạo lại `ch07_2` nếu muốn sạch tuyệt đối. |

### 2. Xác minh các mục nghi khác trong `qa/voice_check.md` (đều ĐẠT)
- **Số và giờ (`ch03_3` 0,34 s & 1,7 s; `ch08_5` 9,28 s & 10,68 s)**: Giọng đọc rõ ràng kiểu Đức ("sieben Uhr einundfünfzig", "neun Uhr einundfünfzig"), không mất số; Whisper chỉ gộp thành "7.51" / "9.51".
- **Tên riêng nhất quán**: `Borman` (đọc "Bormen", kể cả "Bormans" ở `ch02_2`), `Anders` (đọc "Änders"), `Lovell`, `George Low`, `McDivitt`, `Michael Collins`, `Margaret Hamilton`, `Lauren`, `Mount Marilyn`, `Earthrise`, `TIME`, `USS Yorktown`, `Saturn V`, `LM-3`, `LTA-B`, `TLI`, `MIT`, `Sond 5`, `Programm 01` đều đọc đúng và nhất quán toàn tập.
- **Từ ghép & đồng âm**: `KI-Illustrationen`, `US-Nationalarchiv`, `US-Luftwaffe`, `US-Marine`, `Apollo-Raumschiffe`, `Gemini-Kapsel`, `Magen-Darm-Virus?`, `herumlenkt`, `so weit`, `schiefgeht`, `Rat` (đồng âm `Rad`), `Bordtonband`, `hundert` đều phát âm rõ, tự nhiên.
- **Độ đủ câu & âm sắc**: Không nuốt chữ, không lặp chữ, không sót câu; âm sắc Konrad đều và mượt xuyên suốt 10 chương.

### 3. Chấm điểm theo `docs/qc-checklist.md`
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **26/40** (số, năm, ngày, giờ rất tốt; trừ điểm 6 lỗi nặng ở 4 từ `Houstoner`, `Transearth`, `Slayton`, `Laitin` và 1 lỗi nhẹ `Genesis`).
- Không nuốt chữ, lặp chữ, sót câu: **25/25**.
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **19/20**.
- Ngữ điệu câu hỏi, câu chốt, liệt kê: **14/15**.

**Gợi ý thực hiện nhanh**: Chỉ cần cập nhật 5 mục trong `core/lexicon.yaml` (`Houstoner`, `Transearth`, `Slayton`, `Laitin`, `Genesis`) rồi tạo lại đúng **5 đoạn** (`ch04_3`, `ch06_4`, `ch07_1`, `ch08_1`, `ch08_5`) là xử lý dứt điểm toàn bộ lỗi nặng.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 84; LỖI NẶNG: 6
