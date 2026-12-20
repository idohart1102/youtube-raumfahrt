Em đã xem hết 9 tờ khung (0–107 s) và đọc bản chép lời. Kết quả chấm nháp chương ch05 dưới đây.

# qc-chapter E012, ch05 „Die Thermoskanne“ (107,1 s)

**Cách kiểm:** đã đọc hết 9 tờ khung, mỗi giây 1 khung, và bản chép lời Whisper có mốc giây. Không xem được chuyển động giữa các khung, không nghe được tiếng. Vì vậy những điểm sau **không kiểm được bằng tờ khung/bản chép**:
- Cảnh hoặc lóe sáng ngắn hơn 1 s.
- Độ giật ở mối nối.
- Nhạc so với giọng (to, nhỏ, lúc tắt), SFX, hơi thở, âm sắc giọng.

**Lời đọc:** bản chép khớp nguyên văn cả 19 câu của đoạn kịch bản ch05, không thiếu câu, không lặp chữ. Whisper chép „Kalypso“ nhưng Calypso nằm trong lexicon_ok, nên không tính lỗi.

**Tiếng (theo số đo):**
- Độ to −14,5 LUFS, LRA 2,5 LU, đỉnh thật −1,7 dBFS. Không có chỗ quá to hay méo.
- Chương này không có tiếng gốc, nên không cần kiểm phụ đề hay luật tắt nhạc dưới tiếng gốc.

**Tư liệu thật:** khoảng 0–37 s là minh họa 3D, từ 38 s trở đi là tư liệu. Tư liệu chiếm chừng 60–64% chương. Con số này hợp với ngoại lệ ch04–ch05 Sếp đã duyệt; sàn 65% tính theo cửa sổ 6 phút, không tính riêng chương, nên em không ghi lỗi.

**Chữ trên hình đạt:**
- Tên chương chỉ ghi tên, hiện 0–2 s, trên nền tối, đọc rõ.
- Thanh dòng thời gian „Juli 2024 → August 2024“ đúng mốc. Thanh hiện từ khoảng giây 4, sau tên chương, mảnh, không giống slide.
- Logo R có ở mọi khung. Ở 38–43 s nền trắng nên logo mờ, nhưng vẫn thấy.
- Không có thẻ, chú thích, nhãn Symbolbild hay chữ báo AI. Danh sách thẻ trong hướng dẫn cũng là „không có“, khớp.

**Minh họa:** các cảnh 0–37 s là PNG 3D cắt lớp (van, ống, Hundehütte), đúng chuẩn mô hình kỹ thuật, không thấy vật vẽ phẳng kiểu SVG. Riêng mũi tên cong xanh ở 27–31 s trông như nằm sẵn trong ảnh render, nhưng em không kiểm được nguồn.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 98,6–107 s | **nặng** | Hình ngược với câu then chốt kết chương. Lời nói „Am Harmony-Modul hängt Calypso…“ (tàu đang cập trạm). Hình là Starliner bay tự do trên nền sa mạc, mũi cập trạm quay thẳng vào máy quay, không dính trạm nào. Đây gần như chắc là cảnh tiếp cận ngày 6/6 hoặc lúc tách ra, tức sai trạng thái và sai thời điểm so với tháng 7–8 của chương. Chương này lại kết bằng hình vật (kiểu (a)) nên hình phải đúng. | Đổi sang tư liệu NASA quay từ camera ngoài ISS, cảnh Starliner **đang cập ở cổng trước Harmony** (tháng 7–8/2024), cho máy đẩy chậm. Nếu chỉ có ảnh tĩnh thì thêm chuyển động camera. |
| 8,9–14,4 s (khung 10–11 s) | nhẹ | Lời nói „Feuern die Düsen dicht hintereinander, staut sich die Hitze…“ nhưng có khoảng 2 s chen cảnh khoang tổ bay treo trong xưởng. Cảnh này không có động cơ, không có nhiệt, và cắt ngang giữa hai cảnh van. | Bỏ đoạn xưởng, kéo dài cảnh van nóng (12–19 s) lùi về 8,9 s, hoặc đổi sang cận cảnh cụm Hundehütte. |
| 20–26 s | nhẹ | Minh họa „Gasblasen stören den Fluss“ dùng van tay quay kiểu ống nước công nghiệp. Tàu vũ trụ không dùng loại van này, người xem dễ hiểu sai vật. | Làm lại asset: ống dẫn có van điện từ giống mẫu ở 0–19 s, giữ bọt khí, bỏ tay quay. |
| 44–57 s | nhẹ | Lời nói về thử nghiệm từng động cơ, Hundehütte chưa ai thử trọn bộ, rồi câu hỏi „Halten die Triebwerke den Heimweg aus?“. Hình suốt 13 s chỉ là khoang tổ bay treo trong xưởng, không thấy mô-đun dịch vụ hay Hundehütte. Riêng cảnh nhìn từ dưới 47–57 s gần như đứng yên khoảng 10,5 s, chỗ này chùng ngay trước cú lật. | Đổi sang tư liệu thử động cơ hoặc mô-đun dịch vụ trong xưởng (thấy các Hundehütte). Cắt cảnh 47–57 s xuống còn ≤ 5 s và đặt cảnh mới đúng lúc câu „Eine komplette Hundehütte…“ vang lên. |
| 0–9 s; 12–19 s | nhẹ | Hai cảnh van 3D gần như đứng yên, lần lượt khoảng 10 s và 8 s. Câu „Dichtung aus Teflon“ (5,9 s) không có phóng tới vòng đệm. | Thêm phóng chậm vào chỗ vòng đệm ở khoảng 6 s, hoặc đánh dấu vòng đệm bằng khung 4 góc. |
| 69–72 s | nhẹ | Lời nói „Boeing hält das für ausreichend…“ nhưng hình là hàng ghế lãnh đạo NASA, có Nelson, không có ai của Boeing, nên người xem dễ hiểu sai bên đang nói. | Đổi sang tư liệu Boeing (xưởng hoặc phòng điều khiển Starliner), hoặc chuyển ảnh chân dung tổ bay (72–73 s) lên sớm hơn. |
| 80–87 s; 93–98 s | nhẹ | Hai cảnh cận người đang nói ở họp báo, mấp máy môi nhưng không có tiếng gốc. Em không nhận ra người. Người xem tưởng sắp có tiếng gốc. Câu then chốt „Mit Wilmore und Williams an Bord gäbe es … keinen zweiten Versuch“ lại đặt trên mặt một quan chức không rõ tên chứ không phải tổ bay. | 93–98 s: đổi sang Wilmore/Williams trên ISS hoặc Starliner đang cập. 80–87 s: đổi sang cảnh van hoặc mô-đun dịch vụ (lời đang nói về van lúc phanh và lúc tách mô-đun). |
| 74–87 s, 93–98 s | nhẹ | Trích tư liệu họp báo NASA. Nếu đây là họp báo ngày 24/8 thì chương sau („Einstimmig“) dùng chính nó cho tiếng gốc o03/o04, có nguy cơ lặp tư liệu trong tập. Ở ch05 nó còn chiếu trước cảnh quyết định. | Đối chiếu nguồn với edl. Nếu trùng với ch06 thì thay bằng tư liệu khác. |
| 68 s | nhẹ (cần kiểm) | Cảnh laptop và máy in chỉ thấy ở 1 khung. Có thể là cảnh ≤ 1 s, cũng có thể là kéo nét trong cùng clip. | Kiểm độ dài cảnh trong edl. Nếu < 1 s thì nhập vào cảnh trước hoặc kéo dài. |
| 57 s (cú lật [RẼ]) | (không kiểm được) | Không có khoảng lặng > 0,8 s trước cú lật. Không biết nhạc có tắt hay hạ ở đây không. | Nghe lại trên bản trộn: nhạc phải hạ hoặc tắt trước 57,6 s. |

## Điểm (docs/qc-checklist.md, mục Chương)

| Mục | Điểm |
|---|---|
| Hình khớp lời | 14/25 |
| Âm thanh (chỉ chấm được qua số đo) | 17/20 |
| Chữ trên hình | 14/15 |
| Chuyển động, điểm cắt | 12/15 |
| Đúng thời đại, đúng vật | 11/15 |
| Giọng đọc | 10/10 |
| **Tổng** | **78/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 78; LỖI NẶNG: 1
