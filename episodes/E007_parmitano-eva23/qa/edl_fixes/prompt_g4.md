You are Opus 5.5 High fixing failed contact-sheet scenes for Raumzeugen E007 (g4: ['ch09', 'ch10']).
Below are 42 scenes that GPT 6.2 sol marked SỬA in qa/sheet_review.md, followed by the verified clean replacement catalog.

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

## FAILED SCENES IN g4 (42 scenes)
[
  {
    "id": "s133",
    "ch": "ch09",
    "current": {
      "id": "s133",
      "at": "ch09_1",
      "kind": "still",
      "src": "I92",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh địa hình Trái Đất không cho thấy việc NASA xếp loại sự cố là «High Visibility Close Call», ý chính ở đoạn mở chương.",
    "gpt_fix": "Thay bằng cận cảnh mục phân loại trong tài liệu điều tra NASA, làm nổi đúng cụm «High Visibility Close Call»."
  },
  {
    "id": "s102",
    "ch": "ch09",
    "current": {
      "id": "s102",
      "at": "ch09_1:Die#2",
      "kind": "still",
      "src": "I62",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Lời giới thiệu Chris Hansen, kỹ sư trưởng chương trình ISS, nhưng khung là phi hành gia Nga trong EVA 36, không phải Hansen.",
    "gpt_fix": "Thay bằng chân dung hoặc tư liệu đã xác minh của Chris Hansen; nếu không có, dùng trang báo cáo gốc ghi tên và vai trò của ông."
  },
  {
    "id": "s103",
    "ch": "ch09",
    "current": {
      "id": "s103",
      "at": "ch09_1:Dezember",
      "kind": "still",
      "src": "I63",
      "year": 2013,
      "motion": "auto",
      "infocard": {
        "type": "time",
        "text": "26. Februar 2014 · NASA-Bericht",
        "at": 3.9,
        "dur": 3.3
      }
    },
    "gpt_issue": "[major] Cận cảnh EVA 36 của Nga không khớp với việc ký và công bố báo cáo điều tra NASA. Thẻ ngày công bố đặt trên ảnh này dễ khiến người xem gắn nhầm ảnh với sự kiện.",
    "gpt_fix": "Thay bằng trang ký và bìa báo cáo NASA gốc; đưa thẻ «26. Februar 2014» vào đúng câu công bố và bảo đảm logo R hiện ở góc phải trên."
  },
  {
    "id": "s035",
    "ch": "ch09",
    "current": {
      "id": "s035",
      "at": "ch09_1:Er#3",
      "kind": "clip",
      "src": "F13",
      "in": 102.71,
      "year": 2014
    },
    "gpt_issue": "[major] Ba khung đầu là đồ họa hố đen, khung cuối là thẻ tiếng Anh «Total Lunar Eclipse». Cả hai đều không khớp nguồn EVA đã khai hoặc lời về 49 khuyến nghị của NASA.",
    "gpt_fix": "Thay toàn bộ clip bằng các trang khuyến nghị trong báo cáo NASA gốc; lia hoặc đẩy máy nhẹ để làm rõ phần kỹ thuật và văn hóa an toàn."
  },
  {
    "id": "s104",
    "ch": "ch09",
    "current": {
      "id": "s104",
      "at": "ch09_2",
      "kind": "still",
      "src": "I64",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh EVA 36 của Nga không phải tư liệu về phát hiện «bình thường hóa sai lệch» trong cuộc điều tra EVA 23 và chưa được khai đứng thay.",
    "gpt_fix": "Dùng trang báo cáo nêu phát hiện này. Nếu giữ ảnh EVA Nga dưới câu giải thích chung, khai stand_in và không đặt thẻ riêng lên ảnh."
  },
  {
    "id": "s105",
    "ch": "ch09",
    "current": {
      "id": "s105",
      "at": "ch09_2:Gemeint",
      "kind": "still",
      "src": "I65",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh EVA 36 của Nga tiếp tục đứng thay cho phần giải thích về cuộc điều tra EVA 23 mà chưa khai stand_in; điểm cắt từ s104 lặp mô-típ phi hành gia Nga ngoài trạm.",
    "gpt_fix": "Chuyển sang sơ đồ ngắn cho thấy sai lệch lặp lại dần được coi là bình thường. Nếu giữ ảnh dưới câu nói chung, khai stand_in và không thêm thẻ riêng."
  },
  {
    "id": "s106",
    "ch": "ch09",
    "current": {
      "id": "s106",
      "at": "ch09_2:Etwas",
      "kind": "still",
      "src": "I66",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[minor] Ảnh chuẩn bị EVA 23 trong khoang Quest phù hợp với bối cảnh; khung mẫu không thấy logo R ở góc phải trên.",
    "gpt_fix": "Giữ ảnh và bổ sung logo R ở góc phải trên, độ đậm 80%, xuyên suốt cảnh."
  },
  {
    "id": "s107",
    "ch": "ch09",
    "current": {
      "id": "s107",
      "at": "ch09_2:Beim",
      "kind": "still",
      "src": "I67",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[minor] Khung ảnh hai bộ EMU phù hợp với lời bình, nhưng không thấy logo R ở góc trên phải.",
    "gpt_fix": "Đặt logo R ở góc trên phải, độ đậm 80%, và kiểm tra logo trên toàn cảnh."
  },
  {
    "id": "s110",
    "ch": "ch09",
    "current": {
      "id": "s110",
      "at": "ch09_3:Und",
      "kind": "still",
      "src": "I70",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Parmitano và Cassidy đúng tổ bay nhưng là ảnh chụp trước EVA ngày 16/7, không có chú thích ngày chụp dưới câu dẫn thẳng vào sự cố hôm đó.",
    "gpt_fix": "Đổi sang tư liệu EVA 23 ngày 16/7/2013, ưu tiên đoạn đầu chuyến đi bộ ngoài không gian."
  },
  {
    "id": "ch09_s19",
    "ch": "ch09",
    "current": {
      "id": "ch09_s19",
      "ch": "ch09",
      "at": "ch09_5:Ein",
      "kind": "illus",
      "depth": true,
      "year": 2013,
      "illus_method": "c",
      "illus_reason": "Không có ảnh thật hợp pháp của đệm HAP bên trong mũ EMU trong footage.yaml (đề nghị tu-lieu tìm ảnh ISS038 làm ref). Sa bàn mặt cắt mũ sau 2013: nền 9router + mũ EMU cắt dọc 9router bám D03/D02/I14; Remotion lo vòng đánh dấu, đường nước, nhãn. Đầu ma-nơ-canh xám không mặt. Dữ kiện F45.",
      "illus": {
        "method": "c",
        "layers": [
          {
            "img": "bg03",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 1.0,
            "h": 1.0,
            "depth": 0.3,
            "pan": 20
          },
          {
            "img": "sub06",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 0.7,
            "h": 0.71,
            "depth": 1.2,
            "pan": 30
          }
        ],
        "items": [
          {
            "tag": "circle",
            "x": 799,
            "y": 540,
            "r": 72,
            "at": "ch09_5:Polster",
            "dur": 0.8,
            "color": "ice",
            "width": 3,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "text",
            "x": 690,
            "y": 430,
            "text": "HAP · Saugpolster",
            "size": 44,
            "font": "sans",
            "anchor": "end",
            "at": "ch09_5:HAP",
            "dur": 0.8,
            "color": "white"
          },
          {
            "tag": "path",
            "d": "M960,640 C900,650 850,620 815,590",
            "at": "ch09_5:Wasser",
            "dur": 1.4,
            "color": "ice",
            "width": 3,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "circle",
            "x": 960,
            "y": 640,
            "r": 7,
            "at": "ch09_5:Wasser",
            "dur": 0.4,
            "color": "ice",
            "fill": "ice"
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
            "x": 80,
            "y": 0,
            "s": 1.12,
            "tilt": 3
          }
        }
      },
      "reason": "ch09_5.s2 (~8,5 s): đệm sau gáy sáng lên đúng chữ 'Polster', nhãn ở 'HAP', đường nước bò về đệm ở 'Wasser'; camera dịch về gáy."
    },
    "gpt_issue": "[major] Hai khung cuối khoanh HAP ở vùng trên tai thay vì sau đầu; vỏ mũ còn che mất một phần chữ «Saugpolster».",
    "gpt_fix": "Đối chiếu ảnh kỹ thuật NASA, đánh dấu miếng thấm đúng vị trí sau đầu và đưa nhãn ra ngoài đường viền mũ."
  },
  {
    "id": "ch09_s20",
    "ch": "ch09",
    "current": {
      "id": "ch09_s20",
      "ch": "ch09",
      "at": "ch09_5:Dazu",
      "kind": "illus",
      "depth": true,
      "year": 2013,
      "illus_method": "c",
      "illus_reason": "Tiếp sa bàn mũ (cùng asset sub06): ống thở khẩn từ thân áo lên trước miệng và luồng khí khi mũ ngập; không có ảnh thật ống thở trong tư liệu đã khai. Dữ kiện F45.",
      "illus": {
        "method": "c",
        "layers": [
          {
            "img": "bg03",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 1.0,
            "h": 1.0,
            "depth": 0.3,
            "pan": 20
          },
          {
            "img": "sub06",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 0.7,
            "h": 0.71,
            "depth": 1.2,
            "pan": 30
          }
        ],
        "items": [
          {
            "tag": "path",
            "d": "M1041,771 C1060,700 1090,640 1135,590",
            "at": "ch09_5:Schlauch",
            "dur": 1.4,
            "color": "ice",
            "width": 6,
            "grow": true
          },
          {
            "tag": "text",
            "x": 1190,
            "y": 720,
            "text": "Schnorchel",
            "size": 44,
            "font": "sans",
            "anchor": "start",
            "at": "ch09_5:Schnorchel",
            "dur": 0.8,
            "color": "white"
          },
          {
            "tag": "path",
            "d": "M820,430 C890,405 960,450 1030,420 S1150,400 1190,430",
            "at": "ch09_5:Läuft",
            "dur": 1.2,
            "color": "ice",
            "width": 2,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "path",
            "d": "M1027,886 L1041,771 M1120,606 L1135,590 L1152,608",
            "at": "ch09_5:Luft",
            "dur": 1.0,
            "color": "white",
            "width": 3
          }
        ],
        "camera": {
          "from": {
            "x": 80,
            "y": 0,
            "s": 1.12,
            "tilt": 3
          },
          "to": {
            "x": -90,
            "y": -20,
            "s": 1.18,
            "tilt": -2
          }
        }
      },
      "reason": "ch09_5.s3-s4 (~11,7 s): ống thở vẽ dần ở 'Schlauch', nhãn ở 'Schnorchel', mực nước trong mũ ở 'Läuft der Helm voll', mũi tên khí từ thân áo lên miệng ở 'Luft'; camera chuyển từ gáy sang trước miệng."
    },
    "gpt_issue": "[major] Hai khung cuối gắn nhãn «Schnorchel» với nét xanh chạy lên vùng trán, không chỉ đúng ống từ thân bộ đồ tới miệng.",
    "gpt_fix": "Cho đường dẫn nhãn trỏ vào ống cạnh miệng và mở khung xuống phần thân trên để thấy đường ống liên tục từ thân bộ đồ đến miệng."
  },
  {
    "id": "s114",
    "ch": "ch09",
    "current": {
      "id": "s114",
      "at": "ch09_5:Zur",
      "kind": "clip",
      "src": "F11",
      "in": 217.3,
      "year": 2013
    },
    "gpt_issue": "[major] Cả ba khung là cảnh vận chuyển Soyuz, không cho thấy việc kiểm tra miếng đệm trong mũ.",
    "gpt_fix": "Thay bằng cận cảnh kiểm tra miếng đệm trong mũ EVA, hoặc sơ đồ chỉ rõ vị trí miếng đệm."
  },
  {
    "id": "s148",
    "ch": "ch09",
    "current": {
      "id": "s148",
      "ch": "ch09",
      "at": "ch09_6",
      "kind": "photo",
      "year": 2011,
      "reason": "ch09_6.s1 (~4,7 s): toàn cảnh trạm, nhãn mốc 'Dezember 2013' đúng chữ trong lời, dòng phụ EVA-24 · EVA-25 (F45); nhịp nhanh hơn ch09_5 (y_do).",
      "src": "I110",
      "kb": "zoom_in"
    },
    "gpt_issue": "[major] Khung mẫu chỉ có nền tối, logo và thanh thời gian. Metadata ghi 2011, nhưng lời kể lần đầu dùng cả hai thiết bị trong chuyến EVA tháng 12/2013.",
    "gpt_fix": "Khôi phục hình bằng tư liệu đúng chuyến EVA tháng 12/2013; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s149",
    "ch": "ch09",
    "current": {
      "id": "s149",
      "ch": "ch09",
      "at": "ch09_6:Rick",
      "kind": "photo",
      "year": 2011,
      "reason": "ch09_6.s2-s3 (~9,9 s): camera đẩy vào vị trí bơm ở 'Pumpe', nhãn „Ammoniak-Pumpe“; hai chấm sáng (Mastracchio, Hopkins, không nhãn tên) hiện ở 'Polster und Schnorchel'. Khối minh họa ch09_6 ≈ 14,6 s.",
      "src": "I111",
      "kb": "pan_right"
    },
    "gpt_issue": "[major] Khung mẫu chỉ có nền tối, logo và thanh thời gian; không thấy Mastracchio, Hopkins hay công việc trên hệ thống làm mát. Metadata ghi nhầm 2011.",
    "gpt_fix": "Dùng tư liệu EVA tháng 12/2013 của Mastracchio và Hopkins khi xử lý bơm làm mát ISS; sửa năm sự kiện thành 2013."
  },
  {
    "id": "ch09_s25",
    "ch": "ch09",
    "current": {
      "id": "ch09_s25",
      "ch": "ch09",
      "at": "ch09_7",
      "kind": "clip",
      "src": "F04",
      "in": 153.58,
      "year": 2013,
      "reason": "'Am 7. Oktober 2014': băng NASA EVA-27 thật (F13@29.0, đoạn cuối: mô-đun trạm, Trái Đất phía sau), ~2,3 s tới 'steigt', hết trước 36.1."
    },
    "gpt_issue": "[major] Cả ba khung là cảnh một người ngồi trước laptop từ nguồn năm 2013, không khớp mốc 7/10/2014 trong lời.",
    "gpt_fix": "Mở đoạn bằng tư liệu EVA ngày 7/10/2014 và sửa năm sự kiện thành 2014."
  },
  {
    "id": "ch09_s26",
    "ch": "ch09",
    "current": {
      "id": "ch09_s26",
      "ch": "ch09",
      "at": "ch09_7:steigt",
      "kind": "clip",
      "src": "F11",
      "in": 309.53,
      "year": 2013,
      "reason": "'steigt … aus': cận cửa chốt gió và găng tay, rồi phi hành gia bên thân trạm (F13@21.8, khung 25-28), ~3,2 s, hết trước 29.0."
    },
    "gpt_issue": "[major] Cả ba khung là cảnh vận chuyển Soyuz năm 2013, không phải cảnh Alexander Gerst ra ngoài ISS trong chuyến EVA ngày 7/10/2014.",
    "gpt_fix": "Nối sang khung thấy rõ Gerst ra ngoài ISS trong chuyến EVA ngày 7/10/2014; sửa năm sự kiện thành 2014."
  },
  {
    "id": "s135",
    "ch": "ch09",
    "current": {
      "id": "s135",
      "at": "ch09_7:Alexander",
      "kind": "still",
      "src": "I93",
      "year": 2013,
      "motion": "auto",
      "infocard": {
        "type": "person",
        "text": "Alexander Gerst · ESA-Astronaut, 38",
        "at": 0.2,
        "dur": 3.5
      }
    },
    "gpt_issue": "[major] Khung chỉ thấy Trái Đất từ ISS năm 2013, nhưng lời và thẻ đang giới thiệu Alexander Gerst, 38 tuổi, trong sứ mệnh Blue Dot năm 2014.",
    "gpt_fix": "Đổi sang ảnh hoặc clip Gerst trong sứ mệnh Blue Dot năm 2014 và đặt thẻ tên trên khung có Gerst."
  },
  {
    "id": "ch09_s28",
    "ch": "ch09",
    "current": {
      "id": "ch09_s28",
      "ch": "ch09",
      "at": "ch09_7:Fünf",
      "kind": "clip",
      "src": "F13",
      "in": 109.61,
      "year": 2014,
      "reason": "'Fünf Jahre zuvor … in Köln … Zusammen mit Reid Wiseman': cận phi hành gia EVA-27 trên thân trạm (F13@14.5, sau vệt chuyển cảnh), ~5,4 s tới 'bleibt', hết trước 21.8; lời Köln chỉ ở tiếng đọc, không hình Parmitano."
    },
    "gpt_issue": "[major] Cả ba khung là đồ họa nguyệt thực và pha Mặt Trăng, không khớp lời về Gerst và Parmitano bắt đầu ở Köln rồi chuyển sang Reid Wiseman. Hình cũng không khớp nguồn EVA đã khai.",
    "gpt_fix": "Dùng tư liệu ESA về Gerst và Parmitano tại Köln khi kể chuyện hai người bắt đầu; chuyển sang tư liệu EVA năm 2014 có Gerst và Wiseman khi lời nhắc Wiseman."
  },
  {
    "id": "s115",
    "ch": "ch09",
    "current": {
      "id": "s115",
      "at": "ch09_7:bleibt",
      "kind": "still",
      "src": "I74",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Ảnh tổ bay ISS năm 2013 chụp bên trong trạm, trong khi lời nói Gerst ở ngoài trạm 6 giờ 13 phút cùng Wiseman.",
    "gpt_fix": "Dùng cảnh Gerst và Wiseman bên ngoài ISS trong chuyến EVA ngày 7.10.2014."
  },
  {
    "id": "s116",
    "ch": "ch09",
    "current": {
      "id": "s116",
      "at": "ch09_7:Er#2",
      "kind": "still",
      "src": "I75",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh tổ bay bên trong ISS gần như lặp lại bố cục s115 và không cho thấy Gerst ngoài trạm. Ngày 16.7.2013 trong lời là mốc EVA trước đó, không phải ngày Gerst ra ngoài.",
    "gpt_fix": "Dùng một góc EVA khác có Gerst bên ngoài ISS ngày 7.10.2014; nếu chuyển về mốc 16.7.2013, dùng tư liệu đúng chuyến EVA của Parmitano."
  },
  {
    "id": "s117",
    "ch": "ch09",
    "current": {
      "id": "s117",
      "at": "ch09_7:All",
      "kind": "still",
      "src": "I76",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy Karen Nyberg trong lúc chuẩn bị EVA 22, không phải Luca Parmitano hay sự cố nước vào mũ trong EVA 23 mà lời đang nhắc lại.",
    "gpt_fix": "Dùng tư liệu đúng EVA 23 ngày 16.7.2013, chẳng hạn ảnh Parmitano trong chuyến EVA hoặc trích đoạn báo cáo sự cố."
  },
  {
    "id": "s10_01",
    "ch": "ch10",
    "current": {
      "id": "s10_01",
      "at": "ch10_1",
      "kind": "still",
      "src": "I18",
      "motion": "auto",
      "year": 2016,
      "infocard": {
        "type": "time",
        "text": "15. Januar 2016 · EVA-35",
        "at": 4.0,
        "dur": 3.5
      },
      "why": "Mở chương trên ảnh thật I18 (ISS047-E-048133): Tim Kopra, người được nhắc tên, bên bộ EMU trên ISS năm 2016; cảnh sạch ≈ 4 s đầu cho tên chương, rồi thẻ mốc „15. Januar 2016 · EVA-35“ (F46) lúc lời đọc ngày. Lời không khẳng định ảnh là lúc ở ngoài trạm. ≈ 9.9 s."
    },
    "gpt_issue": "[major] Ảnh ISS047 cho thấy Kopra làm việc với bộ đồ bên trong ISS, nhưng lời và thẻ ngày 15.1.2016 đặt người xem vào cuộc EVA-35 bên ngoài trạm.",
    "gpt_fix": "Thay bằng tư liệu EVA-35 ngày 15.1.2016 đã xác minh có Kopra, ưu tiên khung có cả Tim Peake; giữ thẻ ngày trên cảnh đúng."
  },
  {
    "id": "s118",
    "ch": "ch10",
    "current": {
      "id": "s118",
      "at": "ch10_1:In",
      "kind": "still",
      "src": "I77",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh buổi thuyết trình năm 2013 không khớp với sự cố nước trong mũ Kopra ở EVA-35 năm 2016. Không nhận ra Kopra trong khung.",
    "gpt_fix": "Sửa mốc sự kiện thành 2016 và dùng ảnh hoặc tài liệu NASA về mũ của Kopra trong EVA-35; nếu không có ảnh, dùng sơ đồ vị trí bọt nước và miếng đệm."
  },
  {
    "id": "s072",
    "ch": "ch10",
    "current": {
      "id": "s072",
      "at": "ch10_1:Houston",
      "kind": "clip",
      "src": "F01",
      "in": 358.07,
      "year": 2013
    },
    "gpt_issue": "[major] Cả bốn khung là phòng điều khiển từ bản tin năm 2013, trong khi lời kể Houston kết thúc EVA-35 của Kopra năm 2016 sau 4 giờ 43 phút.",
    "gpt_fix": "Sửa mốc sự kiện thành 2016 và thay bằng đoạn phòng điều khiển của chính EVA-35 hoặc nhật ký NASA ghi thời lượng và số bộ đồ 3011."
  },
  {
    "id": "s050",
    "ch": "ch10",
    "current": {
      "id": "s050",
      "at": "ch10_2:Nach",
      "kind": "clip",
      "src": "F01",
      "in": 409.86,
      "year": 2013
    },
    "gpt_issue": "[major] Cả ba khung lấy từ vụ EVA của Parmitano năm 2013, nhưng 6 giờ 54 phút là thời lượng chuyến EVA của Maurer và Chari năm 2022.",
    "gpt_fix": "Dùng đoạn kết EVA ngày 23-03-2022 của Maurer và Chari; sửa năm sự kiện thành 2022."
  },
  {
    "id": "s119",
    "ch": "ch10",
    "current": {
      "id": "s119",
      "at": "ch10_2:Am#2",
      "kind": "still",
      "src": "I78",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung là ảnh một buổi nói chuyện năm 2013, không phải Maurer trở vào ISS sau sự cố nước trong mũ năm 2022.",
    "gpt_fix": "Dùng tư liệu Maurer trở vào ISS ngày 23-03-2022. Nếu không có hình ghi lại nước trong mũ, dùng sơ đồ kính và đệm thấm; sửa năm sự kiện thành 2022."
  },
  {
    "id": "s120",
    "ch": "ch10",
    "current": {
      "id": "s120",
      "at": "ch10_2:Doch",
      "kind": "still",
      "src": "I80",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy Chris Cassidy mặc bộ Sokol khi trở về bằng Soyuz năm 2013, không phải bộ EMU liên quan đến việc NASA tạm dừng EVA năm 2022.",
    "gpt_fix": "Dùng tư liệu kiểm tra EMU hoặc tài liệu NASA về đợt tạm dừng năm 2022; sửa năm sự kiện thành 2022."
  },
  {
    "id": "s136",
    "ch": "ch10",
    "current": {
      "id": "s136",
      "at": "ch10_2:Erst",
      "kind": "still",
      "src": "I98",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Trái Đất chụp năm 2013 không thể hiện mốc NASA cho phép nối lại EVA vào tháng 10-2022.",
    "gpt_fix": "Dùng tài liệu NASA về quyết định hoặc đồ họa dòng thời gian ghi «Oktober 2022»; sửa năm sự kiện thành 2022."
  },
  {
    "id": "s137",
    "ch": "ch10",
    "current": {
      "id": "s137",
      "at": "ch10_3",
      "kind": "still",
      "src": "I99",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung chỉ cho thấy Trái Đất, không cho thấy bộ EMU hay thiết kế có từ thời Space Shuttle mà lời đang mô tả.",
    "gpt_fix": "Dùng ảnh EMU thật thời Space Shuttle hoặc sơ đồ cấu tạo EMU có đối chiếu tư liệu NASA."
  },
  {
    "id": "s138",
    "ch": "ch10",
    "current": {
      "id": "s138",
      "at": "ch10_3:Reicht",
      "kind": "still",
      "src": "I100",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh địa hình năm 2013 không minh họa được đệm thấm và màng nước trên kính mũ của Maurer năm 2022; lời đang đối chiếu hai mốc khác nhau.",
    "gpt_fix": "Dùng sơ đồ mũ EMU chỉ rõ đệm thấm và màng nước trên kính, phân biệt biện pháp bổ sung sau vụ năm 2013 với sự cố Maurer năm 2022."
  },
  {
    "id": "s056",
    "ch": "ch10",
    "current": {
      "id": "s056",
      "at": "ch10_3:Der#2",
      "kind": "clip",
      "src": "F11",
      "in": 222.2,
      "year": 2013
    },
    "gpt_issue": "[major] Cả ba khung là chi tiết của cụm tên lửa Soyuz, không phải ống thở trong bộ đồ EVA mà lời đang giải thích.",
    "gpt_fix": "Đổi sang tư liệu đúng về ống thở trong bộ đồ EVA hoặc sơ đồ cho thấy vị trí ống và cách phi hành gia lấy hơi khi nước tràn vào mũ."
  },
  {
    "id": "s147",
    "ch": "ch10",
    "current": {
      "id": "s147",
      "at": "ch10_3:Zeit#2",
      "kind": "still",
      "src": "I81",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung tĩnh cho thấy khoang quan sát Cupola, không phải khoang khóa khí Quest mà Parmitano phải quay về.",
    "gpt_fix": "Dùng tư liệu khoang Quest của ISS trong giai đoạn sự cố năm 2013 hoặc sơ đồ chỉ đường về Quest."
  },
  {
    "id": "s057",
    "ch": "ch10",
    "current": {
      "id": "s057",
      "at": "ch10_4",
      "kind": "clip",
      "src": "F11",
      "in": 200.12,
      "year": 2013
    },
    "gpt_issue": "[major] Cả ba khung là cảnh đưa Soyuz TMA-09M ra bệ phóng, không phải công việc ngoài ISS bị bỏ dở ngày 16/7/2013.",
    "gpt_fix": "Dùng tư liệu EVA ngày 16/7/2013 hoặc sơ đồ vị trí công việc đi cáp chưa hoàn thành."
  },
  {
    "id": "s10_16",
    "ch": "ch10",
    "current": {
      "id": "s10_16",
      "at": "ch10_4:Auch",
      "kind": "clip",
      "src": "F13",
      "in": 115.58,
      "year": 2014,
      "why": "'Auch das Modul, für das Parmitano draußen Kabel verlegen sollte, ließ lange auf sich warten': chính các sợi cáp ngày 16.7.2013 (F16, y_do), điểm vào sau khung nhiễu sọc đầu cảnh. Nguồn 200.5-~206.4 (cảnh 200.3-207.0). ≈ 5.9 s."
    },
    "gpt_issue": "[major] Các khung mô phỏng nguyệt thực không liên quan đến mô-đun mà Parmitano dự kiến đi cáp; hình cũng không khớp nguồn EVA đã khai.",
    "gpt_fix": "Thay bằng hình đúng mô-đun Nauka trong giai đoạn chuẩn bị hoặc dòng thời gian nối công việc đi cáp năm 2013 với vụ phóng năm 2021; cập nhật nguồn theo hình mới."
  },
  {
    "id": "s10_17",
    "ch": "ch10",
    "current": {
      "id": "s10_17",
      "at": "ch10_4:Nauka-0.3",
      "kind": "clip",
      "src": "F11",
      "in": 313.5,
      "year": 2013,
      "why": "'Nauka, das russische Modul, startete erst am 21. Juli 2021': tiếp đoạn cáp kế tiếp (ống trắng, dây cáp, tay áo), cắt trong khoảng lặng ngay trước 'Nauka'; ngày phóng chỉ ở lời, không thẻ (y_do). Nguồn 207.9-~213.7 (cảnh 207.9-214.0). Người chạy máy: nếu 'Acht' rơi sau 214.0 nguồn thì báo lại. ≈ 5.8 s."
    },
    "gpt_issue": "[major] Cả bốn khung là cảnh vận chuyển Soyuz TMA-09M năm 2013, trong khi lời xác định vụ phóng Nauka ngày 21/7/2021.",
    "gpt_fix": "Thay bằng tư liệu đúng vụ phóng Nauka bằng Proton-M ngày 21/7/2021 và sửa mốc sự kiện trong bảng dựng thành 2021."
  },
  {
    "id": "s139",
    "ch": "ch10",
    "current": {
      "id": "s139",
      "at": "ch10_5",
      "kind": "still",
      "src": "I101",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung duy nhất là ảnh Trái Đất từ quỹ đạo, không cho thấy Luca Parmitano hay lần hạ cánh tháng 11/2013 mà lời đang kể.",
    "gpt_fix": "Dùng tư liệu Soyuz TMA-09M hạ cánh ngày 11/11/2013 hoặc ảnh đội thu hồi đón Parmitano ngay sau khi hạ cánh."
  },
  {
    "id": "s140",
    "ch": "ch10",
    "current": {
      "id": "s140",
      "at": "ch10_5:2019+5.2",
      "kind": "still",
      "src": "I102",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh bánh quy năm 2013 không khớp lời kể về việc Parmitano trở thành chỉ huy ISS năm 2019; năm sự kiện ở hàng này cũng ghi sai.",
    "gpt_fix": "Dùng tư liệu bàn giao quyền chỉ huy ISS cho Parmitano năm 2019 và sửa năm sự kiện thành 2019."
  },
  {
    "id": "s141",
    "ch": "ch10",
    "current": {
      "id": "s141",
      "at": "ch10_5:Sechs",
      "kind": "still",
      "src": "I104",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung năm 2013 chỉ thấy Trái Đất và tấm pin ISS, không khớp các chuyến đi bộ ngoài trạm để sửa AMS-02 năm 2019–2020.",
    "gpt_fix": "Dùng ảnh hoặc video Parmitano thao tác tại AMS-02 trong một chuyến sửa chữa đã xác minh; cập nhật năm sự kiện thành 2019–2020."
  },
  {
    "id": "s142",
    "ch": "ch10",
    "current": {
      "id": "s142",
      "at": "ch10_5:An",
      "kind": "still",
      "src": "I105",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh sông chụp từ quỹ đạo không cho thấy AMS-02 hay phần đóng góp của RWTH Aachen và KIT mà lời đang nói.",
    "gpt_fix": "Thay bằng ảnh thật nhận ra rõ AMS-02 trên ISS, hoặc tư liệu đã xác minh về phần cứng AMS-02 do hai trường tham gia phát triển."
  },
  {
    "id": "s143",
    "ch": "ch10",
    "current": {
      "id": "s143",
      "at": "ch10_6",
      "kind": "still",
      "src": "I106",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung nhìn từ bên trong Cupola không khớp đoạn chuyển về sự cố tháng 7/2013, khi Parmitano ở ngoài ISS, bám dây an toàn và có nước trong mũ.",
    "gpt_fix": "Dùng tư liệu đúng chuyến EVA ngày 16/07/2013; nếu không có hình đúng khoảnh khắc, dùng sơ đồ đường trở về khoang khí khóa thay vì ảnh Cupola."
  },
  {
    "id": "s071",
    "ch": "ch10",
    "current": {
      "id": "s071",
      "at": "ch10_6:Griff",
      "kind": "clip",
      "src": "F11",
      "in": 0.15,
      "year": 2013,
      "why": "'... und tastet sich Griff um Griff zur Schleuse': video thật EVA-23, phi hành gia lần theo thân trạm về chốt gió (đoạn khác s10_14 cùng cảnh). Nguồn 75.6-~78.7 (cảnh 72.1-80.0), trước khung ám xanh 79.1. ≈ 3 s."
    },
    "gpt_issue": "[major] Cả ba khung cho thấy Soyuz TMA-09M trong nhà lắp ráp, trong khi lời kể Parmitano bám từng tay vịn để về khoang khóa khí ISS.",
    "gpt_fix": "Đổi sang tư liệu EVA-23 cho thấy đường về khoang khóa khí Quest; nếu thiếu hình đúng khoảnh khắc, dùng sơ đồ minh họa đường về Quest."
  },
  {
    "id": "s145",
    "ch": "ch10",
    "current": {
      "id": "s145",
      "at": "ch10_6:Sein",
      "kind": "still",
      "src": "I108",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung Cupola cho thấy Chris Cassidy đúng lúc lời dẫn vào đoạn trích của Luca Parmitano, dễ khiến người xem gán câu trích cho Cassidy.",
    "gpt_fix": "Thay bằng ảnh Parmitano trên ISS năm 2013 hoặc trang bài viết gốc, ngay từ câu dẫn vào đoạn trích."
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
