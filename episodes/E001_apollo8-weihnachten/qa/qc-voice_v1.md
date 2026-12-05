Đã nghe trực tiếp toàn bộ 10 file âm thanh từ `ch00.mp3` đến `ch09.mp3` (đủ 47 đoạn từ `ch00_1` đến `ch09_5`) và kiểm tra kỹ toàn bộ 48 mốc trong danh sách nghi của `qa/voice_check.md`.

### 1. Bảng lỗi theo đoạn

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| `ch01_1` | 4,1 s | **Nặng** | `Kennedy Space Center` đọc thành "Kennedy **Schpais** Center" (chữ `Sp-` trong lexicon `Speis` bị máy tiếng Đức đọc thành `/ʃp/` như từ *Speise* – món ăn). | Xóa mục `Kennedy Space Center: Kennedi Speis Senter` khỏi `core/lexicon.yaml` (để `eleven_multilingual_v2` đọc nguyên bản `"Kennedy Space Center"`) → tạo lại đoạn `ch01_1`. |
| `ch01_1` | 9,5 s | **Nặng** | `LM-3` bị nuốt mất chữ `M`, máy chỉ đọc **"L-Drei"** (`L3`). | Sửa lexicon: `"LM-3" → "El-Em-Drei"` (hoặc `"El Em Drei"`) → tạo lại đoạn `ch01_1`. |
| `ch02_1` | 10,6 s & 28,7 s | **Nặng** | `Lovell` (2 lần) đọc sai nguyên âm thành **"Law-well / Lorwell"** (`/lɔːwɛl/`) thay vì `/ˈlʌvəl/`, do `lexicon.yaml` đang ghi `Lovell: Lawwell` (dù chính ghi chú đầu file ghi Konrad vốn đọc đúng `Jim Lovell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` (để nguyên `"Lovell"`) → tạo lại đoạn `ch02_1`. |
| `ch02_3` | 8,7 s | **Nặng** | `Lovell` đọc thành **"Lorwell / Law-well"** (cùng lỗi `Lovell: Lawwell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` → tạo lại đoạn `ch02_3`. |
| `ch03_2` | 4,0 s | **Nặng** | `Cape Kennedy` đọc thành **"Kaip Kennedy"** (`/kaɪp/`) do lexicon ghi `Keip` bị máy tiếng Đức đọc `ei` thành `/aɪ/`. | Xóa mục `Cape Kennedy: Keip Kennedi` khỏi `core/lexicon.yaml` (để nguyên `"Cape Kennedy"`, hoặc `"Kehp Kennedy"`) → tạo lại đoạn `ch03_2`. |
| `ch03_3` | ~10,5 s | **Nặng** | `Michael Collins` bị Đức hóa tên `Michael` thành **"Mi-cha-el Collins"** (`/ˈmɪçaʔeːl/`, âm `ch` Đức) thay vì tên tiếng Anh `/ˈmaɪkəl/` (Whisper không gắn cờ mục này). | Thêm vào lexicon: `"Michael Collins" → "Maikel Kollins"` → tạo lại đoạn `ch03_3`. |
| `ch04_2` | ~9,5 s & ~13,5 s | Nhẹ | Ngữ điệu hai câu hỏi *"um umzukehren?"* (để quay về?) và *"an die Schwerelosigkeit?"* (thích nghi với tình trạng không trọng lực?) hơi phẳng, hạ nhẹ cuối câu. | Không bắt buộc; có thể tạo lại đoạn `ch04_2` nếu muốn sắc thái hỏi rõ hơn. |
| `ch05_4` | 5,1 s | **Nặng** | `Lovell` đọc thành **"Lorwell / Law-well"** (cùng lỗi `Lovell: Lawwell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` → tạo lại đoạn `ch05_4`. |
| `ch06_1` | 13,8 s | **Nặng** | `Lovell` đọc thành **"Law-well"** (cùng lỗi `Lovell: Lawwell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` → tạo lại đoạn `ch06_1`. |
| `ch06_1` | 19,6 s | Nhẹ | `Mount Marilyn` bị nhấn và kéo dài âm tiết cuối thành **"Maunt Märi-liin"** (như "Marylene") do lexicon ghi `Märilin`. | Xóa mục `Mount Marilyn: Maunt Märilin` (hoặc đổi `"Mount Marilyn" → "Maunt Märilyn"`) → xử lý cùng lượt tạo lại `ch06_1`. |
| `ch06_3` | ~7,0 s | **Nặng** | `Earthrise` đọc cứng kiểu Đức thành **"Ört-rais"** (âm `th` trong `Örthrais` bị đọc thành `/t/`, Whisper không gắn cờ). | Xóa mục `Earthrise: Örthrais` khỏi `core/lexicon.yaml` (để `eleven_multilingual_v2` đọc nguyên bản `"Earthrise"`) → tạo lại đoạn `ch06_3`. |
| `ch06_4` | 21,5 s | **Nặng** | `Joe Laitin. Laitin` đọc thành **"Lai-tin"** (`/ˈlaɪtɪn/`) thay vì `/ˈleɪtən/`, do lexicon ghi `Laitin: Leitin` (`ei` tiếng Đức đọc thành `/aɪ/`). | Sửa lexicon: `"Laitin" → "Layton"` (hoặc `"Lehten"`, nghe thử) → tạo lại đoạn `ch06_4`. |
| `ch06_5` | ~14,0 s | Nhẹ | Câu hỏi Có/Không *"Kommen die drei wieder nach Hause?"* (Ba người họ có về được nhà không?) ngữ điệu cuối câu hơi phẳng/hạ nhẹ. | Không bắt buộc; tạo lại đoạn `ch06_5` nếu muốn tăng độ căng câu hỏi cuối chương. |
| `ch07_1` | 13,7 s | **Nặng** | `Transearth Injection` đọc gãy và sai âm thành **"Trans-ört In-tschek-schen"** (`th` bị đọc thành `/t/`, `Indschekschen` cứng) do lexicon ghi `Transörth Indschekschen`. | Xóa mục `Transearth Injection: Transörth Indschekschen` khỏi `core/lexicon.yaml` (để máy đọc nguyên bản `"Transearth Injection"`) → tạo lại đoạn `ch07_1`. |
| `ch07_2` | ~4,5 s | Nhẹ | Có tiếng hít thở gắt nghe khá rõ sau câu *"...was es ersetzen kann."* (không có gì thay thế được) trước *"Die kleinen Steuerdüsen..."* (các động cơ đẩy nhỏ). | Tạo lại đoạn `ch07_2` hoặc cắt bớt tiếng thở ở khâu trộn âm. |
| `ch07_3` | 18,6 s | **Nặng** | `Lovell` đọc thành **"Law-well / Lorwell"** (cùng lỗi `Lovell: Lawwell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` → tạo lại đoạn `ch07_3`. |
| `ch07_4` | 1,5 s | **Nặng** | `Lovell` đọc thành **"Law-well"** (cùng lỗi `Lovell: Lawwell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` → tạo lại đoạn `ch07_4`. |
| `ch07_4` | ~4,3 s | Nhẹ | Có tiếng hít thở gắt rất rõ sau *"...gezündet hat."* (đã đánh lửa) trước *"Seit Stunden..."* (Nhiều giờ liền...). | Sẽ tự xử lý khi tạo lại đoạn `ch07_4` để sửa `Lovell`. |
| `ch08_1` | 10,6 s | **Nặng** | `Deke Slayton` đọc thành **"Diek Slaiten"** (`/ˈslaɪtən/`, nghe dính như "Deeks Laiten") do lexicon ghi `Slayton: Sleiten` (`ei` tiếng Đức đọc thành `/aɪ/`). | Xóa mục `Slayton: Sleiten` khỏi `core/lexicon.yaml` (để nguyên `"Slayton"`, hoặc `"Slehten"`) → tạo lại đoạn `ch08_1`. |
| `ch08_2` | 3,0 s | **Nặng** | `Lovell` đọc thành **"Law-well"** (cùng lỗi `Lovell: Lawwell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` → tạo lại đoạn `ch08_2`. |
| `ch08_4` | 2,1 s | **Nặng** | `Lovell` đọc thành **"Law-well"** (cùng lỗi `Lovell: Lawwell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` → tạo lại đoạn `ch08_4`. |
| `ch08_5` | 11,2 s | **Nặng** | `Houstoner` bị tách chữ `H` đầu thành **"Ha-Justoner Zeit"** (`/haːˈjuːstonɐ/`, Whisper nghe thành `H.J. Stoner`), vừa sai nặng vừa không nhất quán với `ch04_3` và `ch06_4` (do lexicon ghi `Hjustoner`). | Sửa lexicon: `"Houstoner" → "Justoner"` (hoặc xóa khỏi lexicon) → tạo lại đoạn `ch08_5`. |
| `ch09_3` | ~0,0 s & ~8,5 s | Nhẹ | Có tiếng hít thở nhẹ ở đầu đoạn và trước *"Und das Wichtigste..."* (Và điều quan trọng nhất...). | Không bắt buộc; có thể giảm nhẹ khi trộn âm. |
| `ch09_4` | 6,6 s | **Nặng** | `Lovell` đọc thành **"Law-well / Lorwell"** (cùng lỗi `Lovell: Lawwell`). | Xóa mục `Lovell: Lawwell` khỏi `core/lexicon.yaml` → tạo lại đoạn `ch09_4`. |

---

### 2. Xác minh các mục khác & nguyên nhân gốc

- **Các mục `‼` báo giả của Whisper (đọc ĐÚNG trong audio):**
  - `ch03_3` (0,34 s & 1,78 s): *"Um sieben Uhr einundfünfzig Ortszeit"* (7 giờ 51 phút giờ địa phương) đọc chuẩn, rõ từng chữ; Whisper chỉ viết gộp thành `7.51`.
  - `ch08_5` (9,8 s): *"Um neun Uhr einundfünfzig"* (9 giờ 51 phút) đọc chuẩn; chỉ từ `Houstoner` ngay sau đó (11,2 s) bị lỗi thật.
- **Các tên riêng, viết tắt và số liệu đọc TỐT và nhất quán:** `Borman` (*Bormen*), `Anders` (*Änders*), `George Low` (*Dschordsch Loh*), `McDivitt` (*Mäk-Diwitt*), `Margaret Hamilton`, `Lauren`, `USS Yorktown`, `TIME`, `TLI`, `LTA-B`, `MIT`, `Saturn V`, `Programm 01` (*Programm Null Eins*), `KI-Illustrationen`, `US-Nationalarchiv`, `Bordtonband`, cùng toàn bộ mốc ngày, năm, giờ và số lớn (`1.400`, `384.000`, `39.000`, `1968`, `1970`, `2023`–`2026`).
- **Nguyên nhân gốc tập trung ở nhóm mục `# E001 Apollo 8 (chưa thử)` trong `core/lexicon.yaml`:** phiên âm kiểu tiếng Anh đặt vào giọng tiếng Đức gây 5 nhóm lỗi hệ thống: (1) viết `ei` cho `/eɪ/` → đọc thành `/aɪ/` (`Keip`, `Sleiten`, `Leitin`); (2) viết `Sp-` đầu từ → đọc thành `/ʃp/` (`Speis`); (3) viết `th` → đọc thành `/t/` (`Örthrais`, `Transörth`); (4) viết `aw` → đọc thành `/ɔː/` (`Lawwell`); (5) viết cụm không có trong tiếng Đức `Hj-` → tách thành chữ cái `Ha` (`Hjustoner`).
- **Tổng số đoạn bắt buộc tạo lại sau khi sửa `core/lexicon.yaml`: 17 đoạn** (`ch01_1`, `ch02_1`, `ch02_3`, `ch03_2`, `ch03_3`, `ch05_4`, `ch06_1`, `ch06_3`, `ch06_4`, `ch07_1`, `ch07_3`, `ch07_4`, `ch08_1`, `ch08_2`, `ch08_4`, `ch08_5`, `ch09_4`).

### 3. Chấm điểm theo `docs/qc-checklist.md`

- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **12/40** (số/ngày/giờ/năm chuẩn, nhưng 10 từ/tên riêng đọc sai nặng trên 17 đoạn)
- Không nuốt chữ, lặp chữ, sót câu: **20/25** (1 lỗi nuốt chữ `M` ở `LM-3`)
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **16/20** (âm sắc Konrad rất đều, chỉ có 2 tiếng hít thở gắt rõ ở `ch07_2`, `ch07_4`)
- Ngữ điệu (câu hỏi, câu chốt, liệt kê): **13/15** (tốt nhìn chung, vài câu hỏi hơi phẳng ở `ch04_2`, `ch06_5`)

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 61; LỖI NẶNG: 18
