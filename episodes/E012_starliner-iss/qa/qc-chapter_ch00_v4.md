# Báo cáo qc-chapter · E012 · ch00 (hook, 00:00–01:02.2)

**Giới hạn của lần chấm này:** Tôi chấm hình qua 31 khung, mỗi khung cách nhau 2 giây, nên cảnh ngắn hơn 2 giây có thể lọt giữa hai khung. Tiếng chấm qua bản Whisper và số đo âm lượng. Tôi **không nghe được** chất giọng, mức nhạc so với giọng và SFX, nên các mục đó không trừ điểm.

## 1. Đối chiếu lời (Whisper so với kịch bản)

- Đủ cả 13 câu của đoạn hook trong kịch bản: không thiếu câu, không thừa câu, không lặp chữ.
- Số và tên đọc đúng:
  - „200 Meter“, „6. Juni 2024“, „5 von 28“, „8 Tage“, „286 Tagen“ đều đúng.
  - Starliner, NASA, ISS, Butch Wilmore, Boeing đúng như lexicon_ok.
- Khác biệt chỉ nằm ở cách Whisper viết chữ („Service -Modul“, „soweit“), không phải lỗi đọc.
- CTA Nhịp 1 „abonnier diesen Kanal…“ rơi vào khoảng 53–60 s, đúng khung 0:35–0:60 và chỉ có một lần.
- Âm lượng tích hợp −14,4 LUFS, đỉnh thật −1,7 dBTP, LRA 3,3 LU: hợp lý. Không có khoảng lặng bất thường.
- Chương này không có tiếng gốc (O-Ton) nên không có phụ đề để kiểm.

## 2. Bản đồ cảnh (ước theo khung)

| Khoảng | Hình | Lời cùng lúc | Nhận xét |
|---|---|---|---|
| 0–~6 s | Starliner tiến lại trước mép Trái Đất | „Rund 200 Meter… kommt nicht mehr weiter“ | Cảnh mở mạnh, đúng vật. Đạt. |
| ~6–12 s | Module ISS ở tiền cảnh, Starliner nhỏ ở xa, thẻ hook „6. JUNI 2024 · 200 M VOR DER ISS / 5 TRIEBWERKE AUS“ | „Es ist Boeings Starliner…“ | Thẻ hook có ở mốc 7,0 s, không đè chủ thể, số liệu khớp kịch bản. Lần chuyển cảnh đầu nằm giữa 5,0 và 7,0 s; khung 2 s không xác nhận được nó có ≤ 6,5 s hay không. |
| ~12–16 s | Cận Starliner, mặt cổng ghép | „…zum ersten Mal Menschen zur ISS“ | Đạt. |
| ~16–24 s | **s240**: ảnh Wilmore đeo đèn đầu, mặc đồ thường, đang sửa thiết bị trong ISS | „Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet…“ | **Lỗi nặng**, xem bảng lỗi. Logo R vẫn thấy mờ ở góc phải trên; độ tương phản thấp không tính là lỗi. |
| ~24–30 s | Phần mũi và cơ cấu ghép của Starliner cạnh cổng ISS, mép Trái Đất | „Am Servicemodul schaltet die Bordsoftware…“ | Lệch vật, lỗi nhẹ. |
| ~30–36 s | Starliner chính diện trên nền đen | „5 von 28 sind inzwischen weg…“ | Gần trùng hình cảnh ~12–16 s. |
| ~36–42 s | Starliner **đã ghép** vào ISS | „…den Rückzug von der Station, ohne anzudocken“ | Hình lộ trước kết quả, lỗi nhẹ. |
| ~42–48 s | Wilmore và Williams đồ bay xanh, máy bay T-38 | „Geplant waren rund 8 Tage…“ | Đúng người. Thời điểm trước chuyến bay hợp với chữ „geplant“. Đạt. |
| ~48–52 s | Từ trên cao: tàu vớt và capsule Dragon trên biển | „…erst nach 286 Tagen zurück und nicht mit Boeing“ | Khớp lời. **Logo NASA của nguồn nằm dưới logo R.** |
| ~52–62 s | Starliner nhìn từ phía đuôi trên nền mây | Câu dẫn và CTA | Đạt, cảnh khoảng 9 s, không quá dài. |

## 3. Ba câu hỏi bắt buộc cho ảnh tĩnh s240 (16–24 s)

1. **Đúng vật?** Đúng người là Butch Wilmore.
2. **Đúng thời điểm?** **Sai.** Khung cho thấy ông ở trong ISS, mặc áo thun, đang làm bảo trì, tức là sau khi đã ghép. Lời kể đúng lúc ông đang lái tay trong buồng Starliner trước khi ghép.
3. **Đúng sắc thái?** Lệch. Cảnh sinh hoạt thường ngày đặt dưới câu căng thẳng nhất của hook.

Cảnh này không được khai `stand_in`, và lời khẳng định một hành động cụ thể của chính người trong hình. Kết luận: **SỬA**.

## 4. Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| ~16–24 s (s240) | **nặng** | Hình không khớp lời ở câu then chốt của hook. Lời nói Wilmore chuyển sang lái tay và giữ capsule ở điểm chờ; hình là ảnh ông sửa thiết bị trong ISS, sai thời điểm và sai nơi (khung [00:17]–[00:23], Whisper [00:13.0–00:25.7]). | Thay bằng tư liệu buồng lái Starliner trong chuyến CFT (camera cabin, tổ bay mặc đồ Boeing xanh, 5–6/6/2024) nếu kho có. Nếu không có, dùng góc ngoài cho thấy Starliner đứng yên ở điểm chờ (khác clip ~6–12 s và ~30–36 s), còn tên Wilmore để lời mang. Không dùng lại ảnh trong ISS ở câu này. |
| ~36–42 s | nhẹ | Lời nói khả năng phải rút lui „ohne anzudocken“, nhưng hình đã cho thấy Starliner ghép xong ở ISS. Hình làm mất căng thẳng và lộ trước kết cục. | Đổi sang cảnh Starliner còn lơ lửng cách trạm, chưa ghép. Đẩy cảnh đã ghép sang ch01, câu „dockt Starliner schließlich an“. |
| ~24–30 s | nhẹ | Lời nói „Am Servicemodul… Steuertriebwerk“, nhưng hình chỉ thấy phần mũi và cơ cấu ghép, không thấy Servicemodul hay động cơ. | Đổi sang cảnh nhìn phía đuôi Starliner, thấy Servicemodul và các hộp động cơ (như clip ~52–62 s, nhưng lấy đoạn khác), hoặc dời cảnh này lên câu „zur ISS bringt“. |
| ~48–52 s | nhẹ | Rác tư liệu: logo NASA của nguồn nằm ngay dưới và chồng lên logo R ở góc phải trên (khung [00:49], [00:51]). | Phóng và cắt khung hoặc đặt `anchor` sang trái hay xuống dưới để loại logo NASA khỏi vùng góc phải trên; hoặc lấy bản clip sạch không watermark. |
| ~12–16 s / ~30–36 s | nhẹ | Hai cảnh Starliner chính diện trên nền đen gần trùng hình (cùng góc, cùng nền). | Đổi một trong hai cảnh sang góc khác, ví dụ cảnh có ISS ở tiền cảnh hoặc nhìn phía đuôi. |
| ~6–12 s | nhẹ (cần máy xác nhận) | Lần chuyển cảnh đầu nằm trong (5,0; 7,0] s; khung 2 s không chứng minh được nó ≤ 6,5 s. Dòng nhỏ đỏ „6. JUNI 2024 · 200 M VOR DER ISS“ có thể khó đọc ở 480p. | Kiểm mốc cắt trong `edl.json`, đặt trong 5,0–6,5 s. Tăng cỡ hoặc độ sáng dòng phụ của HeroCard nếu dưới chuẩn Mono 38. |

**Không thấy lỗi ở các điểm sau:**
- Logo R có mặt ở mọi khung.
- Không có nhãn Symbolbild, không có chữ báo AI, không có chữ nguồn hay credit.
- Không có SVG hay hình phẳng; mọi cảnh đều là tư liệu thật.
- Không sai thời đại: toàn bộ hình thuộc 2024–2025.
- Không có khung đen hay nhiễu băng, không có cảnh dưới 1 s trong các khung đã thấy.
- Tỉ lệ tư liệu thật ước khoảng 100%, trên sàn 75%.
- Không có thẻ thông tin hay thanh dòng thời gian, đúng kế hoạch của ch00.

## 5. Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 11/25 |
| Âm thanh (không nghe được mức nhạc và SFX, không trừ) | 20/20 |
| Chữ trên hình | 14/15 |
| Chuyển động, điểm cắt, rác tư liệu | 11/15 |
| Đúng thời đại, đúng vật | 14/15 |
| Giọng đọc | 10/10 |
| **Tổng** | **80/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 80; LỖI NẶNG: 1
