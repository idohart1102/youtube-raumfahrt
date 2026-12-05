### Tóm tắt đối chiếu `facts.md` với `raw.md`, `brief.md` và nguồn chính thức

- **Độ chính xác dữ kiện**: Toàn bộ **76/76 dòng (`F01`–`F76`)** đều **ĐÚNG** về con số, ngày tháng, mốc `GET`, quy đổi múi giờ (Houston `CST = UTC−6`, `EST = UTC−5`, Trung Âu `MEZ = UTC+1`), lời trích và mốc hiện tại (ngày mất của Borman 2023, Anders 2024, Lovell 2025, Margaret Hamilton 30/9/2026).
- **Đối chiếu `raw.md` và `brief.md`**: Nhất quán hoàn toàn về quy ước múi giờ Houston, giải quyết chênh lệch nguồn (`LOI-1` `246,5 s` vs `246,9 s`; `TEI` `203,7 s`; tác giả *Earthrise* là Anders; ước lượng khán giả Đêm Giáng sinh không chốt số cứng) và hai quy ước biên tập (`F38`, `F41`). Mọi dữ kiện cốt lõi trong `brief.md` đều có dòng tương ứng trong `facts.md`.
- **Khuyến nghị nâng chất lượng nguồn (không ảnh hưởng độ đúng)**:
  1. `F35`, `F40`: Đổi link dẫn từ Wikipedia sang nguồn sơ cấp/báo chí uy tín trực tiếp (thông cáo NASA cho Borman/Anders/Lovell; *Washington Post* / MIT / AP cho Margaret Hamilton).
  2. `[SP4205]` (`history.nasa.gov/SP-4205/...`): Nên bổ sung link lưu trữ NTRS (`https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf`) phòng trường hợp tên miền `history.nasa.gov` cũ chuyển hướng hỏng.
  3. `F42` và `F48` trùng lặp nội dung về Apollo 6 (có thể giữ `F48` chi tiết hơn và bỏ `F42` nếu muốn gọn).

---

### Bảng kiểm chứng chi tiết (`F01`–`F76`)

| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| F01 | ĐÚNG | [Apollo 8 Mission Report (NTRS)](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | 21/12/1968, 7:51:00 EST = 6:51:00 CST, LC-39A, Cape Kennedy. Khớp `raw.md` F01. |
| F02 | ĐÚNG | [Apollo 8 Mission Report](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Borman (CDR), Lovell (CMP), Anders (LMP dù không mang LM). Khớp `raw.md` F02. |
| F03 | ĐÚNG | [NASA Apollo 8](https://www.nasa.gov/mission/apollo-8/) | Chuyến có người đầu tiên của Saturn V (`AS-503`). |
| F04 | ĐÚNG | [Chariots for Apollo (NTRS SP-4205)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | LM-3 tới KSC 14/6/1968, phát hiện >100 lỗi đáng kể. Nên dùng thêm link NTRS thay vì chỉ `history.nasa.gov`. |
| F05 | ĐÚNG | [Chariots for Apollo (NTRS SP-4205)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | George Low đề xuất ngày 9/8/1968 đưa CSM-103 lên quỹ đạo Mặt Trăng không cần LM. |
| F06 | ĐÚNG | [NASA Bio: George M. Low](https://www.nasa.gov/general/george-m-low/) | Sinh 10/6/1926 tại Viên (Áo), sang Mỹ năm 1940. Khớp `raw.md` F33 và `brief.md`. |
| F07 | ĐÚNG | [NASA NSSDCA: Zond 5](https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1968-076A) | Phóng 14/9/1968 (UTC), mang 2 rùa thảo nguyên, hạ Ấn Độ Dương 21/9/1968. |
| F08 | ĐÚNG | [Chariots for Apollo (NTRS SP-4205)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | NASA công bố chính thức ngày 12/11/1968 sau thành công Apollo 7. |
| F09 | ĐÚNG | [Chariots for Apollo (NTRS SP-4205)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | Đổi tổ bay Borman–McDivitt tháng 8/1968 (~4 tháng chuẩn bị). Khớp `raw.md` F07. |
| F10 | ĐÚNG | [Apollo 8 Mission Report, App. A](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Khối thử LTA-B nặng 19.900 lb (~9.026 kg ≈ 9 tấn), không có hệ thống hoạt động. |
| F11 | ĐÚNG | [NASA Gemini VII](https://www.nasa.gov/mission/gemini-vii/) | Bay 4–18/12/1965 (13 ngày 18 giờ 35 phút, thường gọi sứ mệnh 14 ngày). |
| F12 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | GET `002:27:22`, CAPCOM Michael Collins: *"(Alright,) Apollo 8. You are Go for TLI."* |
| F13 | ĐÚNG | [Apollo 8 Mission Report, Table 3-II/6-I](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | TLI bắt đầu `002:50:37`, đốt ~318–319 s (>5 phút), đạt ~35.505 ft/s (~10,82 km/s ≈ 38.959 km/h). |
| F14 | ĐÚNG | [Apollo 8 Mission Report, Sec. 3](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Quỹ đạo tự quay về (*free-return*) trước LOI-1. |
| F15 | ĐÚNG | [Apollo 8 Mission Report, Sec. 8](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Khoảng 19 giờ bay, Borman buồn nôn, nôn 2 lần, tiêu chảy; trao đổi bác sĩ kênh riêng; tiếp tục bay. |
| F16 | ĐÚNG | [Apollo 8 Mission Report, Table 6-I](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | LOS lúc `068:58:45 GET` = `03:49:45 CST` sáng 24/12/1968. Quy đổi múi giờ chính xác. |
| F17 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | CAPCOM Jerry Carr chúc *"Safe journey, guys"*; Lovell đáp *"We'll see you on the other side."* (xen giữa có câu Anders *"Thanks a lot, troops."*). |
| F18 | ĐÚNG | [Apollo 8 Mission Report, Table 3-II](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | LOI-1 `069:08:16,4 GET` = `03:59:16 CST` (~4:00 sáng 24/12), đốt `246,5 s` (PLR ghi `246,9 s`). |
| F19 | ĐÚNG | [Apollo 8 Mission Report, Sec. 3](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Sau LOI-1 mất quỹ đạo tự quay về, chỉ SPS đưa được tàu về. |
| F20 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Nguyên văn Lovell ở vòng 1: *"essentially gray, no color; looks like plaster of Paris or sort of a grayish beach sand"*. |
| F21 | ĐÚNG | [NASA SVS 4129](https://svs.gsfc.nasa.gov/4129) | `AS08-14-2383` do Anders chụp lúc `075:48:39 GET`, vòng 4 = `10:39:39 CST` (~10:40 Houston) = `17:39:39 MEZ` (~17:40 giờ Trung Âu), 24/12/1968. |
| F22 | ĐÚNG | [NASA AFJ / SVS 4129](https://svs.gsfc.nasa.gov/4129) | Bản NASA AFJ ghi *"There's the Earth comin' up"* (một số bản chép khác và `raw.md` O-03 ghi *"Here's"*); câu đùa Borman chính xác. |
| F23 | ĐÚNG | [NASA Earthrise](https://www.nasa.gov/image-article/earthrise/) | Hasselblad 500EL, ống kính tele Carl Zeiss Sonnar 250 mm. |
| F24 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Vòng 9, `086:06:40`–`086:08:50 GET` = `20:57`–`20:59 CST` (~21:00 Houston) đêm 24/12, đọc Sáng Thế 1:1–10. |
| F25 | ĐÚNG | [NASA Archives / AFJ](https://www.nasa.gov/history/afj/ap08fj/) | Nguyên văn câu kết của Borman hoàn toàn chính xác. |
| F26 | ĐÚNG | [NASA History](https://www.nasa.gov/history/afj/ap08fj/) | Ước tính dao động ~500 triệu đến ~1 tỷ; không chốt số cứng là chuẩn xác (khớp `raw.md`, `brief.md`). |
| F27 | ĐÚNG | [Apollo 8 Mission Report, Sec. 1](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | 10 vòng, `069:08:16` → `089:19:17 GET` = 20 giờ 11 phút. |
| F28 | ĐÚNG | [Apollo 8 Mission Report, Table 3-II](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | TEI `089:19:16,6 GET` = `00:10:17 CST` sáng 25/12, đốt `203,7 s` (~3 phút 24 giây). |
| F29 | ĐÚNG | [Apollo 8 Mission Report, Table 3-II & Sec. 4](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | TEI `Δv = 3.519,5 ft/s` (`1.072,7 m/s` ≈ `1.070 m/s`); RCS không thể thay SPS. |
| F30 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Thời điểm AOS (ló ra khỏi Mặt Trăng sớm/đúng/muộn) cho Houston biết ngay kết quả đốt TEI. |
| F31 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/22b-day4_tei.html) | `089:34:25` Lovell & `089:34:31` Mattingly (`00:25 CST` sáng 25/12); nguyên văn chính xác. |
| F32 | ĐÚNG | [Apollo 8 Mission Report, Sec. 4.1](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | `106:27:28 GET` (`17:18 CST` 25/12), Lovell bấm nhầm P01, mất mốc IMU; nguyên văn chính xác. |
| F33 | ĐÚNG | [Apollo 8 Mission Report, Sec. 4.1](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Căn lại IMU bằng ngắm sao (Rigel, Sirius) với hỗ trợ của Houston và đội MIT. |
| F34 | ĐÚNG | [MIT News](https://news.mit.edu/2016/scene-at-mit-margaret-hamilton-apollo-software-0817) | Ghi rõ là lời kể của Margaret Hamilton về sự cố mô phỏng của con gái Lauren; NASA ban đầu chỉ cho thêm ghi chú tài liệu. |
| F35 | ĐÚNG | [Wikipedia: Margaret Hamilton](https://en.wikipedia.org/wiki/Margaret_Hamilton_(software_engineer)) | Mất 30/9/2026 tại Cambridge, MA, 90 tuổi (xác nhận qua cáo phó Washington Post/Guardian/MIT). **Ghi chú**: nên thay link Wikipedia bằng nguồn báo chí chính thống trực tiếp. |
| F36 | ĐÚNG | [Apollo 8 Mission Report, Sec. 1 & Table 6-I](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Vào khí quyển `36.194 ft/s` (~11,03 km/s), đáp Thái Bình Dương 27/12/1968 lúc `147:00:42 GET` (`09:51:42 CST`), tàu USS Yorktown vớt. |
| F37 | ĐÚNG | [NASA Apollo 13](https://www.nasa.gov/history/apollo-13-the-successful-failure/) | Tháng 4/1970, Apollo 13 dùng LM *Aquarius* làm "lifeboat" sau vụ nổ bình oxy. |
| F38 | ĐÚNG | Quy ước biên tập (dựa F37) | Khớp `brief.md`: không gán từ "xuồng cứu sinh" (*Rettungsboot*) cho người năm 1968. |
| F39 | ĐÚNG | [PBS American Experience](https://www.pbs.org/wgbh/americanexperience/features/moon-event-saved-1968) | Bức điện "You saved 1968" gửi Borman; người gửi không rõ, câu chữ hơi khác nhau giữa các nguồn → chỉ diễn ý, không đặt ngoặc kép. |
| F40 | ĐÚNG | [Wikipedia: Apollo 8](https://en.wikipedia.org/wiki/Apollo_8) | Borman mất 7/11/2023 (95 tuổi), Anders 7/6/2024 (90 tuổi), Lovell 7/8/2025 (97 tuổi). **Ghi chú**: nên thay link Wikipedia bằng thông cáo NASA từng người. |
| F41 | ĐÚNG | Quy ước biên tập | Đúng về mặt kỹ thuật và khớp `brief.md`: không ngụ ý LM thay được SPS cho TEI. |
| F42 | ĐÚNG | [NASA Apollo 6](https://www.nasa.gov/mission/apollo-6/) | Apollo 6 (4/1968, không người) gặp pogo và hỏng động cơ tầng 2. **Ghi chú**: trùng lặp với F48, có thể gộp. |
| F43 | ĐÚNG | [JFK Library](https://www.jfklibrary.org/learn/about-jfk/historic-speeches/address-to-joint-session-of-congress-may-25-1961) | Diễn văn 25/5/1961, nguyên văn *"before this decade is out"*. |
| F44 | ĐÚNG | [NASA Gemini XI](https://www.nasa.gov/mission/gemini-xi/) | Tháng 9/1966, đỉnh quỹ đạo 1.374 km (~1.370 km / *"knapp 1.400"* đều chuẩn). |
| F45 | ĐÚNG | [NASA Moon Facts](https://science.nasa.gov/moon/facts/) | Khoảng cách trung bình Trái Đất – Mặt Trăng ~384.400 km. |
| F46 | ĐÚNG | [NASA Apollo 8](https://www.nasa.gov/mission/apollo-8/) | Borman (Đại tá USAF, phi công thử), Lovell (sĩ quan Hải quân Mỹ), Anders (chuyến bay vũ trụ đầu tiên). |
| F47 | ĐÚNG | [NASA Saturn V](https://www.nasa.gov/reference/saturn-v/) | Saturn V cao 110,6 m (363 ft). |
| F48 | ĐÚNG | [NASA Apollo 6](https://www.nasa.gov/mission/apollo-6/) | Apollo 6 phóng 4/4/1968, dao động pogo, 2 động cơ J-2 tầng S-II tắt sớm; được khắc phục trước Apollo 8. |
| F49 | ĐÚNG | [Apollo 8 Mission Report, Sec. 8](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Borman uống thuốc ngủ Seconal trước khi phát bệnh. |
| F50 | ĐÚNG | [Apollo 8 Mission Report, Sec. 1-2](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Chụp ảnh bề mặt Mặt Trăng và các bãi đáp Apollo tương lai là mục tiêu chính thức của sứ mệnh. |
| F51 | ĐÚNG | [Smithsonian Magazine](https://www.smithsonianmag.com/science-nature/who-chose-apollo-8-genesis-reading-180971076/) | Julian Scheer (NASA Public Affairs) dặn Borman *"do something appropriate"*. |
| F52 | ĐÚNG | [PBS American Experience](https://www.pbs.org/wgbh/americanexperience/features/moon-event-saved-1968) | Bối cảnh 1968: ám sát MLK (4/1968), RFK (6/1968), biểu tình, chiến tranh Việt Nam. |
| F53 | ĐÚNG | [Apollo 8 Mission Report, Sec. 4.3](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | SPS dùng nhiên liệu tự bốc cháy (*hypergolic*), nén bằng heli, không cần bộ đánh lửa. |
| F54 | ĐÚNG | [Apollo 8 Mission Report, Sec. 1](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Vận tốc hồi quyển (~11,03 km/s) cao nhất con người từng đạt tính tới tháng 12/1968. |
| F55 | ĐÚNG | [Apollo 8 Mission Report, Sec. 4.1](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | P01 là chương trình khởi tạo trước phóng; gọi giữa bay khiến máy tính đặt lại mốc như trên bệ phóng. |
| F56 | ĐÚNG | [NASA Apollo 7](https://www.nasa.gov/mission/apollo-7/) | Apollo 7 bay 11–22/10/1968 (11 ngày quỹ đạo Trái Đất), thành công, mở đường chốt Apollo 8 lên Mặt Trăng. |
| F57 | ĐÚNG | [NASA Apollo 13](https://www.nasa.gov/history/apollo-13-the-successful-failure/) | Jim Lovell là chỉ huy Apollo 13 (4/1970). |
| F58 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Michael Collins là CAPCOM lúc "Go for TLI", sau đó bay Apollo 11 (7/1969). |
| F59 | ĐÚNG | [NASA Apollo 8](https://www.nasa.gov/mission/apollo-8/) | Tổ bay Apollo 8 là những người đầu tiên thấy toàn bộ Trái Đất như một quả cầu từ không gian sâu. |
| F60 | ĐÚNG | [IAU / Wikipedia: Mount Marilyn](https://en.wikipedia.org/wiki/Mount_Marilyn) | Lovell đặt tên Mount Marilyn trên Apollo 8; IAU chính thức công nhận ngày 26/7/2017. |
| F61 | ĐÚNG | [NASA SVS 4129](https://svs.gsfc.nasa.gov/4129) | Tranh cãi ai chụp *Earthrise* được phục dựng 3D của NASA SVS (2013) chốt là Anders. |
| F62 | ĐÚNG | [Smithsonian Magazine](https://www.smithsonianmag.com/science-nature/who-chose-apollo-8-genesis-reading-180971076/) | Simon Bourgin hỏi Joe Laitin; vợ là Christine Laitin gợi ý mở đầu Kinh Thánh; in trên giấy chống cháy trong sổ kế hoạch bay. |
| F63 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Deke Slayton gói gà tây + nước sốt và 3 chai brandy nhỏ; Borman cấm mở. |
| F64 | ĐÚNG | [TIME (3/1/1969)](https://time.com/) | TIME số 3/1/1969 chọn Borman, Lovell, Anders là *"Men of the Year"* 1968. |
| F65 | ĐÚNG | [NASA Earthrise](https://www.nasa.gov/image-article/earthrise/) | Câu nói nổi tiếng sau sứ mệnh của Anders; dùng diễn ý không ngoặc kép là an toàn. |
| F66 | ĐÚNG | [Chariots for Apollo (NTRS SP-4205)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | LM-3 là tàu đổ bộ đầu tiên dự kiến chở người (sau LM-1 không người bay trên Apollo 5). |
| F67 | ĐÚNG | [NASA NSSDCA: Zond 5](https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1968-076A) | Rùa trên Zond 5 sống sót; Mỹ lo Liên Xô sắp đưa người bay vòng Mặt Trăng. |
| F68 | ĐÚNG | [Apollo 8 Mission Report, Sec. 1 & 4.1](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Anders phụ trách hệ thống và chụp ảnh; Lovell dùng kính lục phân (*sextant*) ngắm sao dẫn đường. |
| F69 | ĐÚNG | [NASA Saturn V](https://www.nasa.gov/reference/saturn-v/) | Hai chuyến Saturn V không người trước Apollo 8: Apollo 4 (11/1967) và Apollo 6 (4/1968). |
| F70 | ĐÚNG | [Apollo 8 Mission Report, Sec. 3](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Tầng 3 S-IVB đốt TLI trong vòng quỹ đạo Trái Đất thứ 2 (~1,5 vòng). |
| F71 | ĐÚNG | [Apollo 8 Mission Report, Sec. 8](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | Bác sĩ cân nhắc cúm dạ dày/virus đường ruột (*Magen-Darm-Virus*) hoặc phản ứng thích nghi không trọng lực (SAS). |
| F72 | ĐÚNG | [Apollo 8 Mission Report, Table 6-I](https://ntrs.nasa.gov/api/citations/19700033031/downloads/19700033031.pdf) | LOS `068:58:45` → AOS/đàm thoại `069:33:44` (đúng ~35 phút mất liên lạc). |
| F73 | ĐÚNG | [Apollo 8 Flight Journal](https://www.nasa.gov/history/afj/ap08fj/) | Anders nói *"Hand me that roll of color quick, will you..."* trước khi chụp `AS08-14-2383`. |
| F74 | ĐÚNG | [NASA Bio: George M. Low](https://www.nasa.gov/general/george-m-low/) | Low là Giám đốc ASPO (Apollo Spacecraft Program Office) tại Houston năm 1968. |
| F75 | ĐÚNG | [Chariots for Apollo (NTRS SP-4205)](https://ntrs.nasa.gov/api/citations/19790020032/downloads/19790020032.pdf) | Cửa sổ phóng tháng 12/1968 mở từ 21/12 theo góc chiếu sáng bãi đáp tương lai; tới quỹ đạo Mặt Trăng 24/12. |
| F76 | ĐÚNG | [de.wikipedia: Zond / Sond](https://de.wikipedia.org/wiki/Zond) | *Sond 5* là cách chuyển tự tiếng Đức của *Зонд-5* (bên cạnh *Zond 5* cũng dùng phổ biến). |

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0.
