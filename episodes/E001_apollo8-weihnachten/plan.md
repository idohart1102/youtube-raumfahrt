# Plan sản xuất E001: Apollo 8, Giáng sinh 1968 quanh Mặt Trăng
Lập ngày 2026-12-05 (Opus, điều phối). Sếp chọn đề ngày 2026-12-05. Căn cứ chọn đề: `research/sóng-2026-12-04.md`, `research/qc-de-tap1-2026-12-04/draft-v3.md` (8/10 sau 3 vòng QC).

Plan này là bản đồ đường đi. Luật vẫn nằm ở hiến pháp, luật chuyên đề, sổ tay và `docs/pipeline.md`; chỗ nào lệch thì luật thắng.

## 0. Thông số tập
| Mục | Giá trị | Căn cứ |
|---|---|---|
| Mã | E001_apollo8-weihnachten | `new_episode.py` |
| Kênh đích, bộ áo | Raumzeugen, `raumzeugen` (bộ áo duy nhất đang có) | `docs/bo-ao.md` |
| Nhóm độ dài | 22-26 phút, nhắm khoảng 24 phút | Hiến pháp Điều 7, sổ tay A.4 |
| Số chữ lời đọc | Khoảng 2.700-2.850 chữ (24 phút, trừ khoảng 2,5 phút tiếng gốc, màn hình nguồn, màn hình kết) | A.4, 130 chữ/phút |
| Kiểu cấu trúc | K2 Giải cứu: mỗi rủi ro là một bậc câu hỏi, đỉnh ở lời giải cuối | A.6 |
| Thang câu hỏi | 7 bậc (mục 2) | A.4 |
| Chương | 9 chương, trung bình 2,5-2,8 phút | A.4 |
| Tiếng gốc | 7-9 đoạn, mỗi đoạn 5-20 giây, phụ đề tiếng Đức | A.8 |
| Thẻ trên hình | Tối đa khoảng 18, mỗi chương tối đa 2, cách nhau ít nhất 30 giây; mặc định không đặt | `card-rules.md` |
| Video chuyển động | Từ khoảng 80% | Hiến pháp Điều 3 mục 3 |
| Người chết | Không có trong biến cố (được dùng câu trích làm móc, K9 hợp lệ) | `title-thumbnail-rules.md` 2.2 |
| Quốc xã | Không áp dụng; không đưa von Braun vào trừ khi cần, nếu nhắc thì kèm phê phán (A.10) | Luật cứng 6 |
| Lịch đăng mục tiêu | Vào kho chậm nhất 10/12; Sếp đăng riêng tư 11/12 kiểm Content ID, công khai 12-14/12 | draft-v3 |
| Thí nghiệm | Không. Tập 1 là mốc chuẩn để so | Hiến pháp Điều 6 |

## 1. Góc kể và điều mới
- **Góc**: Apollo 8 bay tới Mặt Trăng **không có tàu đổ bộ**, tức không có "xuồng cứu sinh" như Apollo 13 sau này. Sau khi vào quỹ đạo Mặt Trăng, đường về của ba người chỉ còn trông vào **một động cơ SPS** đốt **sau lưng Mặt Trăng**, lúc mất liên lạc với Trái Đất. Câu chuyện đi qua chuỗi rủi ro: quyết định táo bạo tháng 8/1968, tên lửa Saturn V lần đầu chở người, Borman ốm, LOI (đốt vào quỹ đạo) trong im lặng, đêm Giáng sinh, TEI (đốt rời quỹ đạo về Trái Đất) và câu "Santa Claus", rồi sự cố P01 xóa dữ liệu định hướng trên đường về.
- **Điều mới so với video tiếng Đức dẫn đầu** (hiến pháp Điều 3 mục 10, ghi vào `log.md`):
  - Quarks (WDR 2018): góc ảnh Earthrise thay đổi nhận thức. Stellara 3,5k: "nhiệm vụ chết người", 78 phút. Ingenieurswerk 578: "vì sao không có tàu đổ bộ".
  - Raumzeugen: chuỗi rủi ro kể bằng tiếng gốc không-đất (air-to-ground) và bản ghi trên tàu; cao trào là TEI, không phải Earthrise; có sự cố P01 mà các bản tiếng Đức chưa kể.
  - Không viết câu "chưa ai kể bằng tiếng Đức" (chưa quét Mediathek ARD, ZDF).
- **Móc hiện tại** (A.4): kỷ niệm 58 năm, cùng mùa Giáng sinh. Thêm Artemis II nếu `facts.md` xác nhận tình trạng chuyến bay có người quanh Mặt Trăng tính tới tháng 12/2026. **Phải kiểm, không viết theo trí nhớ.**
- **Hậu chuyện**: số phận của ba người (Borman, Lovell, Anders) tới hôm nay. **Phải kiểm ngày mất từng người trong `facts.md`** trước khi viết.
- **Góc DACH**: chỉ đưa vào nếu tìm được mối nối có thật gắn vào biến cố (ví dụ cách truyền hình Tây Đức hoặc Đông Đức phát buổi Genesis đêm 24/12). Không ép.

## 2. Thang câu hỏi (bản nháp, Opus chốt ở brief)
| Bậc | Câu hỏi | Trả lời ở chương |
|---|---|---|
| 1 | Vì sao NASA quyết định đưa người lên Mặt Trăng chỉ 4 tháng sau khi đổi kế hoạch, trên một tên lửa chưa từng chở người? | 2 |
| 2 | Không có tàu đổ bộ thì nếu hỏng, ba người còn đường nào? (quỹ đạo tự quay về free-return, chỉ có trước LOI) | 3 |
| 3 | Chỉ huy Borman ốm trên đường đi: có phải quay về không? | 4 |
| 4 | LOI sau lưng Mặt Trăng, Houston không nghe được gì: động cơ có đốt đúng không? | 5 |
| 5 | Mười vòng quanh Mặt Trăng, Earthrise, buổi đọc Genesis: thế giới thấy gì, tổ bay thấy gì? | 6 |
| 6 | TEI: một động cơ, không dự phòng, lại sau lưng Mặt Trăng. Nếu nó im thì sao? | 7 (đỉnh) |
| 7 | Đã trên đường về, sự cố P01 xóa dữ liệu định hướng: sửa thế nào? | 8 |

**Cài trước, trả sau** (A.5):
- Cài #1 ở phút đầu: "một động cơ", không có dự phòng. Trả ở TEI (đỉnh).
- Cài #2 ở chương bối cảnh: một chi tiết đời thường của Lovell (ví dụ vai hoa tiêu, tìm sao). Trả ở P01, khi chính Lovell căn lại định hướng bằng sao.

**Kết thúc giả** 2-3 lần: sau khi vào quỹ đạo thành công (cuối chương 5); sau "Santa Claus" (cuối chương 7, rồi lật sang P01).

## 3. Khung chương (24 phút, mốc theo % ở A.4)
| # | Tên chương (nháp, tiếng Đức) | Nghĩa | Mốc | Nội dung chính | Tiếng gốc dự kiến |
|---|---|---|---|---|---|
| 0 | (mở, không tên) | | 0:00-1:30 | Mở giữa cảnh: 25/12/1968, phía sau Mặt Trăng, Houston chờ tín hiệu. Cài #1. Đảo khung, câu hỏi lớn, câu nói rõ giọng tổng hợp và ảnh AI (trước 3:00) | Tiếng chờ tín hiệu của Mission Control (nếu có băng) |
| 1 | Ein Plan im August | Một kế hoạch tháng Tám | 1:30-4:00 | Tháng 8/1968 đổi kế hoạch; tàu đổ bộ chưa sẵn sàng; sức ép cuộc đua (chỉ nêu điều có nguồn) | |
| 2 | Drei Männer | Ba người | 4:00-6:30 | Borman, Lovell, Anders, mỗi người một chi tiết đời thường. Cài #2 | |
| 3 | Start ohne Rettungsboot | Phóng không có xuồng cứu sinh | 6:30-9:00 | 21/12 phóng Saturn V; TLI; free-return giải thích bằng sa bàn | Đếm ngược và phóng (băng NASA) |
| 4 | Übelkeit an Bord | Buồn nôn trên tàu | 9:00-11:00 | Borman ốm; trao đổi kín với mặt đất; quyết định bay tiếp | Câu trao đổi về sức khỏe (theo bản ghi) |
| 5 | Funkstille | Im lặng vô tuyến | 11:00-13:30 | LOI sau lưng Mặt Trăng, mất liên lạc, chờ. Kết thúc giả #1 | Câu trước khi mất tín hiệu; tín hiệu trở lại |
| 6 | Heiligabend im Mondorbit | Đêm Giáng sinh trên quỹ đạo Mặt Trăng | 13:30-16:30 | Earthrise (ảnh AS08-14-2383 và băng trên tàu), buổi phát hình đọc Genesis | Bản ghi trên tàu lúc thấy Trái Đất mọc; trích Genesis ngắn |
| 7 | Das Triebwerk | Động cơ | 16:30-19:30 | TEI, sau lưng Mặt Trăng lần cuối. Trả #1. Đỉnh: "Please be informed, there is a Santa Claus". Kết thúc giả #2. Tắt nhạc 1 giây trước câu lật | **Câu Santa Claus** (Lovell, với CAPCOM Mattingly) |
| 8 | Ein falscher Befehl | Một lệnh nhầm | 19:30-22:00 | P01 (khoảng GET 106:27, 25/12): dữ liệu định hướng bị xóa, Lovell căn lại bằng sao. Trả #2. Đáp biển 27/12, USS Yorktown | Trao đổi về sự cố P01; thu hồi |
| 9 | Was bleibt | Điều còn lại | 22:00-23:30 | Hậu chuyện: Apollo 13 sau này có tàu đổ bộ làm xuồng cứu sinh; ba người hôm nay; móc Artemis nếu đã kiểm. Kết dưới 30 giây, quay về hình mở đầu | |
| | Nguồn, màn hình kết | | 23:30-24:00+ | Màn hình ghi nguồn 6 giây, vùng trống 18 giây | |

Tên chương phải cụ thể, ngắn; Opus có thể đổi ở bước kịch bản. "Funkstille" dễ đụng tên chương video khác: kiểm trước khi chốt.

## 4. Đóng gói giai đoạn 1 (bước 2b, skill `dong-goi`)
- **Tiêu đề chính**: „Apollo 8: Warum Weihnachten 1968 alles an einem Triebwerk hing“ (K5, 62 ký tự, vidIQ 80).
  - Lời hứa: video phải chứng minh "mọi thứ treo vào một động cơ" bằng dữ kiện, trả trước mốc 75% (TEI ở khoảng 70-80% là sát; trả sớm hơn bằng giải thích ở chương 3 và 5).
- **Dự phòng**: „„Es gibt einen Weihnachtsmann“ | Apollo 8 (1968)“ (K9). Dịch sát "there is a Santa Claus" là „Es gibt einen Weihnachtsmann“; bản „den Weihnachtsmann“ trong draft-v3 lệch nghĩa nhẹ, để Neon chấm.
- **Thumbnail**: phải thấy Mặt Trăng (hoặc Trái Đất mọc trên chân trời Mặt Trăng). Biến thể A (vật thể) hoặc C (con số). Chữ tối đa 4 từ, không lặp chữ của tiêu đề; nhãn thời điểm IBM Plex Mono, ví dụ "25. DEZ. 1968 · MONDRÜCKSEITE" (kiểm dữ kiện). Tập 1 của kênh nên không vướng luật xoay vòng.
- **Phiếu lời hứa** chấm bởi Neon Med (`gemini_run.py --role qc-promise`), máy `check_title.py` trước.

## 5. Tư liệu (bước 2a, skill `tu-lieu`)
Cần khoảng 200-300 cảnh video không lặp cho 24 phút. Mỗi nguồn khai bằng `footage.py add` kèm giấy phép.

| Nguồn | Loại | Giấy phép | Dùng cho chương | Việc cần làm |
|---|---|---|---|---|
| NASA JSC "Apollo 8: Go for TLI" (JSC-500, 1969, khoảng 22 phút) | Phim tổng kết | NASA, phạm vi công cộng | 1, 3, 5, 6, 8 | Tải bản tốt nhất; dò viền 4:3; bỏ đoạn có chữ chèn |
| NARA "Debrief: Apollo 8" | Phim | Public Domain Mark (đọc "Use Restriction" của hồ sơ) | 2, 9 | Lưu ảnh chụp trang hồ sơ làm bằng chứng |
| 16mm quay trên tàu (T802327) | Phim trên tàu | NASA | 4, 6, 7 | Đây là "nhân chứng" quý nhất, dành cho đỉnh |
| "Apollo 8 – Countdown and Launch – Full Mission" | Phim phóng | **Chưa rõ gốc** | 3 | **Xác minh nguồn gốc NASA hoặc NARA**; không rõ thì bỏ |
| Buổi phát hình Genesis 24/12 | Truyền hình NASA | NASA | 6 | Chỉ dùng bản gốc NASA, không dùng bản có logo CBS |
| "Mercury Gemini Apollo HD Resource Reel" | Phim nhiều sứ mệnh | NASA | 1, 3 | **Lọc kỹ sai thời đại**: chỉ cảnh đúng Apollo 8 hoặc ghi "Symbolbild" |
| Thu hồi trên USS Yorktown | Phim | NASA/US Navy | 8 | Kiểm có chữ chèn hay logo không |
| Ảnh AS08-14-2383 (Earthrise) và ảnh Hasselblad Apollo 8 | Ảnh tĩnh | NASA | 6, thumbnail | Phần ảnh tĩnh, chuyển động chậm |
| Băng air-to-ground và băng trên tàu (Apollo Flight Journal, NASA) | Âm thanh | NASA | Mọi tiếng gốc | Khai trong `oton.yaml`; **kiểm người nói** theo bản ghi AFJ, không tin Whisper |

**Không dùng**: CBS/Walter Cronkite, C-SPAN Reel America, BBC, Quarks, mọi bản re-upload chưa rõ gốc.

**Phần không phải video** (tối đa khoảng 20%): ảnh Hasselblad, 1-3 khối sa bàn (free-return và LOI/TEI sau lưng Mặt Trăng; một động cơ SPS so với tàu đổ bộ làm xuồng cứu sinh), ảnh AI chỉ khi thiếu (ví dụ cảnh trong khoang lúc P01), có tham chiếu thật trong `images.yaml`, không dựng mặt người thật.

**Cổng thoát**: nếu kiểm kê cho thấy không đủ khoảng 80% video cho 22-26 phút, Opus hạ xuống 15-20 phút (khả năng thấp vì kho Apollo 8 dày).

## 6. Kịch bản (bước 3, skill `viet-kich-ban`)
1. **3a Số liệu thô** (Carbon Med) → `raw.md`, chỉ nguồn chính thức: Apollo 8 Mission Report, Apollo Flight Journal, bản ghi air-to-ground và onboard, NASA History, NARA.
2. **3b Brief và `facts.md`** (Opus; Neon Med chấm; Opus xử lý mọi dòng nghi). Danh sách bắt buộc kiểm, đã biết là dễ sai:
   - Ngày và giờ: phóng 21/12/1968; LOI 24/12; số vòng quanh Mặt Trăng (10); TEI 25/12; đáp biển 27/12; múi giờ (ghi rõ giờ Houston hay UTC hay giờ Đức).
   - Lý do đổi kế hoạch tháng 8/1968 (tàu đổ bộ chậm) và vai trò của nỗi lo về Liên Xô: chỉ viết phần có nguồn.
   - Borman ốm: triệu chứng và cách tổ bay báo về (theo bản ghi, không thêm thắt).
   - Nguyên văn câu "Please be informed, there is a Santa Claus", người nói, người nghe (Mattingly), mốc GET.
   - Sự cố P01: thời điểm (khoảng GET 106:27, 25/12), ai bấm, hậu quả, cách sửa. **Không lẫn với ngày 23/12** (lỗi vòng QC 1 của Gemini).
   - Free-return: đúng là chỉ có trước LOI; sau LOI chỉ còn TEI.
   - Earthrise: ai chụp, mã ảnh, lời trên băng.
   - Hậu chuyện: tình trạng và ngày mất của Borman, Lovell, Anders; tình trạng Artemis II.
3. **3c Kịch bản tiếng Đức** (Opus) theo sổ tay A: thì hiện tại, câu 8-10 chữ, cú rẽ 30-60 giây, câu móc cuối mỗi chương, 6-10 câu hỏi thật, "ihr" 1-3 lần, không "Sie", không chào. Đầu file ghi kiểu cấu trúc, thang câu hỏi, cặp cài, điều mới. Đánh dấu `[KAPITEL]`, `[O-TON …]`, `[PAUSE]`, `[RẼ]`.
   - **Câu nói rõ giọng tổng hợp và ảnh AI** viết mới, đặt trước 3:00.
   - **Bản lược tiếng Việt** `script.vi.md` gửi Sếp đọc, không chặn.
   - Từ điển phát âm `core/lexicon.yaml` thêm: Borman, Lovell, Anders, Mattingly, Saturn V, SPS, TEI, LOI, Genesis, USS Yorktown, Houston, Hasselblad.
4. **Máy kiểm A.9** (`script_check.py`), rồi **Neon High chấm** (tối đa 3 lượt).

## 7. Giọng (bước 4a, skill `giong`)
- Konrad, `eleven_multilingual_v2`, theo đoạn văn. Khoảng 18-20 nghìn ký tự.
- Whisper lấy mốc từng từ; máy so ≥ 95%; tên riêng, số, năm khớp 100%.
- Neon High nghe một lượt, soi danh sách nghi (tối đa 2 lượt). Lỗi chỉ tạo lại đoạn lỗi.

## 8. Dựng (bước 4b-4e, skill `dung-tap`)
- **Pha 1** (Opus): `edl.json` từng câu một cảnh, tiếng gốc, sa bàn, nhạc theo cú rẽ (đổi bài khoảng 2,5-3 phút), SFX gắn cảnh (bíp Quindar quanh CAPCOM, nhiễu radio từ băng NASA, tiếng gầm Saturn V từ phim phóng). Tắt nhạc 1 giây trước câu Santa Claus và trong lúc chờ tín hiệu sau LOI.
- **Lớp chặn 1** `plan_lint.py`: tỉ lệ video, ngân sách thẻ, nhãn, đoạn dùng hai lần.
- **Lớp chặn 2**: cắt clip, ảnh ghép 1-3 giây quanh mốc cắt kèm câu lời và năm; **GPT 6.2 sol soi toàn bộ**. Rủi ro riêng của tập này: cảnh Apollo khác (11, 13) lẫn trong reel tổng hợp; bảng đo phim, chữ chèn trong phim JSC-500.
- **Pha 2** Neon Med sửa gộp; ngoại lệ do Opus ghi.
- **Lớp chặn 3**: trộn âm liền cả tập, render nháp theo chương, Neon High kiểm từng chương (tối đa 3 lượt mỗi chương).
- Tập 1 thuộc "3 tập đầu kiểm chặt": **Opus chốt mắt đủ ảnh ghép của mọi chương**.

## 9. Đóng gói giai đoạn 2, QC cuối, giao kho
- **Bước 5**: thumbnail thật từ đúng tư liệu đã dùng (2 phương án cho Test & Compare); GPT 6.2 sol soi; Carbon chấm (tối đa 3 lượt); **vidIQ chấm ≥ 80 bắt buộc** (Sonnet chạy). `metadata.md`: tiêu đề, mô tả có `[KANAL]`, dòng minh bạch giọng tổng hợp và ảnh AI, nguồn trích câu Santa Claus (nguyên văn, người nói, nguồn), hashtag, tag, chương; bình luận ghim có bằng chứng đổ bộ là thật (C, vì đề liên quan Mặt Trăng).
- **Bước 6a-6c**: ghép bản cuối từ cache (không render lại), -14 LUFS; Neon High duyệt 3 đoạn 480p (đạt ≥ 85, 0 lỗi nặng, mục tiêu ≥ 90); **so kênh mẫu** (bắt buộc ở 3 tập đầu); Opus chốt mắt, điền bảng kiểm Điều 9, `status.py signoff`.
- **Bước 6d**: `deliver.py` lên Drive `Youtube/10 Raumfahrt (Raumzeugen)/Kho`, ghi `docs/kho.md`, hẹn xóa media sau 12 giờ. Báo Sếp: link Drive, thời lượng, điểm bản cuối, bản lược tiếng Việt.
- Sau tập này: **bản nâng cấp sau tập 1** (`docs/pipeline.md` mục 8) và cửa sổ sửa code.

## 10. Lịch
**Sếp đổi ngày 2026-12-05: dồn toàn bộ vào hôm nay (05/12), chạy liền các bước.** Bảng dưới là lịch cũ, chỉ giữ để tham khảo thứ tự bước. Đăng riêng tư chờ kiểm Content ID vẫn giữ (luật C.2); ngày công khai do Sếp chọn.

| Ngày (lịch cũ) | Việc |
|---|---|
| 05/12 (hôm nay) | Mở tập (xong). Tải tư liệu chạy nền (2a). Phiếu lời hứa (2b). Số liệu thô (3a) |
| 06/12 | Brief, `facts.md` (3b). Kịch bản và cổng Neon High (3c) |
| 07/12 | Giọng (4a). Kế hoạch cảnh Pha 1 (4b) |
| 08/12 | Cắt clip, ảnh ghép, GPT soi, Pha 2 (4c-4d). Bắt đầu nháp theo chương (4e) |
| 09/12 | Hết các chương. Thumbnail, metadata (5). Bản cuối, Neon High, so kênh mẫu (6a-6b) |
| 10/12 | Opus chốt, giao kho (6c-6d). Ngày đệm nếu cổng nào phải chạy thêm vòng |
| 11/12 | Sếp đăng riêng tư, chờ kiểm Content ID |
| 12-14/12 | Sếp công khai (trước 15/12) |

## 11. Việc cần Sếp và rủi ro
**Chặn tiến độ, cần Sếp xử lý trước bước 4b (khoảng 07/12):**
1. **Thư viện nhạc trống.** Chrome đang đăng nhập tài khoản chưa có kênh YouTube nên không vào được Audio Library. Sếp chọn: chuyển Chrome sang một tài khoản đã có kênh, hoặc cho em tạo kênh trên tài khoản hiện tại. Không có nhạc thì không trộn âm được (sổ tay B.2 cấm bỏ nhạc).
2. **Credit vidIQ** phải còn cho bước 5 (chấm thumbnail ≥ 80). Hết thì em nhắn Sếp nâng gói.

**Rủi ro nội dung:**
- Bản "Countdown and Launch – Full Mission" chưa rõ gốc: bỏ nếu không xác minh được.
- Reel tổng hợp lẫn cảnh Apollo khác: GPT soi, sai thì ghi "Symbolbild" hoặc bỏ.
- TEI ở khoảng 70-80% thời lượng: lời hứa của tiêu đề phải được trả một phần trước 75% (giải thích ở chương 3 và 5).
- Mùa lễ: giả thuyết người Đức xem ít video dài trong 24-26/12 chưa kiểm; vì vậy đăng trước 15/12.
- Tập thật đầu tiên chạy trọn đường ống: có thể lộ lỗi code. Lỗi giữa chừng ghi `docs/error-log.md`, chỉ sửa trong cửa sổ sau khi chốt tập (khóa code trong tập).

**Lỗi nhỏ đã thấy**: `new_episode.py` không ghi cột "Nhóm độ dài" vào dòng E001 của `docs/kho.md` dù đã truyền `--length-group 22-26`. Ghi sổ lỗi, sửa ở cửa sổ sửa code.
