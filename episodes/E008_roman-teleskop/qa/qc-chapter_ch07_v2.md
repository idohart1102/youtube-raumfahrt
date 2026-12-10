### 1. Rà soát các lỗi lượt trước (lượt 1)
Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch07_20261210-231810/video.mp4) (02:42) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch07_20261210-231810/audio.mp3). Cả **4/4 lỗi** của lượt trước đều **đã hết**:

1. **02:23–02:34 (Nặng – fake PNG ca-rô ở cảnh Beta Carinae, `ch07_s23`)**: **Đã hết.** Ngôi sao Beta Carinae đã được dựng hiệu ứng ánh sáng/quầng tròn trong suốt mượt trên nền trời sao đêm, không còn mảng chữ nhật ca-rô trắng-xám; khung 4 góc và các nhãn `BETA CARINAE / ERSTES CGI-ZIEL` (02:27–02:31), `KEIN PLANET BEKANNT` (02:32–02:34) nằm gọn ở vùng trống, không đè chủ thể (đạt v5.9).
2. **01:09–01:35 & 01:48–01:55 (Nhẹ – cảnh dài 15 s và nhảy hình trùng góc khung CGI, `ch07_s11–s15`, `ch07_s18`)**: **Đã hết.** Cảnh `ch07_s11` được cắt gọn (3,7 s); `ch07_s12` xen góc quay ngang kỹ sư phòng sạch; `ch07_s14` chuyển sang góc kỹ sư thao tác trước buồng chân không; `ch07_s15` chuyển sang cảnh cẩu cụm CGI; `ch07_s18` đổi sang đồ họa 3D tàu Roman ngoài không gian. Không còn nhảy hình cùng góc máy hay cảnh tư liệu vượt 12 s.
3. **02:12–02:16 (Nhẹ – `DETEKTOR CGI` sát mép phải, tàu Roman hơi thấp, `ch07_s21`)**: **Đã hết.** Con chip và cụm nhãn `DETEKTOR CGI / ESA` đã dịch sang trái, chừa lề phải rộng rãi; mô hình tàu Roman được nâng cao rõ rệt (đáy tàu cách mép dưới thoải mái trên ngưỡng 180 px), các nhãn `STERNSENSOREN`, `BATTERIEN`, khung 4 góc và hạt ánh sáng gọn gàng, không chạm nhau hay đè vật (đạt v5.9).
4. **02:35–02:41 (Nhẹ – cận cảnh người nói tắt tiếng / lip-flap, `ch07_s24`)**: **Đã hết.** Đã thay bằng cảnh toàn hội trường AGU với 3 màn hình lớn chiếu tinh vân Carina, dẫn chuyển mượt sang chương 8.

---

### 2. Bảng lỗi hiện tại (lượt chấm lại có phạm vi)

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 01:30–01:40 và 01:56–02:05 | Nhẹ | **Lặp cặp góc máy phòng sạch (`ch07_s15→s16` lặp lại cấu trúc hình với `ch07_s19→s20`)**: khi thay `ch07_s15` bằng cảnh cẩu cụm CGI bọc giấy bạc ngay trước `ch07_s16` (toàn cảnh buồng thử chân không), cặp 2 góc máy này lặp lại gần như y hệt bố cục ở `01:56–02:05` (`ch07_s19` cẩu cụm CGI → `ch07_s20` toàn cảnh buồng chân không) chỉ cách nhau ~15 giây (tuy là hai khoảnh khắc khác nhau trong cùng cuộn phim gốc nên không phạm lỗi tái dùng đúng cùng đoạn clip). | Nếu còn dư tư liệu phòng sạch khác của CGI, có thể đổi một trong hai cảnh cẩu (`ch07_s15` hoặc `ch07_s19`) sang góc cận thao tác khác; không bắt buộc chặn duyệt. |

- **Lỗi nặng mới toàn chương**: 0.
- **Lỗi nhẹ-hoãn ở cảnh không đổi**: 0.

---

### 3. Kiểm tra nhanh các hạng mục khác
- **Âm thanh & giọng đọc**: Nhạc nền êm dưới giọng Konrad, tắt hoàn toàn trong đoạn tiếng gốc `o06` (00:39–00:54); tiếng gốc rõ, phụ đề tiếng Đức đúng `oton.yaml`, tối đa 2 dòng, không ngoặc kép, tên người nói `Shawn Domagal-Goldman · 2026` chỉ hiện ở khối đầu và đọc rõ; SFX tiết chế. Phát âm tên riêng và thuật ngữ (`Roman`, `CGI`, `JPL`, `PAM`, `Oliver Krause`, `von Hoerner und Sulger`, `Schwetzingen`, `Millibogensekunden`, `New Norcia`, `Beta Carinae`) đều đúng chuẩn `qa/lexicon_ok.md`, không lặp hay nuốt chữ.
- **Chữ trên hình & đồ họa**: Tên chương `Ein Loch ins Sternenlicht` (00:00–00:03) sạch, không có chữ "KAPITEL"/số chương. Thẻ thông tin `Shawn Domagal-Goldman · NASA` (00:31–00:34) đúng sự thật, dễ đọc, không đè thanh dòng thời gian hay logo. Thanh chương `30.08.2026 → 07.12.2026` mảnh, chạy mượt. Logo R hiện liên tục góc phải trên xuyên suốt 00:00–02:41. Không có nhãn AI, "Symbolbild" hay dòng nguồn/credit trên hình.

---

### 4. Bảng điểm (thang 100 – Chương)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 24 / 25 | Hình bám sát lời và từ khóa; trừ 1 điểm nhẹ do cặp góc máy phòng sạch `01:30–01:40` và `01:56–02:05` hơi lặp bố cục. |
| Âm thanh (nhạc, SFX, tiếng gốc, phụ đề) | 20 / 20 | Nhạc cân bằng, tắt gọn trước và trong O-Ton `o06`, phụ đề đúng luật. |
| Chữ trên hình & đồ họa v5.9 | 15 / 15 | Tên chương, thẻ thông tin, thanh chương và 3 cảnh minh họa (`s21`, `s22`, `s23`) đều sạch, thoáng, đúng luật v5.9. |
| Chuyển động, điểm cắt, không rác tư liệu | 13 / 15 | Hết hoàn toàn lỗi fake PNG, jump cut và lip-flap; trừ 2 điểm nhẹ cho việc lặp cặp góc máy `s15–s16` / `s19–s20`. |
| Đúng thời đại, đúng vật | 15 / 15 | Tư liệu CGI, MPIA Heidelberg, AGU 2026, tàu Roman 3D và bản đồ New Norcia đều chính xác. |
| Giọng đọc đúng | 10 / 10 | Tự nhiên, rõ ràng, đúng toàn bộ từ điển phát âm đã duyệt. |
| **Tổng** | **97 / 100** | **0 lỗi nặng, 1 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 97; LỖI NẶNG: 0
