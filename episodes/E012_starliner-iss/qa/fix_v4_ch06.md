# E012 · ch06 „Einstimmig" — sửa nội dung vòng v4 (theo qc-chapter_ch06_v3, 52/100, 11 lỗi nặng)

Người sửa: Opus 5.5 Medium (sua-noi-dung). Bản lưu trước khi sửa: `edl.json.bak_v4_ch06`.
Không có gói `qa/packs/sua-noi-dung_ch06*.md`, nên em sửa thẳng theo phiếu v3. Lời, giọng, audio_plan, tiếng gốc và mốc lời giữ nguyên; neo `at` của các cảnh còn lại không đổi.
Em xác minh người và vật trên tờ khung hình F14/F14b/F17/F01 và ảnh I75/I77/I143/I146, lưu ở `qa/fix_v4_ch06_frames/`.

## Cảnh đã đổi (mốc theo chương, ước lượng từ chapter_scenes v3)

| Mốc | Cảnh cũ → mới | Nguồn mới | Lý do (dòng phiếu) |
|---|---|---|---|
| 0:12–0:17 | s169: I43 (Williams + Barratt) → clip | F17 @140,0–144,1: Wilmore và Williams cùng làm việc trong lab ISS 2024 | nặng 0:12: người bên cạnh không phải Wilmore |
| 0:17–0:24 | s110: P03 (chân dung 2021) → clip | F14b @175,0: Nelson phát biểu tại họp báo 24/8/2024, cận cảnh, đáy là bàn | nặng 0:16: thanh chương đè vai áo vest, sai thời điểm, sai sắc thái |
| 0:24–0:40 | s225 (I63 walkout Crew-9) + s245_b (I64) + s112 (F02 phòng mặc đồ) → **một** clip s225 | F14b @214,9–230,7: đúng đoạn băng của o03 (Nelson đang nói câu được trích) | nặng 0:24: sai người, sai sự kiện dưới câu trích. Cũng hết lỗi nặng 0:38 (thanh chương đè người mặc đồ bay) |
| 0:40–0:45 | s006_ch06: F28 @89,6 (vòng ghép nối, có bug NASA LIVE) → clip | F01 @205,5–210,5: Starliner bay tự do trên nền đen, đáy là viền Trái Đất, không có logo. `stand_in` (tiếp cận 6/6/2024) | nặng 0:40: chữ đè vòng ghép nối, logo NASA LIVE |
| 0:45–0:51 | s190: I173 (khán giả xem phóng Crew-8) → clip | F14b @400,5–405,9: góc rộng bục họp báo 24/8 (Nelson, Free, Bowersox, Stich… không ai của Boeing) | nặng 0:44: không có bục họp báo |
| 0:51–0:58 | s191: I77 (Dragon nhỏ trên nền đen) → clip | F01 @197,6–205,3: Starliner lớn ở nửa trên, đáy là Trái Đất. `stand_in`: lúc tiếp cận, khai hỏa RCS, thay cho chuyến về; lời dùng thể giả định „müssten" | nặng 0:50: sai tàu, chủ thể quá nhỏ |
| 1:05–1:15 | s019: F01 @320 (ghép nối Starliner, lặp cảnh) → still | I75 (Crew Dragon chụp từ ISS, chuỗi iss071e0479xx thời Expedition 71), `focus` scale 2,4 vào tàu. `stand_in`, lời không khẳng định là lúc ghép nối | nặng 1:04: sai tàu (Starliner thay Endeavour), chữ đè vòng ghép nối, lặp tư liệu |
| 1:15–1:21 | s192: I165 (Freedom/Crew-9 tiếp cận) → still | I77 (cùng chuỗi Dragon iss071e0479xx), `focus` scale 2,4. `stand_in` | nặng 1:14: sai tàu Crew-9. Hết luôn lỗi nhẹ trùng I165/I166 |
| 1:51–2:05 | s138 (F14 @181,5, **người khác Stich**) + s138_x1 + s227 (I109) + s228 (I101) + s194 (I76) → **một** clip s138 | F14 @540,0–554,4: Steve Stich (tóc xám dày, kính, áo xanh) nói tại họp báo 24/8, kéo hết khối o04 | nặng 1:42: hai mặt khác nhau cùng mang tên Stich; nặng 1:54: chân dung Nelson dưới câu của Stich; nhẹ 1:58: hình không liên quan, Dragon trên nền đen lặp |

Người trong P04 (s113, chân dung „Steve Stich") giống người trong F14 @382–430 / 534–622, nên chân dung và người nói giờ là cùng một người. Dòng tên „Steve Stich · 2024" của o04 nay khớp hình.

Kiểm tay (vì plan_lint bị chặn, xem dưới):
- Không cảnh nào dưới 2 s. Cảnh ngắn nhất là s169, 4,1 s.
- Đoạn nguồn không chồng lên chỗ khác trong tập:
  - F01 197,6–210,5 nằm giữa s104 (194–197,5) và s251 (@212).
  - F14 540–554 không đụng 360–393 / 5–12.
  - F17 140–144 không đụng 120,8–130,4 / 131,5–139,5.
  - F14b chỉ có ở ch06: 30–38, 130–134, 175–183, 214,9–230,7, 400,5–406.
- Không SVG, không nhãn nào.
- Tư liệu thật tăng: bỏ 6 ảnh và chân dung, thêm 7 clip họp báo / tư liệu.

## Chưa sửa xong / còn chặn

1. **plan_lint không chạy được.** `status.yaml` đang `can_sep: true` (vòng lặp chữ ký lỗi `21895fca00f5`, 73 lỗi gốc, từ vòng trước). `timeline.py`, `plan_lint --auto-fix` và `plan_lint` đều dừng ngay ở thông báo chờ Sếp. Em không tự `status.py resume`, vì việc này thuộc MrBeast. Sau khi resume, cần chạy lại `timeline.py E012` → `plan_lint.py E012 --auto-fix` → `plan_lint.py E012`. Có hai điểm cần soi:
   - `focus` trên still I75/I77 (định dạng chép từ cảnh cũ có `focus`).
   - Cảnh báo `stand_in` của ch06.
2. **1:15–1:21 chỗ nằm dưới ghế:** hình giờ là đúng loại tàu (Crew Dragon), nhưng chưa thể hiện bố trí khoang. Trong kho không có ảnh nội thất Endeavour có giấy phép. Muốn đủ thì người chạy máy phải tạo PNG 3D Technical Studio Model (khoang Dragon, khung 4 góc chỉ chỗ dưới ghế) qua `gen_images.py`. Bước này không thuộc vai Opus.
3. **I75/I77:** em chưa xác minh chắc là Endeavour. Số ảnh iss071e0479xx thuộc Expedition 71, khi chỉ có Endeavour (Crew-8) là Dragon chở người ở ISS. Nhưng caption gốc chưa đọc, nên em khai `stand_in` cho an toàn.
4. **Lỗi nhẹ 1:20–1:28 (s150, bộ đồ xanh Boeing):** chưa sửa.
   - F06 @49 là đồ bay xanh NASA, không phải bộ đồ áp suất Boeing, và người tràn dải đáy.
   - I32 (walkout bộ đồ Boeing) đã dùng ở s172.
   - F02 phòng mặc đồ có người tràn đáy phải.
   - Em giữ F17 @30,04 như cũ.
5. **F01 @210,4:** ISS bắt đầu lộ ở mép trái trong khoảng 0,1 s cuối của s006_ch06. Câu này không nói gì về trạm nên không mâu thuẫn, nhưng cần soi khi render.
6. **Lỗi nhẹ „Commercial Crew Programm" (1:43,7):** thuộc giọng/lexicon, ngoài phạm vi edl.
7. **o03 (Whisper không bắt được):** cần người nghe thật xác nhận. Ngoài phạm vi edl.
