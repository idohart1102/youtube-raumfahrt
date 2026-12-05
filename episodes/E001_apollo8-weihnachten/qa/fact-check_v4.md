Báo cáo kiểm chứng dữ kiện (`facts.md`) cho tập **E001 – Apollo 8**, đối chiếu với nguồn chính thức (NASA History, Mission Report `MSC-PA-R-69-1`, Apollo 8 Flight Journal, NSSDCA, MIT, IAU, Smithsonian, PBS) cùng `raw.md` và `brief.md`.

### Lưu ý cấu trúc trước khi vào bảng
- **Trùng mã dòng**: `facts.md` có **2 dòng `F70`** và **2 dòng `F71`** (tổng 78 dòng dữ kiện). Trong bảng dưới đây tách thành `F70 (1)`, `F71 (1)` và `F70 (2)`, `F71 (2)` để Opus đánh lại mã.
- **Trùng nội dung**: `F42` và `F48` cùng nói về sự cố pogo và tắt động cơ tầng hai của Apollo 6 (4/1968), có thể gộp.

---

### Bảng kiểm chứng từng dòng

| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| F01 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Phóng 21/12/1968, 7:51:00 EST (6:51:00 CST), bãi 39A, Cape Kennedy. Khớp `raw.md` F01. |
| F02 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Đúng tên và chức danh 3 phi hành gia (Borman CDR, Lovell CMP, Anders LMP dù không mang LM). |
| F03 | ĐÚNG | [NASA SP-4029 Apollo 8 Summary](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_08a_Summary.htm) | Chuyến có người đầu tiên của Saturn V (AS-503). |
| F04 | ĐÚNG | [Chariots for Apollo (NTRS)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | LM-3 tới KSC tháng 6/1968, phát hiện hơn 100 lỗi đáng kể, không kịp bay 1968. |
| F05 | ĐÚNG | [Chariots for Apollo (NTRS)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | Ngày 9/8/1968, George Low đề xuất đưa CSM-103 lên quỹ đạo Mặt Trăng không cần LM. |
| F06 | ĐÚNG | [NASA Bio George M. Low](https://www.nasa.gov/general/george-m-low/) | Sinh 10/6/1926 tại Viên (Áo), sang Mỹ năm 1940. Khớp `raw.md` F33 và `brief.md`. |
| F07 | ĐÚNG | [NSSDCA Zond 5](https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1968-076A) | Phóng 21:42:11 UTC ngày 14/9/1968 (lưu ý: giờ Moskva là rạng sáng 15/9/1968, nhiều tài liệu tiếng Đức ghi 15/9), mang rùa, hạ xuống Ấn Độ Dương 21/9/1968. |
| F08 | ĐÚNG | [Chariots for Apollo (NTRS)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | NASA công bố chính thức ngày 12/11/1968. |
| F09 | ĐÚNG | [Chariots for Apollo (NTRS)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | Đổi tổ bay tháng 8/1968 (21/8/1968 theo `raw.md` F07), còn khoảng 4 tháng chuẩn bị. |
| F10 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | LTA-B nặng 19.900 lb (≈ 9.026 kg ≈ 9 tấn), chỉ là khối dằn kết cấu. |
| F11 | ĐÚNG | [NASA Gemini VII](https://www.nasa.gov/mission/gemini-vii/) | Borman và Lovell bay Gemini 7 tháng 12/1965, kéo dài gần 14 ngày (330 giờ 35 phút). |
| F12 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Michael Collins nói `"Apollo 8, you are Go for TLI."` lúc GET 002:27:22. |
| F13 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | TLI bắt đầu GET 002:50:37, kéo dài ~5 phút 18–19 giây (317,7–319 s), đạt ~10,82 km/s (~38.960 km/h, làm tròn 38.900 km/h chấp nhận được). |
| F14 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Quỹ đạo tự quay về (*free-return trajectory*) trước LOI-1. |
| F15 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Khoảng 19 giờ GET, Borman buồn nôn, nôn 2 lần, tiêu chảy; trao đổi qua kênh riêng với bác sĩ; nhiệm vụ tiếp tục. |
| F16 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | LOS lúc GET 068:58:45 = 03:49:45 CST sáng 24/12/1968. Quy đổi giờ Houston chuẩn. |
| F17 | ĐÚNG | [Honeysuckle Creek / AFJ](https://honeysucklecreek.net/apollo8/a8_audio_highlights.html) | Carr: `"Safe journey, guys."`; Lovell: `"We'll see you on the other side."` (Lưu ý đối chiếu `raw.md`: câu `"Thanks a lot, troops."` xen giữa là của Anders, không phải Lovell; `facts.md` không trích câu này nên không sai). |
| F18 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | LOI-1 lúc GET 069:08:16,4 (= 03:59:16 CST ≈ 4:00 sáng 24/12), đốt 246,5 s (PLR ghi 246,9 s). |
| F19 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Sau LOI mất quỹ đạo tự quay về, chỉ SPS đưa được tàu về. |
| F20 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Trích đúng lời mô tả của Lovell ở vòng 1. |
| F21 | ĐÚNG | [NASA SVS 4129](https://svs.gsfc.nasa.gov/4129) | AS08-14-2383, Bill Anders, GET 075:48:39 = 10:39:39 CST (≈ 10:40 Houston) = 17:39:39 MEZ (≈ 17:40 giờ Trung Âu) ngày 24/12/1968. Góp ý nhỏ: thêm `www.` vào link `nasa.gov/history/afj/...`. |
| F22 | ĐÚNG | [NASA SVS 4129](https://svs.gsfc.nasa.gov/4129) | Khớp bản ghi AFJ/SVS (`"There's the Earth comin' up"` — đã sửa tốt lỗi chép `"Here's"` trong `raw.md`). |
| F23 | ĐÚNG | [NASA Earthrise](https://www.nasa.gov/image-article/earthrise/) | Máy Hasselblad 500EL, ống kính tele Carl Zeiss Sonnar 250 mm. |
| F24 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Vòng 9, GET 086:06:40–086:08:50 = 20:57:40–20:59:50 CST (≈ 21:00 Houston) đêm 24/12, đọc 10 câu đầu sách Sáng Thế. |
| F25 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Trích nguyên văn đúng câu kết của Frank Borman. |
| F26 | ĐÚNG | [NASA History](https://www.nasa.gov/mission/apollo-8/) | Ước tính hàng trăm triệu (đến khoảng nửa tỷ–1 tỷ); quy ước không chốt số cứng khớp `brief.md`. |
| F27 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | 10 vòng, từ GET 069:08:16 đến 089:19:17 = 20 giờ 11 phút. |
| F28 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | TEI lúc GET 089:19:16,6 (= 00:10:17 CST sáng 25/12), đốt 203,7 s (≈ 3 phút 24 giây). |
| F29 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Δv = 3.519,5 ft/s ≈ 1.072,7 m/s (≈ 1.070 m/s); RCS không đủ năng lực thay SPS. |
| F30 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Thời điểm AOS sớm hay muộn lập tức cho Houston biết cú đốt TEI có đúng quỹ đạo không. |
| F31 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/22b-day4_tei.html) | GET 089:34:25–089:34:31 (= 00:25 CST ngày 25/12). Trích lời Lovell và Mattingly chuẩn. |
| F32 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | GET 106:27:28 (= 17:18 CST ngày 25/12), Lovell bấm nhầm P01, mất mốc quán tính. Lời trích sát bản ghi AFJ (nguyên văn `"and no attitude light on our computer"`). |
| F33 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Căn lại IMU bằng ngắm sao (Rigel và Sirius) với hỗ trợ từ Houston và MIT. |
| F34 | ĐÚNG | [MIT News / Tech Review](https://news.mit.edu/2016/scene-at-mit-margaret-hamilton-apollo-software-0817) | Đã ghi rõ nguồn gốc là lời kể của Margaret Hamilton (không phải biên bản NASA). Khớp thực tế giai thoại "Lauren bug". |
| F35 | ĐÚNG | [MIT News / Wikipedia](https://en.wikipedia.org/wiki/Margaret_Hamilton_(software_engineer)) | Xác nhận Margaret Hamilton mất 30/9/2026 tại Cambridge, MA, thọ 90 tuổi. **Góp ý nguồn**: thay link Wikipedia bằng thông báo chính thức của MIT (`news.mit.edu`). |
| F36 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Vào khí quyển ~11,03 km/s; đáp Thái Bình Dương 27/12/1968, GET 147:00:42 (= 09:51:42 CST Houston), USS Yorktown vớt. |
| F37 | ĐÚNG | [NASA Apollo 13](https://www.nasa.gov/history/apollo-13-the-successful-failure/) | Apollo 13 (4/1970) dùng tàu đổ bộ Aquarius làm "lifeboat". |
| F38 | ĐÚNG | Quy ước biên tập (dựa F37) | Quy ước hợp lý, khớp `brief.md`. |
| F39 | ĐÚNG | [PBS American Experience](https://www.pbs.org/wgbh/americanexperience/features/moon-event-saved-1968) | Bức điện gửi Borman đại ý "You saved 1968", người gửi vô danh, câu chữ hơi khác nhau giữa các nguồn → chỉ diễn ý không đặt ngoặc kép là chuẩn. |
| F40 | ĐÚNG | [NASA / Britannica](https://www.britannica.com/biography/James-A-Lovell-Jr) | Cả 3 mốc mất và tuổi đều đúng: Borman 7/11/2023 (95), Anders 7/6/2024 (90), Lovell 7/8/2025 (97). **Góp ý nguồn**: dẫn thẳng 3 thông cáo NASA thay cho Wikipedia. |
| F41 | ĐÚNG | Quy ước biên tập | Đúng về kỹ thuật và khớp `brief.md`. |
| F42 | ĐÚNG | [NASA Apollo 6](https://www.nasa.gov/mission/apollo-6/) | Apollo 6 (4/1968) gặp dao động pogo và tắt sớm 2 động cơ tầng S-II. (Trùng nội dung với F48, nên gộp). |
| F43 | ĐÚNG | [JFK Library](https://www.jfklibrary.org/learn/about-jfk/historic-speeches/address-to-joint-session-of-congress-may-25-1961) | Diễn văn 25/5/1961 trước Quốc hội Mỹ: `"before this decade is out"`. |
| F44 | ĐÚNG | [NASA Gemini XI](https://www.nasa.gov/mission/gemini-xi/) | Gemini 11 (9/1966) đạt độ cao kỷ lục ~1.370–1.374 km (~850 dặm). |
| F45 | ĐÚNG | [NASA Moon Facts](https://science.nasa.gov/moon/facts/) | Khoảng cách trung bình Trái Đất – Mặt Trăng ≈ 384.400 km. |
| F46 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Borman đại tá Không quân, cựu phi công thử; Lovell sĩ quan Hải quân; Anders bay lần đầu. |
| F47 | ĐÚNG | [NASA Saturn V](https://www.nasa.gov/reference/saturn-v/) | Saturn V cao 110,6 m (363 ft). |
| F48 | ĐÚNG | [NASA Apollo 6](https://www.nasa.gov/mission/apollo-6/) | Apollo 6 phóng 4/4/1968, pogo và hai động cơ J-2 tầng S-II tắt sớm, được khắc phục trước Apollo 8. (Trùng F42). |
| F49 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Borman uống thuốc ngủ Seconal trước khi phát triệu chứng ốm. |
| F50 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Chụp ảnh bề mặt và khảo sát bãi đáp tương lai là mục tiêu chính của sứ mệnh. |
| F51 | NGHI | [Smithsonian Magazine](https://www.smithsonianmag.com/science-nature/who-chose-apollo-8-genesis-reading-180971076/) | Bản thân sự kiện đúng, nhưng câu trích trong Smithsonian là `"say something appropriate"` (một số nguồn thứ cấp nhớ thành `"do something appropriate"`). Nếu đặt trong ngoặc kép nên kiểm nguyên văn bản Smithsonian để trích chính xác. |
| F52 | ĐÚNG | [PBS American Experience](https://www.pbs.org/wgbh/americanexperience/features/moon-event-saved-1968) | Martin Luther King bị ám sát 4/4/1968, Robert F. Kennedy 5–6/6/1968, biểu tình và chiến tranh Việt Nam. |
| F53 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | SPS dùng nhiên liệu tự bốc cháy (*hypergolic*: Aerozine 50 / N2O4), đẩy bằng áp suất khí heli, không cần bộ đánh lửa. |
| F54 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | ~36.194 ft/s (~11,03 km/s), vận tốc vào khí quyển cao nhất con người đạt tới thời điểm 1968. |
| F55 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | P01 là chương trình khởi tạo trước phóng; chạy giữa chuyến bay khiến máy tính xóa mốc định hướng như đang ở bệ phóng. |
| F56 | ĐÚNG | [NASA Apollo 7](https://www.nasa.gov/mission/apollo-7/) | Apollo 7 (11–22/10/1968), 11 ngày trên quỹ đạo Trái Đất, thành công; sau đó NASA chốt Apollo 8 lên Mặt Trăng. |
| F57 | ĐÚNG | [NASA Apollo 13](https://www.nasa.gov/history/apollo-13-the-successful-failure/) | Lovell là chỉ huy Apollo 13 (4/1970). |
| F58 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Michael Collins là CAPCOM lúc "Go for TLI", sau đó bay Apollo 11 tháng 7/1969. |
| F59 | ĐÚNG | [NASA Apollo 8](https://www.nasa.gov/mission/apollo-8/) | Tổ bay Apollo 8 là những người đầu tiên nhìn thấy toàn bộ Trái Đất như một quả cầu. |
| F60 | ĐÚNG | [IAU / Astronomy](https://www.astronomy.com/space-exploration/mount-marilyn-a-lunar-love-story/) | Lovell đặt tên Mount Marilyn theo tên vợ trong Apollo 8; IAU công nhận chính thức ngày 26/7/2017. |
| F61 | ĐÚNG | [NASA SVS 4129](https://svs.gsfc.nasa.gov/4129) | Phục dựng 3D của NASA SVS (2013) xác định dứt khoát William Anders chụp AS08-14-2383. |
| F62 | ĐÚNG | [Smithsonian Magazine](https://www.smithsonianmag.com/science-nature/who-chose-apollo-8-genesis-reading-180971076/) | Simon Bourgin hỏi Joe Laitin; vợ là Christine Laitin gợi ý bắt đầu từ sách Sáng Thế; in trên giấy chống cháy trong sổ kế hoạch bay. |
| F63 | ĐÚNG | [NASA / Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Deke Slayton gói bữa tối Giáng sinh (gà tây, nước sốt) và 3 chai brandy nhỏ; Borman cấm mở. |
| F64 | ĐÚNG | [TIME / NASA](https://www.nasa.gov/mission/apollo-8/) | TIME số ngày 3/1/1969 chọn Borman, Lovell, Anders là "Men of the Year" 1968. |
| F65 | ĐÚNG | [NASA Earthrise](https://www.nasa.gov/image-article/earthrise/) | Đúng phát biểu nổi tiếng của Bill Anders. |
| F66 | ĐÚNG | [Chariots for Apollo (NTRS)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | LM-3 là tàu đổ bộ đầu tiên dự kiến chở người (sau LM-1 bay thử không người trên Apollo 5). |
| F67 | ĐÚNG | [NSSDCA Zond 5](https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1968-076A) | Hai con rùa trên Zond 5 sống sót; giới chức Mỹ lo Liên Xô sắp đưa người bay vòng Mặt Trăng. |
| F68 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Anders phụ trách hệ thống và chụp ảnh; Lovell ngắm sao bằng kính lục phân (*sextant*) để dẫn đường. |
| F69 | ĐÚNG | [NASA Saturn V](https://www.nasa.gov/reference/saturn-v/) | Hai chuyến không người trước Apollo 8 là Apollo 4 (11/1967) và Apollo 6 (4/1968). |
| F70 (1) | ĐÚNG | [NASA Apollo 8 Rollout](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_08a_Summary.htm) | AS-503 được đưa ra bãi 39A ngày 9/10/1968. **Lỗi đánh mã**: trùng mã `F70` với dòng TLI bên dưới. |
| F71 (1) | ĐÚNG | [NASA Apollo 7](https://www.nasa.gov/mission/apollo-7/) | Apollo 7 phóng 11/10/1968 bằng Saturn IB từ bãi 34. **Lỗi đánh mã**: trùng mã `F71` với dòng y tế bên dưới. |
| F70 (2) | NGHI | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | TLI đúng là do tầng ba S-IVB, nhưng tàu vào quỹ đạo đậu lúc ~00:11:34 GET và đốt TLI lúc 02:50:37 GET (~159 phút / chu kỳ ~88 phút ≈ **1,8 vòng**, tức **gần 2 vòng**). Ghi "khoảng một vòng rưỡi" hơi non. Đồng thời trùng mã `F70`. |
| F71 (2) | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Bác sĩ cân nhắc cúm dạ dày/virus đường ruột (*viral gastroenteritis*) hoặc phản ứng thích nghi không trọng lực. Đồng thời trùng mã `F71`. |
| F72 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | AOS sau LOI lúc GET 069:33 (~34–35 phút sau LOS 068:58:45). |
| F73 | ĐÚNG | [NASA SVS 4129](https://svs.gsfc.nasa.gov/4129) | Đúng lời Anders xin cuộn phim màu trước khi chụp AS08-14-2383. |
| F74 | ĐÚNG | [NASA Bio George M. Low](https://www.nasa.gov/general/george-m-low/) | Low là Giám đốc ASPO tại Houston năm 1968. |
| F75 | ĐÚNG | [Chariots for Apollo (NTRS)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | Cửa sổ phóng tháng 12/1968 bắt đầu 21/12 (chọn theo góc chiếu sáng Mặt Trời ở bãi đáp tương lai), tới quỹ đạo Mặt Trăng 24/12. |
| F76 | NGHI | [de.wikipedia.org/wiki/Zond](https://de.wikipedia.org/wiki/Zond) | Trên Wikipedia tiếng Đức, tên bài chính là **Zond** / **Zond 5** (không có bài riêng `Sond 5`); cách viết *Sond 5* chỉ là biến thể phiên âm ít phổ biến hơn. Kịch bản tiếng Đức nên ưu tiên viết `Zond 5` (hoặc ghi chú rõ). |

---

### Tóm tắt đối chiếu với `raw.md` và `brief.md`
- **Khớp `brief.md`**: Đủ toàn bộ dữ kiện cho 8 bậc câu hỏi, góc DACH (George Low ở Viên, giờ Trung Âu của Earthrise, không nhắc von Braun), móc hiện tại (Margaret Hamilton mất 9/2026, tổ bay đều đã mất), và các quy ước biên tập (giờ Houston, không chốt cứng số khán giả, F38, F41).
- **Cải thiện so với `raw.md`**: `facts.md` đã sửa chính xác `"Here's"` → `"There's"` (F22), bỏ lỗi gán nhầm câu `"Thanks a lot, troops."` của Anders cho Lovell (F17), và giữ cách nói thận trọng `"hàng trăm triệu"` cho lượng khán giả (F26).
- **Việc Opus cần xử lý (0 SAI, 3 NGHI + lỗi đánh mã)**:
  1. Đánh lại mã bị trùng `F70`, `F71` (thành `F70`–`F78`) và gộp `F42`–`F48`.
  2. Chỉnh 3 dòng `NGHI`: kiểm nguyên văn `"say something appropriate"` (`F51`), đổi `"một vòng rưỡi"` thành `"gần hai vòng"` (~1,8 vòng) (`F70 (2)`), và ưu tiên cách viết `"Zond 5"` thay vì `"Sond 5"` (`F76`).
  3. Thay 2 link Wikipedia ở `F35` và `F40` bằng nguồn chính thức (MIT News, thông cáo NASA) và thêm `www.` vào link AFJ ở `F21`.

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0.
