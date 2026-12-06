# Đề xuất thumbnail CTR cao theo mẫu thắng cùng ngách (2026-12-06, bản 2 sau QC vòng 1)
**Trạng thái**: Sếp đã chốt 3 điểm, hiệu lực ngay cho mọi tập. 3 điểm này đã ghi vào `docs/title-thumbnail-rules.md` (v5.2) và skill `tao-thumbnail`:
- phép thử 1 giây;
- chữ tối đa 6 từ, được dùng từ khóa chủ đề dù tiêu đề đã có;
- bỏ ô ngày giờ chữ Mono.

Mọi điểm khác trong file này **vẫn chỉ là đề xuất** (màu, con số, bảng kiểm M1-M9, quy trình). MrBeast giao việc này sau khi Sếp xem 13 thumbnail viral cùng ngách và nhận xét 2 phương án tập 2 chưa đạt.

Tệp đi kèm (`research/thumbnail-ctr-2026-12-06/`):
- `dataset.md`: 71 thumbnail đã mã hoá, chữ trên ảnh kèm nghĩa tiếng Việt. Bản máy đọc là `ma-hoa.tsv`.
- `render_mau.py`: dựng 2 mẫu, có ghi các bản nháp đã thử.
- Ảnh mẫu, ảnh cũ, tờ kiểm: ở máy, không đưa lên Git (luật cứng 9).
- QC: `research/thumbnail-ctr-qc-rN.md`.

## 0. Tóm tắt
1. **Chủ thể nhận ra ngay, cộng chữ cho biết chủ đề, là thứ tách thắng và thua rõ nhất.**
   - Đạt theo định nghĩa rộng (chữ tự nêu chủ đề, **hoặc** chữ chỉ gợi ý nhưng chủ thể nhận ra được): thắng 40/41 (98%), thua 14/20 (70%), p ≈ 0,004.
   - Riêng việc chủ thể nhận ra được: thắng 83%, thua 55%, p ≈ 0,03.
   - Đạt theo đúng câu chữ Sếp duyệt (biết chủ đề **và** chủ thể nhận ra ngay): thắng 54%, thua 30%. Chênh lệch theo cùng hướng nhưng chưa có ý nghĩa thống kê (p ≈ 0,1).
2. **Hai phương án cũ của tập 2 đều trượt phép thử 1 giây**, dù vidIQ chấm 87 và 80.
   - „1.450 KM ZU SEHEN“ (nhìn thấy từ cách 1.450 km) trên nền mây: không có từ chủ đề, không có chủ thể.
   - „90× HIROSHIMA“ (gấp 90 lần Hiroshima): chữ gợi ý hạt nhân, nhưng vòm sáng mờ không nhận ra là gì.
3. **Luật cấm lặp chữ tiêu đề không giúp gì** (lặp: thắng 51%, thua 40%, p ≈ 0,4). Hai nhóm không khác nhau; Sếp đã bỏ phần cấm cho từ khóa chủ đề.
4. **Ô ngày giờ Mono**: không thumbnail nào trong 71 mẫu có. Sếp đã bỏ.
5. **Không nên nới màu cam, vàng.** Chữ màu nóng là chuẩn chung của ngách (thắng 80%, thua 95%), không tách thắng thua, và cam, vàng là màu của Sternenakte và Tiefe & Ferne. Đề xuất giữ màu bộ áo.
6. **Con số không phải yếu tố thắng** (thắng 20%, thua 30% sau khi bỏ tên sản phẩm như „Raptor 3“). Đề xuất chỉ ở mức khuyến nghị.
7. **2 phương án mới cho tập 2** theo luật v5.2, tư liệu có giấy phép, không có ô ngày giờ. Chấm vidIQ cùng chỗ gắn, cùng tiêu đề:

   | Phương án | Chữ (nghĩa) | Hình | vidIQ |
   |---|---|---|---|
   | Mẫu 1 | „ATOMBOMBE / 400 KM HOCH“ (bom nguyên tử / cao 400 km) | Tên lửa Thor phóng ban đêm 1962 | **94** |
   | Mẫu 2 | „ATOMBOMBE / STRAHLUNG UM DIE ERDE“ (bom nguyên tử / bức xạ quanh Trái Đất) | Trái Đất và vành đai bức xạ, minh họa NASA | **81** |
   | Cũ PA1 | „1.450 KM ZU SEHEN“ | Mây | 87 |
   | Cũ PA2 | „90× HIROSHIMA“ | Vòm sáng mờ | 80 |

8. **Giới hạn**: tương quan, một người mã hoá và không mù, thử khoảng 10 đặc điểm cùng lúc. CTR thật chỉ đo được sau khi đăng. Đề xuất chạy Test & Compare giữa mẫu 1 và PA1 cũ (mục 8).

## 1. Dữ liệu và cách làm
- **Nguồn**: vidIQ. Lúc bắt đầu có 409 credit; dùng khoảng 115 credit tính cả các lượt chấm lại; còn khoảng 294.
  - **Lấy mẫu thắng**: 5 lượt `vidiq_outliers` (language=de, video dài, ≥ 100.000 view, xếp theo breakout).
    - 4 lượt giới hạn kênh dưới 300.000 người theo dõi, từ khóa: Raumfahrt Geschichte Katastrophe; Atombombe Explosion Geschichte; Weltall Raumsonde Astronaut; Unglück Technik Geschichte.
    - Lượt Apollo, Mondlandung, Challenger, Sowjetunion **không giới hạn** cỡ kênh.
  - **Lấy nhóm đối chứng**: 7 lượt `vidiq_channel_videos`. Có đối chứng cho 6 kênh: Letzte Stunden, Mars Chroniken, WELT Space, Planet Neugier, Akte Ernstfall, Tiefe & Ferne. Lượt Sternenakte trả về rỗng.
  - **Xem ảnh**: `vidiq_get_images`.
  - vidIQ chỉ phủ 6 tháng gần nhất với tiếng Đức.
- **Thành phần mẫu thắng** (để đọc số cho đúng):
  - Có 4 đài lớn ngoài giới hạn cỡ kênh: ARTEde 2,8M, tagesschau 2,3M, ZDFinfo 808K, ntv 439K. Ba video của tagesschau, ZDFinfo, ntv lấy từ thư viện mẫu sẵn có; ARTE lấy từ lượt không giới hạn.
  - Có mấy đề **cận ngách**, không phải vũ trụ: tai nạn máy bay (Learjet, Boeing), công ty máy kéo, tàu Gustloff, lũ lụt, tuyết lở. Đây là các đề lịch sử kỹ thuật và thảm họa cùng khán giả.
  - Bỏ 4 đài lớn thì kết quả gần như không đổi (mục 2).
- **Mẫu**:

  | Nhóm | Số lượng | Định nghĩa |
  |---|---|---|
  | Thắng (W) | 41, từ 27 kênh | ≥ 100.000 view, breakout ≥ 1 |
  | Thua (L) | 20, từ 6 kênh | Đối chứng cùng kênh và cùng công thức đồ họa, view dưới khoảng 1/5 video thắng của kênh đó |
  | Tham khảo (M) | 10 | Dưới 100.000 view hoặc breakout dưới 1, không tính vào thống kê |

- **Mã hoá từng thumbnail**: số chữ; chữ có nêu chủ đề không (Y / chỉ nhờ hình / N); có lặp từ khóa của tiêu đề không; chủ thể có nhận ra trong 1 giây ở cỡ nhỏ không; màu chữ; có con số không (không tính năm); có ô nhãn phụ hoặc logo không; ảnh có phải AI hay dựng không.
- **Thống kê**: kiểm định Fisher. Thử khoảng 10 đặc điểm cùng lúc, nên p dưới 0,01 mới nên coi là chắc.

## 2. Kết quả: thắng so với thua

| Đặc điểm | Thắng (41) | Thua (20) | p (2 phía) | Bỏ 4 đài lớn (37 thắng) | Đọc |
|---|---|---|---|---|---|
| **Phép thử 1 giây, định nghĩa rộng** (chữ nêu chủ đề, **hoặc** chữ gợi ý và chủ thể nhận ra) | **40 (98%)** | **14 (70%)** | **0,004** | 36/37 (97%), p 0,006 | Tách rõ nhất |
| **Phép thử 1 giây theo câu chữ Sếp duyệt** (chữ nêu chủ đề **và** chủ thể nhận ra) | 22 (54%) | 6 (30%) | 0,10 | 20/37 (54%), p 0,10 | Cùng hướng, chưa chắc |
| Chủ thể nhận ra trong 1 giây | 34 (83%) | 11 (55%) | 0,03 | 31/37 (84%), p 0,03 | Tách rõ |
| Chữ tự nêu chủ đề, không cần hình | 28 (68%) | 10 (50%) | 0,26 | 25/37, p 0,26 | Cùng hướng, yếu |
| Chữ hoàn toàn không nói chủ đề | 1 (2%) | 4 (20%) | | | |
| 1-6 chữ | 34 (83%) | 16 (80%) | 1,0 | | Ít chữ là chuẩn chung; giới hạn 6 không làm hẹp mẫu thắng |
| Lặp từ khóa của tiêu đề | 21 (51%) | 8 (40%) | 0,43 | 20/37, p 0,41 | Không tách (tính cả ô lặp một phần: 59% và 55%) |
| Con số (không tính năm, bỏ tên sản phẩm „Raptor 3“, „Teil 3“) | 8 (20%) | 6 (30%) | 0,52 | | Không tách |
| Chữ màu nóng (vàng, cam, đỏ) | 33 (80%) | 19 (95%) | | | Chuẩn chung, không tách |
| Ảnh AI hoặc dựng | 17 (41%) | 7 (35%) | | | Ảnh thật vẫn thắng |

Ghi chú:
- **Ô nhãn phụ**: không thumbnail nào có ô ngày giờ Mono. Nhãn nơi và năm chỉ kênh Letzte Stunden dùng, có ở cả 6 video thắng lẫn 4 video thua.
- **Ảnh thật vẫn thắng**: War Stories „DIE HÖLLE 1914“ (địa ngục 1914), ảnh đen trắng thật, 249K view, 7,4x. ARTE „DIE NS-INGENIEURE FÜR DEN MOND“ (các kỹ sư Quốc xã đưa người lên Mặt Trăng), ảnh NASA, 344K. Planet Neugier, khung phim thật, 373K, 10,7x.
- **So sánh sạch nhất** là 6 kênh có cả thắng lẫn thua cùng một công thức. Ở đó, theo định nghĩa rộng: thắng 19/20, thua 14/20, p ≈ 0,09.

Năm điều rút ra:
1. **Cùng một công thức đồ họa vẫn có cả video thắng lẫn thua.** Letzte Stunden 209K so với 1,6K; Tiefe & Ferne 154K so với 10K. Đề tài, thời điểm và kênh chiếm phần lớn.
   - Ví dụ rõ nhất: „SCHLIMMER ALS TITANIC!“ (tệ hơn Titanic) 155K, còn „MEHR TOTE ALS DIE TITANIC“ (chết nhiều hơn Titanic) chỉ 2,7K. Cùng đề tàu Gustloff, cùng một ý.
   - Không được hứa thumbnail mới chắc chắn tăng view.
2. **Neo vào từ ai cũng biết.** Kênh breakout cao nhất trong mẫu: Was Deutschland aufgab, 1,1K người theo dõi, 131K view, 114x, với „1957 / TSCHERNOBYL / 32 JAHRE VERSCHWIEGEN“ (1957 / Chernobyl / 32 năm giấu kín). Thumbnail dùng Tschernobyl dù tiêu đề cũng có.
   - Áp vào tập 2: người xem không biết „Starfish Prime“, nhưng ai cũng hiểu „Atombombe“ (bom nguyên tử).
3. **Thumbnail thua thường dùng chữ văn chương, không nêu chủ đề.**
   - „Für dich nie wieder.“ (với bạn thì không bao giờ nữa), 12K.
   - „Längst verglüht. Dann kam ihr letztes Signal.“ (tưởng đã cháy rụi, rồi tín hiệu cuối của nó tới), 10,7K.
   - „DAS UNNATÜRLICHSTE NATURPHÄNOMEN“ (hiện tượng tự nhiên kỳ lạ nhất), 11,5K.
   - „57 m → 18 m“, 20K.
   - Ngoại lệ duy nhất ở nhóm thắng là Venera của Tiefe & Ferne; kênh này có 3 video khác cùng công thức nhưng thua.
4. **Có những video thắng lớn không có từ chủ đề**: „KI“ (AI) 400K, „WAR ER ZU RETTEN?“ (có cứu được anh ấy không?) 373K, „IN DEN TOD GESCHICKT“ (bị đưa vào chỗ chết) 338K, „FAKE“ (giả) 322K. Ở các video này, chủ thể ảnh rất rõ (tên lửa nổ, máy bay rơi, máy bay ném bom) gánh phần chủ đề.
   - Vì vậy câu chữ Sếp duyệt (chủ đề **và** chủ thể) chặt hơn mức số liệu đòi hỏi. Nhưng nó an toàn cho kênh mới chưa có thương hiệu, và loại đúng kiểu lỗi của E002.
5. **Màu chữ không tách thắng thua.** Giả thuyết nới cho dùng cam, vàng khi nền có lửa không có số liệu đỡ.

## 3. Chẩn đoán 2 phương án cũ của tập 2

| Phương án | Chữ (nghĩa) | Chữ nêu chủ đề | Chủ thể 1 giây | Phép thử 1 giây (v5.2) | vidIQ (chấm lại 2026-12-06) |
|---|---|---|---|---|---|
| PA1 `P1c-1450km.jpg` | „1.450 KM / ZU SEHEN“ (nhìn thấy từ cách 1.450 km) | N | N (mây trắng, vệt tối) | **Trượt** | 87 |
| PA2 `PA2n-maunaloa-hiro.jpg` | „90× / HIROSHIMA“ (gấp 90 lần Hiroshima) | Gần đạt: Hiroshima là tên ai cũng biết, gợi ra hạt nhân | N (vòm sáng mờ) | **Trượt** (vì chủ thể) | 80 |

Cả hai đều có ô „8. JULI 1962 · 23 UHR …“ (8/7/1962, 23 giờ) kiểu slide. vidIQ chấm điểm cao vì nó chỉ đo kỹ thuật (luật 3.1 điểm 6).

## 4. Luật: điều đã chốt và điều còn đề xuất

| # | Điều | Trạng thái |
|---|---|---|
| R1 | **Phép thử 1 giây** (v5.2 mục 3.1 điểm 0): che tiêu đề, chỉ nhìn ảnh và chữ ở cỡ 168×94 vẫn biết chủ đề, và chủ thể nhận ra ngay. Chữ có từ khóa chủ đề người xem phổ thông hiểu; tên mã chuyên môn (Starfish Prime) không được là từ khóa duy nhất. Không dùng nền chỉ có mây hay quầng sáng mờ. | **Sếp chốt 2026-12-06**, đã ghi luật và skill |
| R2 | **Từ khóa chủ đề được trùng tiêu đề**, hoặc dùng từ đồng nghĩa phổ thông hơn (Atomwaffe → Atombombe). Ngoài từ khóa thì không lặp chữ tiêu đề (v5.2 mục 2.3, 3.1 điểm 3). | **Sếp chốt**, đã ghi; máy `check_title.py --topic` |
| R3 | **Chữ tối đa 6 từ**, đếm theo khoảng trắng (v5.2 mục 3.1 điểm 3; Sếp sửa từ 5 thành 6). Giữ cỡ ≥ 110 px, diện tích ≤ 30%. | **Sếp chốt**, đã ghi; `render_thumb.py` và `check_title.py` chặn khi quá 6 từ |
| R4 | **Bỏ ô ngày giờ Mono** (v5.2 mục 3.1 điểm 5). Năm hay ngày cần cho thông điệp thì nằm trong chữ chính. | **Sếp chốt**, đã ghi; `render_thumb.py` chặn spec có `label` |
| R5 | **Màu: giữ bảng màu bộ áo, không nới cam, vàng.** Nền lửa thì dùng chữ trắng cộng xanh băng (mẫu 1 được vidIQ 94); đỏ chỉ cho nguy hiểm, như hiện hành. | Đề xuất (thực chất là giữ nguyên) |
| R6 | **Con số**: khuyến nghị không để con số đứng một mình làm toàn bộ thông điệp, trừ biến thể C khi chủ thể hoặc sơ đồ đã tự nói chủ đề. Không đổi mục 2.3, 3.2, 3.4. | Đề xuất, chỉ khuyến nghị (số liệu không tách) |
| R7 | **Quy trình: chọn chủ thể trước, viết chữ sau.** Hai phương án khác nhau ở chủ thể. | Đã ghi vào skill như một phần của phép thử 1 giây |
| R8 | Bảng ví dụ mục 2.3 viết lại theo R1, R2. | Đã làm trong v5.2 (ví dụ: „BLITZ IN DIE RAKETE“, sét đánh vào tên lửa) |

### 4.1 Những chỗ đã sửa đồng bộ, và chỗ còn lại
- **Đã sửa**:
  - `docs/title-thumbnail-rules.md` v5.2: đầu file, mục 2.3 (gạch đầu dòng và bảng ví dụ), 2.4 điểm 6, 3.1 điểm 0 (mới), 3, 5, 8, mục 5 điểm 3 và 6.
  - Skill `tao-thumbnail`: đầu, bảng mã hoá mẫu, nguyên lý, bước chữ và dựng, bảng đối chiếu dòng 1 và 12, thứ tự cổng, nội dung trình Sếp.
  - Skill `dong-goi` (dòng chữ thumbnail) và mẫu `templates/phieu-loi-hua.md`.
  - `check_title.py`: thêm `--topic`, chặn khi quá 6 từ, chặn khi không có từ khóa chủ đề, chỉ chặn lặp chữ ngoài từ khóa chủ đề.
  - `render_thumb.py`: chặn `label`, chặn khi quá 6 từ, đổi ví dụ trong phần ghi chú đầu file.
- **Còn lại cho MrBeast**: ghi dòng quyết định v5.2 vào `docs/decisions.md` và dòng trạng thái vào `AGENTS.md`. Agent bị chặn quyền sửa hai file này (luật cứng 10).
  - `docs/bo-ao.md` dòng 10 và `card-rules.md` nói về nhãn thời điểm **trong video**, không đổi.
  - `status.py thumb-offer` không vẽ nhãn, không cần sửa.
  - Phép thử cỡ nhỏ cũ (3.1 điểm 7) giữ nguyên làm bước kỹ thuật; điểm 0 là bước nội dung.

## 5. Bảng kiểm máy (đề xuất; M1, M3, M4 một phần đã có trong máy)
Thêm ô `topic_keywords` cho mỗi tập. **Chốt ô này ở `dong-goi` giai đoạn 1** từ `promise.md` (từ khóa của lời hứa), trước khi làm thumbnail, để người làm thumbnail không tự đặt rồi tự đạt (QC vòng 1, lỗi 8a).

| # | Kiểm | Cách đo | Trượt khi | Trạng thái |
|---|---|---|---|---|
| M1 | Số từ | Tách theo khoảng trắng | Hơn 6 từ | **Đã có**: `render_thumb.py`, `check_title.py` |
| M2 | Có từ khóa chủ đề | So với `topic_keywords` đã chốt ở giai đoạn 1 (không phân biệt hoa thường) | Không có từ nào | **Đã có**: `check_title.py --topic`; còn thiếu việc chốt danh sách ở giai đoạn 1 |
| M3 | Không chép tiêu đề | Chữ trùng tiêu đề, trừ từ khóa chủ đề và từ phụ | Có chữ trùng | **Đã có**: `check_title.py` |
| M4 | Không ô ngày giờ | Spec có `label` | Có `label` | **Đã có**: `render_thumb.py` |
| M5 | Cỡ chữ và diện tích | Như hiện hành | Như hiện hành | Như cũ |
| M6 | Màu chữ | Màu nằm trong bảng bộ áo | Màu lạ | Đề xuất |
| M7 | Mảng tối trống (**chỉ cảnh báo**) | Tỷ lệ điểm ảnh độ sáng < 14/255, tính ngoài hộp chữ | Trên 35% thì cảnh báo | Đề xuất. Ngưỡng chưa hiệu chỉnh được: điểm „khoảng trống“ của vidIQ không đi theo tỷ lệ này (nháp có 13% tối vẫn bị 55, bản có 39% tối được 81) |
| M8 | Góc dưới phải trống | Không có điểm ảnh của chữ trong vùng 220×90 | Có chữ | Như cũ |
| M9 | **Phép thử 1 giây bằng mô hình đọc ảnh, không cho xem tiêu đề** | Xem chi tiết dưới bảng | Trượt một trong hai lượt hỏi | Đề xuất |

Chi tiết M9:
- Gửi GPT 6.2 sol (cổng `thumbnail-gpt`) 2 bản, tên file trung tính (`a.jpg`, `b.jpg`), đã bỏ metadata:
  - **(a)** bản 168×94 nguyên vẹn, hỏi: „Video này nói về gì? Một câu, ≤ 10 từ.“
  - **(b)** bản đã làm mờ chữ, hỏi: „Chủ thể chính của ảnh là gì?“
- Gemini 4 Neon High chấm khớp hay không: (a) so với `promise.md`, (b) so với chủ thể đã khai trong phiếu.
- Đạt khi cả (a) và (b) khớp. Lượt (b) kiểm riêng vế „chủ thể nhận ra ngay“, để M9 không trùng với M2.
- Kết quả ghi vào `qa/gates.jsonl`.

## 6. Không nên bắt chước (dù mẫu thắng có dùng)
- **Giật tít sai sự thật**: „SIE GREIFEN SICH AN!“ (chúng đang tấn công!), UFO; „DIE UNGLAUBLICHE WAHRHEIT“ (sự thật khó tin); „EXPLOSION IM WELTRAUM!🚨“ (vụ nổ trong vũ trụ). Phạm luật cứng 7.
- **Mặt người do AI vẽ hoặc dựng**: Letzte Stunden, Akte Ernstfall.
  - Akte Ernstfall còn có „TOD NACH 73 SEKUNDEN“ (chết sau 73 giây), dựng cảnh Challenger nổ bằng AI. Phạm 3.3: cảnh nổ cho đề có người chết, và ảnh AI giả như thật.
- **Hoạt hình Hitler** („ZIEL: BERLIN?“, mục tiêu: Berlin?): cấm theo 3.3.
- **Vòng tròn đỏ, mũi tên, ô zoom** (Planet Neugier, visou): 3.3.
- **Huy hiệu „ECHTES FOTO“, „ECHTE AUFNAHME“** (ảnh thật, cảnh quay thật) và chữ vàng: chữ ký của Tiefe & Ferne.
- **Chữ trắng cộng cam**: chữ ký của Sternenakte và Mars Chroniken.
- **Mặt người dẫn chương trình**: kênh không lộ mặt.
- **Ảnh phim truyện hoặc diễn viên** (WELT Space „SCIENCE-FICTION WIRD REALITÄT!“, khoa học viễn tưởng thành hiện thực): 3.3.
- **Hình đứng thay mà chữ khẳng định nơi hoặc sự kiện**: ví dụ cầu lửa chưa rõ là vụ nổ nào mà ghi „IM ALL“ (trong vũ trụ). Đã loại ở bản mẫu 2 cũ (mục 7). Không dùng bom nấm thả ở đảo Christmas làm hình cho Starfish (luật cứng 3).
- **Câu văn chương không nêu chủ đề** (nhóm thua của Tiefe & Ferne): trượt R1.

## 7. Hai phương án mới cho tập 2 (Starfish Prime), theo luật v5.2
Tiêu đề đã duyệt: „Atomwaffe im All: Was uns Starfish Prime schon 1962 gezeigt hat“ (vũ khí hạt nhân trong vũ trụ: điều Starfish Prime đã cho ta thấy từ năm 1962). Sếp cho 2 mẫu này thay P1c và PA2n làm 2 phương án mới.

| | Mẫu 1 (khuyên) | Mẫu 2 (khác hướng) |
|---|---|---|
| Ảnh | `research/thumbnail-ctr-2026-12-06/mau-1d-atombombe-400km.jpg` | `research/thumbnail-ctr-2026-12-06/mau-2c-atombombe-strahlung.jpg` |
| Chữ (nghĩa) | „ATOMBOMBE / 400 KM HOCH“ (bom nguyên tử / cao 400 km), 4 từ | „ATOMBOMBE / STRAHLUNG UM DIE ERDE“ (bom nguyên tử / bức xạ quanh Trái Đất), 5 từ |
| Chủ thể và cảm xúc | Tên lửa Thor rời bệ ban đêm, lửa và khói: nguyên nhân, căng thẳng | Trái Đất giữa vành đai bức xạ: hệ quả toàn cầu, đáng sợ |
| Nguồn ảnh | F02 giây 1354, „USAF Participation in Operation Dominic“, Commons, Public Domain (USAF/AEC). Cùng chuỗi cảnh s054 và s057 của video | F11 giây 44, „Van Allen Probes Human-Made Bubble“, NASA Goddard 2017, Public Domain. Rõ là hình minh họa, không giả ảnh chụp |
| Đúng sự thật | 400 km có trong `facts.md` F02 và trong 60 giây đầu kịch bản („rund 400 Kilometer hoch. Im Weltraum.“). Starfish nổ lúc 23 giờ ngày 8/7/1962 giờ Hawaii, tức ban đêm. Ảnh là tên lửa Thor của chiến dịch Dominic 1962 (đúng loại, đúng nơi, đúng năm); chữ không khẳng định đây đúng là lần phóng Starfish. „Atombombe“ là cách nói phổ thông của Atomwaffe; đầu đạn W49 thực ra là bom nhiệt hạch | Kịch bản: „Die Bombe hat einen künstlichen Strahlungsgürtel geschaffen.“ (quả bom đã tạo ra một vành đai bức xạ nhân tạo), ở chương 3-4. Hình minh họa vành đai Van Allen nói chung; chữ nói về bức xạ quanh Trái Đất, đúng với hình và với sự việc |
| Phép thử 1 giây (tự chấm; cần cổng M9 hoặc người chấm độc lập xác nhận) | Chủ đề: Y. Chủ thể: Y (tên lửa phóng; ở cỡ nhỏ khối lửa nổi hơn thân tên lửa). **Đạt** | Chủ đề: Y. Chủ thể: Y (Trái Đất). **Đạt** |
| Từ khóa chủ đề (`check_title.py --topic Atombombe,Atomwaffe`) | Đạt | Đạt |
| vidIQ (`vidiq_score_thumbnail`; chỗ gắn là video tagesschau fQi31mhnGpg, không phải video của kênh; điểm chỉ so được trong cùng lượt chấm) | **94** | **81** |
| Biến thể 3.4 | **Cần MrBeast quyết.** Tên lửa lệch phải, chữ trái: hình thức giống A (vật thể). Nhưng con số 400 km là cú lật, giống tiền lệ P1c („1.450 KM“ trên ảnh tràn khung, xếp C, qua cổng Carbon), nên có thể xếp C. `docs/kho.md` ghi E001 và E002 cùng kênh raumzeugen, E001 là A. Nếu xếp A thì mẫu 1 phạm 3.4 | C (sơ đồ vành đai bức xạ), khác E001 |

Hai bản cũ, chấm cùng lượt để so: PA1 `cu-PA1-P1c-1450km.jpg` vidIQ 87; PA2 `cu-PA2-PA2n-maunaloa-hiro.jpg` vidIQ 80. Ảnh gốc ở `pollock/episodes/E002_starfish-prime-1962/goi-dang/thumb/` được chép sang, không bị đụng.

Đường dẫn trên máy: `/Users/admin/orca/workspaces/8. niche Raumfahrt/bonefish/research/thumbnail-ctr-2026-12-06/` (thêm tờ kiểm `*-check.jpg` có bản 168×94 màu và trắng đen).

**Còn phải làm trước khi giao kho** (theo skill `tao-thumbnail`, chưa làm ở bước nghiên cứu này):
1. Chép 2 bản vào `episodes/E002…/goi-dang/thumb/` trên nhánh của tập.
2. Bảng đối chiếu nguyên tắc kênh 14 dòng.
3. Cổng GPT (`gpt_review.py thumb`) và Carbon.
4. `status.py vidiq`, `status.py thumb-offer`. (F01, F02, F11 đã có dòng trong `footage.yaml` của tập.)

**Các bản nháp đã loại** (để không làm lại):
- 1a và 1b (tên lửa lệch phải, nền trái tối đặc): vidIQ 53 và 55, bị trừ vì quá nhiều khoảng trống.
- 1c (phóng tràn khung): mất thân tên lửa.
- Bản sửa của 1d (QC vòng 1): chữ thu từ 128 xuống 118 px cho khỏi chạm thân tên lửa, xóa chấm bụi phim. Vẫn được vidIQ 94.
- **Mẫu 2 cũ „ATOMBLITZ / IM ALL“ (chớp hạt nhân / trong vũ trụ), cầu lửa F01 giây 1265**: vidIQ 81, nhưng **bị loại**.
  - Không xác định được đó là vụ nổ nào. Vệt khói tên lửa sát cầu lửa gợi ý một vụ nổ thấp như Bluegill (khoảng 50 km) hay Kingfish (khoảng 97 km).
  - Như vậy chữ „IM ALL“ khẳng định nơi xảy ra trên hình đứng thay, có thể sai (QC vòng 1, lỗi 6).
  - Ở cỡ nhỏ, cầu lửa trông như Mặt Trăng.
  - Các lượt sửa của nó được vidIQ 74 và 55.
- Cầu lửa tròn trắng F01 giây 258: trông như Mặt Trăng.
- Sơ đồ quỹ đạo AEC (F01 giây 596-645): đó là sơ đồ radar đo đầu đạn bay tới, không phải đường bay của tên lửa Thor, nên dễ hiểu sai. Không dùng.
- **Nhận xét về vidIQ**: cùng một khung hình mà điểm dao động 55-81 chỉ vì cách cắt và độ sáng. Không dùng điểm vidIQ để chọn bản (luật 3.1 điểm 6).

## 8. Giới hạn và cách đo thật
**Giới hạn**:
- Dữ liệu là tương quan, không chứng minh nhân quả.
- **Chưa mã hoá mù**: một người (Opus) mã hoá và biết nhóm của từng ảnh. Các ô „nhận ra trong 1 giây“ mang tính chủ quan. Biến „phép thử 1 giây“ còn được ghép sau khi đã xem dữ liệu.
  - Đề xuất làm thêm: một mô hình thứ hai (GPT 6.2 sol hoặc Gemini) mã hoá lại 61 ảnh thắng và thua, không cho biết nhóm, view hay tiêu đề; báo mức trùng khớp (kappa). Lần này chưa làm. Luật đã do Sếp chốt nên không chờ việc này, nhưng nên làm trước khi dùng số liệu cho luật tiếp theo.
- Mẫu nhỏ (41 thắng, 20 thua), chỉ 6 tháng gần đây, đối chứng chỉ từ 6 kênh, thử khoảng 10 đặc điểm cùng lúc.
- View phụ thuộc rất nhiều vào đề tài, thời điểm và kênh (cặp Titanic 155K so với 2,7K).
- Điểm vidIQ chỉ đo kỹ thuật.

**CTR thật chỉ đo được sau khi đăng.** Cách đo đề xuất:
1. **Tập 2: Test & Compare giữa mẫu 1 mới và PA1 cũ (P1c).** Đây là thử nghiệm trực tiếp luật mới với luật cũ trên cùng video, cùng thời điểm. Theo v5.0 cần Sếp chọn „cả 2“. Nếu Sếp chọn mẫu 2 thì thử mẫu 2 với PA1.
   - Giữ nguyên tiêu đề trong lúc thử; chạy tới khi YouTube báo kết quả, tối đa 2 tuần.
   - YouTube chọn bản thắng theo tỷ lệ thời gian xem, không theo CTR. Ghi cả CTR từng bản nếu Studio có hiện.
   - **Kênh mới dễ không đủ lượt hiển thị để YouTube kết luận.** Khi đó ghi là „không phân định“, giữ bản theo luật mới, và không coi đó là bằng chứng cho bên nào.
2. **Bằng chứng chính là kết quả Test & Compare cộng dồn qua nhiều tập**, không phải phép so E001-E002 (chỉ 2 tập, lại khác đề). Mỗi tập Sếp chọn „cả 2“ thì ghi chủ thể, chữ, có đạt phép thử 1 giây không, và kết quả vào `research/so-dong-goi.md`.
3. **Sau 10 tập**: xem các bản thắng Test & Compare có đạt phép thử 1 giây nhiều hơn bản thua không. Nếu không có tương quan thì đề xuất Sếp hạ R1 xuống mức khuyến nghị.
