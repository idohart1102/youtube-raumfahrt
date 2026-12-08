Đã nghe toàn bộ 11 câu thử trong [thu.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-lexicon_20261208-162413/thu.mp3) (vòng 2, tập E006).

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | Gemini 6 | SAI | Tschi-mi-ni sechs (âm đầu bị đẩy sang "Tschi-" nghe như "Chimini", sai nguyên âm /ɛ/; số "sechs" đúng) | Dschämmini (hoặc Dschemmini) |
| 2 | Gemini | SAI | Tschi-mi-ni (giống câu 1, chữ `Dschemini` bị đọc méo nguyên âm đầu thành "Tschi-mi-ni") | Dschämmini (hoặc Dschemmini) |
| 3 | Gemini (chữ gốc) | SAI | Ge-mi-ni (đọc âm /g/ cứng kiểu Đức hóa, không gần tên sứ mệnh Mỹ /ˈdʒɛmini/ và ở vòng 1 còn dễ dao động) | Dschämmini (hoặc Dschemmini) |
| 4 | Guenter Wendt | ĐÚNG | Günter Wendt (tự nhiên, chuẩn tên gốc Đức; U-S-A trong câu cũng rõ) | |
| 5 | Gemini 6A | SAI | Tschi-mi-ni sechs A (phần "sechs A" tự nhiên, nhưng cả hai chỗ `Dschemini` đều đọc sai thành "Tschi-mi-ni") | Dschämmini (hoặc Dschemmini) |
| 6 | Frank Borman | SAI | Frank Bormen ("Frank" bị Đức hóa âm /a/ giống câu 7; phần họ "Bormen" ổn — lỗi do `sent_to_tts` gửi `Frank Bormen`, chưa áp được `Fränk Bormen`) | Fränk Bormen (đặt ưu tiên trước mục `Borman: Bormen` để không bị thay thế trước) |
| 7 | Frank Borman (chữ gốc) | SAI | Frank Bormen ("Frank" bị Đức hóa âm /a/ thay vì /æ/ gần tiếng Anh Mỹ; "Bormen" ổn) | Fränk Bormen |
| 8 | Al Bean | ĐÚNG | Äl Bien (/ɛl biːn/, tách rõ, nguyên âm dài ở "Bien" chuẩn, không còn dính thành "Albin") | |
| 9 | Al Bean (chữ gốc) | SAI | Al-Biin / Albin ("Al" bị Đức hóa âm /a/, nghe dính như tên Đức "Albin") | Äl Bien (giữ mục đã đạt ở câu 8) |
| 10 | China Lake | ĐÚNG | Tschaina Lake (/ˈtʃaɪna leɪk/, có âm /t/ rõ ở đầu, "Lake" tự nhiên) | |
| 11 | China Lake (chữ gốc) | SAI | Schaina Lake (mất âm /t/ đầu, trượt sang âm /ʃ/) | Tschaina Lake (giữ mục đã đạt ở câu 10) |

### Ghi chú kỹ thuật cần sửa trước vòng thử kế tiếp
- **3/5 nhóm tên đã đạt**: `Guenter Wendt` (`Günter`), `Al Bean` (`Äl Bien`), `China Lake` (`Tschaina Lake`) đọc rõ, tự nhiên cho tai khán giả phim tài liệu Đức; các câu đối chứng chữ gốc (#9, #11) đều sai nên giữ 3 mục này.
- **Lỗi `Gemini: Dschemini` (#1, #2, #5)**: Konrad đọc `Dschemini` thành "Tschi-mi-ni" (nâng nguyên âm `e` thành `i` và vô thanh hóa thành `Tschi-`). Đề xuất đổi sang `Dschämmini` (hoặc thử thêm `Dschemmini`) để ép nguyên âm ngắn mở `/ɛ/`. Đây là tên sứ mệnh chính của tập E006 nên bắt buộc sửa đạt.
- **Lỗi áp từ điển ở `Frank Borman` (#6)**: Trong `mau.json`, câu #6 ghi `"lexicon": "Fränk Bormen"` nhưng `sent_to_tts` thực tế chỉ gửi `"Frank Bormen, 37, Kommandant."` (giống hệt câu #7). Nguyên nhân nhiều khả năng do mục `Borman: Bormen` đứng phía trên trong `core/lexicon.yaml` đã đổi `Borman` → `Bormen` trước, khiến cụm `Frank Borman` không còn khớp. Cần đảm bảo cụm dài được thay trước rồi nghe thử lại `Fränk Bormen`.
- Tính 4 lỗi nặng là 4 câu áp từ điển còn đọc sai (#1, #2, #5, #6); 4 câu đối chứng `(chữ gốc)` (#3, #7, #9, #11) không tính trùng vào số lỗi nặng.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 55; LỖI NẶNG: 4
