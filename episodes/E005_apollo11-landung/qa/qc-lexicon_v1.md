Đã nghe toàn bộ 38 câu thử trong [thu.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-lexicon_20261206-144234/thu.mp3) và đối chiếu từng tên cần soát theo `mau.json`.

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | Apollo 11 | ĐÚNG | Apollo elf | |
| 2 | Eagle | ĐÚNG | Igel (/ˈiːɡəl/) | |
| 3 | Neil Armstrong | ĐÚNG | Niel Armstrong | |
| 4 | Buzz Aldrin | SAI | Bäss Ohldrin (ở câu 21 bị đọc thành Beis Ohldrin — "Bass" bị đọc kiểu tiếng Anh "bass/base", "Oldrin" bị khép âm O dài thành "Ohl-") | Buzz Olldrin (bỏ "Bass", dùng "ll" để O mở ngắn /ɔl/) |
| 5 | Aldrin | SAI | Ohldrin (/ˈoːldrɪn/, âm O khép dài như từ "old", không phải /ˈɔldrɪn/) | Olldrin (hoặc thử chữ gốc Aldrin) |
| 6 | Zwölfhundertzwei | ĐÚNG | Zwölfhundertzwei | |
| 7 | Steve Bales | SAI | Schtief Bails ("St-" bị Đức hóa thành "Scht-", "Beils" có "ei" bị đọc thành /aɪ/) | Steve Beyls (hoặc Steve Behls; bỏ "Stiev" để giữ gốc "Steve", tránh "ei") |
| 8 | Bales | SAI | Bails (/baɪls/, lỗi "ei" theo chính tả Đức) | Beyls (hoặc Behls; tránh "ei") |
| 9 | Trench | ĐÚNG | the Trentsch | |
| 10 | Guidance Officer | ĐÚNG | Gaidens Offiser | |
| 11 | GUIDO | ĐÚNG | Gaido (/ˈɡaɪdo/) | |
| 12 | Ottumwa | ĐÚNG | Ottamwa (/ˈɔtamva/) | |
| 13 | Iowa | SAI | Ai - O - wa (bị ngắt rời từng âm tiết gượng gạo do dấu gạch nối trong "Ei-o-wa") | Aiowa (viết liền, bỏ gạch nối và tránh "ei"; hoặc thử chữ gốc Iowa) |
| 14 | Jack Garman | SAI | Tscheck Garmen ("Dschäck" sau "heißt" bị vô thanh hóa thành "Check/Tscheck" /tʃɛk/) | Jack Garmen (giữ chữ gốc "Jack", bỏ "Dschäck") |
| 15 | Garman | ĐÚNG | Garmen | |
| 16 | Capcom | ĐÚNG | Käpkom | |
| 17 | Charlie Duke | ĐÚNG | Tscharli Djuk | |
| 18 | Duke | ĐÚNG | Djuk | |
| 19 | Kennedy Space Center | ĐÚNG | Kennedy Space Center | |
| 20 | Saturn fünf | ĐÚNG | Saturn fünf | |
| 21 | Collins | ĐÚNG | Kollins | |
| 22 | Columbia | ĐÚNG | Kolumbia (/koˈlʊmbia/) | |
| 23 | Richard Koos | ĐÚNG | Ritschard Kuhs | |
| 24 | Koos | ĐÚNG | Kuhs | |
| 25 | Margaret Hamilton | ĐÚNG | Margret Hämilton | |
| 26 | Garmans | ĐÚNG | Garmens | |
| 27 | Zwölfhunderteins | ĐÚNG | Zwölfhunderteins | |
| 28 | Same type | SAI | Saim taip ("Seim" có "ei" bị đọc thành /zaɪm/) | Same type (bỏ mục lexicon để giữ gốc tiếng Anh, hoặc Seym taip; tránh "ei") |
| 29 | West Crater | SAI | West Kraiter ("Kreiter" có "ei" bị đọc thành /ˈkʁaɪtɐ/) | West Kreyter (hoặc West Krehter / giữ gốc West Crater; tránh "ei") |
| 30 | Armstrongs | ĐÚNG | Armstrongs | |
| 31 | Dukes | ĐÚNG | Djuks | |
| 32 | Paul Fjeld | SAI | Pohl Fjeld ("Pohl" đọc thành O khép dài /poːl/ như chữ "Pol", không phải /pɔːl/ hay /paʊl/) | Poll Fjeld (hoặc giữ chữ gốc Paul Fjeld) |
| 33 | Lynn Dunseith | SAI | Linn dan-siet ("Dannsieth" bị đọc y như cụm tiếng Đức "dann sieht" /ˈdanziːt/, lỗi dùng "th") | Linn Danssieß (hoặc Linn Danssies; tránh "th") |
| 34 | Los Angeles | ĐÚNG | Los Angeles | |
| 35 | Richard Nixon | ĐÚNG | Ritschard Nixen | |
| 36 | Nixon | ĐÚNG | Nixen | |
| 37 | 26-Jährigen | ĐÚNG | sechsundzwanzigjährigen | |
| 38 | Same Type | SAI | Saim taip ("Seim" có "ei" bị đọc thành /zaɪm/) | Same Type (giữ gốc tiếng Anh hoặc Seym Taip; tránh "ei") |

**Nhận xét ngắn gọn:**
- Đạt **27/38** mục, sai **11/38** mục.
- Phần lớn lỗi lặp lại do dùng tổ hợp chữ tiếng Đức cấm trong sổ lỗi 34 (`ei` → `/aɪ/` ở `Beils`, `Seim`, `Kreiter`, `Ei-o-wa`; `th` → `/t/` ở `Dannsieth`) và `St-` ở `Stiev` bị Đức hóa thành `Scht-`, cộng với `Bass` bị đọc sang âm tiếng Anh "bass/base" và `Pohl`/`Oldrin` bị khép âm O dài.
- **Lưu ý bổ sung ngoài danh sách thử:** trong `core/lexicon.yaml` có mục `Cape Kennedy: Keip Kennedy` chưa đưa vào bài thử này nhưng cũng dùng `ei` (rất dễ bị đọc thành "Kaip"), nên kiểm tra và sửa (`Cape Kennedy` hoặc `Keyp Kennedy`) ở vòng thử kế tiếp.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 68; LỖI NẶNG: 11.
