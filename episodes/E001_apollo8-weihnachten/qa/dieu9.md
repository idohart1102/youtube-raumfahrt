# Bảng kiểm hiến pháp Điều 9 (E001)
Opus điền "Có", "Không" hoặc "Không áp dụng", kèm căn cứ (file, cổng, mốc giây).

| # | Câu hỏi | Có/Không | Căn cứ |
|---|---|---|---|
| 1 | Mọi con số, ngày tháng, lời trích đều có nguồn trong `facts.md`? | Có | facts.md F01-F80; cổng facts và script vòng 8 ĐẠT 90 (qa/qc-script_v8.md); script_check ĐẠT |
| 2 | Mọi tư liệu đều có giấy phép ghi trong bảng nguồn? | Có | footage.yaml (F01-F20, I01-I25 kèm giấy phép), oton.yaml o01-o07, images.yaml ai01/ai02/ai03/ai06; mô tả liệt kê ảnh NASA đúng edl (package vòng 2 ĐẠT 97) |
| 3 | Video tư liệu chuyển động chiếm từ khoảng 80% thời lượng? | Có | plan_lint: video tư liệu 80% (qa/plan_lint.md) |
| 4 | Người soi hình (GPT 6.2 sol) và người duyệt bản cuối (Gemini 4 Neon High) không còn lỗi sai thời đại chưa sửa? Cảnh minh họa có nhãn "Symbolbild"? | Có | Không có lỗi sai thời đại (qc-final v1, 3 đoạn: "không có vật thể sai thời đại", nhãn thời điểm đủ); ảnh ghép GPT đã duyệt hoặc ngoại lệ có lý do (qa/asset_override.md, phương án A Sếp duyệt: hình cùng sứ mệnh không gắn Symbolbild). Còn lỗi nhẹ thiếu Symbolbild nhất quán ở 1:43 và 2:51 (error-log 42). Cổng chương 8 và bản cuối qua bằng ngoại lệ Sếp quyết 2026-12-05 (ch08 80 điểm, bản cuối 84,3 điểm) |
| 5 | Không phô cảnh cái chết, không phát âm thanh lúc tổ bay tử nạn? | Có | Không có cái chết trong tập; nhắc phi hành gia đã mất trang trọng (ch09), không có âm thanh tử nạn |
| 6 | Đề dính Quốc xã có phê phán rõ? (ghi "không áp dụng" nếu không dính) | Không áp dụng | Tập không nhắc von Braun, V2 hay Peenemünde |
| 7 | Tiêu đề và thumbnail hứa gì, video đã trả đúng? | Có | Tiêu đề 'kein Rettungsboot' và 'Weihnachten 1968' được trả ở cuối ch01 (~25%), qa/qc-script_v8.md mục 2; thumbnail Earthrise/phi hành đoàn khớp nội dung |
| 8 | Không có câu, khuôn câu, hình, bảng màu chép của đối thủ? | Có | Kiểm A.1 trong script_check ĐẠT; bộ áo raumzeugen (IBM Plex, Barlow Condensed), không dùng đề hay khuôn câu Sternenakte |
| 9 | Đã nói rõ giọng tổng hợp và ảnh AI bằng lời và trong mô tả? Ảnh AI trông như thật có nhãn "KI-Illustration"? | Có | ch00_4 câu báo giọng tổng hợp và ảnh KI; mô tả mục Transparenz; ảnh AI trông như thật có nhãn KI-Illustration (images.yaml), sơ đồ minh họa không nhãn |
| 10 | Tập này khác tập trước, và có ít nhất một góc kể, nhân chứng hoặc tư liệu khác với các video tiếng Đức dẫn đầu cùng đề (ghi trong nhật ký)? | Có | Tập đầu của kênh; góc khác: khối LTA-B 9 tấn, George Low sinh ở Viên, giờ Trung Âu đêm Giáng sinh, sự cố P01 (log.md, brief.md) |
| 11 | Gói đăng đủ (video, thumbnail, metadata trung lập kênh, bảng nguồn, phụ đề) và đã ghi vào sổ kho? | Có | goi-dang/: final.mp4, thumb-A/B, metadata.md trung lập ([KANAL]), de.srt, chapters.txt; sổ kho ghi khi giao (deliver.py ghi docs/kho.md) |
