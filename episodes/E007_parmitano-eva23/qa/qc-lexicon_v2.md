Đã nghe trực tiếp toàn bộ file [thu.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-lexicon_20261208-141457/thu.mp3) (vòng 2, 12 câu thử đối chiếu giữa bản dùng từ điển `lexicon.yaml` và bản chữ gốc).

### Bảng chấm từng câu

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | ISS | SAI | "I-E-S-S" (tách thành 4 âm chữ cái, nghe rời rạc và thừa âm `E`) | Bỏ mục từ điển, dùng chữ gốc `ISS` (như câu #2 đã ĐÚNG); nếu cần khóa chống đọc thành "eins" ở câu khác thì thử `Ih-Äss-Äss` |
| 2 | ISS (chữ gốc) | ĐÚNG | "I-Es-Es" (`/iː ɛs ɛs/` liền mạch, chuẩn cách đọc phim tài liệu Đức) | — |
| 3 | David Korth | SAI | "Deschwid Kort" (âm `j` bị đọc thành âm xát `sch`/`ʒ` kiểu Slav, nghe rất lạ) | `Däiwid Kort` (hoặc `Dehwid Kort`) |
| 4 | David Korth (chữ gốc) | SAI | "Dahwid Kort" (Đức hóa tên giám đốc bay người Mỹ thành `/ˈdaːvɪt/` thay vì kiểu Anh `/ˈdeɪvɪd/`) | `Däiwid Kort` (hoặc `Dehwid Kort`) |
| 5 | Pawel Winogradow | ĐÚNG | "Pawel Winogradoff" (âm cuối `-f` rõ, trọng âm `Wi-no-GRA-doff` chuẩn cách đọc tên Nga trong tiếng Đức) | — |
| 6 | Pawel Winogradow (chữ gốc) | SAI | "Pawel Winogrado" (mất âm cuối `-w/-f`, bị đọc thành `-o` theo kiểu địa danh Đức) | `Pawel Winogradoff` (giữ bản câu #5 đã ĐÚNG) |
| 7 | Fan-Pump-Separator | ĐÚNG | "Fän Pamp Separahtor" (`Fan Pump` kiểu Anh tự nhiên, `Separator` tròn chữ theo từ mượn kỹ thuật tiếng Đức) | — |
| 8 | Fan-Pump-Separator (chữ gốc) | SAI | "Fän-Pamp-Sekerator" (vấp chữ `Separator`, biến âm `/p/` thành `/k/`) | `Fan Pump Separator` (bỏ gạch nối như câu #7 đã ĐÚNG) |
| 9 | ISS-Programms | SAI | "I-Ace-Ace-Programms" (giữ được âm `I` `/iː/` nhưng `Es-Es` bị Anh hóa thành `/eɪs eɪs/`) | `Ih-Äss-Äss-Programms` (hoặc `Ih-Ess-Ess-Programms`) |
| 10 | ISS-Programms (chữ gốc) | SAI | "Ai-Es-Es-Programms" (đọc `ISS` theo kiểu Anh `/aɪ ɛs ɛs/` thay vì kiểu Đức `/iː ɛs ɛs/`) | `Ih-Äss-Äss-Programms` (hoặc `Ih-Ess-Ess-Programms`) |
| 11 | Mission Beyond | ĐÚNG | "Missiohn, Bijond" (`Mission` đọc đúng tiếng Đức `/mɪˈsi̯oːn/`, nghỉ nhẹ như dấu hai chấm, `Beyond` đọc đúng tiếng Anh `/biˈjɔnt/`) | — |
| 12 | Mission Beyond (chữ gốc) | SAI | "Mischen Beyond" (danh từ tiếng Đức `Mission` bị kéo sang cách đọc tiếng Anh `/ˈmɪʃən/`) | `Mission, Beyond` (giữ bản câu #11 đã ĐÚNG) |

### Tổng hợp nhanh cho vòng sửa tiếp theo
- **Đã có phương án ĐÚNG (4/6 tên):**
  - `ISS`: dùng **chữ gốc** (câu #2 ĐÚNG; cần gỡ `Ih-Es-Es` vì câu #1 SAI).
  - `Pawel Winogradow`: giữ `Pawel Winogradoff` (câu #5 ĐÚNG).
  - `Fan-Pump-Separator`: giữ `Fan Pump Separator` (câu #7 ĐÚNG).
  - `Mission Beyond`: giữ `Mission, Beyond` (câu #11 ĐÚNG).
- **Chưa có phương án ĐÚNG, cần thử vòng 3 (2/6 tên):**
  - `David Korth`: thử `Däiwid Kort` hoặc `Dehwid Kort`.
  - `ISS-Programms`: thử `Ih-Äss-Äss-Programms` hoặc `Ih-Ess-Ess-Programms` (nhân đôi `ss` và ưu tiên `Ä` để giữ âm `/ɛs/` tiếng Đức sau tên tiếng Anh "Chris Hansen").
- **Ghi chú thêm bên lề (ngoài cột `term`):** Trong câu #7 và #8, cụm `Ef-Pe-Es` (cho `FPS` — hệ thống quạt-bơm-tách nước) hơi bị kéo đầu âm thành "E-Ef-Pe-Es" / "Äi-Ef-Pe-Es"; nên để ý khi chạy TTS thật hoặc kiểm tra lại `Äff-Pe-Äss` nếu cần.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 55; LỖI NẶNG: 3
