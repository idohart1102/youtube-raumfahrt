# Báo cáo qc-chapter: E012, chương ch03 „Ein akzeptiertes Leck“ (0–114,4 s)

**Em đã xem và nghe được những gì:** em đọc đủ 10 tờ khung hình (mỗi giây một khung), toàn bộ bản chép lời Whisper và số đo tiếng. Em không phát được tiếng trực tiếp, nên các chỗ sau không kiểm được qua tờ khung và bản chép:
- Nhạc có lấn giọng không.
- Nhạc có tắt dưới tiếng gốc o02 không.
- Mức SFX.
- Âm sắc giọng.

Cảnh hay lóe ngắn hơn 1 s có thể lọt giữa hai khung, em không thấy được.

Số đo tiếng: −14,4 LUFS, LRA 3,4 LU, đỉnh thật −1,7 dBFS, không có đoạn im quá 0,8 s. Các số này hợp lệ.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 109–114 s | **nặng** | Câu kết chương (kiểu kết „vật“ theo L5) nói: „an ihrem **Servicemodul** sitzen **vier Kästen**, in die **im Orbit** niemand hineinschauen kann“. Hình lại là **khoang người lái** Starliner đang lắp trong xưởng dưới mặt đất (cờ Mỹ, giàn vàng, công nhân). Hình không có mô-đun dịch vụ, không có hộp động cơ, không ở quỹ đạo. Hình lệch lời ngay câu then chốt của chương (luật 13). | Đổi sang ảnh hoặc video thật của mô-đun dịch vụ Starliner lúc đang ghép ở ISS, thấy rõ các cụm động cơ lồi ra (doghouse), có máy đẩy chậm. Nếu không có tư liệu thì dùng PNG 3D 9router của mô-đun dịch vụ, có refs và bảng màu vật liệu, khung 4 góc nhắm vào 4 hộp. Không dùng SVG. |
| 72–79 s | **nặng** | LỖI NẶNG v5.9: khối phụ đề o02 („Drei, zwei, eins, Zündung…“ cùng dòng „Lauren Brennecke · 2024“) đè nửa dưới thân Atlas V. Ở 78–79 s nó che đúng chỗ đánh lửa và khói, tức chính chi tiết lời đang nói. | Đặt lại khung clip (thu nhỏ hoặc neo trên) để đáy tên lửa và luồng lửa nằm trên mép trên khối phụ đề (khoảng y < 500 px). Cách khác là cắt chặt hơn từ một góc máy khác của cùng lần phóng. |
| 38–49 s | nhẹ | Lời kể kỹ thuật cốt lõi của chương: rò helium ở mặt bích, trên mô-đun dịch vụ, helium đẩy nhiên liệu. Hình chỉ là tên lửa trên bệ (cảnh đêm ở xưởng ghép, cận Starliner trên đỉnh Atlas), không chỉ ra chỗ rò. | Từ khoảng 40 s chèn cận mô-đun dịch vụ. Hoặc dùng sa bàn PNG 3D có chú thích neo chỉ vào mặt bích và động cơ, đặt ở vùng trống. |
| 80–85 s | nhẹ | (s218) Lời nói „erste Nacht im Orbit“. Ảnh Starliner dưới cực quang, theo em là ảnh chụp từ ISS khi tàu đã ghép trạm. Sai thời điểm, nhưng người xem chỉ thấy Starliner ban đêm trên quỹ đạo nên không bị hiểu sai rõ. | Nếu có thì dùng ảnh ngoài tàu đêm 5–6/6/2024 trước khi ghép. Nếu không, khai `stand_in` và giữ lời như hiện tại. |
| 86–91 s | nhẹ | (s157) Câu nói về van helium đóng trong giờ ngủ. Hình là Suni Williams nằm cười trong khoang Starliner: sắc thái thoải mái, không có van, giai đoạn chưa rõ. | Dùng cảnh khoang tối, tổ bay ngủ, đúng ngày bay. Hoặc dùng PNG 3D đường helium với van đóng. |
| 15,8–23,7 s | nhẹ | (s108) Chủ ngữ của câu là Atlas V nên hình Atlas V đúng vật. Nhưng vế „seit Gordon Cooper, 61 Jahre zuvor“ không có hình 1963. Lỗi này không phải sai thời đại vì lời không khẳng định hình là năm 1963. | Chèn 2–3 s tư liệu Mercury-Atlas 9 (Faith 7) năm 1963 hoặc ảnh Cooper ở khoảng 20,5–23,7 s. |
| 49–54 s và 60–64 s | nhẹ | Cùng một clip flycam nhìn từ trên xuống bệ (có bãi đỗ xe) dùng hai lần trong chương, khung gần như trùng. | Thay đoạn 60–64 bằng clip khác, ví dụ cận mô-đun dịch vụ (khớp luôn với câu „Die Dichtung bleibt…“). |
| 21–24 s và 36–38 s | nhẹ | Hai lần dùng góc máy thấp ngược nắng có chữ ULA, rất có thể là cùng một clip (quay dọc thân tên lửa). | Đổi một trong hai bằng góc máy khác. |
| 24–29 s và 41–49 s | nhẹ | Chữ số của phim nguồn in cứng ở góc trái dưới („4182“, „4101“), là rác tư liệu, lại nằm đúng chỗ thẻ Cấp 2 hay đặt. Riêng cận loa phụt 24–29 s, từ khung em không xác nhận được đó là bộ phận của Atlas V/Centaur. | Phóng to và cắt bỏ góc có số, hoặc đổi đoạn. Kiểm lại nguồn clip loa phụt. Cận loa phụt hiện kết thúc đúng lúc lời nói „Ventil an der Oberstufe“ (khoảng 29–30 s), nên dời mốc cắt về sau khoảng 2 s. |
| 64–79 s | nhẹ | Đảo trình tự: 64–70 s đã cho thấy tên lửa rời bệ, rồi 70–79 s quay lại cảnh tên lửa còn trên bệ để đếm ngược. | Đặt o02 (đếm ngược và đánh lửa) trước, cảnh bay lên sau. Hoặc rút đoạn 64–70 s còn khoảng 3 s rồi vào o02. |
| 3–5 s | nhẹ | Lời nói „Suni Williams 58“ khoảng 3 s, nhưng hình vẫn là Wilmore tới 5 s. Hình đổi trễ khoảng 1,5 s. | Dời điểm cắt sang Williams về khoảng 3,3 s. |
| 10 s | nhẹ (cần đo) | Cảnh tổ bay trước tòa nhà chỉ hiện ở một khung, có thể ngắn dưới 2 s. Tờ khung không đo được chính xác. | Đo bằng EDL. Nếu dưới 1 s thì gộp vào cảnh kề. |
| 38–54 s, 79 s | nhẹ (chưa xác nhận) | Whisper chép „Leck“ thành „Leg“ hai lần và „Heliumlecks“ thành „Helium-Lacks“. Có thể giọng nuốt âm cuối /k/ của từ khóa chương. Em không nghe trực tiếp được nên không kết luận. | Nghe lại ba chỗ này. Nếu âm cuối yếu thì tạo lại đoạn giọng hoặc thêm „Leck“ vào lexicon. |
| 69,7–79 s | không kiểm được | o02 tiếng Anh không có trong bản chép, nên không kiểm được nhạc đã tắt (mute_music) hay chưa. Cuối file có dòng „Vielen Dank“ (114,1 s), khả năng cao là Whisper tự bịa trên đoạn đuôi. | Nghe lại o02 và 0,5 s cuối chương. |

## Phần đạt
- Tên chương chỉ có tên, không có „KAPITEL“, đọc được. Thanh dòng thời gian „Mai 2024 → Juni 2024“ mảnh, gọn, chạy suốt chương.
- Logo R có ở mọi khung em xem.
- Thẻ mốc „5. Juni 2024 · 10:52 Uhr EDT · SLC-41“ hiện khoảng 65–69 s:
  - Đúng sự kiện, mang thông tin mới vì lời chỉ nói „Einen Tag vor dem Anflug“.
  - Một dòng ở góc trái dưới, không đè tên lửa, không chạm logo.
- Phụ đề o02 có 2 dòng, không ngoặc kép, có tên người nói và năm.
- Không thấy SVG hay đồ họa phẳng, không nhãn Symbolbild hay nhãn AI, không chữ nguồn.
- Tỉ lệ tư liệu thật gần 100%, vượt sàn.
- Các tên đã duyệt (Wilmore, Williams, Atlas V, Gordon Cooper, Cape Canaveral, Calypso) nghe khớp với bản chép.

## Điểm (docs/qc-checklist.md, mục „Chương“)

| Mục | Điểm |
|---|---|
| Hình khớp lời | 15/25 |
| Âm thanh (phần lớn không kiểm được) | 16/20 |
| Chữ trên hình | 9/15 |
| Chuyển động, điểm cắt | 11/15 |
| Đúng thời đại, đúng vật | 12/15 |
| Giọng đọc | 8/10 |
| **Tổng** | **71/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 71; LỖI NẶNG: 2
