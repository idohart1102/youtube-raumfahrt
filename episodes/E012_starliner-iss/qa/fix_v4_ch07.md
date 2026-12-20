# Sửa v4 ch07 «Calypso fliegt allein»: sau phiếu qc-chapter_ch07_v3 (63/100, 4 lỗi nặng)

Không có gói `qa/packs/sua-noi-dung_ch07*.md`, nên em sửa thẳng theo phiếu v3. Bản lưu trước khi sửa: `edl.json.bak_v4_ch07`.
Mốc tính tương đối trong chương; ch07 bắt đầu ở mốc tuyệt đối ≈ 709,67 s.

## Cảnh đã đổi

| Mốc | Cảnh cũ → mới | Nguồn | Lý do (dòng phiếu) |
|---|---|---|---|
| 93,9–98,9 | s196: I05 still → **clip F16 @404,0–409,0** | Video NASA PD hồng ngoại, CFT tiếp đất 7/9/2024: 3 dù, khoang treo bên dưới. Dải đáy là trời xám trống | nặng 1:32: chữ «Sept. 2024» nằm trên vỏ Calypso. Mọi cách đóng khung I05 (3:2) đều có vỏ tràn kín dải đáy, nên phải bỏ I05 |
| 98,9–106,1 | s032_ch07: I92 (khung gần đen) → **I90**, anchor y=1,0, motion out. **Bỏ s033_ch07** (F27 @185, cụm vòi 1,4 s), s032 kéo dài lấp chỗ trống | NASA «Boeing CFT Landing», White Sands, đêm tiếp đất: xe thu hồi STARLINER cùng đội đón trên nền cát. Đáy là cát trống | nặng 1:38: khung đen dưới câu chốt chương; nhẹ 1:44: cảnh vòi chen vào gây giật |
| 124,6–127,7 | s121: I61 (Hague + Gorbunow) → **P09 Stephanie Wilson**, anchor (0,6; 0,15) | Chân dung NASA chính thức NHQ201907110001 | nặng 2:04: «Abdocken» đè áo Hague; nhẹ 2:00: Wilson không có trong hình, Hague/Gorbunow hiện quá sớm dưới câu «bleiben am Boden» |
| 140,4–144,0 | s157: I22 (Williams trong khoang Starliner) → **clip F20 @46,0–49,6**, khai `stand_in` | NASA PD, Crew-9 Launch Highlights: khoang Dragon Freedom với Hague, Gorbunow và ghế bên cạnh | nặng 2:20: sai tàu, ghế không trống, «Sept. 2024» đè áo Williams |
| 144,0–146,0 | mới **s157_b: F20 @44,0–46,0**, `stand_in` | Tổ Crew-9 mặc bộ đồ SpaceX trong cầu dẫn. Mép trái và phải đáy là tường trống | vế «zwei SpaceX-Anzüge» |
| 146,0–148,5 | mới **s157_c: F20 @20,5–23,0**, `stand_in` | Tổ Crew-9 mặc bộ đồ SpaceX bước ra cửa NASA, 28/9/2024 | vế «maßgeschneidert für Wilmore und Williams» |
| cả chương | Thanh chương «Sept. 2024 → Abdocken» → **«Ende Aug. 2024 → Freedom dockt an»** | facts F31 (cập trạm 29/9/2024) | nhẹ: mốc hai đầu thanh lệch với nội dung chương |

Kiểm tay:
- Không đoạn nguồn nào trùng trong tập. F20 dùng ở: ch02 13,63–18,7; ch07 20,5–23 / 44–46 / 46–49,6 / 69,23…; ch09 63,47. F16 404–409 không chạm 354,9–360 hay 328,97.
- Không cảnh nào dưới 2 s. Ngắn nhất là s157_b, 2,0 s.
- Không SVG, không nhãn nào. Ảnh đứng thay đều khai `stand_in`.
- Số cảnh tư liệu thật tăng: 2 still đổi thành 4 clip.

## Chưa sửa / còn chặn

1. **plan_lint và timeline không chạy được.** `status.yaml` đang `can_sep: true` (chữ ký lỗi `21895fca00f5`, 73 lỗi gốc), giống tình trạng của ch06. Em không tự `status.py resume`. Sau khi MrBeast resume: chạy `timeline.py E012` → `plan_lint.py E012 --auto-fix` → `plan_lint.py E012`.
2. **Hình chưa khớp hết với câu:**
   - Câu «Die Kapsel … ist zurück, nur ohne sie» (s032) giờ hiện xe thu hồi STARLINER và đội đón, không phải chính khoang Calypso. Ảnh duy nhất có khoang rõ là I05, nhưng vỏ tàu luôn tràn dải đáy, trái luật 8.7. Nếu Neon High vẫn đòi thấy khoang, cần tìm thêm ảnh NASA thu hồi CFT chụp xa (loạt jsc2024e06xxxx hoặc KSC-20240907) có khai giấy phép.
   - Hai bộ đồ SpaceX trong hình là của Hague và Gorbunow, không phải của Wilmore và Williams. Em đã khai `stand_in`; lời nói «für Wilmore und Williams» không khẳng định hình là bộ đồ của họ.
   - Khung «ghế trống» là khoang Freedom trên bệ phóng 28/9, không phải lúc cập trạm. Ghế trống chỉ thấy một phần.
3. **P09 Wilson (s121):** nhãn trái của thanh chương có thể chạm mép tay áo xanh của bà ở góc dưới trái. Khi soi khung cần kiểm lại. Nếu chạm thì đổi anchor y→0, hoặc chấp nhận dùng ảnh P08 (Cardman) kéo dài.
4. **Lỗi nhẹ chưa sửa:**
   - Hình rời trạm bị khối vỡ ở 0:56 và 1:14 (I140 / I139).
   - Logo NASA LIVE ở clip F27: clip không có tham số crop trong schema.
   - Họp báo 13/9 bị dùng sớm ở 0:26–0:42.
   - Mở chương 0:00–0:09.
   - Cánh tay áo đỏ ở 0:22.
   - Khung tối ở 1:06–1:14 (F15 @2105).
   - Khung hồng ngoại trơn ở 1:23.
   - Falcon phóng sớm ở 1:55 (s036).
   - Thứ tự chào đón / tiếp cận ở 2:14.
   
   Các lỗi này cần ứng viên video mới qua `candidates.py`, nhưng lệnh này cũng bị can_sep chặn.
