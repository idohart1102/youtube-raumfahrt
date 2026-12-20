# Báo cáo qc-chapter: E012, chương ch04 „Beweise, die verglühen“

**Cách chấm:** em không phát được video hay tiếng. Em đã đọc đủ 8 tờ khung hình (mỗi giây 1 khung), bản chép lời Whisper có mốc giây, và số đo tiếng. Khung lấy ở đầu mỗi giây, nên cảnh hay lóe sáng ngắn hơn 1 giây có thể không thấy.

Mọi khoảng cách tính bằng px là em ước trên tờ khung thu nhỏ, chưa đo trên khung gốc. Em chỉ được chạy ffprobe, mà ffprobe không trích được khung hình.

## Bản đồ cảnh (theo tờ khung)
| Giây | Hình | Lời (bản chép) |
|---|---|---|
| 0–5 | Starliner cập ISS, có hiệu ứng nhòe chuyển động; tên chương hiện ở giây 0–2 | Flugzeug / Prüfstand |
| 6–10 | Cẩu khoang người lái trong nhà xưởng, thấy rõ tấm chắn nhiệt ở đáy | „Servicemodul hat keinen Hitzeschild“ |
| 11–16 | Minh họa 3D: khoang người lái tách ra, khoang phục vụ cháy | trennt sich … verglüht |
| 17–22 | Phim camera hồng ngoại bám một đốm sáng, có lớp số liệu HUD | „kann niemand ausbauen … am Boden nachstellen“ |
| 23–29 | Starliner cập trạm, nền Trái Đất | Calypso bleibt angedockt |
| 30–35 | Nền gần như đen, một chấm tàu nhỏ có đèn đỏ/xanh | „28 kleine Steuertriebwerke“ |
| 36–40 | Nhấc khoang người lái khỏi khoang phục vụ trong nhà xưởng | 12 Triebwerke an der Kapsel |
| 41–46 | Thử thoát hiểm trên bệ ở White Sands | 20 große Triebwerke |
| 47–52 | Cận cảnh khoang phục vụ, thấy cái hộp „Doghouse“ | Kästen |
| 53–56 | Hộp „Doghouse“ mở ra, thấy cụm vòi phun | Doghouses, Hundehütten |
| 57–60 | Bãi trắng White Sands, xe tải, xa xa có khoang tàu đã đáp | White Sands, Prüfstand |
| 61–67 | Bệ thử nhìn từ dưới lên, bắt đầu khai hỏa ở giây 65 | Prüfstand / Impulsfolge |
| 68–71 | Lóe sáng xanh lục, không nhận ra là vật gì | Hunderte Zündimpulse |
| 72–73 | Bệ thử (cùng đoạn phim) | |
| 74–78 | Williams và đồng đội trong ISS | Wilmore und Williams warten |
| 79–85 | Bệ thử (cùng đoạn phim) | In der Wüste … Schub bricht ein |
| 86–93 | Cận khoang Starliner trong nhà xưởng | Ursache … Hundehütte |

## Bảng lỗi
| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 0–2 s | **nặng** | **LỖI NẶNG v5.9 (a):** chữ cuối của tên chương („verglühen“) có vẻ chạm hoặc sát mép trái vỏ khoang Starliner. Ước trên tờ khung, chữ kết thúc khoảng x≈218/480, mép khoang khoảng x≈210–220. | Đo lại trên khung gốc. Nếu chạm thì dời tên chương sang vùng tối bên trái (lên trên hoặc sang trái), hoặc đẩy khung hình cho khoang tàu lệch phải, cách chữ ít nhất 40 px. |
| 11–16 s | **nặng** | **LỖI NẶNG v5.9 (c):** chủ thể minh họa (khoang phục vụ đang cháy cùng mảnh vỡ) sát đáy. Em ước còn khoảng 130–160 px, dưới mức tối thiểu 180 px. | Thu nhỏ hoặc dời cụm khoang phục vụ lên trên, để mép dưới cả mảnh vỡ cách đáy ít nhất 180 px. Làm xong cho máy đo lại. |
| 17–22 s | nhẹ | Hình không khớp lời và sai thời điểm. Đây là phim hồng ngoại bám đốm sáng (độ cao khoảng 4.271 MSL), có vẻ là khoang tàu hạ xuống ở White Sands tháng 9/2024. Nó nằm dưới thanh „Juni–Juli 2024“ và ngay sau câu „verglüht“, nên người xem dễ hiểu nhầm đó là khoang phục vụ đang cháy. Lời ở đây là „am Boden nachstellen“. | Đổi sang hình kỹ sư hoặc phòng thử ở mặt đất (WSTF), hoặc kéo dài minh họa ở giây 11–16 phủ hết câu „kann niemand ausbauen“. |
| 17–22 s | nhẹ | Chữ HUD của phim gốc (giờ, „ARR4,271 MSL“, FOCUS…) nằm dưới logo R. Lớp chữ HUD cũng chiếm phần lớn khung. Ở mép trên có dòng số bị cắt dở. | Phóng to và cắt khung để bỏ cột HUD bên phải và dải trên. Nếu không được thì thay đoạn phim (cùng hướng sửa với dòng trên). |
| 30–35 s | nhẹ | Khoảng 6 s khung gần như đen, chỉ có một chấm tàu nhỏ. Lời nói „28 kleine Steuertriebwerke“ mà hình không cho thấy vòi phun nào. Cảnh nhòe/không rõ chủ thể dài quá trần 4 s. | Thay bằng cận cảnh khoang phục vụ hoặc cụm hộp vòi phun, hoặc ảnh thật có máy đẩy vào các vòi phun RCS. |
| 6–10 s | nhẹ | Câu „Servicemodul hat keinen Hitzeschild“ đi với hình tấm chắn nhiệt to của khoang người lái. Hình nói gần như ngược lời. | Đổi sang hình khoang phục vụ (không có tấm chắn nhiệt), hoặc dời cảnh này sang câu „trennt sich von der Kapsel“. |
| 68–71 s | nhẹ | Lóe sáng xanh lục khoảng 4 s, không nhận ra chủ thể là gì. | Bỏ cảnh này, kéo dài đoạn bệ thử hoặc chèn hình khác của buổi thử WSTF. |
| 61–67 / 72–73 / 79–85 s | nhẹ | Cùng một đoạn phim bệ thử dùng 3 lần trong khoảng 25 s. Hình lặp và chùng. | Giữ một lần dài, các chỗ còn lại thay bằng phim thử khác hoặc cận cảnh bộ phận đã tháo ra. |
| 57–60 s | nhẹ | Hình White Sands có khoang tàu đã đáp kèm xe cứu hộ. Đó là sự kiện tháng 9, xuất hiện sớm trong mạch kể Juni–Juli. Hình đứng thay yếu, dễ lộ trước diễn biến sau. | Cắt khung bỏ khoang tàu, hoặc đổi sang toàn cảnh khu thử WSTF. |
| 93 s | cần kiểm tra | Ở khung cuối, mép phải dưới có vẻ ghi „Juli 2026“ và có chữ lạ „OD“. Tờ khung quá nhòe nên em không khẳng định được. | Mở khung gốc giây 93: kiểm chữ của thanh dòng thời gian, xem có watermark của phim nguồn không. |

## Âm thanh
- Số đo: −14,4 LUFS, LRA 2,7 LU, đỉnh thật −1,6 dBFS. Không vượt ngưỡng.
- Đoạn im 92,5–93,6 s là phần nghỉ cuối chương, hợp lý.
- Chương này không có tiếng gốc.
- **Không kiểm được bằng tờ khung hay bản chép:**
  - nhạc có lấn giọng không;
  - nhạc có tắt trước cú lật [RẼ] ở khoảng 56,7 s không;
  - mức SFX ở cảnh minh họa cháy và cảnh khai hỏa bệ thử.

## Chữ trên hình
- Tên chương chỉ ghi tên, không có „KAPITEL“ hay số chương.
- Thanh dòng thời gian „Juni 2024 → Juli 2024“ mảnh, đúng mốc, đặt sát đáy.
- Không có chú thích hay thẻ thông tin nào, khớp với kế hoạch.
- Không thấy nhãn Symbolbild, nhãn báo AI hay chữ nguồn.
- Logo R có mặt ở mọi khung đã xem.

## Thời đại / vật
- Không thấy vật hiện đại lọt vào cảnh cũ, cũng không thấy tàu khác.
- Lệch thời điểm ở giây 17–22 và 57–60 (phim tháng 9) đã ghi ở bảng lỗi.
- Minh họa ở giây 11–16 là ảnh 3D render, không thấy dấu hiệu vẽ bằng SVG hay hình phẳng.

## Giọng (theo bản chép lời)
- Đủ 17 câu, đúng thứ tự kịch bản. Không thấy nuốt câu hay lặp chữ.
- Số đọc đúng: 28, zwölf, 20, 18-mal.
- „Kalypso“ và „Dog Houses“ chỉ là cách Whisper viết, hai tên đều có trong danh sách đã duyệt.
- Độ thật và âm sắc giọng: không kiểm được bằng bản chép.

## Tỉ lệ tư liệu thật
Chỉ có minh họa ở giây 11–16 (khoảng 6 s) không tính. Phần tư liệu thật khoảng 90%, dù trừ thêm cảnh tối ở giây 30–35 vẫn trên sàn 65%. Đạt.

## Điểm
| Mục | Điểm |
|---|---|
| Hình khớp lời | 16/25 |
| Âm thanh (phần lớn không kiểm được, chấm dè dặt) | 16/20 |
| Chữ trên hình (2 lỗi nặng v5.9 + HUD dưới logo) | 4/15 |
| Chuyển động, điểm cắt, rác tư liệu | 10/15 |
| Đúng thời đại, đúng vật | 12/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **67/100** |

Hai lỗi nặng đều dựa trên số đo ước từ tờ khung. Nếu đo trên khung gốc thấy cả hai đều nằm trong luật thì chương chỉ còn lỗi nhẹ.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 67; LỖI NẶNG: 2
