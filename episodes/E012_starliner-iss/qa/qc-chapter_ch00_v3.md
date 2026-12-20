# Báo cáo qc-chapter: E012 ch00 (hook, 01:02.2)

**Giới hạn của lượt chấm:** Tôi chấm hình theo lưới 2 s một ô, nên cảnh ngắn hơn 2 s hoặc điểm cắt chính xác có thể lọt giữa hai ô. Phần tiếng chấm theo bản Whisper và số đo âm lượng. Chất giọng, âm sắc và độ cân nhạc/giọng tôi **không nghe được**, nên không trừ điểm vì giới hạn này.

## Dựng lại dòng cảnh (ước từ khung)

| Khoảng | Hình | Lời (Whisper) |
|---|---|---|
| 0–~6 s | Starliner tiếp cận trên nền đường chân trời Trái Đất (tư liệu thật) | „Rund 200 Meter vor der ISS…“ |
| ~6–~12 s | Mô-đun ISS tiền cảnh, Starliner nhỏ phía trên + HeroCard „6. JUNI 2024 · 200 M VOR DER ISS / 5 TRIEBWERKE AUS“ | „…Boeings Starliner, 6. Juni 2024…“ |
| ~12–~16 s | Khung gần đen, Starliner là chấm xanh nhỏ góc phải trên, mép ISS góc trái dưới | „…Menschen zur ISS bringt. Kommandant Butch Wilmore…“ |
| ~16–~24 s | **Atlas V + Starliner trên bệ phóng** | „…hat auf Handsteuerung umgeschaltet und hält die Kapsel auf ihrem Haltepunkt“ |
| ~24–~30 s | Mission Control Houston + chú thích „Mission Control, Houston“; góc phải trên có logo NASA LIVE | „Am Servicemodul schaltet die Bordsoftware…“ |
| ~30–~36 s | Starliner bị cắt ở mép trên, gần 70% khung đen | „5 von 28 sind inzwischen weg…“ |
| ~36–~42 s | Starliner **đã cập** Harmony | „…den Rückzug von der Station, ohne anzudocken“ |
| ~42–~48 s | Wilmore + Williams cạnh T-38, cười | „Geplant waren rund 8 Tage…“ |
| ~48–~52 s | Drone: tàu vớt SpaceX + Dragon trên biển; góc phải trên có logo NASA | „…286 Tagen zurück und nicht mit Boeing“ |
| ~52–62 s | Capsule trên nền mây Trái Đất | Nhịp 1 CTA „…abonnier diesen Kanal…“ |

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| ~16–24 s (s240) | **nặng** | Xác nhận đúng ghi chú ảnh ghép v5.3. Lời giới thiệu lần đầu „Kommandant Butch Wilmore“ và câu then chốt của hook „auf Handsteuerung umgeschaltet… hält die Kapsel auf ihrem Haltepunkt“ nằm trên khung bệ phóng SLC-41. Khung này không có Wilmore, và là pha trước phóng chứ không phải pha giữ vị trí gần ISS ngày 6/6. Theo 3 câu hỏi: đúng vật (Starliner/Atlas V) nhưng **sai thời điểm**. Theo mục 13: câu giới thiệu người mà khung là nơi khác. | Thay bằng tư liệu NASA ngày 6/6/2024: camera ngoài ISS quay Starliner đang treo ở điểm dừng, hoặc hình buồng lái Starliner có Wilmore nếu có trong nguồn NASA. Không dùng lại đúng đoạn của cảnh 0–6 s hay 30–36 s. Nếu không có tư liệu, dựng sa bàn PNG 3D 9router (Starliner có `refs` + ISS) đúng pha giữ vị trí, chủ thể cách đáy ≥ 180 px. |
| ~24–30 s | nhẹ | Lời nói về phần mềm tắt từng động cơ ở Servicemodul, hình là toàn cảnh MCC chung. Màn hình lớn còn đang chiếu cảnh cửa nối bên trong trạm, tức pha sau khi cập, lệch với lời. | Dời MCC sang chỗ khác hoặc rút ngắn. Dưới câu Servicemodul nên đặt tư liệu cận Servicemodul / Doghouse của Starliner (ảnh thật có máy đẩy), hoặc cảnh tiếp cận. |
| ~36–42 s | nhẹ | Câu điều kiện „…den Rückzug von der Station, ohne anzudocken“ nằm trên hình Starliner **đã cập** Harmony. Hình tháo ngòi căng thẳng của hook và ngược nghĩa đen của câu. Câu là giả định chứ không khẳng định trạng thái, nên tôi xếp nhẹ. | Đổi sang khung Starliner còn treo trước trạm. Giữ ảnh đã cập cho câu „dockt Starliner schließlich an“ ở ch01. |
| ~25–29 s; ~49–51 s | nhẹ | Logo NASA của bên khác (bug „NASA LIVE“, logo NASA meatball) nằm ở góc phải trên, chồng ngay dưới logo R. Đây là rác tư liệu, và là chữ/logo tư liệu nằm dưới logo kênh. | Phóng/cắt khung để đẩy bug ra ngoài, hoặc che bằng vùng crop. Cách khác là dùng bản nguồn sạch không bug. |
| ~12–16 s | nhẹ | Khung gần đen toàn phần, chủ thể chỉ là chấm nhỏ, trong 60 giây đầu khó nhận ra chủ thể (mục 10c). | Thay bằng cú gần hơn của cùng đợt tiếp cận, hoặc phóng crop vào capsule. |
| ~30–36 s | nhẹ | Capsule bị cụt ở mép trên, khoảng 70% khung là nền đen. | Dời khung (`anchor` lên trên) hoặc thu nhỏ để thấy trọn capsule. |
| ~7–11 s | nhẹ (cần xác nhận) | HeroCard nằm trên phần thân mô-đun ISS tiền cảnh, sát một tấm nhãn trên vỏ. Nó không đè Starliner, vốn là chủ thể lời đang nói. Tôi không nâng lên LỖI NẶNG v5.9 vì ISS ở đây là khung tiền cảnh, nhưng người dựng nên kiểm. | Nếu được, nâng thẻ lên vùng đen phía trên mô-đun, bên trái Starliner. |
| ~5–7 s | — (không xác minh được) | Lần chuyển cảnh đầu nằm giữa ô 5,0 s và 7,0 s, nên không kiểm được khung 5,0–6,5 s. HeroCard đã hiện ở 7,0 s, tức đạt mức ≤ 7,0 s nhưng sát biên. | Máy đối chiếu mốc cắt trong EDL. |

## Các mục đạt

- **Logo R** có mặt ở mọi ô.
- **Không có** nhãn Symbolbild, chữ báo AI, SVG hay vòng nét đứt. Không có chữ nằm trong dải 40 px đáy.
- **Chú thích „Mission Control, Houston“ (~24 s):**
  - Đúng nơi, năm 2024 khớp.
  - Một dòng Mono, không kiểu slide, đọc được.
  - Đây là nhãn nơi chốn lần đầu nên chấp nhận được, dù MCC khá dễ nhận.
- **Thẻ hook:** „6. JUNI 2024 · 200 M VOR DER ISS / 5 TRIEBWERKE AUS“ đúng với kịch bản.
- **Lời:** Whisper khớp kịch bản từng câu, không thiếu, không thừa câu nào. Số và ngày đọc đúng: 200, 6. Juni 2024, 5 von 28, 8 Tage, 286. Tên Butch Wilmore, Starliner, NASA, ISS đọc đúng theo lexicon_ok.
- **Âm thanh:** chương không có tiếng gốc nên không có yêu cầu tắt nhạc. Mức -14,4 LUFS, đỉnh thật -1,7 dBTP. Độ cân nhạc/giọng và SFX: **không nghe được**.
- **Nhịp 1 CTA** nằm ở ~53–60 s, trong khung cho phép.
- **Tỉ lệ tư liệu thật** của chương gần như toàn bộ, vượt sàn 75%.
- **Thời đại:** không thấy hình sai thời đại.
- **Cảnh ~42–48 s (Wilmore + Williams):** đúng người, đúng sắc thái cho câu „geplant“.
- **Cảnh ~48–52 s (Dragon đáp biển):** khớp „nicht mit Boeing“.

## Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời | 14/25 |
| Âm thanh | 19/20 |
| Chữ trên hình | 13/15 |
| Chuyển động, điểm cắt, rác | 11/15 |
| Đúng thời đại, đúng vật | 13/15 |
| Giọng | 10/10 |
| **Tổng** | **80** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 80; LỖI NẶNG: 1
