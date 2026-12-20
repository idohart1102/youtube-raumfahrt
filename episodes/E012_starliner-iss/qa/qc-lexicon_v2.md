Đã nghe toàn bộ file [thu.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-lexicon_20261217-185746/thu.mp3) (đủ 8 câu thử theo mốc thời gian trong `mau.json`, âm thanh rõ, không bị cắt).

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | Crew-8 | ĐÚNG | Kru acht (`/kruː axt/`), tự nhiên, rõ ràng | |
| 2 | Crew-9 | ĐÚNG | Kru neun (`/kruː nɔʏn/`), tự nhiên, rõ ràng | |
| 3 | Steve Stich | SAI | Schtihf Schtitsch (`/ʃtiːf ʃtɪtʃ/`) — cả hai từ đều bị Đức hóa âm đầu `St-` thành `Scht-` (nghe giống tiền tố Đức *Stief-*) | `Steve Stitch` (giữ `Steve` vì Konrad đã đọc chuẩn `/stiːv/` ở câu 4; thêm `t` thành `Stitch` để model nhận diện từ tiếng Anh `/stɪtʃ/`, tránh bị đọc thành `Scht-` như `Stitsch`) |
| 4 | Steve Stich (chữ gốc) | SAI | Stiif Schtich (`/stiːv ʃtɪç/`) — tên `Steve` đọc đúng kiểu Anh, nhưng họ `Stich` bị Đức hóa thành *Schtich* (giống danh từ tiếng Đức *der Stich*, thiếu âm cuối `-tsch` và bị `Scht-`) | `Steve Stitch` |
| 5 | GPS-Signal | ĐÚNG | Ge-Pe-Es-Signal (`/geː peː ɛs zɪɡˈnaːl/`), chuẩn phim tài liệu Đức, đồng bộ với `I-S-S`, `E-S-A`, `U-S-A` | |
| 6 | GPS-Signal (chữ gốc) | ĐÚNG | Dschi-Pi-Es-Signal (`/dʒiː piː ɛs zɪɡˈnaːl/`), cách đọc kiểu Anh vẫn được Duden và người Đức chấp nhận, tuy nhiên kém đồng bộ hơn bản #5 | |
| 7 | Zena Cardman | ĐÚNG | Sina Kartmän (`/ˈziːna ˈkaʁtmɛn/`), âm đầu `/z/` và nguyên âm dài `/iː/` mượt, đúng tai người Đức cho tên Mỹ `Zena Cardman` | |
| 8 | Zena Cardman (chữ gốc) | SAI | Tseh-na Kartmän (`/ˈtseːna ˈkaʁtmɛn/`) — `Zena` bị Đức hóa hoàn toàn, nghe giống từ *Zehner* (tờ 10 euro) | `Sina Kardmän` (giữ đúng mục lexicon đã đạt ở câu 7) |

### Tóm tắt so sánh A/B cho vòng tiếp theo
- **Đã đạt, giữ nguyên trong `core/lexicon.yaml`:** `Crew-8` (`Crew acht`), `Crew-9` (`Crew neun`), `GPS-Signal` (`Ge-Pe-Es-Signal` — khuyên dùng bản này thay cho chữ gốc ở #6 để đồng nhất phong cách phim tài liệu Đức), `Zena Cardman` (`Sina Kardmän` — bắt buộc dùng vì chữ gốc ở #8 đọc sai thành *Tseh-na*).
- **Duy nhất 1 mục cần sửa và thử lại ở vòng 3:** `Steve Stich` (đổi `Stihf Stitsch` thành `Steve Stitch`; dự phòng `Steve Sstitsch` nếu vẫn bị Đức hóa âm `St-`).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 63; LỖI NẶNG: 3
