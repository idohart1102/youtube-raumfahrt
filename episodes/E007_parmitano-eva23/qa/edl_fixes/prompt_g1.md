You are Opus 5.5 High fixing failed contact-sheet scenes for Raumzeugen E007 (g1: ['ch00', 'ch01', 'ch02']).
Below are 25 scenes that GPT 6.2 sol marked SỬA in qa/sheet_review.md, followed by the verified clean replacement catalog.

CRITICAL RULES (MUST FOLLOW 100%):
1. Return ONLY a single valid JSON object mapping scene_id -> updated scene dict (complete replacement for that scene object in edl.json). No markdown fences, no commentary outside JSON.
2. Preserve `id`, `at`, `ch` (if present), and `oton` (if present) on every scene!
3. NEVER use F11 (Soyuz rollout), F13 > 45s (astronomy graphics), F04 > 50s (NASA_Technology/wildlife), Russian EVA I23-I28/I55-I65, or random Earth/cracker photos I82-I108!
4. Every photo/doc ID (`I...`, `D...`) you pick MUST be unique within your group (never repeat the same photo/doc across two scenes). If a photo is marked `used=True`, ONLY reuse it if you are fixing a scene that already uses it or if you mark `reuse_ok` — better: pick `used=False` photos/docs or clean unused video shots (`F01`, `F02`, `F03`, `F05`, `F06`, `F09`, `F12`)!
5. Keep video clips cleanly spaced: never pick two `in` timestamps within 10s of each other from the same `Fxx` file!
   - Group partition hint to avoid cross-group collisions on F01/F03/F02/F05/F06/F09/F12:
     * g1 (ch00-ch02): prefer F03 (EVA-22), F05, F06, F09, and F01 in=[20..300]
     * g2 (ch03-ch05): prefer F01 in=[300..900], F02 in=[0..300], F12 in=[0..200]
     * g3 (ch06-ch08): prefer F01 in=[900..1500], F02 in=[300..700], F12 in=[200..500], D01-D04, D09, D10, D12
     * g4 (ch09-ch10): prefer F01 in=[1500..2200], F02 in=[700..1200], F12 in=[500..900], D05-D08, D11, I124-I136, I18-I22
6. For `kind: "doc"`, ALWAYS set `focus: {"x": 0.5, "y": 0.45, "z": 1.45, "at": <same string as scene at>}` and `year: 2014`.
7. For `kind: "photo"`, ALWAYS set `kb` (one of `"zoom_in"`, `"zoom_out"`, `"pan_left"`, `"pan_right"`) and accurate `year`. If it is a portrait of a person, add `"anchor": "top"` so faces are not cropped.
8. For `kind: "video"` (or `"clip"`), keep `kind: "video"`, `src`, `in`, and `year` accurate (2013 for EVA-23/22, 2014 for Gerst, etc.).
9. Fix minor layout bugs GPT noted:
   - `ch05_s04`: move `"Erdschatten"` label left/down away from top-right Logo R (e.g. `x: 0.35, y: 0.25`).
   - `ch09_s19` / `ch09_s20`: adjust label coordinates so `"Saugpolster"` is outside helmet contour at nape and `"Schnorchel"` points directly to snorkel at mouth.
   - `s106` / `s107`: keep photo as-is (Logo R is automatically overlaid by Remotion; just ensure no `no_logo` flag).
   - Remove any misleading `infocard` on scenes that do not match the exact moment (or keep `infocard` short <=10 words with `" · "` separator when on matching footage/doc).
   - If a scene is a genuine stand-in for an abstract/general sentence (like `s104`, `s105`), either use `D07` (Normalization of Deviance MIB page) or set `"stand_in": true` and remove `infocard`.

## FAILED SCENES IN g1 (25 scenes)
[
  {
    "id": "s073",
    "ch": "ch00",
    "current": {
      "id": "s073",
      "at": "ch00_1",
      "kind": "clip",
      "src": "F01",
      "in": 263.8,
      "year": 2013,
      "why": "Hook hạng 1 h01 (qa/hook_rank.json): cận găng tay trên vỏ trắng trạm, cánh pin, khoảng đen; sạch chữ, không thẻ/chú thích. Hết ở 'Raumstation' = 5.74 s lời + lead_in 0.8 ≈ 6.5 s (nguồn 263.8-270.3, gọn trong cảnh 263.8-270.7)."
    },
    "gpt_issue": "[major] Cảnh mở gọi tên Luca Parmitano lần đầu, nhưng cả bốn khung chỉ cho thấy góc nhìn sát vỏ ISS và găng tay; không nhận ra người.",
    "gpt_fix": "Mở bằng cận cảnh Luca có dấu hiệu nhận diện rõ trong tư liệu EVA-23 ngày 16/7/2013; giữ điểm cắt đầu ở khoảng 6,5 giây."
  },
  {
    "id": "s00_09",
    "ch": "ch00",
    "current": {
      "id": "s00_09",
      "at": "ch00_2:knappe",
      "kind": "clip",
      "src": "F01",
      "in": 247.53,
      "year": 2013,
      "why": "'Eine knappe halbe Stunde vorher ... Funkspruch noch ruhig': nhịp chậm, chi tiết vỏ trạm và dây cáp lúc đầu EVA, dẫn vào tiếng gốc. Nguồn 41.2-46.2 (cảnh 40.5-48.4, né tím nhẹ khung đầu)."
    },
    "gpt_issue": "[minor] Khung cuối s00_09 và khung đầu s00_10 gần như cùng bố cục găng tay và thành ISS; găng tay nhảy vị trí ngay điểm cắt.",
    "gpt_fix": "Nối liền đoạn F01 qua mốc 41,5 giây nếu có đủ hình, hoặc đổi s00_09 sang một góc EVA-23 khác để dành cú cận cho lời trích."
  },
  {
    "id": "ch01_s04",
    "ch": "ch01",
    "current": {
      "id": "ch01_s04",
      "ch": "ch01",
      "at": "ch01_2:Im",
      "kind": "illus",
      "depth": true,
      "year": 2013,
      "illus_method": "c",
      "illus_reason": "Không có hình thật bên trong mũ lúc nước bò quanh đầu (camera mũ quay ra ngoài, D02 chỉ là ảnh sau EVA). Mặt cắt mũ EMU (9router, ref bản vẽ D03) với đầu mô hình không mặt người; mũi tên lộ trình gáy → tai → mắt → mũi/miệng theo F27. Nền 9router.",
      "illus": {
        "method": "c",
        "layers": [
          {
            "img": "bg01",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 1.0,
            "h": 1.0,
            "depth": 0.3,
            "pan": 30
          },
          {
            "img": "sub01",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 0.62,
            "h": 0.735,
            "depth": 1.2,
            "pan": 40
          }
        ],
        "items": [
          {
            "tag": "path",
            "d": "M770,650 C790,590 840,540 900,525",
            "at": "ch01_2:Nacken",
            "dur": 1.2,
            "color": "ice",
            "width": 4
          },
          {
            "tag": "circle",
            "x": 905,
            "y": 522,
            "r": 34,
            "at": "ch01_2:Ohren",
            "dur": 0.7,
            "color": "ice",
            "width": 3,
            "grow": true
          },
          {
            "tag": "path",
            "d": "M905,522 C960,480 1020,462 1078,470",
            "at": "ch01_2:Augen",
            "dur": 1.0,
            "color": "ice",
            "width": 4
          },
          {
            "tag": "path",
            "d": "M1078,470 C1130,490 1150,530 1140,575 M1122,560 L1140,575 L1155,555",
            "at": "ch01_2:Nase",
            "dur": 1.0,
            "color": "ice",
            "width": 4
          },
          {
            "tag": "circle",
            "x": 1135,
            "y": 565,
            "r": 58,
            "at": "ch01_2:Mund",
            "dur": 0.8,
            "color": "ice",
            "width": 3,
            "dashed": true,
            "grow": true
          }
        ],
        "camera": {
          "from": {
            "x": 0,
            "y": 0,
            "s": 1.0,
            "tilt": 0
          },
          "to": {
            "x": -40,
            "y": 10,
            "s": 1.12,
            "tilt": 8
          }
        }
      },
      "reason": "Sa bàn chiều sâu (~9,3 s, ch01_2.s3): màng nước bò theo đúng thứ tự lời, mỗi đoạn mũi tên neo vào từ Nacken/Ohren/Augen/Nase/Mund; camera đẩy dần về phía mặt."
    },
    "gpt_issue": "[major] Đến khung cuối chỉ thấy vệt xanh mờ ở phần sau và đỉnh đầu; hình chưa cho thấy nước lan qua mắt tới trước mũi và miệng như lời kể.",
    "gpt_fix": "Giữ góc cắt bên của mũ, tăng tương phản lớp nước và cho lớp nước lan từ gáy qua tai tới mắt, rồi tới trước mũi và miệng theo nhịp lời."
  },
  {
    "id": "ch01_s08",
    "ch": "ch01",
    "current": {
      "id": "ch01_s08",
      "ch": "ch01",
      "at": "ch01_4:Und",
      "kind": "still",
      "src": "I05",
      "motion": "auto",
      "year": 2013,
      "reason": "I05 Parmitano EVA-22 ngày 09.07.2013, cùng bộ đồ EMU 3011, đúng 'sein Anzug … eine Woche vorher'."
    },
    "gpt_issue": "[minor] Ảnh EVA-22 chụp ngày 9/7/2013, đúng với câu «một tuần trước», nhưng chưa có thẻ riêng ghi ngày ảnh. Mốc 16/7 ở thanh chương không phải ngày của ảnh.",
    "gpt_fix": "Thêm thẻ «9. Juli 2013» khi ảnh xuất hiện; giữ nguyên thanh thời gian chương."
  },
  {
    "id": "c02_01",
    "ch": "ch02",
    "current": {
      "id": "c02_01",
      "ch": "ch02",
      "at": "ch02_1",
      "kind": "clip",
      "src": "F03",
      "in": 74.46,
      "year": 2013,
      "note": "Mở chương: phỏng vấn Parmitano 2013 (áo ESA), cảnh 23.8-31.7 sạch, ~4.6 s dưới tên chương; không thẻ (tên chương 3.2 s)."
    },
    "gpt_issue": "[major] Cả ba khung đều không nhận ra Luca Parmitano khi lời lần đầu giới thiệu tên và tuổi của anh.",
    "gpt_fix": "Dùng chân dung Luca I14 có chuyển động máy nhẹ; đặt thẻ tên và tuổi ở lần giới thiệu này."
  },
  {
    "id": "c02_02",
    "ch": "ch02",
    "current": {
      "id": "c02_02",
      "ch": "ch02",
      "at": "ch02_1:Er",
      "kind": "clip",
      "src": "F04",
      "in": 182.45,
      "note": "\"Er stammt aus Paternò\": ảnh tuổi nhỏ trong phim hồ sơ (bé trong phao bơi), ~3.4 s, trong cảnh 151.2-159.0; ảnh viền đen là khuôn ảnh gốc của phim."
    },
    "gpt_issue": "[major] Cả ba khung là cảnh một nhóm người trong phòng, không cho thấy Paternò hay làm rõ liên hệ với quê của Luca.",
    "gpt_fix": "Đổi sang tư liệu xác thực về Paternò hoặc bản đồ định vị Paternò trên đảo Sicilia."
  },
  {
    "id": "ch03_s04",
    "ch": "ch02",
    "current": {
      "id": "ch03_s04",
      "ch": "ch02",
      "at": "ch02_1:Testpilot",
      "kind": "clip",
      "src": "F01",
      "in": 35.42,
      "note": "Cắt đúng từ \"Testpilot\": ảnh Parmitano quân phục Không quân Ý (khung B3), vào sau đoạn chồng hình 210-212, ~2 s, hết trước 215.0."
    },
    "gpt_issue": "[major] Cả ba khung là cảnh EVA trên ISS, không minh họa vai trò phi công thử nghiệm của Luca trong Không quân Ý. Nguồn là EVA kết thúc sớm ngày 16/7, không phải ngày 9/7 ở mốc chương.",
    "gpt_fix": "Thay bằng ảnh hoặc phim lưu trữ đã xác minh về Luca thời làm phi công thử nghiệm trong Không quân Ý."
  },
  {
    "id": "c02_04",
    "ch": "ch02",
    "current": {
      "id": "c02_04",
      "ch": "ch02",
      "at": "ch02_1:Im",
      "kind": "clip",
      "src": "F04",
      "in": 192.95,
      "year": 2013,
      "note": "\"Im Mai 2009 wählt ihn die ESA\": phỏng vấn, cảnh 20.0-23.8 vào sau mối nối, ~3.1 s (tới 'ESA')."
    },
    "gpt_issue": "[major] Cả ba khung là cảnh thiết bị thử nghiệm của NASA năm 2013, không phải đợt tuyển phi hành gia ESA tháng 5/2009. Hai khung đầu còn chữ @NASA_Technology.",
    "gpt_fix": "Bắt đầu tư liệu công bố lớp phi hành gia ESA tháng 5/2009 ngay từ đầu câu; sửa năm sự kiện trong metadata thành 2009."
  },
  {
    "id": "c02_05",
    "ch": "ch02",
    "current": {
      "id": "c02_05",
      "at": "ch02_1:ESA",
      "kind": "still",
      "src": "I23",
      "year": 2013,
      "motion": "auto",
      "infocard": {
        "type": "person",
        "text": "Luca Parmitano · ESA-Astronaut, 36",
        "at": 0.4,
        "dur": 3.5
      },
      "anchor": {
        "x": 0.5,
        "y": 0.4
      }
    },
    "gpt_issue": "[major] Ảnh trong ISS năm 2013 không khớp với lời về việc ESA tuyển Luca năm 2009 và khóa huấn luyện cơ bản ở Köln.",
    "gpt_fix": "Nối tư liệu tuyển chọn ESA 2009 từ cảnh trước, rồi cắt sang tư liệu khóa huấn luyện ở Köln khi lời chuyển ý; bỏ thẻ tuổi 36 ở đoạn hồi tưởng."
  },
  {
    "id": "s066",
    "ch": "ch02",
    "current": {
      "id": "s066",
      "at": "ch02_2",
      "kind": "clip",
      "src": "F11",
      "in": 151.7,
      "year": 2013
    },
    "gpt_issue": "[major] Cả bốn khung là cảnh vận chuyển tên lửa Soyuz năm 2013, trong khi lời kể về sáu tân phi hành gia gặp nhau tại Trung tâm Phi hành gia châu Âu ở Köln-Porz.",
    "gpt_fix": "Thay bằng ngoại cảnh EAC ở Köln-Porz khi nêu địa điểm, rồi cắt sang ảnh hoặc phim lưu trữ của đúng sáu thành viên khóa ESA 2009."
  },
  {
    "id": "s067",
    "ch": "ch02",
    "current": {
      "id": "s067",
      "at": "ch02_3",
      "kind": "clip",
      "src": "F11",
      "in": 124.61,
      "year": 2013
    },
    "gpt_issue": "[major] Cả bốn khung là cảnh chuẩn bị Soyuz trong nhà xưởng, không phải bể huấn luyện ở Köln. Không nhận ra Hervé Stevenin trong hình khi lời giới thiệu ông.",
    "gpt_fix": "Dùng tư liệu bể huấn luyện ESA ở Köln; cắt sang hình đã xác minh của Stevenin đúng lúc lời gọi tên ông."
  },
  {
    "id": "c02_08",
    "ch": "ch02",
    "current": {
      "id": "c02_08",
      "ch": "ch02",
      "at": "ch02_3:Später",
      "kind": "clip",
      "src": "F03",
      "in": 94.91,
      "year": 2013,
      "note": "Ngắt khối minh họa bằng tư liệu thật (Parmitano, phỏng vấn 2013) ở 'Später trainiert Parmitano', ~2.3 s tới 'Tauchbecken', trong cảnh 31.7-35.0."
    },
    "gpt_issue": "[major] Ba khung cho thấy cảnh thao tác ngoài ISS, không phải cảnh Parmitano tập dưới nước như lời đang dẫn vào.",
    "gpt_fix": "Đưa điểm cắt sang hình bể NBL ngay từ «Später trainiert Parmitano»; ưu tiên tư liệu đúng buổi tập nếu có."
  },
  {
    "id": "c02_11",
    "ch": "ch02",
    "current": {
      "id": "c02_11",
      "ch": "ch02",
      "at": "ch02_4",
      "kind": "clip",
      "src": "F11",
      "in": 7.69,
      "year": 2013,
      "note": "Sojus TMA-09M trong xưởng lắp ráp Baikonur (05/2013, F02): cẩu treo trên thân tên lửa, ~5.2 s tới 'von', trong cảnh 46.8-54.0."
    },
    "gpt_issue": "[major] Cả ba khung là cảnh chuẩn bị trong nhà xưởng, không phải cảnh Soyuz TMA-09M cất cánh ngày 28.5.2013.",
    "gpt_fix": "Cắt sang tư liệu phóng đúng chuyến Soyuz TMA-09M tại câu «Am 28. Mai 2013 startet er»."
  },
  {
    "id": "c02_12",
    "ch": "ch02",
    "current": {
      "id": "c02_12",
      "ch": "ch02",
      "at": "ch02_4:von",
      "kind": "clip",
      "src": "F11",
      "in": 2.49,
      "year": 2013,
      "note": "'von Baikonur zur ISS': cận cảnh kỹ sư siết bu-lông khớp nối, ~2.3 s, trong cảnh 40.0-46.8 (chữ trên áo là logo đồng phục, không phải chữ đài)."
    },
    "gpt_issue": "[major] Cả ba khung vẫn ở trong nhà xưởng, kéo dài hình chuẩn bị qua câu chốt về chuyến bay từ Baikonur tới ISS.",
    "gpt_fix": "Nối tiếp cú máy tên lửa rời bệ ở Baikonur từ cảnh trước, hoặc chuyển sang tư liệu chính Soyuz TMA-09M tiếp cận ISS."
  },
  {
    "id": "c02_14",
    "ch": "ch02",
    "current": {
      "id": "c02_14",
      "at": "ch02_4:Ein",
      "kind": "still",
      "src": "I24",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung là ảnh bộ đồ Nga từ Russian EVA 35, không phải phòng thí nghiệm Columbus hay thiết bị thí nghiệm của Parmitano.",
    "gpt_fix": "Thay bằng tư liệu ESA/NASA năm 2013 quay bên trong Columbus hoặc cho thấy thiết bị thí nghiệm của Parmitano tại đó."
  },
  {
    "id": "c02_18",
    "ch": "ch02",
    "current": {
      "id": "c02_18",
      "at": "ch02_5:Parmitano",
      "kind": "still",
      "src": "I25",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung lấy từ Russian EVA 35, không phải Parmitano trong bộ đồ trắng không sọc ở chuyến EVA đầu tiên cùng Cassidy.",
    "gpt_fix": "Thay bằng ảnh hoặc clip EVA-22 ngày 9/7/2013 cho thấy Parmitano trong bộ đồ trắng không sọc, ưu tiên khung lúc anh ra khỏi khoang khí."
  },
  {
    "id": "c02_19",
    "ch": "ch02",
    "current": {
      "id": "c02_19",
      "ch": "ch02",
      "at": "ch02_6",
      "kind": "clip",
      "src": "F11",
      "in": 25.31,
      "year": 2013,
      "infocard": {
        "type": "time",
        "text": "9. Juli 2013 · 12:02 UTC · EVA-22",
        "at": 1.0,
        "dur": 3.5
      },
      "note": "Băng NASA EVA-22: phi hành gia trên tay robot ngoài trạm, ~7 s trong cảnh 50.4-58.0 (bỏ cảnh 50.0-50.4 ám tím). Thẻ mốc thêm giờ + tên EVA (F10), cách thẻ Cassidy ~20 s."
    },
    "gpt_issue": "[major] Cả bốn khung là cận cảnh thiết bị Soyuz trên mặt đất, nhưng thẻ EVA-22 khiến người xem hiểu đây là hình cuộc đi bộ ngoài trạm ngày 9/7/2013.",
    "gpt_fix": "Thay bằng tư liệu EVA-22 ngày 9/7/2013 của Parmitano và Cassidy; đặt thẻ thời điểm trên hình đúng sự kiện."
  },
  {
    "id": "c02_20",
    "ch": "ch02",
    "current": {
      "id": "c02_20",
      "ch": "ch02",
      "at": "ch02_6:Luca",
      "kind": "clip",
      "src": "F11",
      "in": 39.76,
      "year": 2013,
      "note": "'erste Italiener ... Es läuft gut': đôi găng làm việc với thiết bị ngoài trạm (EVA-22), ~6.3 s tới 64.9, trước khung cháy hồng 65+."
    },
    "gpt_issue": "[major] Cả bốn khung cho thấy một kỹ thuật viên thao tác trên thiết bị Soyuz trong nhà xưởng, không phải cảnh Luca Parmitano đi bộ ngoài trạm như lời kể.",
    "gpt_fix": "Dùng ảnh hoặc clip EVA-22 thấy rõ Parmitano ngoài ISS, chọn góc khác ảnh selfie ở cảnh kế."
  },
  {
    "id": "c02_22",
    "ch": "ch02",
    "current": {
      "id": "c02_22",
      "ch": "ch02",
      "at": "ch02_7",
      "kind": "clip",
      "src": "F11",
      "in": 61.28,
      "year": 2013,
      "note": "Băng EVA-23 (16.07.2013): Parmitano (cờ Ý trên tay áo) ra cửa chốt gió; từ 'Sieben Tage später ... denselben Anzug' rơi giữa cảnh, ~7.3 s tới 63.65, trong cảnh 56.3-64.0 (bỏ 56.0-56.3)."
    },
    "gpt_issue": "[major] Cả bốn khung là cảnh Soyuz trong nhà xưởng, không khớp với bước ngoặt trong lời: bảy ngày sau, Parmitano mặc lại chính bộ đồ EVA đó.",
    "gpt_fix": "Dùng tư liệu chuẩn bị EVA-23 có Parmitano và bộ đồ đã được xác minh, hoặc dùng tài liệu gốc về việc tái sử dụng bộ đồ."
  },
  {
    "id": "ch03_s10",
    "ch": "ch00",
    "current": {
      "id": "ch03_s10",
      "at": "o03",
      "kind": "clip",
      "src": "F11",
      "in": 113.0,
      "year": 2013,
      "why": "o03 trên chính băng F01 gần đồng bộ (tiếng 135,6 s): Parmitano cờ Ý bên thiết bị (F01@132.7); không thẻ, không chú thích"
    },
    "gpt_issue": "[major] Tiếng gốc là Parmitano báo có nước ở sau đầu trong EVA, nhưng hai khung đầu là thiết bị Soyuz, khung cuối là một người trong nhà lắp ráp, không nhận ra Parmitano.",
    "gpt_fix": "Ngay từ đầu câu trích, dùng hình Parmitano trong EVA ngày 16/7/2013; nếu không có đoạn quay đúng lúc nói, dùng ảnh đúng buổi EVA đó."
  },
  {
    "id": "ch03_s20",
    "ch": "ch00",
    "current": {
      "id": "ch03_s20",
      "at": "o02",
      "kind": "clip",
      "src": "F11",
      "in": 250.07,
      "year": 2013,
      "why": "o02: bàn tay Parmitano trên thân trạm (F01@263.8, sạch; tránh vệt nhiễu giữa F01@270.7); không thẻ"
    },
    "gpt_issue": "[major] Cả ba khung là cảnh đưa Soyuz TMA-09M ra bệ, không phải sự cố EVA ngày 16/7/2013. Ba giây đầu tiếng gốc cũng không thấy Parmitano.",
    "gpt_fix": "Mở đoạn tiếng gốc bằng hình tư liệu của Parmitano ít nhất ba giây đầu, rồi cắt sang hình EVA đúng ngày nếu có."
  },
  {
    "id": "ch03_s29",
    "ch": "ch00",
    "current": {
      "id": "ch03_s29",
      "at": "o04",
      "kind": "clip",
      "src": "F13",
      "in": 50.93,
      "year": 2014,
      "why": "o04: thân trạm và tay Parmitano (F01@295.3), bỏ đoạn nhiễu 290,7-295,2; không thẻ"
    },
    "gpt_issue": "[major] Khung vệ tinh và đồ họa quỹ đạo từ nguồn 2014 không khớp lời gốc của Luca Parmitano ngày 16.7.2013; không thấy Luca ở đầu khối tiếng gốc. Trường năm sự kiện cũng ghi sai là 2014.",
    "gpt_fix": "Sửa năm sự kiện thành 2013 và mở khối bằng tư liệu Luca Parmitano trong đúng EVA ngày 16.7.2013."
  },
  {
    "id": "ch03_s30",
    "ch": "ch00",
    "current": {
      "id": "ch03_s30",
      "at": "o04+5.0",
      "kind": "clip",
      "src": "F13",
      "in": 76.64,
      "year": 2014,
      "why": "o04 tiếp: găng tay, cánh tay ngoài thân trạm (F01@301.7), hết trước 308,0; không thẻ"
    },
    "gpt_issue": "[major] Khung giữa hiện bảng «Brightest pulsar!», hai khung hai bên là hiệu ứng nhòe; đoạn chèn từ nguồn 2014 không liên quan đến diễn tiến sự cố EVA 2013.",
    "gpt_fix": "Bỏ toàn bộ đoạn đồ họa nguồn và nối bằng một góc máy khác của EVA ngày 16.7.2013, tránh trùng hình với cảnh kế tiếp."
  },
  {
    "id": "ch03_s33",
    "ch": "ch00",
    "current": {
      "id": "ch03_s33",
      "at": "o05",
      "kind": "clip",
      "src": "F11",
      "in": 46.93,
      "year": 2013,
      "why": "o05 \"in meinen Augen\": găng tay che ống kính rồi thao tác (F01@168.4), hết trước 175,6; không thẻ"
    },
    "gpt_issue": "[major] Bốn khung đều là cảnh lắp ráp Soyuz, không khớp tiếng gốc Parmitano báo nước đã vào mắt. Ba giây đầu không thấy người nói.",
    "gpt_fix": "Mở tiếng gốc bằng ảnh thật Luca Parmitano (I14), rồi chuyển sang tư liệu đúng cuộc EVA ngày 16.07.2013."
  },
  {
    "id": "s04_05",
    "ch": "ch00",
    "current": {
      "id": "s04_05",
      "at": "o06$",
      "kind": "clip",
      "src": "F13",
      "in": 140.67,
      "year": 2014,
      "why": "'Im Funk klingt das nach Abbruch': ở lại phòng điều khiển ngay sau lệnh, nhân viên cúi đầu bên bàn. Đoạn 360.5-~363.3 chưa dùng (o06 bắt đầu 363.6). ≈ 2.8 s."
    },
    "gpt_issue": "[major] Cả cảnh là bìa Popular Mechanics năm 2014, sai hình và sai năm trong mạch kể cuộc gọi EVA ngày 16/7/2013.",
    "gpt_fix": "Thay cả cảnh bằng một cú máy khác từ EVA ngày 16/7/2013 hoặc hình phòng điều khiển đúng phiên liên lạc."
  }
]

## VERIFIED CLEAN REPLACEMENT CATALOG
# Verified Clean Replacement Catalog for E007

STRICT RULES:

- NEVER use F11 (Soyuz rollout), F13 > 45s (astronomy graphics), F04 > 50s (NASA_Technology/wildlife), Russian EVA I23-I28/I55-I65, or random Earth/cracker I82-I108.

- Each photo/doc ID may ONLY be used ONCE in the entire episode (check used=False).

- Each video Fxx@in may NOT overlap another scene within 8s.

- For kind=doc, ALWAYS include focus: {x: 0.5, y: 0.45, z: 1.5, at: <same as scene at>} or kb.

- For kind=photo, ALWAYS include kb (e.g. zoom_in, zoom_out, pan_left, pan_right) and year matching the event/photo.

- Keep real footage ratio >= 75% (prefer video/photo/doc; only use illus if no real visual fits).

## 1. Official NASA MIB 2014 Documents (kind: doc, year: 2014)
- `D01` (used=True): media/raw/D01-NASA-MIB-2014-Cover.png
- `D02` (used=True): media/raw/D02-NASA-MIB-2014-Fig1-1-Water-In-Helmet.png
- `D03` (used=True): media/raw/D03-NASA-MIB-2014-Fig3-1-EMU-Components.png
- `D04` (used=True): media/raw/D04-NASA-MIB-2014-FPS-Separator-Blocked.png
- `D05` (used=False): NASA MIB 2014 Report p.19: High Visibility Close Call & Executive Summary
- `D06` (used=False): NASA MIB 2014 Report p.2: Board Signature / Chris Hansen Chair, Feb 2014
- `D07` (used=False): NASA MIB 2014 Report p.8: Normalization of Deviance finding
- `D08` (used=False): NASA MIB 2014 Report p.21: 49 Recommendations summary
- `D09` (used=False): NASA MIB 2014 Report p.20: EVA-22 post-EVA water misdiagnosis
- `D10` (used=False): NASA MIB 2014 Report p.3: ALCLR silicate contamination root cause
- `D11` (used=False): NASA MIB 2014 Report p.196: Helmet Absorption Pad & Snorkel mitigation
- `D12` (used=False): NASA MIB 2014 Report p.38: EVA-23 Timeline 12:41-13:38 UTC

## 2. Verified NASA PD Photos (kind: photo)
- `I01` (yr=2013, used=False): media/raw/I01-ISS036-E-020862-EVA-23-Spacewalk-July-16-2013.jpg
- `I02` (yr=2013, used=False): media/raw/I02-ISS036-E-019558-EVA-23-Camera-1-July-16-2013.jpg
- `I03` (yr=2013, used=False): media/raw/I03-ISS036-E-019555-EVA-23-Camera-1-July-16-2013.jpg
- `I04` (yr=2013, used=False): media/raw/I04-ISS036-E-019660-EVA-23-Camera-2-July-16-2013.jpg
- `I05` (yr=2013, used=False): media/raw/I05-ISS036-E-016625-EVA-22-Parmitano-July-9-2013.jpg
- `I06` (yr=2013, used=False): media/raw/I06-ISS036-E-016781-EVA-22-Cassidy-July-9-2013.jpg
- `I07` (yr=2013, used=False): media/raw/I07-ISS036-E-016704-Luca-Parmitano-EVA-22-Spacewalk-Selfie-July-.jpg
- `I08` (yr=2013, used=False): media/raw/I08-ISS036-E-038552-Quest-Airlock-with-Malfunctioning-EMU-3011.jpg
- `I09` (yr=2013, used=False): media/raw/I09-ISS036-E-038556-Quest-Airlock-EMU-3011-Inspection.jpg
- `I10` (yr=2013, used=False): media/raw/I10-ISS036-E-027931-Chris-Cassidy-Working-EMU-Loop-Scrub.jpg
- `I11` (yr=2013, used=False): media/raw/I11-ISS036-E-014852-Luca-Parmitano-at-Work-in-Quest-Airlock.jpg
- `I12` (yr=2013, used=False): media/raw/I12-ISS036-E-017843-Karen-Nyberg-in-Quest-Airlock.jpg
- `I13` (yr=2013, used=False): media/raw/I13-ISS036-E-005771-Luca-Parmitano-in-ISS-Cupola.jpg
- `I14` (yr=2013, used=False): media/raw/I14-JSC2013-E-007948-Luca-Parmitano-Official-Portrait-in-EMU.jpg
- `I15` (yr=2013, used=False): media/raw/I15-JSC2013-E-013362-Chris-Cassidy-Official-Portrait.jpg
- `I16` (yr=2012, used=False): media/raw/I16-JSC2012-E-238484-Karen-Nyberg-Official-Portrait.jpg
- `I17` (yr=2013, used=False): media/raw/I17-JSC2013-E-013363-Pavel-Vinogradov-Official-Portrait.jpg
- `I18` (yr=2016, used=False): media/raw/I18-ISS047-E-048133-Tim-Kopra-EMU-Cooling-Loop-Maintenance-2016.jpg
- `I19` (yr=2022, used=False): media/raw/I19-ISS066-E-174224-Matthias-Maurer-EVA-80-Spacewalk-March-23-20.jpg
- `I20` (yr=2022, used=False): media/raw/I20-ISS066-E-173933-Matthias-Maurer-EVA-80-Outside-ISS-March-23-.jpg
- `I21` (yr=2019, used=False): media/raw/I21-ISS061-E-045472-Luca-Parmitano-AMS-02-Spacewalk-November-201.jpg
- `I22` (yr=2019, used=False): media/raw/I22-ISS061-E-064794-Luca-Parmitano-Expedition-61-AMS-02-EVA-2019.jpg
- `I29` (yr=2013, used=False): media/raw/I29-ISS036E038678-working-in-airlock-on-EMU-repairs.jpg
- `I30` (yr=2013, used=False): media/raw/I30-ISS036E027932-Cassidy-working-EMU-loop-scrub.jpg
- `I31` (yr=2013, used=False): media/raw/I31-ISS036E027923-Cassidy-working-EMU-loop-scrub.jpg
- `I32` (yr=2013, used=False): media/raw/I32-ISS036E022368-Parmitano-in-Quest-airlock.jpg
- `I33` (yr=2013, used=False): media/raw/I33-ISS036E014640-Cassidy-in-in-Airlock-preparing-for-EVA.jpg
- `I34` (yr=2013, used=False): media/raw/I34-ISS036E017393-USOS-Extravehicular-Activity-EVA-22-Preparatio.jpg
- `I35` (yr=2013, used=False): media/raw/I35-ISS036E019775-Parmitano-with-food-packets-in-Node-1.jpg
- `I36` (yr=2013, used=False): media/raw/I36-ISS036E022498-Parmitano-in-Columbus-module.jpg
- `I37` (yr=2013, used=False): media/raw/I37-ISS036E036830-Parmitano-in-Node-3.jpg
- `I38` (yr=2013, used=False): media/raw/I38-ISS036E005522-Parmitano-in-the-Node-1-module.jpg
- `I39` (yr=2013, used=False): media/raw/I39-ISS036E034881-Material-Science-Laboratory-MSL-Solidification.jpg
- `I40` (yr=2013, used=False): media/raw/I40-JSC2013E007742-jsc2013e007742.jpg
- `I41` (yr=2013, used=False): media/raw/I41-JSC2013E007740-jsc2013e007740.jpg
- `I42` (yr=2013, used=False): media/raw/I42-JSC2013E066477-jsc2013e066477.jpg
- `I43` (yr=2013, used=False): media/raw/I43-JSC2013E066462-jsc2013e066462.jpg
- `I44` (yr=2013, used=False): media/raw/I44-JSC2013E066472-jsc2013e066472.jpg
- `I45` (yr=2013, used=False): media/raw/I45-JSC2013E002334-jsc2013e002334.jpg
- `I46` (yr=2013, used=False): media/raw/I46-JSC2013E066482-jsc2013e066482.jpg
- `I47` (yr=2013, used=False): media/raw/I47-JSC2013E066458-jsc2013e066458.jpg
- `I48` (yr=2013, used=False): media/raw/I48-JSC2013E002347-jsc2013e002347.jpg
- `I49` (yr=2013, used=False): media/raw/I49-JSC2013E002336-jsc2013e002336.jpg
- `I50` (yr=2013, used=False): media/raw/I50-JSC2013E066435-jsc2013e066435.jpg
- `I51` (yr=2013, used=False): media/raw/I51-JSC2013E002345-jsc2013e002345.jpg
- `I52` (yr=2013, used=False): media/raw/I52-JSC2013E002343-jsc2013e002343.jpg
- `I53` (yr=2013, used=False): media/raw/I53-JSC2013E066455-jsc2013e066455.jpg
- `I54` (yr=2013, used=False): media/raw/I54-JSC2013E007728-jsc2013e007728.jpg
- `I66` (yr=2013, used=False): media/raw/I66-ISS036E019886-EVA-23-prep-in-the-Quest-airlock.jpg
- `I67` (yr=2013, used=False): media/raw/I67-ISS036E008124-EMUs-in-Airlock.jpg
- `I68` (yr=2013, used=False): media/raw/I68-ISS036E020248-EVA-23-prep-in-the-Quest-airlock.jpg
- `I69` (yr=2013, used=False): media/raw/I69-ISS036E028137-AL-video-troubleshoot.jpg
- `I70` (yr=2013, used=False): media/raw/I70-ISS036E007508-Parmitano-and-Cassidy-in-the-Airlock.jpg
- `I71` (yr=2013, used=False): media/raw/I71-ISS036E028167-AL-video-troubleshoot.jpg
- `I72` (yr=2013, used=False): media/raw/I72-ISS036E028183-AL-video-troubleshoot.jpg
- `I73` (yr=2013, used=False): media/raw/I73-ISS036E013069-Cassidy-in-Airlock.jpg
- `I74` (yr=2013, used=False): media/raw/I74-ISS036E013240-ISS036-flight-engineers.jpg
- `I75` (yr=2013, used=False): media/raw/I75-ISS036E013216-ISS036-flight-engineers.jpg
- `I76` (yr=2013, used=False): media/raw/I76-ISS036E017492-EVA-22-preparations.jpg
- `I77` (yr=2013, used=False): media/raw/I77-1400032-1400032.jpg
- `I78` (yr=2013, used=False): media/raw/I78-1400019-1400019.jpg
- `I80` (yr=2013, used=False): media/raw/I80-201309110037HQ-Expedition-36-Soyuz-TMA-08M-Landing.jpg
- `I109` (yr=2013, used=False): media/raw/I109-ISS036E026298-Crew-participates-in-onboard-training-activity.jpg
- `I79` (yr=2013, used=False): media/raw/I79-ISS039E005387-ISS-Cupola-Earth.jpg
- `I81` (yr=2013, used=False): media/raw/I81-ISS042E099123-ISS-Cupola-Earth.jpg
- `I110` (yr=2011, used=True): Overall view of International Space Station exterior truss and cooling modules (NASA PD)
- `I111` (yr=2011, used=True): Overall view of International Space Station solar arrays and truss (NASA PD)
- `I112` (yr=2013, used=False): Expedition 36 Soyuz TMA-09M Rollout (soyuz_launch, NASA PD)
- `I113` (yr=2013, used=False): Expedition 36 Soyuz (soyuz_launch, NASA PD)
- `I114` (yr=2013, used=False): Expedition 37 Soyuz Landing Preparation (soyuz_landing, NASA PD)
- `I115` (yr=2013, used=False): Expedition 37 Landing (soyuz_landing, NASA PD)
- `I116` (yr=2013, used=False): Parmitano at work in airlock (eva22, NASA PD)
- `I117` (yr=2013, used=False): Cassidy in Airlock (eva22, NASA PD)
- `I118` (yr=2013, used=False): Cassidy in Airlock (eva22, NASA PD)
- `I119` (yr=2013, used=False): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I120` (yr=2013, used=False): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I121` (yr=2013, used=False): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I122` (yr=2008, used=False): Kimbrough and Boe on aft FD (kimbrough, NASA PD)
- `I123` (yr=2009, used=False): ISS ULF2 Flight Control Team in FCR-1 - Orbit 3 - Flight Director David Korth (korth, NASA PD)
- `I124` (yr=2014, used=False): Wiseman and Gerst in the A/L (gerst_eva27, NASA PD)
- `I125` (yr=2014, used=False): Expedition 40 Press Conference (gerst_portrait, NASA PD)
- `I126` (yr=2022, used=False): iss066e174224 (maurer_eva80, NASA PD)
- `I127` (yr=2022, used=False): iss066e173933 (maurer_eva80, NASA PD)
- `I128` (yr=2019, used=False): iss061e093907 (parmitano_cmd, NASA PD)
- `I129` (yr=2011, used=False): Exterior view of ISS taken with a Fisheye Camera during EVA (ams02, NASA PD)
- `I130` (yr=2011, used=False): View of ISS taken during STS-134 Flyaround (ams02, NASA PD)
- `I131` (yr=2023, used=False): iss069e030000 (nauka, NASA PD)
- `I132` (yr=2022, used=False): iss068e024067 (nauka, NASA PD)
- `I133` (yr=2000, used=False): MS Grunsfeld prepares for EVA (lcvg, NASA PD)
- `I134` (yr=2013, used=False): KSC-2013-2931 (shuttle_emu, NASA PD)
- `I135` (yr=2001, used=False): MS Gernhardt  in Quest airlock (quest_airlock, NASA PD)
- `I136` (yr=2001, used=False): MS Reilly in airlock at the end of the third EVA (quest_airlock, NASA PD)

## 3. Unused Clean NASA Video Shots (F01 EVA-23, F02 Briefing, F03 EVA-22, F05 Crew, F06/F09 Parmitano, F12 EVA-23 Media)
### F01 (26 clean unused shots)
- `F01` in=48.4 (dur=7.9s, CL=4): phi hành gia mặc đồ bảo hộ trắng làm việc cạnh vách kim loại tàu vũ trụ | ngoài trạm vũ trụ | không rõ
- `F01` in=56.3 (dur=7.9s, CL=4): phi hành gia mặc đồ bảo hộ trắng thao tác gần cửa khoang tàu vũ trụ | ngoài trạm vũ trụ | không rõ
- `F01` in=64.2 (dur=7.9s, CL=4): phi hành gia mặc đồ bảo hộ trắng di chuyển dọc thân kim loại tàu vũ trụ | ngoài trạm vũ trụ | không rõ
- `F01` in=72.1 (dur=7.9s, CL=3): phi hành gia mặc đồ bảo hộ trắng leo dọc thân tàu vũ trụ | ngoài trạm vũ trụ | không rõ
- `F01` in=103.8 (dur=6.1s, CL=4): thân mô-đun tàu vũ trụ với dây cáp, thiết bị cơ khí và đồ bảo hộ phi hành gia | ngoài trạm vũ trụ | không rõ
- `F01` in=110.0 (dur=6.1s, CL=4): thân mô-đun tàu vũ trụ, hệ thống dây cáp và phi hành gia đang thao tác | ngoài trạm vũ trụ | không rõ
- `F01` in=168.4 (dur=7.2s, CL=4): găng tay phi hành gia che ống kính rồi thao tác với thiết bị | trong khoang tàu vũ trụ | không rõ
- `F01` in=207.9 (dur=7.6s, CL=4): ống dẫn màu trắng, dây cáp và tay áo phi hành gia gần vỏ kim loại | bên ngoài tàu vũ trụ | không rõ
- `F01` in=215.6 (dur=7.7s, CL=4): ống dẫn màu trắng, dây cáp và tay áo phi hành gia | bên ngoài tàu vũ trụ | không rõ
- `F01` in=277.7 (dur=6.9s, CL=4): phi hành gia mặc đồ bảo hộ và vỏ mô-đun vũ trụ | ngoài không gian | không rõ
- `F01` in=421.2 (dur=7.7s, CL=4): phi hành gia áo xanh che tiền cảnh, phía sau đồng đội chỉnh bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=429.0 (dur=7.7s, CL=4): nhóm phi hành gia lơ lửng thao tác với bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=436.7 (dur=7.7s, CL=4): nữ phi hành gia tóc bay và đồng đội kiểm tra bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=444.4 (dur=7.7s, CL=4): hai phi hành gia lơ lửng thao tác với bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=452.2 (dur=7.7s, CL=4): nhóm phi hành gia nâng và chỉnh bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=459.9 (dur=7.7s, CL=4): phi hành gia áo xanh di chuyển qua tiền cảnh trước nhóm đang làm việc | khoang trạm vũ trụ | không rõ
- `F01` in=467.6 (dur=7.7s, CL=4): phi hành gia áo xanh quay lưng ở tiền cảnh, phía sau chuyển chi tiết đồ vũ trụ | khoang trạm vũ trụ | không rõ
- `F01` in=475.4 (dur=7.7s, CL=4): phi hành gia áo xanh đỡ và chuyển bộ phận bộ đồ vũ trụ màu trắng | khoang trạm vũ trụ | không rõ
- `F01` in=483.1 (dur=7.7s, CL=4): phi hành gia áo xanh kéo gần bộ phận bộ đồ vũ trụ trắng có vòng nối | khoang trạm vũ trụ | không rõ
- `F01` in=490.9 (dur=7.7s, CL=4): cận tay phi hành gia cầm bộ phận đồ vũ trụ trắng viền đỏ ở tiền cảnh | khoang trạm vũ trụ | không rõ
- `F01` in=498.6 (dur=7.7s, CL=3): nhóm phi hành gia thao tác với bộ đồ vũ trụ trắng, người áo xanh di chuyển bên trái | khoang trạm vũ trụ | không rõ
- `F01` in=506.3 (dur=7.7s, CL=4): nữ phi hành gia tóc bay và đồng đội áo sọc chỉnh bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=514.1 (dur=7.7s, CL=4): phi hành gia lơ lửng trong khoang | khoang trạm vũ trụ | không rõ
- `F01` in=521.8 (dur=7.7s, CL=4): phi hành gia thao tác thiết bị | khoang trạm vũ trụ | không rõ
- `F01` in=529.5 (dur=7.7s, CL=4): phi hành gia lắp thiết bị | khoang trạm vũ trụ | không rõ
- `F01` in=537.3 (dur=7.7s, CL=4): phi hành gia trao đổi, lắp thiết bị | khoang trạm vũ trụ | không rõ
### F03 (4 clean unused shots)
- `F03` in=9.6 (dur=7.9s, CL=3): cánh tay robot ngoài không gian | bên ngoài trạm vũ trụ | không rõ
- `F03` in=25.5 (dur=6.8s, CL=3): cánh tay robot trạm vũ trụ | bên ngoài trạm vũ trụ | không rõ
- `F03` in=32.3 (dur=6.8s, CL=3): cánh tay robot trạm vũ trụ | bên ngoài trạm vũ trụ | không rõ
- `F03` in=39.1 (dur=5.5s, CL=4): hai cánh tay robot thao tác thiết bị | bên ngoài trạm vũ trụ | không rõ
### F02 (39 clean unused shots)
- `F02` in=0.0 (dur=6.7s, CL=4): toàn cảnh 4 người ngồi sau bàn họp báo, phía dưới có màn hình nhỏ | phòng họp báo | không rõ
- `F02` in=6.7 (dur=6.6s, CL=4): toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu | phòng họp báo | không rõ
- `F02` in=64.3 (dur=7.8s, CL=4): cận cảnh người đàn ông mặc vest cà vạt sọc tiếp tục phát biểu tại bàn họp báo, cuối cảnh cúi nhìn xuống | phòng họp báo | Kenneth Todd
- `F02` in=72.0 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=79.8 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=87.5 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=95.3 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=103.1 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=110.8 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=118.6 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=126.3 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=134.1 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=141.9 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=149.6 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=157.4 (dur=4.2s, CL=4): toàn cảnh bốn người ngồi sau bàn họp báo, phía trước có màn hình hiển thị biểu trưng | phòng họp báo | không rõ
- `F02` in=161.6 (dur=7.9s, CL=4): Người đàn ông mặc vest xám, cà vạt hoa văn ngồi nói trước phông xanh, có thẻ tên hiện ở phần giữa và cuối cảnh | phòng họp báo | David Korth
- `F02` in=169.5 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, nhìn xuống rồi ngẩng lên trước phông xanh, có thẻ tên ở đầu cảnh | phòng họp báo | David Korth
- `F02` in=177.5 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=185.4 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, cúi nhìn xuống rồi nhìn thẳng trước phông xanh | phòng họp báo | không rõ
- `F02` in=193.3 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu, lúc cúi nhìn xuống bàn trước phông xanh | phòng họp báo | không rõ
- `F02` in=201.3 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, cuối cảnh đưa tay phải diễn đạt trước phông xanh | phòng họp báo | không rõ
- `F02` in=209.2 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=217.1 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, quay đầu nhìn sang bên rồi cúi xuống trước phông xanh | phòng họp báo | không rõ
- `F02` in=225.1 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=233.0 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=240.9 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, cúi nhìn xuống bàn rồi ngẩng lên trước phông xanh | phòng họp báo | không rõ
- `F02` in=248.9 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=256.8 (dur=7.9s, CL=4): Người đàn ông mặc vest nói chuyện tại bàn họp báo, đưa tay lên đầu | phòng họp báo | không rõ
- `F02` in=264.8 (dur=7.9s, CL=4): Người đàn ông mặc vest nói chuyện tại bàn họp báo, giơ tay diễn đạt | phòng họp báo | không rõ
- `F02` in=272.7 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, ra hiệu bằng tay | phòng họp báo | không rõ
- `F02` in=280.6 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, hơi cúi người về trước | phòng họp báo | không rõ
- `F02` in=288.6 (dur=7.9s, CL=4): Người đàn ông mặc vest ngồi nói chuyện tại bàn họp báo, hai tay đặt trên bàn | phòng họp báo | không rõ
- `F02` in=296.5 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, nhìn xuống rồi nhìn thẳng | phòng họp báo | không rõ
- `F02` in=304.4 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, có bóng vai người bên trái khung hình | phòng họp báo | không rõ
- `F02` in=312.4 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, cúi nhìn rồi ngẩng lên nói | phòng họp báo | không rõ
- `F02` in=320.3 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, ra hiệu tay và quay đầu | phòng họp báo | không rõ
- `F02` in=328.2 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, quay đầu sang bên rồi nhìn xuống | phòng họp báo | không rõ
- `F02` in=336.2 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, nhìn xuống rồi ngẩng đầu nói | phòng họp báo | không rõ
- `F02` in=344.1 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, ngẩng đầu nói và ra hiệu tay | phòng họp báo | không rõ
### F05 (35 clean unused shots)
- `F05` in=0.0 (dur=8.0s, CL=4): Phòng huấn luyện rộng có mô hình tàu vũ trụ và nhóm người quanh bàn dài | trong phòng huấn luyện | không rõ
- `F05` in=8.0 (dur=8.0s, CL=4): Nhóm người họp quanh bàn và ba phi hành gia mặc đồ bay xanh | trong phòng họp | không rõ
- `F05` in=15.9 (dur=8.0s, CL=3): Ảnh chân dung cũ của thanh niên tóc xoăn trên nền đen |  | không rõ
- `F05` in=23.9 (dur=8.0s, CL=3): Ảnh đen trắng thanh niên ngồi trên thân cây đổ trong rừng và ảnh chân dung | trong rừng | không rõ
- `F05` in=31.8 (dur=8.0s, CL=3): Ảnh chân dung đen trắng và ảnh nhóm ba thanh niên |  | không rõ
- `F05` in=39.8 (dur=8.0s, CL=4): Ảnh nhóm đen trắng chuyển sang cảnh phỏng vấn phi hành gia mặc áo polo đen | trong phòng phỏng vấn | Fyodor Yurchikhin
- `F05` in=47.8 (dur=8.0s, CL=5): Người đàn ông mặc áo polo đen đang trả lời phỏng vấn và cử chỉ tay | trong phòng phỏng vấn | không rõ
- `F05` in=63.7 (dur=8.0s, CL=3): Ảnh tư liệu các kỹ sư đeo tai nghe, nghe điện thoại và ngồi trong phòng điều khiển | phòng điều khiển | không rõ
- `F05` in=71.6 (dur=8.0s, CL=3): Ảnh tư liệu người đàn ông có ria mép ngồi trong phòng máy tính, ảnh chân dung cận mặt rồi chuyển mờ sang ảnh nhóm nam giới | phòng điều khiển, trong nhà | không rõ
- `F05` in=87.6 (dur=8.0s, CL=4): Ảnh nhóm nam giới, chuyển sang ảnh tập thể phi hành đoàn trong trạm vũ trụ và ảnh phi hành gia mặc áo xanh nhìn qua cửa sập tròn | trong nhà, trong trạm vũ trụ | không rõ
- `F05` in=119.4 (dur=8.0s, CL=4): Phi hành gia mặc áo xanh cười chui qua cửa sập tròn, chuyển mờ sang ảnh dọc phi hành gia cầm máy ảnh ống kính lớn | trong trạm vũ trụ | không rõ
- `F05` in=135.3 (dur=8.0s, CL=5): Chuyển mờ từ ảnh phi hành gia cầm máy ảnh sang cảnh phỏng vấn người đàn ông mặc áo đen đang nói và cử động tay trước nền xanh | trong trạm vũ trụ, phòng phỏng vấn | không rõ
- `F05` in=143.3 (dur=8.0s, CL=4): Người đàn ông áo đen phỏng vấn mỉm cười, chuyển sang người đàn ông đầu trọc mặc áo xanh, rồi sang ảnh dọc em bé mặc đồ trắng | phòng phỏng vấn | không rõ
- `F05` in=151.2 (dur=8.0s, CL=4): Chuỗi ảnh thời thơ ấu: bé trai trong phao bơi, bé trai đứng ngoài trời ôm chó và cậu bé áo xanh ngồi trước dãy núi cao | ngoài trời, vùng núi | không rõ
- `F05` in=159.2 (dur=8.0s, CL=5): Ảnh cậu bé ngồi trước dãy núi, chuyển sang cảnh phỏng vấn người đàn ông đầu trọc mặc áo đen có thẻ tên trước nền xanh | vùng núi, phòng phỏng vấn | Luca Parmitano
- `F05` in=167.2 (dur=8.0s, CL=4): Người đàn ông mặc áo polo đen trả lời phỏng vấn | Phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=175.1 (dur=8.0s, CL=4): Người đàn ông mặc áo polo đen trả lời phỏng vấn | Phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=183.1 (dur=8.0s, CL=3): Ảnh tư liệu thanh niên mặc áo khoác xanh đứng ở quảng trường, chuyển sang ảnh chơi đàn guitar điện | Quảng trường có chim bồ câu; phòng trong nhà | không rõ
- `F05` in=191.1 (dur=8.0s, CL=3): Loạt ảnh tư liệu: thanh niên chơi đàn guitar, thổi nến bánh sinh nhật và đôi nam nữ mặc lễ phục | Trong nhà | không rõ
- `F05` in=199.0 (dur=8.0s, CL=3): Ảnh tư liệu chàng trai mặc lễ phục tuxedo đứng ngoài trời, chồng hình chuyển sang ảnh đứng giữa đồng cỏ | Ngoài trời có cây xanh | không rõ
- `F05` in=207.0 (dur=8.0s, CL=3): Ảnh tư liệu người mặc đồ bảo hộ đứng giữa cánh đồng vùng núi, chồng hình chuyển sang ảnh người đàn ông mặc quân phục xanh đậm | Cánh đồng vùng núi; phòng trưng bày trong nhà | không rõ
- `F05` in=215.0 (dur=8.0s, CL=4): Ảnh người đàn ông mặc quân phục chuyển sang ảnh cận cảnh mặc áo khoác xanh đậm có logo ESA | Trong nhà | không rõ
- `F05` in=230.9 (dur=8.0s, CL=4): Ảnh chân dung người đàn ông mặc áo polo đen chuyển sang ảnh mặc đồ phi hành gia trước lá cờ ba màu xanh trắng đỏ | Phông nền chụp ảnh studio | không rõ
- `F05` in=238.9 (dur=8.0s, CL=4): Ảnh chân dung người đàn ông mặc đồ phi hành gia mờ dần chuyển sang cảnh phỏng vấn mặc áo polo đen | Phòng chụp ảnh studio; phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=246.9 (dur=8.0s, CL=4): Người đàn ông mặc áo polo đen trả lời phỏng vấn | Phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=254.8 (dur=8.0s, CL=4): Người đàn ông mặc áo polo đen trả lời phỏng vấn | Phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=262.8 (dur=8.0s, CL=3): Nữ phi hành gia mặc đồ xanh mỉm cười, chuyển sang ảnh gia đình và ảnh hai trẻ em trên đường đất | Trong nhà và cánh đồng ngoài trời | không rõ
- `F05` in=294.7 (dur=8.0s, CL=3): Ảnh chân dung bé gái áo hồng, chuyển sang ảnh cô gái ngồi chơi đàn piano | Trong nhà | không rõ
- `F05` in=310.7 (dur=8.0s, CL=4): Phụ nữ tóc vàng mặc áo polo đen đang trả lời phỏng vấn | Phòng phỏng vấn phông xanh | không rõ
- `F05` in=349.2 (dur=7.6s, CL=4): Ảnh chân dung nữ phi hành gia áo xanh bên cờ Mỹ, chuyển chồng hình sang ảnh tập thể phi hành gia làm mờ xung quanh | Studio | không rõ
- `F05` in=356.8 (dur=7.6s, CL=4): Nhóm phi hành gia trong trạm vũ trụ và tàu vũ trụ gắn cánh tay robot ngoài không gian | Trong trạm vũ trụ và ngoài không gian | không rõ
- `F05` in=364.5 (dur=7.6s, CL=4): Nữ phi hành gia bay lơ lửng và hai phi hành gia làm việc trong khoang quan sát | Trong trạm vũ trụ | không rõ
- `F05` in=372.1 (dur=7.6s, CL=4): Hai phi hành gia bên máy tính và nữ phi hành gia cười bên cửa sổ tròn | Trong trạm vũ trụ | không rõ
- `F05` in=379.7 (dur=7.6s, CL=4): Nữ nhân vật mặc áo đen trả lời phỏng vấn | Trường quay | không rõ
- `F05` in=387.4 (dur=7.6s, CL=4): Nữ nhân vật phỏng vấn chuyển sang cảnh Trái Đất nhìn từ quỹ đạo | Trường quay và ngoài không gian | không rõ
### F06 (30 clean unused shots)
- `F06` in=0.0 (dur=8.0s, CL=4): dãy bàn máy tính có nhân viên ngồi làm việc, sau đó chuyển sang phi hành gia cầm micro | phòng điều khiển và bên trong khoang trạm vũ trụ | không rõ
- `F06` in=8.0 (dur=8.0s, CL=4): phi hành gia mặc áo tối màu cầm micro nói chuyện trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=16.0 (dur=8.0s, CL=4): phi hành gia cầm micro ở tầm ngực nói chuyện trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=24.0 (dur=8.0s, CL=4): phi hành gia cầm micro rồi đưa lên miệng nói trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=32.0 (dur=8.0s, CL=4): phi hành gia đưa micro gần miệng nói rồi hạ xuống trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=40.0 (dur=8.0s, CL=4): phi hành gia cầm micro đứng lơ lửng lắng nghe trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=48.0 (dur=8.0s, CL=4): phi hành gia cầm micro nhìn thẳng máy quay trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=56.0 (dur=8.0s, CL=4): phi hành gia cầm micro mỉm cười lắng nghe trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=64.0 (dur=8.0s, CL=4): phi hành gia cầm micro khẽ cử động hai tay trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=72.0 (dur=8.0s, CL=4): phi hành gia cầm micro chắp tay phía trước và mỉm cười trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=80.0 (dur=8.0s, CL=4): phi hành gia mỉm cười, thả lỏng tay rồi cầm micro đưa lên trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=88.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro mỉm cười nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=96.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=104.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen hạ micro xuống ngang bụng khi nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=112.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen đặt hai tay trước bụng rồi cầm micro nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=120.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro rồi hạ tay trước bụng khi nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=128.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen nói chuyện, đưa tay cầm micro trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=136.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=144.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro đưa lên trước ngực nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=152.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro và ra hiệu bằng tay khi nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=160.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro, tay trái cử chỉ khi nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=168.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro nói chuyện và cử chỉ tay trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=176.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=184.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện trước cờ ESA và cờ Ý | khoang trạm vũ trụ | không rõ
- `F06` in=192.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, cử chỉ tay | khoang trạm vũ trụ | không rõ
- `F06` in=200.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, giơ tay phải | khoang trạm vũ trụ | không rõ
- `F06` in=208.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, mở hai tay | khoang trạm vũ trụ | không rõ
- `F06` in=216.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, giơ hai tay | khoang trạm vũ trụ | không rõ
- `F06` in=224.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, cử chỉ tay | khoang trạm vũ trụ | không rõ
- `F06` in=232.0 (dur=8.0s, CL=4): phi hành gia cầm micro, vươn tay lấy và cầm tờ giấy | khoang trạm vũ trụ | không rõ
### F09 (10 clean unused shots)
- `F09` in=0.0 (dur=7.9s, CL=3): Người đàn ông trọc đầu mặc áo xanh và ảnh cũ em bé mặc đồ trắng | Trong nhà | không rõ
- `F09` in=7.9 (dur=7.9s, CL=3): Ảnh tư liệu cậu bé ở hồ bơi, đứng bên chó và ngồi trên sườn núi | Ngoài trời và vùng núi | không rõ
- `F09` in=15.8 (dur=7.9s, CL=4): Ảnh cậu bé trên núi chuyển sang người đàn ông mặc áo đen trả lời phỏng vấn | Vùng núi và trường quay | không rõ
- `F09` in=23.8 (dur=7.9s, CL=4): Người đàn ông trọc đầu mặc áo đen trả lời phỏng vấn | Trường quay | không rõ
- `F09` in=31.7 (dur=7.9s, CL=4): Người đàn ông trọc đầu mặc áo đen trả lời phỏng vấn | Trường quay | không rõ
- `F09` in=39.6 (dur=7.3s, CL=3): Ảnh thanh niên mặc áo khoác xanh ở quảng trường và ảnh chơi đàn guitar điện | Quảng trường và trong phòng | không rõ
- `F09` in=46.9 (dur=7.3s, CL=3): Ảnh thanh niên chơi đàn guitar điện, cắt bánh sinh nhật và cặp đôi mặc lễ phục | Trong nhà | không rõ
- `F09` in=98.1 (dur=7.3s, CL=4): ảnh phi hành gia mặc đồ vũ trụ chuyển sang cảnh phỏng vấn người đàn ông trọc đầu mặc áo polo đen | trường quay nền xanh đậm | không rõ
- `F09` in=105.4 (dur=7.3s, CL=5): người đàn ông trọc đầu mặc áo polo đen đang trả lời phỏng vấn | trường quay nền xanh đậm | không rõ
- `F09` in=112.7 (dur=7.3s, CL=4): Người đàn ông mặc áo thun đen có logo ESA đang nói chuyện phỏng vấn | Phòng ghi hình phông xanh | không rõ
### F12 (1 clean unused shots)
- `F12` in=0.0 (dur=7.9s, CL=3): nhân viên ngồi tại bàn điều khiển có logo Mission Operations | phòng điều khiển | không rõ
