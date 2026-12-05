# E002: xác nhận nguồn tư liệu trước khi viết (2026-12-05, Opus)
Theo yêu cầu của MrBeast, bước này chỉ xác nhận nguồn và **chưa tải** (ổ còn khoảng 31 GB). Tải bằng `footage.py add` ở bước `tu-lieu` khi bắt đầu dựng.
- Bảng thô của Gemini Neon Low: `qa/footage-scout_v1.md`. Opus đã kiểm lại từng nguồn qua metadata của archive.org và Commons.
- **Đã loại**: F01 của Gemini (`archive.org/details/OperationDOMINICNuclearTests1962`), vì người tải lên gắn giấy phép CC BY-NC-ND 2.5. Thay bằng các bản gắn Public Domain Mark ở bảng dưới.
- Tất cả nguồn dưới đây là tác phẩm của chính phủ Mỹ (AEC/DOE, USAF, DoD/JTF-8; 17 U.S.C. §105), thuộc phạm vi công cộng. Riêng Universal Newsreel thuộc phạm vi công cộng do tặng NARA; phải tắt tiếng gốc.

## Phim chuyển động đã xác nhận
| Id dự kiến | Phim | Nguồn, giấy phép | Độ dài thô | Khung hình | Dùng cho |
|---|---|---|---|---|---|
| F01 | High Altitude Weapons Effects (1962, AEC): Starfish Prime, Checkmate, Bluegill, Kingfish, Tightrope | Commons `File:High_Altitude_Weapons_Effects_1962_AEC_DOMINIC_STARFISH_PRIME_CHECKMATE_BLUEGILL_KINGFISH_TIGHTROPE.webm`, Public domain, tác giả AEC / USDE (gốc: kênh LLNL) | 21:27 | 1104×589 | Lõi: phóng Thor, vụ nổ, cực quang, các lần thử |
| F02 | USAF Participation in Operation Dominic | Commons `File:USAF_Operation_Dominic.webm`, Public domain, AEC / USDE | 24:06 | 678×442 | Đảo Johnston, Thor, máy bay đo |
| F03 | Operation Dominic (1962) | Commons `File:Operation_Dominic_(1962).webm`, Public domain, AEC / USDE | 20:39 | 678×442 | Bối cảnh loạt thử 1962 |
| F04 | JTF-8 Presents Operation Dominic: Johnston Island (NTA 0800065) | archive.org `JTF8PresentsOperationDominicJohnstonIsland`, Public Domain Mark, DoD/JTF-8 | 18:53 | 320×240 | **Các lần hỏng** (Thor bị hủy, Bluegill), chỉ dùng ô nhỏ hoặc khung ghép vì độ phân giải thấp |
| F05 | Starfish Prime Event Interim Report by Commander JTF-8, kèm Fishbowl Auroral Sequences (NTA 0800062) | archive.org `StarfishPrimeInterimReportByCommanderJTF8`, Public Domain Mark, DoD/JTF-8 | 69:31 (4 phim) | 400×300 (ogv) | Cực quang nhìn từ máy bay; tiếng gốc báo cáo (7:45) |
| F06 | Operation Fishbowl: High Altitude Weapons Effects (USAF, Declassified Film #63) | archive.org `DeclassifiedUSNuclearTestFilm631`, Public Domain Mark, USAF | 28:08 | 480×300 | Dự phòng cho F01 |
| F07 | Thor: The IRBM (USAF, 1959, SFP 639) | archive.org `ThorTheIRBM1959SFP639`, Public Domain Mark, USAF | 25:38 | 480×360 | Tên lửa Thor (đúng thời đại, trước 1962) |
| F08 | High-Altitude Nuclear Weapon Effects, Part 1 và 2 (1963, NTA 0800066/67) | archive.org `HighAltitudeNuclearWeaponEffectsPartOnePhenomenology`, `…PartTwoSystemsInterference`, Public Domain Mark, DoD/AEC | 20:20 + 16:11 | 320×240 | Hoạt hình gốc 1963 về vành đai bức xạ và nhiễu sóng |
| F09 | Universal Newsreel: Telstar Brings World Closer (12/07/1962) | archive.org `1962-07-12_A_Day_in_History`, Public Domain | 3:17 | 640×480 | Telstar, trạm Andover; tắt tiếng |
| F10 | Universal Newsreel Vol. 35 Rel. 60 (23/07/1962): Kennedy on Telstar | archive.org `UniversalNewsreelVolume35Release6007-23-1962`, Public Domain Mark (mô tả NARA) | 6:04 | 1280×720 | Truyền hình xuyên Đại Tây Dương; tắt tiếng |
| F11 | NASA SVS: vành đai Van Allen, từ quyển | svs.gsfc.nasa.gov 3951, 12328 (Gemini đề xuất, kiểm từng mục khi tải; bỏ tiếng) | khoảng 2 | HD | Đồ họa giải thích hiện đại, không gán năm 1962 |

**Tổng phim thô hợp pháp**: khoảng 4 giờ 40 phút, trong đó khoảng 1 giờ 35 phút đúng lõi Fishbowl/Starfish (F01, F04, F05, F06).

## Ảnh tĩnh (bổ sung, Commons, kiểm `extmetadata` khi tải)
- Ảnh Starfish Prime nhìn từ Honolulu và từ máy bay (US Govt).
- Telstar 1 và Thor-Delta phóng ngày 10/07/1962 (NASA).
- Lễ ký Hiệp ước Không gian vũ trụ 27/01/1967.
- Tiếng gốc Kennedy về Hiệp ước cấm thử (26/07/1963): lấy từ JFK Library hoặc NARA khi tải. Phim lễ ký 1963 của White House Naval Photographic Unit: tìm ở bước `tu-lieu`.

## Kết luận của Opus
- **ĐỦ** cho nhóm 15-20 phút, tức cần khoảng 12-16 phút video không lặp. Riêng phần lõi đã có khoảng 95 phút phim thô; phần Telstar và hiệp ước có bản tin và hoạt hình gốc 1963.
- **Rủi ro chất lượng**: phim gốc chỉ có bản SD (320-1104 px). Cách xử lý:
  - Chọn F01 (1104×589) làm phim chính.
  - Phim 320×240 chỉ đặt trong khung, không phóng toàn màn hình.
  - Bản nét hơn của NARA chưa kiểm được: API tìm kiếm của NARA cần khóa.
- **Rủi ro thời đại**:
  - Phim Dominic có cả các vụ thả bom ở đảo Christmas. Chỉ dùng cảnh Johnston Island và Fishbowl cho câu nói về Starfish.
  - Cảnh vụ nổ khác ghi "Symbolbild" nếu không đúng vụ.
- Không có người chết trong chuyện, nên không có băng `death_audio`.
