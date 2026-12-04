# Nguồn tư liệu hợp pháp cho Raumzeugen
Ngày kiểm: 2026-12-04. Bổ sung cho `docs/footage-sources.md` (chưa sửa file đó).
Kênh có bật kiếm tiền. Vì vậy mọi nguồn được xét theo câu hỏi: **dùng cho mục đích thương mại (commercial use) có được không?**

Ký hiệu:
- **[XM]** = đã xác minh trên trang chính sách chính thức trong lần kiểm này.
- **[XM-gián tiếp]** = xác minh qua trích đoạn trang chính thức hiện trong kết quả tìm kiếm, chưa mở được trang.
- **[CXM]** = chưa xác minh. Xem phần 4.

Đây là ghi chép nghiên cứu, không phải tư vấn pháp lý.

---

## 1. Bảng nguồn theo tầng

### Tầng A: dùng thoải mái (phạm vi công cộng, public domain), vẫn ghi nguồn

| Nguồn | Loại | Giấy phép + trang chính sách | Cách lấy | Mạnh về đề | Cạm bẫy |
|---|---|---|---|---|---|
| **NASA Image and Video Library** (images.nasa.gov) | Video, ảnh, âm thanh | Tư liệu NASA "nói chung không có bản quyền tại Mỹ" (generally not subject to copyright). Phải ghi NASA là nguồn. [XM] https://www.nasa.gov/nasa-brand-center/images-and-media/ | API `https://images-api.nasa.gov/search?q=<từ>&media_type=video`, rồi `https://images-api.nasa.gov/asset/<nasa_id>` (chọn `~orig` hoặc `~large.mp4`). Metadata ở `.../metadata/<nasa_id>` | Mọi đề NASA: Apollo, Shuttle, ISS, phóng tàu ở KSC | (1) **Logo, phù hiệu NASA (Insignia, Logotype, "meatball", "worm") không thuộc phạm vi công cộng**, được luật bảo vệ. Không dùng logo làm nhận diện kênh hay thumbnail kiểu "chứng thực". (2) Không được ngụ ý NASA bảo trợ (endorsement). (3) Người nhận diện được (identifiable people): dùng thương mại có thể cần xin phép. Dùng biên tập, kể chuyện thì rủi ro thấp, nhưng tránh đặt mặt phi hành gia lên thumbnail như quảng cáo. (4) **Tư liệu bên thứ ba (third-party)**: NASA dùng không có nghĩa người khác được dùng. API **không có trường giấy phép**. Phải đọc mô tả. Ví dụ: các bản phát sóng phóng tàu SpaceX (Demo-1, Demo-2) trong thư viện có hình ảnh từ camera của SpaceX. (5) Video NASA đời mới có thể chứa **nhạc có bản quyền**. Tắt tiếng gốc |
| **NARA** (Cục Lưu trữ Quốc gia Mỹ, catalog.archives.gov) | Video, phim gốc, âm thanh | Tác phẩm của chính phủ liên bang được "coi như phạm vi công cộng". **NARA không xác nhận tình trạng bản quyền** của bất kỳ món nào và không bảo đảm. Hồ sơ hiến tặng (Donated Materials) có thể có hạn chế. Ghi: "Courtesy: National Archives and Records Administration". [XM] https://www.archives.gov/research/motion-pictures/permissions | Catalog: https://catalog.archives.gov. Kênh YouTube của NARA (US National Archives) tải bằng `yt-dlp --write-info-json -o "%(id)s.%(ext)s" <URL>`. Danh mục phim vũ trụ: https://www.archives.gov/research/motion-pictures/space-exploration [XM] | **Kho dày nhất cho Mercury, Gemini, Apollo, Shuttle đời đầu.** Các loạt (series) chính, đều thuộc RG 255 (NASA): 255-PV (Apollo 7-13, mạnh nhất Apollo 11), 255-S (Kho phim NASA HQ, khoảng 10.000 cuộn, tới STS-8 năm 1983), 255-FR (phim tư liệu JSC 1959-1993), **255-WS (phim 16mm quay trên tàu, Mercury tới đầu Shuttle)**, 255-AVT (âm thanh trên tàu Apollo), 255-PAO (âm thanh không-đất, họp báo). Ngoài ra RG 342 (Không quân Mỹ, USAF, 1947-1984) | Bản gốc phim quay trên tàu nằm ở JSC. Kiểm trường "Use Restriction" trên từng bản ghi catalog. Bỏ qua bản ghi thuộc Donated Materials nếu không rõ |
| **"Soviets in Space" I-IV (1968)**, NARA qua PublicResourceOrg | Video | Đã dùng ở tập Laika. archive.org ghi CC0 (theo `docs/footage-sources.md`) | yt-dlp từ kênh PublicResourceOrg | Chương trình Liên Xô thập niên 1960 | Đây là phim của chính phủ Mỹ dựng lại từ cảnh Liên Xô. **Cảnh gốc Liên Xô bên trong chưa xác minh** tình trạng tại Đức [CXM]. Lệch thời đại khi kể chuyện thập niên 1950 |
| **Universal Newsreel** (NARA, archive.org `universal_newsreels`) | Video | MCA/Universal tặng cho NARA năm 1970 và **chuyển quyền sở hữu cho chính phủ Mỹ năm 1974** (theo NARA). Catalog vẫn ghi phim "có thể chứa tư liệu có bản quyền hoặc quyền khác". [XM-gián tiếp] https://www.archives.gov/research/motion-pictures/newsreels | `https://archive.org/download/<id>/<id>.mp4` | Bản tin 1957-1967: Sputnik, Mercury, Gemini, Apollo 1 | Nhiều băng nhạc và lời bình riêng đã bị Universal hủy trước khi tặng. Nhạc trong bản tin có thể là nhạc thư viện bên thứ ba. **Nên tắt tiếng gốc** |
| **Apollo Flight Journal (AFJ) / Apollo Lunar Surface Journal (ALSJ)** | Video (phim 16mm, TV), ảnh, bản ghi lời | AFJ: "No copyright is asserted for NASA video" [XM-gián tiếp] https://www.nasa.gov/history/afj/ap11fj/videoindex.html. ALSJ: clip video "thuộc phạm vi công cộng", xin ghi tên người số hóa [XM-gián tiếp] https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/video11.html | Tải trực tiếp từ trang từng chuyến (`/history/afj/`, `/history/alsj/`) | Diễn biến từng phút của Apollo. Phim 16mm quay trên tàu | (1) **Một số clip ALSJ lấy từ DVD của Spacecraft Films "with permission"** và từ người phục chế tư nhân. Những clip đó **không** dùng được. (2) **Phần chữ, bình luận của ALSJ có bản quyền.** Trang bìa cấm dùng thương mại tên và hình phi hành gia khi chưa có phép. Chỉ lấy dữ kiện, không chép lời |
| **NASA Audio Collection / Apollo audio** trên archive.org | Âm thanh | Bộ sưu tập do Phòng điều khiển âm thanh JSC quản lý. Các mục `Apollo11Audio`, `Apollo7`, `Apollo9`, `Apollo15`, `Apollo17` gắn **Public Domain Mark 1.0** (kiểm bằng API archive.org ngày 2026-12-04) [XM] | `https://archive.org/details/apolloaudiocollection`; liệt kê bằng `https://archive.org/advancedsearch.php?q=collection:apolloaudiocollection&fl[]=identifier&fl[]=licenseurl&output=json` | Tiếng không-đất, tiếng Mission Control cho mọi tập Apollo | Bản 30 kênh MOCR (phòng điều khiển) do UT Dallas số hóa (exploreapollo.org, apolloinrealtime.org). **Tình trạng giấy phép của bản phục dựng 30 kênh chưa xác minh** [CXM]. Ưu tiên bản NASA đăng |
| **NASA SVS** (Scientific Visualization Studio, svs.gsfc.nasa.gov) | Video đồ họa, mô phỏng, ảnh | "All of our content is in the public domain (unless otherwise noted)". **"Some of our visualizations feature licensed music, which is not in the public domain"**, phần hình vẫn là phạm vi công cộng. [XM-gián tiếp] https://svs.gsfc.nasa.gov/help/ (trang không mở được từ máy kiểm) | Tải từ trang từng mục `svs.gsfc.nasa.gov/<id>`. Trang 10432 có "Apollo Mission Lunar Surface Footage" | Mô phỏng quỹ đạo, Mặt Trăng, Mặt Trời, Trái Đất. Bộ "Apollo" gallery | (1) **Nhạc trong video SVS thường là nhạc thư viện** (Universal Production Music, Killer Tracks, Westar). Phải bỏ tiếng. (2) Mục ghi "unless otherwise noted" (ESA, JAXA, trường đại học) thì theo giấy phép của họ |
| **NASA YouTube, NASA+** | Video | Theo cùng hướng dẫn NASA. Trang hướng dẫn **không nói về nhạc** [XM] | yt-dlp được, nhưng **ưu tiên file gốc từ images.nasa.gov** cùng nội dung | Bản phát sóng phóng tàu hiện đại | Video dựng sẵn của NASA hay có nhạc thư viện. Nhạc đó có thể đã đăng Content ID. Không dùng tiếng gốc. Đây là suy luận từ thực tế SVS và các vụ Content ID, chưa có câu chữ chính thức [CXM] |
| **DVIDS** (dvidshub.net: Space Force, Air Force, lực lượng Mỹ) | Video, ảnh, âm thanh | Tư liệu do nhân viên chính phủ làm khi làm nhiệm vụ "không đủ điều kiện bảo hộ bản quyền tại Mỹ". **Được dùng thương mại**, nhưng phải hiện câu miễn trừ "to the maximum extent practicable": *"The appearance of U.S. Department of War (DoW) visual information does not imply or constitute DoW endorsement."* Được "đề nghị" làm mờ phù hiệu quân sự đặc trưng. Tên, phù hiệu quân chủng là nhãn hiệu. [XM] https://www.dvidshub.net/about/copyright | Tìm trên dvidshub.net, tải từng file. DVIDS cũng có một số âm thanh Apollo 11 | Phóng tên lửa từ Cape Canaveral, Vandenberg. Lịch sử USAF và tên lửa | (1) **Tư liệu của bên không thuộc Bộ có thể có bản quyền dù không ghi chú.** Cảnh phóng do SpaceX, ULA quay rồi đăng lên DVIDS là rủi ro. Chọn file ghi rõ "U.S. Space Force photo/video by ...". (2) Đặt câu miễn trừ trên vào mô tả video |
| **NOAA** | Ảnh, video | Ảnh, âm thanh, video của NOAA "nói chung không có bản quyền". Chú thích có chữ "copyright" thì cần xin phép thêm. [XM-gián tiếp] https://www.omao.noaa.gov/image-licensing-usage-info | Thư viện ảnh NOAA | Vệ tinh thời tiết, ảnh Trái Đất | Không ngụ ý NOAA bảo trợ. Kiểm chú thích từng file |
| **USGS** | Ảnh, bản đồ | Tác phẩm chính phủ Mỹ. Trang chính sách không mở được [CXM] https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits | | Bản đồ Mặt Trăng, Sao Hỏa (Astrogeology) | Kiểm chú thích từng file |
| **Project Apollo Archive** (Flickr `projectapolloarchive`) | Ảnh quét | 25 ảnh mới nhất mang mã giấy phép Flickr 10 = **Public Domain Mark** (kiểm ngày 2026-12-04) [XM] | Tải bản gốc từ trang từng ảnh trên Flickr (nút tải, cỡ "Original") | Ảnh Apollo độ phân giải cao, cả cuộn phim Hasselblad | Đây là bản quét của người lưu trữ độc lập (Kipp Teague), không phải NASA. Một bản sao tuyên bố năm 2015 trên web khác gắn CC BY-NC-SA, có thể chỉ cho phần chữ [CXM]. Ghi "NASA / Project Apollo Archive" |
| **Flickr Commons `nasacommons`** | Ảnh lịch sử | Mã 7 = "No known copyright restrictions" [XM] | Flickr | Ảnh lịch sử NASA | "Không biết có hạn chế" chưa phải là bảo đảm. Đối chiếu với images.nasa.gov |
| **Freesound** (chỉ mục CC0) | Âm thanh, hiệu ứng | Ba giấy phép: CC0, CC BY, CC BY-NC. CC0 dùng gần như mọi việc. [XM] https://freesound.org/help/faq/ | Lọc theo giấy phép trên trang tìm | Tiếng nền, tiếng máy | Không nhận là tác giả. CC BY-NC thì **cấm** (kênh kiếm tiền) |
| **YouTube Audio Library** (giấy phép chuẩn, "Attribution not required") | Nhạc, hiệu ứng | Thành viên YPP **được kiếm tiền** với nhạc và hiệu ứng trong Audio Library. Bài tải từ đây "won't be claimed ... through the Content ID system". [XM] https://support.google.com/youtube/answer/3376882 | YouTube Studio > Audio Library | Nhạc nền | Trang không nói về dùng ngoài YouTube. Chỉ dùng trên YouTube |

### Tầng B: dùng được, nhưng phải ghi tên hoặc kiểm từng file

| Nguồn | Loại | Giấy phép + trang chính sách | Cách lấy | Mạnh về đề | Cạm bẫy |
|---|---|---|---|---|---|
| **ESA**, chỉ các mục ghi rõ **CC BY-SA 3.0 IGO** | Video, ảnh | Chỉ áp dụng "where expressly stated". Ví dụ ghi: "ESA/DLR/FU Berlin, CC BY-SA 3.0 IGO". Phải ghi nguồn, nêu thay đổi, link tới giấy phép. [XM] https://www.esa.int/Services/Creative_Commons_Attribution-ShareAlike_3.0_IGO_CC_BY-SA_3.0_IGO_licence | esa.int/ESA_Multimedia, xem dòng bản quyền dưới từng video, ảnh, hoặc phần credit cuối video | Rosetta, Huygens, Mars Express, Giotto, Ariane, phi hành gia ESA (đề hợp DACH) | (1) **Mục không ghi CC thuộc điều khoản chuẩn của ESA: cấm dùng thương mại "such as ... entertainment, advertisement, merchandising"**, cần văn bản cho phép riêng. Kênh kiếm tiền nên coi là thương mại → tầng C. [XM] https://www.esa.int/terms-and-conditions/terms-and-conditions-for-images-and-videos. (2) **ShareAlike (chia sẻ tương tự)**: ESA cho biết thay đổi lớn mà không chia sẻ lại cùng giấy phép thì cần miễn trừ (waiver). Ghép clip vào video có tính là "tác phẩm phái sinh" buộc cả video theo BY-SA không: chưa rõ [CXM]. Dùng clip ngắn, ít sửa, ghi tên đầy đủ. (3) Logo ESA không thuộc giấy phép. (4) Video ESA dựng sẵn có nhạc: bỏ tiếng |
| **ESO** (Đài thiên văn Nam châu Âu) | Ảnh, video | **CC BY 4.0**, ghi "ESO" (kèm tên tác giả nếu có), rõ ràng và giữ nguyên chữ. **Nhạc không thuộc CC**, trừ "Music Archive". Logo ESO không thuộc giấy phép. Một số trang lưu trữ có ảnh bên thứ ba. [XM] https://www.eso.org/public/copyright/ | eso.org/public/videos, eso.org/public/images | Thiên văn, kính thiên văn, bầu trời Chile | Bỏ tiếng gốc. Không phải đề "sứ mệnh vũ trụ" chính, dùng làm cảnh bổ trợ |
| **NASA/JPL-Caltech** (jpl.nasa.gov, Photojournal) | Ảnh, video | "May be used for any purpose without prior permission", trừ trường hợp đặc biệt. Ghi "Courtesy NASA/JPL-Caltech". Logo JPL, NASA cần duyệt. Tư liệu bên thứ ba có hạn chế, ghi trong chú thích. JPL **không cấp phép từng ảnh**. [XM] https://www.jpl.nasa.gov/jpl-image-use-policy | Photojournal (photojournal.jpl.nasa.gov), images.nasa.gov | Voyager, Viking, các rover Sao Hỏa, Cassini, Galileo | JPL thuộc Caltech nên không tự động là tác phẩm chính phủ. Phải ghi credit đúng mẫu. Đọc chú thích từng file (ví dụ ảnh có "ESA", "MSSS", "University of Arizona" là bên thứ ba) |
| **NASA GSFC Flickr** (`gsfc`), **Webb** (`nasawebbtelescope`) | Ảnh | Mã 11 = **CC BY 4.0** (mẫu 25 ảnh, 2026-12-04) [XM] | Flickr | Hubble, Webb, Trái Đất | Ghi tên theo chú thích |
| **Wikimedia Commons** | Ảnh, ít video | Kiểm từng file qua API `prop=imageinfo&iiprop=extmetadata` (LicenseShortName, Artist, Credit) | Như `docs/footage-sources.md` | Ảnh lịch sử, ảnh Liên Xô cũ đã PD, ảnh Bundesarchiv | Thẻ PD trên Commons do người dùng gắn, có thể sai. Ảnh Liên Xô ghi "PD-RU-exempt" hay "PD-USSR" cần kiểm kỹ cho khán giả Đức [CXM] |
| **Bundesarchiv** qua Wikimedia Commons | Ảnh | Hơn 80.000 ảnh tặng năm 2008, **CC BY-SA 3.0 DE**. Hợp tác đã dừng; ảnh cũ vẫn ở lại Commons, không thêm ảnh mới. [XM-gián tiếp] https://commons.wikimedia.org/wiki/Commons:Bundesarchiv | Commons, tên file dạng `Bild_183-...` | V2, Peenemünde, Đức thời chiến và hậu chiến, CHDC Đức (Sigmund Jähn) | Ghi đúng mẫu: "Bundesarchiv, Bild xxx, Foto: Tên / CC BY-SA 3.0 DE". Bundesarchiv dừng hợp tác vì khoảng 95% lượt dùng ghi tên sai. **Phim của Bundesarchiv (Filmothek) không thuộc diện này**: dùng thương mại có tính phí, có thể có thêm phí bản quyền [XM-gián tiếp] https://www.bundesarchiv.de/im-archiv-recherchieren/archivgut-einsehen-und-nutzen/nutzungshinweise-nach-medienart/nutzung-von-filmen/ |
| **Deutsches Museum Digital** | Ảnh, tài liệu lưu trữ | Nhiều bản ghi mang CC BY-SA 4.0, nhưng không đồng nhất (có bản ghi CC BY-ND). Ghi "Deutsches Museum, München, Archiv" + số ảnh. [XM-gián tiếp] https://digital.deutsches-museum.de | Tải từ trình xem từng bản ghi | Lịch sử tên lửa Đức, Oberth, máy móc | Kiểm từng bản ghi. BY-ND thì không được cắt, sửa → bỏ |
| **Europeana** | Ảnh, ít video | Lọc `reusability=open` trên API Search hoặc trên cổng. [XM-gián tiếp] https://pro.europeana.eu/page/search | API Search với `reusability=open&media=true` | Tư liệu châu Âu thập niên 1950-1970 | "open" có thể gồm CC BY-SA. Dù lọc vẫn phải mở từng bản ghi xem giấy phép thật |
| **Freesound CC BY**, **YouTube Audio Library CC** | Âm thanh, nhạc | Ghi tên tác giả trong mô tả video. [XM] (link như tầng A) | | | Quên ghi tên là vi phạm. Studio tạo sẵn câu ghi tên cho nhạc CC |
| **CriticalPast** | Video | Dịch vụ trả tiền. Tự mô tả là bán giấy phép "royalty-free". Phần lớn tư liệu gốc từ chính phủ Mỹ. [XM-gián tiếp] https://criticalpast.com/all/faq | Mua từng clip | Nhanh khi cần cảnh cụ thể | Họ bán bản số hóa. Nếu cùng cảnh có ở NARA thì lấy NARA, miễn phí. Mua thì giữ hóa đơn |

### Tầng C: không dùng hoặc rủi ro cao

| Nguồn | Lý do (có link) | Ghi chú |
|---|---|---|
| **Logo, phù hiệu NASA, ESA, ESO, DLR, JPL, quân chủng Mỹ** | Không thuộc phạm vi công cộng hoặc giấy phép CC; luật bảo vệ. [XM] trang NASA, ESO, DVIDS, DLR nêu trên | Logo xuất hiện tự nhiên trong cảnh gốc thì được. Không dùng logo làm đồ họa, thumbnail |
| **ESA, mục không ghi CC BY-SA 3.0 IGO** | Cấm thương mại, cần văn bản riêng. [XM] https://www.esa.int/terms-and-conditions/terms-and-conditions-for-images-and-videos | Có thể xin phép qua spaceinvideos@esa.int. Chưa thử |
| **DLR** (Trung tâm Hàng không Vũ trụ Đức) | **CC BY-NC-ND 3.0 DE**: cấm thương mại, cấm sửa. Mục chỉ ghi "Quelle: DLR" không có giấy phép CC, chỉ cho báo chí, truyền hình. [XM] https://www.dlr.de/de/service/impressum | **Bất ngờ:** không phải CC BY. Ngoại lệ: ảnh do ESA phát hành dưới CC BY-SA 3.0 IGO có tên DLR trong credit (ví dụ "ESA/DLR/FU Berlin") thì theo giấy phép ESA → tầng B. Flickr `dlr_de`: mã 0, "All Rights Reserved" |
| **JAXA / ISAS** | Dùng thương mại hay có lợi nhuận **cần đồng ý trước**, nộp đơn qua JAXA Digital Archives, có thể tính phí. [XM] https://www.isas.jaxa.jp/en/imagepolicy/ | Hayabusa, Kaguya: phải xin phép. Video HDTV Kaguya chuyển yêu cầu thương mại sang NHK International [XM-gián tiếp] |
| **CSA** (Cơ quan Vũ trụ Canada) | "May not reproduce ... for the purposes of commercial redistribution" khi chưa có văn bản. [XM] https://www.asc-csa.gc.ca/eng/terms.asp | Video kiếm tiền có phải "commercial redistribution" không: mờ. Tránh. Cảnh phi hành gia Canada trên ISS thường có bản NASA tương đương |
| **CNES** | Trang báo chí nói ảnh tải về "libres de droits" kèm điều kiện và ghi nguồn. Trang pháp lý giữ toàn quyền và cần văn bản. [XM-gián tiếp] https://presse.cnes.fr/en/illustrate-your-stories , https://cnes.fr/mentions-legales | Hai trang mâu thuẫn. Coi là C cho tới khi có văn bản |
| **Roscosmos** | Không tìm thấy điều khoản cho phép tái sử dụng [CXM] | Phim Liên Xô và Nga hiện đại: tránh. Dùng bản phim do chính phủ Mỹ dựng lại (NARA) |
| **SpaceX** (Flickr `spacex`) | 25 ảnh mới nhất mang mã 2 = **CC BY-NC 2.0** (kiểm 2026-12-04) [XM]. Lịch sử: 2015 chuyển sang phạm vi công cộng, tháng 12/2019 đổi sang BY-NC [XM-gián tiếp, báo Vice, Gigazine] | **Bất ngờ cũ:** từng là CC0 nhưng đã rút. Video YouTube của SpaceX có bản quyền. Cảnh SpaceX trong thư viện NASA cũng nên tránh nếu là camera SpaceX |
| **Blue Origin, Rocket Lab** | Thư viện ảnh nói "for media download and use", ghi tên công ty. Điều khoản web giới hạn dùng cá nhân. [CXM] https://rocketlabusa.com/about/gallery | Không có giấy phép thương mại rõ ràng. Tránh |
| **NASA Flickr của các trung tâm**: `nasahqphoto`, `nasa2explore` (mã 16 = CC BY-NC-ND 4.0), `nasakennedy` (13, 14 = BY-ND, BY-NC 4.0), `nasamarshall` (14 = BY-NC 4.0), `nasa_jsc_photo` (1 = BY-NC-SA 2.0) | Mã giấy phép đọc từ trang Flickr ngày 2026-12-04 (25 ảnh mới nhất mỗi tài khoản) [XM] | **Bất ngờ:** ảnh NASA trên Flickr lại gắn NC/ND. Lý do chưa rõ (có thể vì nhiều nhiếp ảnh gia là nhà thầu) [CXM]. Cách xử lý: **tìm cùng ảnh trên images.nasa.gov** và lấy từ đó. Không lấy qua Flickr |
| **Flickr `europeanspaceagency`** | Mã 0 "All Rights Reserved" và mã 11 CC BY 4.0 lẫn lộn [XM] | Kiểm dòng giấy phép trong mô tả từng ảnh. Ưu tiên esa.int |
| **British Pathé, Getty, AP, Reuters, Bundesarchiv Filmothek (khi chưa mua)** | Có bản quyền hoặc tính phí | Như `docs/footage-sources.md` |
| **Bản phục chế thương mại**: Spacecraft Films (DVD), phim "Apollo 11" (2019), "Moonwalk One", "For All Mankind" (1989) | Bản gốc là phim NASA, nhưng bản quét, phục chế, dựng mới thuộc người làm phim. Rất dễ dính Content ID | Xem phần 3 |
| **Periscope Film và kênh re-upload phim cũ** | Hay đăng phim chính phủ PD kèm logo hoặc bản quét riêng. Chưa xác minh họ đòi bản quyền [CXM] | Chỉ dùng làm manh mối tìm tên phim, rồi lấy bản ở NARA |
| **Phim tài liệu truyền hình, tranh nghệ sĩ** (ví dụ tranh của Leonov) | Có bản quyền | |
| **Freesound CC BY-NC**, nhạc "royalty-free" từ kênh YouTube lạ | NC cấm kiếm tiền. YouTube chỉ bảo đảm nhạc trong Audio Library [XM] | |

---

## 2. Quy trình kiểm giấy phép từng file

### 2.1 Các bước
1. **Ưu tiên nguồn gốc.** Tìm file ở nơi phát hành đầu tiên: images.nasa.gov, NARA, JPL Photojournal, esa.int. Không lấy từ bản re-upload.
2. **Đọc dòng bản quyền hoặc credit của chính file đó**, không suy từ tên tổ chức.
   - NASA: đọc `description` và `photographer`, `secondary_creator` trong metadata. Có chữ "Credit: SpaceX", "ESA", "Roscosmos", "courtesy of" → xử lý như bên thứ ba.
   - JPL: đọc chú thích. Mặc định ghi "NASA/JPL-Caltech".
   - ESA: tìm chữ "CC BY-SA 3.0 IGO". Không có → không dùng.
   - NARA: đọc "Use Restriction", "Access Restriction", nguồn hiến tặng.
   - Flickr: đọc dòng giấy phép trên trang ảnh. Mã 0-6, 13-16 không dùng. Mã 4, 5, 11, 12 dùng có ghi tên. Mã 7, 8, 9, 10 là PD hoặc gần PD.
   - archive.org: đọc trường `licenseurl` qua `https://archive.org/metadata/<id>`. Thẻ do người tải lên tự gắn, nên vẫn kiểm nguồn gốc.
   - Commons: API `extmetadata`.
3. **Tắt tiếng gốc** của mọi video dựng sẵn (NASA, SVS, ESA, ESO, newsreel). Chỉ giữ tiếng gốc khi là tiếng thật của sự kiện (không-đất, phòng điều khiển), lấy từ bản NASA.
4. **Soi hình**: không có watermark, logo kênh khác, chữ của bên dựng phim, khung "restored by".
5. **Lưu bằng chứng ngay khi tải**: URL trang nguồn, URL file, ngày tải, dòng giấy phép nguyên văn. Nên lưu bản ảnh chụp trang, hoặc `--write-info-json` khi dùng yt-dlp. Bằng chứng này để dùng khi kháng nghị Content ID.
6. **Ghi vào bảng nguồn của tập** (`research/<mã tập>/sources.md` hoặc cạnh `edl.json`).
7. Mục nào [CXM] thì không dùng cho tới khi kiểm xong.

### 2.2 Mẫu dòng bảng nguồn
```
| clip | nguồn (tổ chức) | tiêu đề / ID gốc | URL trang | giấy phép (nguyên văn) | credit line | tiếng gốc | ngày tải | bằng chứng |
|---|---|---|---|---|---|---|---|---|
| c07 | NASA (KSC) | KSC-19690716-MH-NAS01-0001 | https://images.nasa.gov/details/... | NASA media, not copyrighted in US | NASA | tắt | 2026-12-05 | metadata.json |
| c12 | NARA, RG 255-WS | <National Archives Identifier> | https://catalog.archives.gov/id/... | Use Restriction: Unrestricted | Courtesy: National Archives and Records Administration | tắt | ... | ảnh chụp trang |
| c15 | ESA | <tên video> | https://www.esa.int/ESA_Multimedia/Videos/... | CC BY-SA 3.0 IGO | ESA/<tác giả>, CC BY-SA 3.0 IGO | tắt | ... | ảnh chụp trang |
| c20 | DVIDS / U.S. Space Force | <DVIDS ID> | https://www.dvidshub.net/video/... | US Gov work, DoW disclaimer | U.S. Space Force video by <tên> | tắt | ... | ... |
```

### 2.3 Mẫu credit trong mô tả video (tiếng Đức)
```
Bildquellen / Filmmaterial:
NASA; NASA/JPL-Caltech; Courtesy: National Archives and Records Administration;
ESA/<Urheber>, CC BY-SA 3.0 IGO (https://creativecommons.org/licenses/by-sa/3.0/igo/), Ausschnitt bearbeitet;
Bundesarchiv, Bild 183-XXXX, Foto: <Name>, CC BY-SA 3.0 DE;
ESO, CC BY 4.0.
The appearance of U.S. Department of War (DoW) visual information does not imply or constitute DoW endorsement.
Musik: <tên bài> – <nghệ sĩ> (YouTube Audio Library).
Dieses Video ist nicht mit der NASA, ESA oder anderen Behörden verbunden und wird nicht von ihnen unterstützt.
```
Câu cuối (không liên kết, không được bảo trợ) giúp tránh ngụ ý "endorsement" mà NASA và DVIDS cấm.
Với CC BY-SA, ESA yêu cầu ghi nếu có thay đổi ("Ausschnitt bearbeitet": đoạn trích đã chỉnh sửa).

---

## 3. Rủi ro Content ID và "reused content"

### 3.1 Content ID (hệ thống nhận diện nội dung tự động) bắt nhầm tư liệu NASA
Đây là rủi ro thật, đã xảy ra nhiều lần:
- Video hạ cánh Curiosity (2012) trên kênh NASA bị gỡ do khiếu nại tự động, theo Techdirt là của National Geographic. https://www.techdirt.com/2012/08/06/curiositys-mars-landing-video-disappears-youtube-due-to-bogus-copyright-claim/
- Năm 2020, bản phát sóng phóng tàu của chính NASA bị chặn do khiếu nại của NBC và Disney. Cơ chế: đài truyền hình phát lại hình NASA, đưa chương trình của họ vào Content ID, rồi hệ thống khớp ngược lên hình gốc. https://www.techdirt.com/2020/06/02/just-as-copyright-office-tries-to-ignore-problem-bad-takedowns-nbc-disney-take-down-nasas-public-domain-space-launch/ (trang chặn máy đọc; nội dung theo trích đoạn tìm kiếm)
- Năm 2022, một người lưu trữ phim bị nhiều khiếu nại giả trên cảnh Apollo. https://boingboing.net/2022/07/21/copyright-trolls-claim-public-domain-footage-of-apollo-moon-landing-on-youtube.html (nội dung theo trích đoạn tìm kiếm)

**Ai hay khiếu nại** (theo các vụ trên và suy luận, chưa có danh sách chính thức):
- Đài truyền hình và kênh tài liệu (NBC, Disney/National Geographic) đã dùng cảnh NASA trong chương trình.
- Bên làm phim tài liệu dùng bản phục chế mới. **Phim "Apollo 11" (2019)** dùng phim 65mm/70mm tìm thấy trong NARA và do đội làm phim tự quét. [XM-gián tiếp] https://www.archives.gov/news/articles/apollo-11-screening. Bản quét, chỉnh màu và âm thanh của phim này có bảo hộ hay không, và họ có đăng Content ID không: **chưa xác minh** [CXM]. Cứ coi như có rủi ro. Không lấy cảnh 65mm từ trailer hay bản re-upload của phim này.
- Người bán bản phục chế (Spacecraft Films, các kênh "restored/upscaled/colorized"). Phần sửa mới có thể có bảo hộ riêng.
- Nhà phát hành nhạc thư viện, khi video giữ lại nhạc trong clip NASA, SVS, ESA.

**Cách phòng:**
1. Lấy **file gốc của cơ quan** (images.nasa.gov, NARA), không lấy bản đã phục chế, upscale, tô màu của người khác. Cảnh có cùng nội dung nhưng file gốc khác vẫn có thể bị khớp, nhưng mình có bằng chứng để kháng nghị.
2. **Tắt tiếng gốc** trừ tiếng không-đất lấy từ NASA. Nhạc là nguồn Content ID phổ biến nhất.
3. Nhạc nền chỉ lấy từ YouTube Audio Library: YouTube cam kết nhạc này không bị Content ID. [XM]
4. Lưu URL nguồn, dòng giấy phép và ảnh chụp trang cho từng clip (phần 2).
5. Đăng video ở chế độ không công khai (unlisted) hoặc riêng tư trước 1-2 ngày để xem có claim không, rồi mới công khai. (Thực hành phổ biến, không phải quy định.)
6. Không dùng cảnh mà mình chỉ thấy trong phim tài liệu thương mại.

**Quy trình kháng nghị (dispute)** [XM] https://support.google.com/youtube/answer/2797454:
- Lý do hợp lệ: có đủ quyền, ngoại lệ bản quyền (như fair use), hoặc khớp nhầm. "Public domain" không đứng riêng thành một lý do, mà có link tới mục giải thích. Với tư liệu NASA, chọn "có đủ quyền / tư liệu phạm vi công cộng" và dán link nguồn NASA, NARA.
- Bên khiếu nại có **30 ngày** trả lời. Không trả lời thì claim hết hiệu lực. Nếu video bị chặn có thể "Escalate to Appeal", bên khiếu nại có 7 ngày.
- Kiếm tiền được khôi phục tự động khi mọi claim được gỡ.
- **Rủi ro:** nếu bên khiếu nại bác và gửi yêu cầu gỡ hợp lệ, video bị gỡ và kênh nhận **gậy bản quyền (copyright strike)**. Lạm dụng kháng nghị có thể bị phạt kênh. Kháng nghị đã gửi thì không rút lại được.
- Lời khuyên thực tế: nếu claim chỉ dính một đoạn nhỏ, cân nhắc **cắt hoặc thay đoạn đó** trong Studio thay vì kháng nghị, nhất là khi bằng chứng chưa chắc.

### 3.2 Chính sách "reused content" (nội dung dùng lại) của YPP
[XM] https://support.google.com/youtube/answer/1311392
- Định nghĩa: kênh dùng lại nội dung đã có trên YouTube hoặc nguồn khác "without adding significant original commentary, substantive modifications, or educational or entertainment value".
- Không được kiếm tiền: ghép clip "with little or no narrative", tải và đăng lại không thay đổi đáng kể, sửa nhẹ rồi nhận là của mình.
- Được kiếm tiền: ví dụ "Edited footage from other creators where you add a storyline and commentary". Điều kiện: người xem thấy "a meaningful difference".
- Chính sách áp dụng **cả khi có quyền dùng** ("even if you have permission"). Nghĩa là: **tư liệu hợp pháp không đủ để được kiếm tiền.** Trang không nhắc riêng tới tư liệu phạm vi công cộng.

**Ý nghĩa cho Raumzeugen** (kênh gần như toàn tư liệu lưu trữ):
1. Lời kể Konrad là phần chính, có cốt truyện riêng (khuôn 6 phần trong `docs/channel-dna.md`). Không để đoạn dài chỉ chạy cảnh gốc kèm tiếng gốc.
2. Dựng lại: cắt ngắn theo câu, trộn nhiều nguồn, không đăng nguyên đoạn dài của một phim.
3. Thêm giá trị riêng: bản đồ, dòng thời gian, sơ đồ quỹ đạo, thẻ dữ kiện có nguồn, trích lời gốc có dịch tiếng Đức.
4. Không lấy nguyên cấu trúc của một phim NASA hay một phim tài liệu khác (cùng thứ tự cảnh, cùng nhịp).
5. Mỗi tập khác nhau về câu chuyện, cú lật và đồ họa (luật cứng số 8, chính sách inauthentic content).
6. Tránh đặt tiêu đề như bản gốc ("NASA Film 1969 ...").

---

## 4. Danh sách chưa xác minh [CXM]

1. Trang FAQ của SVS (svs.gsfc.nasa.gov/help/) không mở được từ máy kiểm. Câu "public domain unless otherwise noted" và câu về nhạc có bản quyền lấy từ trích đoạn tìm kiếm.
2. Video trên kênh YouTube và NASA+ của NASA: có chứa nhạc đã đăng Content ID không. Chưa có câu chính thức của NASA.
3. Lý do các tài khoản Flickr NASA (HQ, Kennedy, Marshall, JSC) gắn giấy phép NC/ND. Kiểm chỉ trên 25 ảnh mới nhất mỗi tài khoản.
4. Ảnh Project Apollo Archive: mâu thuẫn giữa Public Domain Mark trên Flickr và một bản sao tuyên bố CC BY-NC-SA năm 2015.
5. Giấy phép của bản số hóa 30 kênh âm thanh phòng điều khiển Apollo 11 (UT Dallas, exploreapollo.org, apolloinrealtime.org).
6. Phim "Apollo 11" (2019): bản quét và phục chế 65mm có được bảo hộ riêng không, có đăng Content ID không.
7. Periscope Film, Spacecraft Films: có khiếu nại Content ID trên cảnh NASA không.
8. CriticalPast: giá, và clip mua có thật là PD không.
9. Roscosmos: không tìm thấy điều khoản dùng lại.
10. CNES: hai trang mâu thuẫn ("libres de droits" so với "mọi quyền thuộc CNES").
11. Blue Origin, Rocket Lab: điều khoản dùng thương mại ảnh, video thư viện báo chí.
12. ESA CC BY-SA 3.0 IGO: ghép clip vào video dài có buộc cả video theo ShareAlike không.
13. USGS: trang chính sách không mở được.
14. Cảnh Liên Xô bên trong phim "Soviets in Space" và ảnh Liên Xô gắn PD trên Commons: tình trạng tại Đức, Áo, Thụy Sĩ.
15. Universal Newsreel: tài liệu nói năm chuyển quyền khác nhau (1974 theo NARA, 1976 theo nguồn khác); tư liệu bên thứ ba bên trong.
16. JAXA: một số bộ dữ liệu quan sát Trái Đất cho dùng thương mại nếu báo trước. Chưa xem chi tiết vì ít liên quan.
17. Trang chính sách JPL không nói về nhạc trong video JPL.
