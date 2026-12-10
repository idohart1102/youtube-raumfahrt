Đã nghe trực tiếp toàn bộ [thu.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-lexicon_20261210-125831/thu.mp3) (13 câu thử vòng 2 cho tập E008).

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | Nancy-Grace-Roman-Weltraumteleskops | ĐÚNG | Nän-si Gräjs Roh-men Weltraumteleskops (đọc chuẩn họ Anh "Rohmen", tự nhiên) | |
| 2 | Nancy-Grace-Roman-Weltraumteleskops (chữ gốc) | SAI | Nän-si Gräjs Ro-mahn Weltraumteleskops (đọc "Roman" thành từ tiếng Đức "tiểu thuyết") | Nancy-Grace-Rohmen-Weltraumteleskops |
| 3 | WFIRST | ĐÚNG | Weh-Först (chữ W kiểu Đức rõ + First tự nhiên theo lối phim tài liệu Đức) | |
| 4 | WFIRST (chữ gốc) | SAI | Wö-Först (nuốt âm chữ W thành âm lướt gượng, không ra "Weh" cũng không ra "Double-U") | Weh-Först |
| 5 | Julie McEnery | ĐÚNG | Dschuli Mäkk-Enneri (đọc đúng tên và họ gốc tiếng Anh) | |
| 6 | Julie McEnery (chữ gốc) | SAI | Schuli Mäkk-Enneri (đọc "Julie" theo kiểu Pháp thiếu âm đầu /d/) | Dschuli McEnery |
| 7 | PAM | SAI | Pi-A-Em (chữ đầu bị lây ngữ cảnh tiếng Anh ngay trước đó nên đọc "Pi" /piː/, hai chữ sau đọc kiểu Đức "A-Em", nửa Anh nửa Đức) | Peh-A-Em |
| 8 | PAM (chữ gốc) | SAI | Pahm (đọc kiểu Đức âm a dài/trầm, không ra chữ viết tắt Đức cũng không ra "Päm" tiếng Anh) | Peh-A-Em |
| 9 | New Norcia | ĐÚNG | Nju Norscha (đúng cách đọc chuẩn Úc/ESA, mượt và rõ) | |
| 10 | New Norcia (chữ gốc) | SAI | Có âm rác lặp đầu câu ("son-soind, son-soind"); tên đọc thành Nju Nortschia (kiểu Ý 3 âm tiết, sai cách đọc Úc/ESA) | Nju Norscha |
| 11 | Beta Carinae | SAI | Beta Kari-Né (trọng âm bị kéo xuống âm cuối và khép thành /eː/ nghe như từ tiếng Pháp, sai trọng âm chuẩn thiên văn Đức Ka-RI-nä) | Beta Karihnä |
| 12 | Beta Carinae (chữ gốc) | SAI | Beta Kari-Na-e (tách đuôi "-ae" thành 2 âm tiết "-a-e" và dồn trọng âm vào "-na-") | Beta Karihnä |
| 13 | Abell 3128 | ĐÚNG | Ahbel einunddreißig achtundzwanzig (tên đọc tự nhiên theo lối thiên văn Đức phổ biến, số đọc rõ ràng) | |

### Tóm tắt kết quả vòng 2
- **5/7 mục từ điển đã ĐẠT** (giữ nguyên trong `core/lexicon.yaml`): `Nancy-Grace-Roman-Weltraumteleskops` (#1), `WFIRST` (#3), `Julie McEnery` (#5), `New Norcia` (#9), `Abell 3128` (#13). Toàn bộ 6 bản chữ gốc đối chứng đều SAI (trong đó câu #10 còn phát sinh âm rác đầu câu), xác nhận cần giữ mục từ điển.
- **2/7 từ CHƯA ĐẠT** (cần sửa và nghe thử lại vòng 3):
  1. `PAM` (#7): `Pe-A-Em` bị đọc thành "Pi-A-Em" do đứng ngay sau cụm tiếng Anh *Precision Alignment Mechanisms*. Đề xuất đổi thành `Peh-A-Em` (thêm `h` để ép âm `/eː/` Đức như `Weh-Först`; hoặc nếu muốn đọc thành từ kiểu NASA thì thử `Päm`).
  2. `Beta Carinae` (#11): `Beta Karinä` bị dồn trọng âm xuống âm cuối ("Kari-Né"). Đề xuất đổi thành `Beta Karihnä` (hoặc `Beta Karínä`) để kéo trọng âm dài về đúng âm tiết thứ hai `Ka-RI-nä`.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 71; LỖI NẶNG: 2
