# Báo cáo qc-chapter, E012 chương ch04 „Beweise, die verglühen“ (93,8 s)

**Cách chấm:** em không phát được video hay tiếng. Em đã đọc hết 8 tờ khung hình (mỗi giây 1 khung), bản chép lời Whisper và số đo tiếng. Cảnh hoặc chi tiết ngắn hơn 1 giây thì em không thấy được. Phần trộn âm (nhạc so với giọng, SFX) không tách được từ một con số LUFS tổng, nên em ghi là **không kiểm được bằng tờ khung hay bản chép**. Em chỉ dùng tờ khung và bản chép; không chạy thêm lệnh nào, kể cả ffprobe.

## Các cảnh theo mốc giây
| Mốc | Hình | Lời |
|---|---|---|
| 0–6 | Atlas V và Starliner trên bệ phóng, tên chương 0–2 s | „Bei einem Flugzeug würden Techniker … ausbauen … Prüfstand“ |
| 6–11 | Mép Trái Đất nhìn từ cửa sổ tàu | „Servicemodul hat keinen Hitzeschild“ |
| 11–23 | Phim hồng ngoại bám theo vật thể lúc vào khí quyển, chữ HUD dày đặc | „verglüht … samt allen defekten Teilen / am Boden nachstellen“ |
| 23–30 | Cận cảnh Starliner đang neo ở ISS | „Calypso bleibt den Sommer über angedockt“: khớp |
| 30–34 | Nền tối, Starliner rất nhỏ ở xa | „28 kleine Steuertriebwerke“ |
| 34–41 | Nhà xưởng, cẩu khoang lên mô-đun dịch vụ | „Zwölf weitere sitzen an der Kapsel“: khớp |
| 41–47 | Thử nóng mô-đun dịch vụ ở White Sands (năm 2019, hình đứng thay) | „20 große Triebwerke“ |
| 47–53 | Khoang trong nhà xưởng, có thợ | „Düsen gebündelt in Kästen“ |
| 53–58 | Cận cảnh một hộp động cơ (doghouse) | „Doghouses, Hundehütten“: khớp |
| 58–61 | Ban đêm, thợ thu hồi khoang Calypso đã đáp ở White Sands | „White Sands … spannen Techniker ein … Flugtriebwerk in einen Prüfstand“ |
| 61–68, 72–74, 79–86 | Thử nóng nhìn từ dưới mô-đun dịch vụ (s265 / s265c / s312 / s012) | „feuern … Impulsfolge“, „Schub bricht ein“ |
| 68–72 | Ống kính mắt cá lóa nắng, góc phải trên có logo „NASA +LIVE“ | „beim Anflug auf die Station“ |
| 74–79 | Trong ISS: Williams và hai nam phi hành gia (một người hói, nhìn từ sau, nhiều khả năng là Wilmore; em không chắc người kia) | „Wilmore und Williams warten“: khớp |
| 86–93,8 | Cận cảnh khoang Starliner trong nhà xưởng | „Ursache steckt … in der Hundehütte“ |

**Phần đạt:**
- Tên chương chỉ có tên, không có „KAPITEL“ hay số, đọc được.
- Thanh dòng thời gian „Juni 2024 ——— Juli 2024“ mảnh, đúng mốc yêu cầu.
- Không có thẻ thông tin hay chú thích, đúng như danh sách.
- Không có nhãn Symbolbild, không có nhãn AI, không có SVG hay đồ họa phẳng.
- Gần như toàn bộ là tư liệu thật, vượt sàn riêng 65%.
- Logo R thấy được ở mọi khung, trừ 68–72 (xem bảng).

## Bảng lỗi
| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 58–61 (s313) | **nặng** | Câu rẽ then chốt kể đợt thử động cơ ở White Sands mùa hè 2024, nhưng hình là cảnh thu hồi khoang Calypso ban đêm tháng 9/2024. Sai sự kiện. Hình còn lộ trước cảnh Calypso trở về, chuyện chương sau mới kể. | Thay bằng tư liệu White Sands đúng đợt tháng 7/2024 (bệ thử hoặc phòng thử). Không có thì dùng hình bệ thử động cơ hay kỹ thuật viên ở bệ thử, khai stand_in, không gắn nhãn. |
| 58–61 (s313) | **nặng** | LỖI NẶNG v5.9: thanh chương và mốc „Juni/Juli 2024“ đè lên vỏ khoang và giá thu hồi ở mép đáy. | Đổi hình như trên. Nếu giữ thì đẩy khung lên để chủ thể cách đáy ít nhất 180 px. |
| 61–68, 72–74 (s265/s312) | **nặng** | LỖI NẶNG v5.9: chữ kỹ thuật của phim nguồn còn lộ trong dải 40 px sát đáy, dưới thanh chương. Thấy rõ nhất ở giây 65, mờ hơn ở 66–67. | Phóng to khoảng 8–10% và dời vùng cắt lên để cắt bỏ hẳn dòng chữ. Giữ trọn mô-đun dịch vụ và luồng phụt. |
| 79–86 (s265c/s012) | **nặng** | LỖI NẶNG v5.9: cùng loại chữ nguồn sót ở mép đáy, nhìn ra ở 81–85. Ở 41–47 tờ khung không thấy chữ; em không khẳng định có hay không. | Phóng cắt như trên, hoặc đổi sang góc thử không có chữ. |
| 68–72 | **nặng** | Logo truyền hình bên khác („NASA +LIVE“) nằm ngay vị trí logo R, làm logo R lẫn hoặc khó thấy. Đây là rác tư liệu, coi như chữ nguồn trên hình. | Đổi sang bản sạch không có logo, hoặc phóng cắt bỏ góc đó, rồi đặt lại logo R. |
| 0–6 (s001) | nhẹ | Lời nói kỹ thuật viên tháo động cơ máy bay đưa lên bệ thử, hình là tên lửa trên bệ phóng. Sai loại thao tác. | Dùng tư liệu thật cảnh tháo hoặc thử động cơ máy bay trên bệ thử, khai stand_in, không gắn nhãn. Tên chương đặt trên cảnh đó, hoặc giữ tên chương trên cảnh bệ phóng 0–2,5 s rồi cắt. |
| 11–23 | nhẹ | Phim hồng ngoại có chữ HUD (giờ, MSL, FOCUS, FOV, CI, HDR) ở hai góc trên và vòng ngắm góc dưới trái. Chữ HUD nằm ngay dưới logo R, mà luật cấm chữ tư liệu dưới logo. Cảnh dài khoảng 12 s, sát trần. Clip là đợt vào khí quyển tháng 9/2024, không phải mô-đun dịch vụ đang cháy. | Phóng cắt bỏ góc HUD, ít nhất góc phải trên. Rút cảnh còn khoảng 7–8 s, chèn một cảnh khác cho câu „am Boden nachstellen“ (17–22,5). |
| 6–11 | nhẹ | Câu nói mô-đun dịch vụ không có tấm chắn nhiệt, hình chỉ là mép Trái Đất, không thấy mô-đun. | Dùng hình mô-đun dịch vụ hoặc cảnh tách mô-đun. |
| 30–34 | nhẹ | Starliner chỉ là một chấm sáng nhỏ trong lúc lời kể 28 động cơ nhỏ. Không thấy chi tiết. | Dùng cận cảnh mô-đun dịch vụ có cụm động cơ. |
| 47–53 | nhẹ | Lời nói „Kästen, die außen am Modul hervorstehen“, nhưng khung chỉ rõ khoang. Không thấy hộp doghouse. | Dời cảnh doghouse (53–58) sớm về khoảng 48 s, hoặc phóng vào vùng mô-đun dịch vụ. |
| 53–58 | nhẹ | Dải đen dọc hai mép (viền 4:3 chưa cắt). | Phóng cho kín khung 16:9 hoặc cắt viền. |
| 61–68 / 72–74 / 79–86 | nhẹ | Cùng một góc máy thử nóng dùng 3 lần trong chương, đã ghi trùng với s265c. Lời ở 56–74 tả một động cơ đơn kẹp trong bệ thử năm 2024; hình là cả mô-đun năm 2019 đặt dưới câu khẳng định cụ thể. Hình đứng thay ở đây còn yếu. | Giữ tối đa 1 lần cảnh này. Thay các lần còn lại bằng tư liệu bệ thử động cơ đơn hoặc hình phòng điều khiển thử. |
| 86–93,8 | nhẹ | Câu kết chương nói „in der Hundehütte“, hình là khoang chở người. Có vẻ cùng cảnh nhà xưởng với 47–53, tức lặp vật. | Kết bằng cận cảnh doghouse (góc khác với 53–58) hoặc cận cảnh van. |
| Cả chương | không kiểu | Âm thanh: độ to −14,4 LUFS, LRA 2,7 LU, đỉnh −1,6 dBTP. Im lặng 92,5–93,6 s là khoảng nghỉ cuối chương, hợp lý. Chương không có tiếng gốc. Nhạc so với giọng và SFX **không kiểm được bằng tờ khung hay bản chép**. | Kiểm bằng tai hoặc tách stem ở vòng sau. |
| Cả chương | không lỗi | Giọng: bản chép khớp kịch bản từng câu, không thấy nuốt chữ hay lặp chữ. „Kalypso“, „Dog Houses“, „18 Mal“ chỉ là cách Whisper viết; Calypso và Doghouses đã có trong sổ duyệt cách đọc. Độ tự nhiên của giọng không kiểm được bằng bản chép. | — |

## Điểm (docs/qc-checklist.md, mục Chương)
| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 14/25 |
| Âm thanh (phần lớn không kiểm được, không thấy dấu hiệu lỗi) | 16/20 |
| Chữ trên hình (chữ nguồn ở dải 40 px đáy, thanh chương đè khoang) | 7/15 |
| Chuyển động, điểm cắt, rác tư liệu (logo NASA LIVE, HUD, viền đen, lặp clip) | 5/15 |
| Đúng thời đại, đúng vật (tư liệu tháng 9/2024 trong chương tháng 6–7) | 10/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **61/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 61; LỖI NẶNG: 5
