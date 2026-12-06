# QC vòng 1: đề xuất thumbnail CTR
**Phán: PHẢI SỬA** (66/100)

Đếm lại thì các con số ở mục 2 khớp hết. Hướng chẩn đoán cũng đúng: hai bản cũ thiếu từ khóa chủ đề và thiếu chủ thể rõ. Vấn đề là luật viết ra chặt hơn, và khác với cái đã đo. Thêm nữa, mẫu được khuyên (mẫu 1) phạm luật xoay vòng 3.4.

## Lỗi phải sửa
1. **R1 khác với biến đã đo (mục 0, 2, 4 R1).**
   - Phép thử ở mục 2 dùng "HOẶC": chữ nêu chủ đề, **hoặc** chữ chỉ gợi ý mà chủ thể nhận ra được. R1 lại bắt "VÀ": (a) có từ khóa **và** (b) chủ thể nhận ra.
   - Đếm theo đúng R1 (chu_neu_chu_de = Y **và** chu_the_1s = Y) thì thắng chỉ được **22/41 (54%)**, thua **6/20 (30%)**. Kiểm định Fisher cho p khoảng 0,07-0,10, tức là không có ý nghĩa thống kê.
   - Theo R1, **19/41 video thắng sẽ trượt**, trong đó có các video lớn nhất: „KI“ (AI) 400K, „WAR ER ZU RETTEN?“ (có cứu được anh ấy không?) 373K, „IN DEN TOD GESCHICKT“ (bị đưa vào chỗ chết) 338K, „Tödliches Geheimprojekt“ (dự án bí mật chết người) 334K, „FAKE“ (giả) 322K.
   - Mẫu 2 cũng trượt R1(b) theo chính bảng mục 7, vì chủ thể chỉ "gần đạt".
   - **Sửa**: hoặc viết R1 đúng như biến đã đo (HOẶC), hoặc giữ "VÀ" nhưng ghi đúng số 54% so với 30%, bỏ con số "98%" ra khỏi phần căn cứ của R1.
2. **Người mã hoá không mù, và biến chính được ghép sau khi đã xem dữ liệu.** R1 thành luật **bắt buộc** chỉ dựa trên ô "nhận ra trong 1 giây" do chính người làm tự chấm.
   - **Sửa**: cho một mô hình thứ hai (GPT 6.2 sol hoặc Gemini) mã hoá lại 61 ảnh thắng và thua, không cho biết nhóm, số view, tiêu đề. Báo mức trùng khớp (kappa).
   - Nếu chưa làm, R1 chỉ được ở mức thí nghiệm khai báo theo hiến pháp Điều 6, chưa bắt buộc.
3. **Mô tả cách lấy mẫu sai với dữ liệu (mục 1).**
   - Mục 1 ghi "kênh dưới 300.000 người theo dõi", nhưng nhóm thắng có ARTEde (2,8M), tagesschau (2,3M), ZDFinfo (808K), ntv (439K).
   - Nhóm thắng còn trộn đề ngoài ngách: máy bay Learjet/Boeing, máy kéo, tàu Gustloff.
   - **Sửa**: ghi đúng cách lọc thực tế. Thêm một lượt tính lại sau khi bỏ 4 đài lớn, để biết các con số có đổi không.
4. **R6 (con số không đứng một mình) có căn cứ yếu và va với luật hiện hành.**
   - Nhóm thua bị tính là "có con số" ở cả tên sản phẩm: „RAPTOR 3“ (2 lần) và „TEIL 3“ (phần 3). Bỏ 3 ô này thì thua còn 6/20 (30%), so với thắng 8/41 (20%), gần như không còn khác biệt.
   - Nhóm thắng có „3.200 MEGAPIXEL“ (150K), một con số đứng một mình.
   - R6 còn va với biến thể C ("con số lớn", mục 3.4), mục 3.2 (đồ họa khi chính con số là câu chuyện) và mục 2.3 ("cảm xúc hoặc con số").
   - **Sửa**: hạ R6 xuống mức khuyến nghị và viết lại cho khớp với biến thể C.
5. **Luật xoay vòng 3.4.**
   - `docs/kho.md` ghi E001 và E002 **cùng kênh raumzeugen**. Mục 3.4 bắt "cả 2 phương án phải khác biến thể tập ngay trước cùng kênh". Mẫu 1 là biến thể A, trùng E001 (A), nên **không được trình**, càng không được đứng ở vị trí khuyên.
   - Mẫu 2 bị xếp vào "C cảnh/dữ liệu", nhưng C là "sơ đồ, quỹ đạo, con số lớn". Ảnh cầu lửa không phải C mà gần A hơn, nên có thể cả 2 mẫu đều phạm.
   - **Sửa**: xếp lại biến thể cho đúng định nghĩa. MrBeast quyết trước khi trình Sếp.
6. **Sự thật của mẫu 2: chữ „IM ALL“ (trong vũ trụ) đặt trên hình đứng thay chưa rõ là vụ nổ nào.**
   - Mục 7 chỉ ghi "F01 giây 1265, loạt Fishbowl". Mấy vụ Fishbowl có vệt khói tên lửa nổ dưới 100 km: Bluegill Triple Prime khoảng 50 km, Kingfish khoảng 97 km, Tightrope khoảng 21 km.
   - Phim "High Altitude Weapons Effects" có thể còn gồm Teak/Orange năm 1958. Nếu đúng thế thì cả câu "1962" trong mô tả nguồn cũng sai.
   - „IM ALL“ là câu khẳng định nơi xảy ra của cái đang thấy trên hình, nên va mục 3.2 (hình đứng thay không được để chữ khẳng định).
   - **Sửa**: ghi rõ tên vụ nổ và độ cao vào `footage.yaml` / `facts.md`. Nếu dưới 100 km thì đổi khung hình hoặc đổi chữ.
7. **Danh sách chỗ phải sửa còn thiếu, và mâu thuẫn với câu "skill `tao-thumbnail` không sửa".**
   - R1 ghi "(chưa có)", nhưng mục 3.1 điểm 7 và 5.6 đã có phép thử cỡ nhỏ. Phải sửa hai chỗ đó, không thêm một điểm 0 trùng lặp.
   - R3 kéo theo mục 2.4 điểm 6 (đang ghi "giới hạn 4 từ"). Còn phải nói rõ thumbnail dùng câu nói thật (3.1 điểm 8) có phải đạt R1(a) không.
   - R4 kéo theo: bảng ở mục 2.3, câu "con số trên nhãn thời điểm" (2.3), mục 5.3, `docs/bo-ao.md` dòng 10, skill `tao-thumbnail` dòng 118/129/151, `render_thumb.py` và `status.py thumb-offer`.
   - R7 đổi quy trình làm, nên skill bắt buộc phải sửa.
   - **Sửa**: thêm một mục "chỗ phải sửa đồng bộ" liệt kê đủ các nơi trên.
8. **M2 và M9 có lỗ hổng.**
   - (a) `topic_keywords` do chính người làm thumbnail khai, nên M2 tự đạt. Danh sách của E002 có cả „Atomblitz“ (chớp hạt nhân), một từ ghép tự đặt, không phải từ phổ thông.
   - (b) M9: mô hình đọc được chữ trên ảnh thì sẽ đạt mọi bản có từ khóa. Như vậy M9 gần như trùng M2 và không kiểm được R1(b).
   - (c) Tên file làm lộ đáp án (`mau-1d-atombombe-…`).
   - **Sửa**: `topic_keywords` chốt ở bước `dong-goi` giai đoạn 1, từ phiếu lời hứa, trước khi làm thumbnail. M9 gửi file tên trung tính, bỏ metadata, và thêm một lượt hỏi "chủ thể là gì" trên bản đã làm mờ chữ. Ghi rõ mô hình thứ hai là mô hình nào và thế nào là đạt.

## Góp ý không bắt buộc
- Luật cấm lặp chữ: bỏ Letzte Stunden (kênh này lặp nơi và năm ở mọi thumbnail) thì thắng 15/35 (43%), thua 6/15 (40%); tính cả ô "~" thì 59% so với 55%. Nên viết là "không tách thắng thua", đừng viết như thể số liệu ủng hộ việc lặp.
- So sánh sạch nhất là 6 kênh có cả thắng lẫn thua: 19/20 so với 14/20, p khoảng 0,09 hai phía. Nên ghi p cho mọi dòng và nói rõ đã thử khoảng 10 đặc điểm cùng lúc.
- `fQi31mhnGpg` là video của tagesschau (dòng 68 trong dữ liệu), không phải video của kênh mình. Nên nói rõ điểm vidIQ chỉ so được với nhau trong cùng một lượt chấm.
- „ATOMBOMBE“ (bom nguyên tử) cho đầu đạn nhiệt hạch W49 là cách nói phổ thông, chấp nhận được. Mục 7 viết "phóng ngày 9/7" thì nên thống nhất theo giờ Hawaii (8/7, 23 giờ) như luật 3.1 điểm 5.
- Cách đo: E001-E002 làm mốc so sánh chỉ có 2 tập và lệch đề tài, yếu. Nên lấy kết quả Test & Compare cộng dồn qua nhiều tập làm bằng chứng chính. Kênh mới dễ không đủ lượt hiển thị để YouTube kết luận, nên ghi trước sẽ làm gì khi kết quả "không phân định".

## Kiểm số liệu
| Chỉ số | Đề xuất ghi | Em đếm được |
|---|---|---|
| Số mẫu W / L / M | 41 / 20 / 10 | 41 / 20 / 10 (W 27 kênh, L 6 kênh) |
| Đạt phép thử 1 giây (định nghĩa HOẶC) | 40 (98%) / 14 (70%) | 40/41 / 14/20 ✔ (Fisher một phía p ≈ 0,004) |
| Cùng 6 kênh | 19/20 so với 14/20 | ✔ (p ≈ 0,09 hai phía) |
| **Đạt R1 đúng như chữ viết (Y và Y)** | (không ghi) | **22/41 (54%) / 6/20 (30%)** |
| Chủ thể nhận ra | 34 (83%) / 11 (55%) | ✔ |
| Chữ tự nêu chủ đề | 28 (68%) / 10 (50%) | ✔ (tính cả "Y(hình)") |
| Chữ hoàn toàn không nêu chủ đề | 1 / 4 | ✔ |
| 1-5 chữ | 31 (76%) / 13 (65%) | ✔ |
| Từ 7 chữ trở lên | 6 / 4 | ✔ |
| Trung vị số chữ | 4 / 4,5 | ✔ |
| Lặp từ khóa tiêu đề | 21 (51%) / 8 (40%) | ✔ (tính cả "~": 59% / 55%) |
| Có con số | 8 (20%) / 9 (45%) | ✔, nhưng bỏ "Raptor 3"/"Teil 3" thì L còn 6 (30%) |
| Chữ màu nóng | 33 (80%) / 19 (95%) | ✔ |
| Ảnh AI hoặc dựng | 17 (41%) / 7 (35%) | ✔ (tính cả "?(dựng)": 18 / 8) |

## Nhận xét 4 ảnh (phép thử 1 giây em tự làm, che tiêu đề)
- **Mẫu 1 „ATOMBOMBE / 400 KM HOCH“ (bom nguyên tử / cao 400 km)**: **Đạt.** Em hiểu ngay là "tên lửa mang bom hạt nhân lên cao". Ở cỡ nhỏ, khối lửa dễ đọc thành vụ nổ hơn là tên lửa, nhưng chữ bù lại được.
  - Lỗi hình: chữ „H“ cuối của „HOCH“ chạm vào thân tên lửa (chữ đè chủ thể); có một chấm bụi đen ở khoảng (828, 390); ảnh nguồn cao 442 px bị phóng to nên mềm.
  - Không có mép cứng, góc dưới phải trống. **Hơn PA1 cũ rõ ràng.** Nhưng đang phạm luật 3.4 (lỗi 5).
- **Mẫu 2 „ATOMBLITZ / IM ALL“ (chớp hạt nhân / trong vũ trụ)**: **Đạt nhờ chữ, chủ thể trượt.** Đĩa trắng bị mép trên cắt, ở cỡ nhỏ trông như Mặt Trăng hoặc đèn rọi. Khoảng 39% khung tối và trống, ảnh nhòe. Tính trung thực của chữ „IM ALL“ chưa kiểm được (lỗi 6). **Không hơn PA2 rõ ràng** (81 so với 80, cả hai đều là khối sáng không rõ hình dạng).
- **PA1 cũ „1.450 KM / ZU SEHEN“ (nhìn thấy từ cách 1.450 km)**: **Trượt.** Mây với vệt tối, không có từ nào chỉ chủ đề. Ô Mono kiểu slide.
- **PA2 cũ „90× / HIROSHIMA“ (gấp 90 lần Hiroshima)**: **Gần đạt về chữ, trượt về chủ thể.** „Hiroshima“ là tên riêng nổi tiếng, nên theo chính R1(a) của đề xuất thì phần chữ đạt; ghi "chỉ gợi ý" là chấm hơi gắt. Vòm sáng mờ thì không nhận ra được.
