# E012 · ch06 „Einstimmig" — sửa nội dung vòng v5 (theo qc-chapter_ch06_v4, 80/100, 1 lỗi nặng)

Người sửa: Opus 5.5 Medium (sua-noi-dung). Bản ứng viên: `qa/v5_tools/cand_ch06.json`. Bản cũ do precheck lưu ở `qa/edl_v4_backups/`.
Lời, giọng, mốc `at`, audio_plan và oton giữ nguyên. Chỉ sửa cảnh `ch06`. Không đụng ch02.

## Cảnh đã đổi

| Cảnh | Mốc (chương) | Cũ → mới | Nguồn | Dòng phiếu |
|---|---|---|---|---|
| s224 | 0:40–0:44 („Boeing hält seine Kapsel…") | still I144 (cận vỏ Starliner kín khung, iss071e257004) → still **I46**, `motion: out`, `anchor {x:0.5, y:0.85}` | I46 = KSC-20240416-PH-KLS02_0083 „Boeing CFT Starliner Lift and Mate", NASA PD, 2024. Khai sẵn trong footage.yaml, chưa dùng ở cảnh nào. Khoang Starliner treo ở nửa trên khung, đáy ảnh là lan can và sàn. Neo zoom ở đáy nên mép dưới khoang đứng yên, cách đáy hơn 180 px. Thanh chương rơi lên lan can/sàn, không đè chủ thể. | **nặng** 0:40: thanh chương đè vỏ Starliner |
| s279 | 0:50–0:58 („Für den Heimflug müssten…") | F01 `in` 197,6 → **201,5** (201,5–209,2) | F01, giữ nguyên `stand_in` | Lỗi gốc precheck: đoạn 197,6+7,7 s vắt qua điểm cắt của phim gốc. Nay nằm trọn shot danh mục `F01@201.5` (7,7 s). Không chồng F01 178,6 / 217 / 225,4. Hình cùng loại (mặt trước Starliner trên nền đen, viền Trái Đất). |

## Lỗi chưa sửa và lý do

1. **~1:20–1:28 s150 (bộ đồ xanh Boeing), nhẹ:** đã soát mọi ảnh khai sẵn chưa dùng (I51, I70–I73, I93, I101, I27, I123…). Không ảnh nào có bộ đồ áp suất xanh Boeing. I51 là đồ bay NASA, sai loại. I32 đã dùng ở s172. Vòng v4 đã loại F06/F02. Muốn sửa thì phải tải thêm ảnh walkout 5/6/2024 khác (vai tu-lieu). Lỗi trùng cửa nối giữa s018 và s150 vì vậy cũng còn.
2. **0:12 s275 trùng hình 1:34 s014_ch06 (F17), nhẹ:** cả F17 @120,8–151,7 là một chuỗi cùng góc máy với hai người. Đổi điểm vào trong F17 vẫn gần trùng hình. Không có ảnh Expedition 71 nhóm hai người nào khai sẵn mà chưa dùng (I35–I42, I139–I148 đã dùng). Cần tải thêm ảnh (vai tu-lieu).
3. **1:04–1:20 Dragon tách nền (s280/s191), nhẹ:** không có ảnh Endeavour đã xác minh, cũng không có ảnh nội thất Dragon có giấy phép. `stand_in` vẫn khai. Muốn sửa cần PNG 3D khoang Dragon qua 9router (người chạy máy, `gen_images.py`).
4. **Phụ đề o04 3 dòng (1:55–2:02), nhẹ:** nằm ở oton.yaml, phiên này cấm sửa. Người chạy máy ngắt lại thành 2 dòng: „sondern eine technische Meinungsverschiedenheit / über das Risiko für die Triebwerke."
5. **„Commercial-Crew-Programm" (1:43) và o03 không nghe được:** thuộc giọng/lexicon, cần người nghe. Ngoài phạm vi edl.

## Tiền kiểm cuối

`precheck.sh qa/v5_tools/cand_ch06.json`: **ĐẠT (0 lỗi, 20 cảnh báo)**. Không cảnh báo nào thuộc cảnh ch06. LỖI GỐC 1 (chính là s279, đã sửa trong bản này) · LỖI MỚI 0 · **CH02: KHÔNG ĐỔI**. Tư liệu thật 91,4%.

## Đã --apply

**Có.** `precheck.sh … --apply`: „ĐÃ ÁP vào edl.json". Đã kiểm lại: s224 `img: I46`, s279 `in: 201.5`.
Bước tiếp cho người chạy máy: timeline → render nháp ch06 → qc-chapter v5. Soi riêng s224 (mép dưới khoang so với thanh chương) và s279.
