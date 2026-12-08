Đã nghe toàn bộ 6 câu thử trong [thu.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-lexicon_20261208-162624/thu.mp3) và đối chiếu từng mục theo `mau.json` (vòng 3, tập E006).

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | Gemini 6 | SAI | `Tschemini sechs` (`/ˈtʃɛmɪni zɛks/` — âm đầu bị vô thanh hóa thành `Tsch-` sắc như "Chemini", nghe gượng; phần số `sechs` đúng) | Bỏ mục `Gemini` khỏi lexicon, dùng chữ gốc `Gemini` (đã nghe ĐÚNG ở câu 3); nếu bắt buộc ép âm Anh `/dʒ/` thì thử `Djämmini` |
| 2 | Gemini | SAI | `Tschemini` (`/ˈtʃɛmɪni/` — phụ âm đầu vô thanh `Tsch-` rõ rệt, không tự nhiên khi lặp nhiều trong phim tài liệu Đức) | Bỏ mục `Gemini` khỏi lexicon, dùng chữ gốc `Gemini` (đã nghe ĐÚNG ở câu 3); nếu bắt buộc ép âm Anh `/dʒ/` thì thử `Djämmini` |
| 3 | Gemini (chữ gốc) | ĐÚNG | `Gemini sechs` (`/ˈɡɛmɪni zɛks/` — âm `G` cứng chuẩn Đức-Latinh như các phim tài liệu ARD/ZDF/Terra X đọc *Gemini-Programm*, tròn vành, rất tự nhiên) | — |
| 4 | Gemini 6A | SAI | `Tschemini sechs` / `Tschemini sechs A` (cả hai lần đều vô thanh `Tsch-` rất lộ khi đứng gần nhau; phần mã `sechs A` đọc chuẩn, tự nhiên) | Bỏ mục `Gemini` khỏi lexicon, dùng chữ gốc `Gemini` (để nguyên `Gemini 6A`, phần `6A` đã đúng) |
| 5 | Frank Borman | ĐÚNG | `Fränk Bormen` (`/fʁɛŋk ˈbɔːrmən/` — tên và họ kiểu Mỹ đồng nhất, tự nhiên theo tai khán giả Đức) | — |
| 6 | Frank Borman (chữ gốc) | SAI | `Frank Bormen` (`/fʁaŋk ˈbɔːrmən/` — `Frank` bị Đức hóa thành `/fʁaŋk/` ghép với họ kiểu Anh `Bormen`, nghe lệch) | Giữ mục `Frank Borman: Fränk Bormen` như câu 5 |

### Nhận xét ngắn
- **Chốt được phương án cho cả hai tên ngay từ bản nghe này:**
  1. **`Gemini`**: `Dschämmini` bị giọng Konrad vô thanh hóa thành `Tschemini` (`/tʃɛmɪni/`) ở cả 3 câu 1, 2, 4 — không đạt. Ngược lại, **chữ gốc `Gemini`** ở câu 3 đọc `/ˈɡɛmɪni/` hoàn toàn tự nhiên, đúng chuẩn phim tài liệu Đức cho chương trình *Gemini* (tương tự *Apollo*, *Saturn*). Khuyến nghị **xóa mục `Gemini: Dschämmini`** trong `core/lexicon.yaml` để dùng chữ gốc `Gemini` (và thử lại `Gemini 6A` với chữ gốc để chốt cổng).
  2. **`Frank Borman`**: mục `Frank Borman: Fränk Bormen` (câu 5) **ĐẠT**, vượt trội bản chữ gốc (câu 6).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 55; LỖI NẶNG: 4
