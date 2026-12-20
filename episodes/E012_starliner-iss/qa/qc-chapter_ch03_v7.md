Em gửi Sếp báo cáo chấm chương ch03 của E012.

# QC chương ch03 „Ein akzeptiertes Leck” (E012)

**Phạm vi đã xem/nghe:** em đọc hết 10 tờ khung hình, từ giây 0 đến 114,4 (1 khung mỗi giây), và bản chép lời Whisper có mốc giây. Mức trộn tiếng em chỉ dựa vào số đo: -14,4 LUFS, LRA 3,4 LU, đỉnh thật -1,7 dBFS. Em **không nghe trực tiếp** được, nên mấy chuyện sau không kiểm được bằng tờ khung và bản chép: nhạc có lấn giọng không, nhạc có tắt dưới o02 và trước cú lật [RẼ] ở 64 s không, SFX to nhỏ ra sao, tiếng gốc o02 có rõ không. Đoạn o02 (khoảng 69,7–79 s) Whisper không chép được chữ nào. Cảnh hay lóe ngắn hơn 1 s cũng có thể lọt qua tờ khung.

**Phần đạt:**
- Tên chương: 0–3 s chỉ ghi „Ein akzeptiertes Leck”, nền rõ, không có chữ "KAPITEL".
- Thanh dòng thời gian „Mai 2024 —— Juni 2024”: mảnh, đúng hai mốc.
- Thẻ thời điểm „5. Juni 2024 · 10:52 Uhr EDT · SLC-41”:
  - Hiện khoảng 65–69 s, ngay sau chữ „hebt … ab”.
  - Ngày, giờ, bệ phóng đúng với chuyến CFT. Lời chỉ nói „Cape Canaveral, beim dritten Versuch” nên thẻ mang thông tin mới.
  - Một dòng góc dưới trái, không đè tên lửa (tên lửa nằm giữa/phải khung).
- Logo R thấy ở mọi khung, kể cả nền nội thất ISS sáng ở 97–108 s.
- Không có nhãn Symbolbild, chữ báo AI hay chữ nguồn/credit. Không có cảnh SVG nào: cả chương là tư liệu/ảnh thật.
- Lời đọc khớp đủ đoạn kịch bản ch03, không thấy câu nào bị nuốt hay lặp.
- Phụ đề o02: không ngoặc kép, có „Lauren Brennecke · 2024”, 2 dòng.
- Tỉ lệ tư liệu thật gần 100%, trên sàn riêng của tập.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 1:49–1:54 (cảnh cuối, câu kết chương „…an ihrem Servicemodul sitzen vier Kästen, in die im Orbit niemand hineinschauen kann”) | **nặng** | Hình không khớp câu kết, là câu then chốt của chương. Hình là khoang chỉ huy Starliner đặt trong xưởng dưới đất, có thợ đeo áo phản quang đang làm việc sát tàu. Không thấy mô-đun dịch vụ, không thấy 4 "hộp" (doghouse). Hình còn ngược ý lời: lời nói "trên quỹ đạo không ai nhìn vào được", hình lại là người chạm tay vào tàu dưới đất. Kiểu kết (a) "vật" của chương vì thế mất vật. | Đổi sang ảnh/clip NASA chụp Starliner đang ghép ở Harmony, thấy rõ mô-đun dịch vụ và các doghouse. Nếu không có thì dựng cảnh sa bàn bằng PNG 3D 9router của mô-đun dịch vụ Starliner, khung 4 góc vào doghouse (vật có tên nên cần `refs` và bảng màu vật liệu). |
| 1:12–1:19 (o02 „Drei, zwei, eins, Zündung…”) | **nặng** (LỖI NẶNG v5.9) | Hộp phụ đề tiếng gốc (khoảng y 533–653 px, rộng gần nửa khung) đè lên thân dưới tên lửa Atlas V và chân bệ. Lúc „Zündung” (khoảng 1:18–1:19), luồng hơi đánh lửa bốc lên ngay sau hộp chữ. Chữ đè đúng chủ thể ở đúng khoảnh khắc lời nói tới. | Phóng/cắt lại cú máy (`anchor` lên trên, zoom khoảng 1,3×) để chân tên lửa và luồng lửa nằm trên vùng phụ đề. Cách khác: đổi sang góc máy có tên lửa ở nửa trên khung, hoặc dời hộp phụ đề sang vùng trống bên trái, không chạm thân tên lửa. |
| 1:04–1:19 | nhẹ | Thứ tự hình bị đảo: 1:04–1:09 đã cho tên lửa cất cánh (kèm thẻ), rồi 1:10–1:19 quay về tên lửa đứng trên bệ, đếm ngược, đánh lửa. Người xem thấy phóng hai lần, cao trào bị lùi lại. | Đặt o02 (bệ, đếm ngược, đánh lửa) liền sau „…beim dritten Versuch”, rồi mới cắt sang cảnh cất cánh. Dời thẻ thời điểm theo cảnh cất cánh (vẫn khoảng 4,5 s), hoặc đặt thẻ ngay đầu đoạn đếm ngược sao cho không trùng phụ đề. |
| 0:28–0:31 („Beim ersten Versuch summt ein Ventil an der Oberstufe”) | nhẹ | 0:24–0:28 là cụm vòi phun RD-180 của tầng một, sau đó là bệ chụp xa. Lời nói tầng trên (Centaur) nhưng không có hình tầng trên. | Ở 0:28 chèn tư liệu Centaur/tầng trên của chuyến CFT (ảnh lắp ráp ở VIF), hoặc dời đoạn vòi phun về câu „Zwei Anläufe…” và kết thúc trước 0:28. |
| 0:24–0:28; 0:41–0:48 | nhẹ | Chữ của phim nguồn còn sót ở góc dưới trái („4182”, „4101”, kiểu số camera/bộ đếm), nằm đúng vùng thẻ Cấp 2 hay dùng. | Phóng cắt để bỏ góc đó, hoặc che mép. Có bản sạch thì thay bằng bản sạch. |
| 0:49–0:53 và 1:00–1:03 | nhẹ | Cùng một cú flycam (tên lửa cạnh tháp, bãi xe bên phải) dùng hai lần trong khoảng 10 s, cùng khung, cùng hướng. | Thay một lần bằng góc khác của chuyến CFT trên bệ SLC-41 (ví dụ cú cận tháp, hoặc bệ chụp từ phía biển chưa dùng). |
| 0:21–0:23 và 0:36–0:37 | nhẹ | Hai cảnh góc thấp ở VIF, cùng nắng chói trái, cùng chữ ULA, nhìn gần như một cú máy (có thể cùng clip, khác đoạn). | Bỏ một trong hai, hoặc đổi 0:36–0:37 sang cú khác (ví dụ cận mô-đun dịch vụ, khớp câu „Heliumleck am Servicemodul”). |
| 1:22–1:27 (s157, „Während der Schlafphase bleiben die Heliumventile geschlossen”) | nhẹ | Trả lời 3 câu hỏi F4: (1) **đúng vật**: Williams trong khoang Starliner (ghế "S2"). (2) **thời điểm lệch**: ảnh có vẻ chụp lúc đã ghép trạm, không phải đêm đầu bay một mình; lời không khẳng định ảnh là lúc đó nên không nặng. (3) **sắc thái lệch nhẹ**: cười tươi trong câu về rò rỉ và đóng van. | Thay bằng tư liệu trong khoang ngày 5–6/6/2024, hoặc clip Starliner bay một mình trên quỹ đạo (nối tiếp cú cực quang 1:20–1:21). Cũng có thể rút ảnh còn khoảng 2 s và kéo dài cú quỹ đạo. |
| 1:28–1:31 (s218) | nhẹ | Ảnh Starliner đã ghép ISS bắt đầu sớm khoảng 3,6 s, khi lời vẫn đang nói đêm đầu và van đóng. Từ 1:31,6 („Nach dem Andocken…”) thì ảnh lại khớp đúng. | Dời điểm vào cảnh s218 về khoảng 1:31,4 s, phần trước lấp bằng cú quỹ đạo hoặc cảnh thay cho s157. |
| khoảng 0:10 | nhẹ (nghi) | Cú hai phi hành gia chỉnh mũ cạnh tòa nhà chỉ thấy ở đúng 1 khung, có thể dưới 2 s (không đo được dưới 1 s bằng tờ khung). | Kiểm `edl`. Dưới 1 s thì gộp vào cảnh trước; nếu nằm trong chuỗi hơn 3 cảnh dưới 2 s thì kéo dài lên ít nhất 2 s. |
| 0:38,0; 0:49,1; 1:19,1 | nhẹ (nghi, không kiểm được bằng tai) | Whisper chép „Leck/Lecks” thành „Leg” hai lần và „Lacks” một lần. Ở 0:54 và 1:00 lại chép đúng „Leck”. Có thể âm „-ck” bị yếu hoặc lệch nguyên âm. | Nghe lại 3 chỗ. Nếu nghe thành „Leg/Lack” thì tạo lại đoạn giọng hoặc thêm „Leck” vào lexicon. |
| 1:54,1 | nhẹ (nghi) | Bản chép có „Vielen Dank.” ở cuối chương, không có trong kịch bản. Nhiều khả năng Whisper nghe nhầm trên nền nhạc hoặc im, nhưng em không xác nhận được. | Nghe lại 1:53–1:54. Nếu thật có tiếng thì cắt (luật cấm câu chào sáo rỗng). |

**3 cảnh chuyển từ vòng ảnh ghép:**
- **s108 (0:16–0:20, Atlas V cho câu Gordon Cooper): em kết luận không lỗi.** Chủ ngữ của câu là chính „die Atlas V unter ihnen” năm 2024. Gordon Cooper chỉ là mốc so sánh, nên hình Atlas V của chuyến CFT là đúng vật, đúng thời điểm.
  - Gợi ý không bắt buộc: chèn khoảng 2 s tư liệu Mercury-Atlas 9 (1963) ngay chữ „Gordon Cooper”.
- **s157:** xếp nhẹ, đã ghi ở bảng.
- **s218:** xếp nhẹ (chỉ lệch mốc vào cảnh), đã ghi ở bảng.

## Điểm theo docs/qc-checklist.md (mục Chương)

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 15/25 |
| Âm thanh (chủ yếu chưa kiểm được bằng tai) | 16/20 |
| Chữ trên hình (phụ đề đè tên lửa, v5.9) | 10/15 |
| Chuyển động, điểm cắt, rác tư liệu | 10/15 |
| Đúng thời đại, đúng vật | 13/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **73/100** |

Còn 2 lỗi nặng nên chương này chưa đạt: cảnh kết 1:49–1:54 không khớp câu kết, và phụ đề o02 đè tên lửa ở 1:12–1:19.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 73; LỖI NẶNG: 2
