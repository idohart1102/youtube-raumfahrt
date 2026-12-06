"""Trạng thái tập, trần vòng, ngoại lệ của Opus và chốt cuối (bộ máy bản 4, bước 6c).

  .venv/bin/python core/scripts/status.py list                       # mọi tập: bước, cờ dừng, cổng còn thiếu
  .venv/bin/python core/scripts/status.py show E001                  # chi tiết cổng, số vòng/trần, chi phí
  .venv/bin/python core/scripts/status.py override E001 --gate sheet --reason "..."   # chỉ Opus: ngoại lệ có lý do
  .venv/bin/python core/scripts/status.py override E001 --gate chapter:ch08 --by sep --reason "Sếp quyết ..."  # cổng Neon: chỉ khi Sếp quyết
  .venv/bin/python core/scripts/status.py dieu9 E001                 # tạo qa/dieu9.md (bảng kiểm hiến pháp Điều 9) để Opus điền
  .venv/bin/python core/scripts/status.py vidiq E001 --score 86 --thumb A.jpg            # ghi điểm vidiq_score_thumbnail (≥ 80)
  .venv/bin/python core/scripts/status.py vidiq E001 --pending --reason "hết credit vidIQ"  # cờ chưa chấm vidIQ (v4.9 mục 5.6)
  .venv/bin/python core/scripts/status.py signoff E001               # chỉ Opus: kiểm đủ cổng + Điều 9, khóa sha bản cuối → bật cờ giao
  .venv/bin/python core/scripts/status.py resume E001 --reason "Sếp cho chạy tiếp"     # gỡ can_sep sau khi Sếp quyết
  .venv/bin/python core/scripts/status.py metrics E001               # đo thời gian từng bước, lượt, lần dừng, chờ người, TTS, lượt model, tiền
  .venv/bin/python core/scripts/status.py policy E002                # tập đang dừng: mục nào của bảng soạn sẵn áp được
  .venv/bin/python core/scripts/status.py resume E002 --policy chuong-loi-nhe --reason "đã sửa ..."   # áp bảng, không hỏi MrBeast
"""
import argparse
import re
import sys

import rz
import sigs

REQUIRED = ['promise', 'facts', 'script-machine', 'script', 'voice-machine', 'voice', 'plan-lint', 'sheet', 'audio-master',
            'render-check', 'final', 'meta', 'package', 'thumbnail', 'thumbnail-gpt', 'thumbnail-vidiq']


def chapter_gates(ep):
    epi = rz.load_json(ep / 'build' / 'episode.json', {})
    chs = {s['ch'] for s in epi.get('scenes', [])}
    return [f'chapter:{c}' for c in sorted(chs)]


def last(ep):
    out = {}
    for g in rz.gates(ep):
        if g['verdict'] == 'LỖI':
            continue
        out[g['gate']] = g
    for g in rz.gates(ep):
        if g['gate'].startswith('override:'):
            out[g['gate'][9:]] = {**g, 'verdict': 'ĐẠT (ngoại lệ)'}
    return out


def first_three(ep):
    """Tập nằm trong 3 tập đầu của kênh (bộ áo) theo thứ tự mã: bắt buộc so kênh mẫu (bộ máy bản 4, bước 6b)."""
    skin = rz.status(ep).get('skin') or 'raumzeugen'
    same = sorted(p.name.split('_')[0] for p in rz.EPISODES.glob('E*') if (rz.status(p).get('skin') or 'raumzeugen') == skin)
    return rz.code_of(ep) in same[:3] or not same


def needed(ep):
    need = REQUIRED + chapter_gates(ep) + (['vs-reference'] if first_three(ep) else [])
    if rz.load_yaml(ep / 'images.yaml'):
        need.append('asset')
    return need


def missing(ep):
    """Cổng chưa ĐẠT ở BẢN HIỆN TẠI (sigs.state: so mã băm đầu vào, sheet/asset tính theo từng phần tử)."""
    return [g for g in needed(ep) if not (sigs.vidiq_state(ep) if g == 'thumbnail-vidiq' else sigs.state(ep, g))[0]]


def cmd_list(a):
    rows = []
    for ep in sorted(rz.EPISODES.glob('E*')):
        st = rz.status(ep)
        rows.append(f"| {ep.name} | {st.get('step')} | {'DỪNG: ' + st.get('can_sep_reason', '') if st.get('can_sep') else ''} | "
                    f"{', '.join(missing(ep)[:6])} |")
    print('| Tập | Bước | Cờ dừng | Cổng còn thiếu |\n|---|---|---|---|\n' + '\n'.join(rows))


def cmd_show(a):
    ep = rz.episode_dir(a.episode)
    st = rz.status(ep)
    L = last(ep)
    print(f"{ep.name}: bước {st.get('step')}, bộ áo {st.get('skin')}, can_sep={st.get('can_sep')} {st.get('can_sep_reason', '')}")
    caps = rz.CFG['caps']
    print('| Cổng | Kết quả | Vòng/trần | Điểm | Người chấm | Ghi chú |\n|---|---|---|---|---|---|')
    for g in needed(ep):
        ok, why = sigs.vidiq_state(ep) if g == 'thumbnail-vidiq' else sigs.state(ep, g)
        x = L.get(g) or {}
        print(f"| {g} | {'ĐẠT' if ok else 'CHƯA'}: {why} | {x.get('round', '')}/{caps.get(g.split(':')[0], '-')} | "
              f"{x.get('score') or ''} | {x.get('by', '')} | {x.get('note', '')} |")
    print(f"\nvideo {st.get('video_ratio')}, {st.get('scenes')} cảnh, thẻ {st.get('cards')}, ảnh AI {st.get('ai_images')}, "
          f"điểm cuối {st.get('final_score')}, chi phí {st.get('cost')}")
    print('Còn thiếu để chốt:', ', '.join(missing(ep)) or 'không')


def cmd_override(a):
    ep = rz.episode_dir(a.episode)
    if len(a.reason) < 15:
        sys.exit('ngoại lệ phải có lý do cụ thể')
    neon = a.gate.split(':')[0] in rz.NO_OVERRIDE
    if a.by in ('sep', 'mrbeast'):
        return override_sep(a, ep, neon)
    if neon:
        sys.exit(f'cổng {a.gate} là cổng Neon High: không có ngoại lệ. Quá trần thì can_sep → Sếp quyết (docs/pipeline.md mục 6).')
    if a.gate in ('sheet', 'asset'):
        sys.exit('ngoại lệ ảnh ghép/ảnh AI ghi theo từng cảnh ở qa/asset_override.md (cảnh, h0, lý do), không ghi cả cổng')
    rz.gate_log(ep, f'override:{a.gate}', 'ĐẠT', 'opus (ngoại lệ)', note=a.reason, in_sha=sigs.current(ep, a.gate))
    rz.log(ep, f'Opus cho ngoại lệ cổng {a.gate}: {a.reason}')
    print('đã ghi ngoại lệ')


def cmd_carry(a):
    """Mang kết quả chấm chương sang bản chỉ khác mã bộ mẫu (sổ lỗi 63). Chỉ cổng chapter:chNN; MrBeast/Sếp duyệt.
    Máy kiểm: tính lại chữ ký chương với mã bộ mẫu ở --code-commit phải ra đúng bản đã ĐẠT (--from-sig, mặc định bản ĐẠT
    gần nhất); có số đo khung trong qa/chapter_carry.json; lý do ghi người quyết. Thiếu một điều kiện thì từ chối."""
    ep = rz.episode_dir(a.episode)
    who = 'Sếp quyết' if a.by == 'sep' else 'MrBeast quyết'
    if who not in a.reason or len(a.reason) < 25:
        sys.exit(f'carry phải ghi rõ "{who} <ngày>: ..." và lý do cụ thể')
    ch = a.chapter
    if not re.fullmatch(r'ch\d\d', ch):
        sys.exit('carry chỉ áp cho cổng chapter:chNN')
    frm = a.from_sig
    if not frm:
        G = [g for g in rz.gates(ep) if g['gate'] in (f'chapter:{ch}', f'override:chapter:{ch}') and g['verdict'] == 'ĐẠT']
        if not G:
            sys.exit(f'chapter:{ch} chưa có bản nào ĐẠT')
        frm = G[-1]['in_sha']
    rec = {'from_sig': frm, 'to_sig': sigs.chapter_sig(ep, ch), 'code_commit': a.code_commit, 'by': who, 'reason': a.reason, 'ts': rz.now()}
    got, why = sigs.chapter_carry_check(ep, ch, rec)
    if not got:
        sys.exit(f'từ chối carry {ch}: {why}')
    d = rz.load_json(ep / sigs.CARRY_FILE, {})
    d.setdefault('carried', {})[ch] = rec
    rz.save_json(ep / sigs.CARRY_FILE, d)
    rz.log(ep, f'carry chapter:{ch}: {why} (bản hiện tại {rec["to_sig"]})')
    print(f'đã carry chapter:{ch}: {why}')


def override_sep(a, ep, neon):
    """Ngoại lệ cổng Neon High do Sếp quyết (MrBeast chuyển lời). Hẹp: một cổng, đúng bản đã chấm ở lượt cuối
    (in_sha của lượt đó phải khớp bản hiện tại), lý do phải ghi "Sếp quyết". Sửa bản sau đó thì ngoại lệ mất hiệu lực."""
    if not neon:
        sys.exit(f'--by {a.by} chỉ dùng cho cổng Neon High; cổng khác dùng ngoại lệ Opus thường')
    who = 'Sếp quyết' if a.by == 'sep' else 'MrBeast quyết'
    if who not in a.reason:
        sys.exit(f'ngoại lệ --by {a.by} phải ghi rõ "{who} <ngày>: ..." trong lý do (sổ ghi đúng người quyết)')
    if rz.v3(ep):  # ngoại lệ tính vào trần gỡ cờ/ngoại lệ cả tập (luồng v3)
        n = unflag_count(ep)
        if n >= rz.CFG['v3']['unflag_max']:
            print(f'lưu ý: tập đã {n} lần gỡ cờ/ngoại lệ (trần {rz.CFG["v3"]["unflag_max"]}): "tập có vấn đề", ghi sổ lỗi')
    G = [g for g in rz.gates(ep) if g['gate'] == a.gate and g['verdict'] != 'LỖI' and not rz._record_valid(ep, g)]
    if not G:
        sys.exit(f'cổng {a.gate} chưa có lượt chấm hợp lệ: không có bản nào để Sếp cho qua')
    last, cur = G[-1], sigs.current(ep, a.gate)
    if last.get('in_sha') != cur:
        sys.exit(f'bản hiện tại ({cur}) khác bản đã chấm ở lượt {last["round"]} ({last.get("in_sha")}): '
                 'đưa về đúng bản đã chấm hoặc chấm lại')
    # ghi chú chép nguyên kết luận của cổng (không viết lại thành "người chấm kết luận ĐẠT")
    note = f'{a.reason} | kết luận cổng lượt {last["round"]}: {last["verdict"]}, {last.get("score")} điểm, {last.get("note") or ""}'
    rz.gate_log(ep, f'override:{a.gate}', 'ĐẠT', rz.BY_SEP if a.by == 'sep' else rz.BY_MRBEAST, note=note, in_sha=cur)
    rz.log(ep, f'{who} ngoại lệ cổng {a.gate} (in_sha {cur}): {note}')
    print(f'đã ghi ngoại lệ {who} cho {a.gate}, gắn bản {cur}')


def cmd_dieu9(a):
    ep = rz.episode_dir(a.episode)
    dna = (rz.ROOT / 'docs' / 'channel-dna.md').read_text(encoding='utf-8')
    m = re.search(r'## Điều 9\..*?\n(\| # \|.*?)(?=\n\n|\n## )', dna, re.S)
    table = m.group(1).replace('| Có/Không |', '| Có/Không | Căn cứ |').replace('|---|---|---|', '|---|---|---|---|')
    table = re.sub(r'\| \|$', '|  |  |', table, flags=re.M)
    p = ep / 'qa' / 'dieu9.md'
    if p.exists():
        sys.exit(f'{p} đã có')
    p.write_text(f'# Bảng kiểm hiến pháp Điều 9 ({rz.code_of(ep)})\nOpus điền "Có", "Không" hoặc "Không áp dụng", kèm căn cứ '
                 '(file, cổng, mốc giây).\n\n' + table + '\n', encoding='utf-8')
    print(p)


def cmd_signoff(a):
    ep = rz.episode_dir(a.episode)
    st = rz.status(ep)
    if st.get('can_sep'):
        sys.exit(f"tập đang dừng (can_sep): {st.get('can_sep_reason')}")
    miss = missing(ep)
    if miss:
        sys.exit('chưa đủ cổng: ' + ', '.join(miss))
    d9 = ep / 'qa' / 'dieu9.md'
    if not d9.exists():
        sys.exit('chưa có qa/dieu9.md: chạy status.py dieu9 rồi điền')
    rows = [r for r in d9.read_text(encoding='utf-8').splitlines() if re.match(r'^\|\s*\d+\s*\|', r)]
    bad = []
    for r in rows:
        cells = [c.strip() for c in r.strip('|').split('|')]
        ans = cells[2].lower() if len(cells) > 2 else ''
        if cells[0] == '11' and ans.startswith('chờ giao'):  # sổ kho do deliver.py ghi sau khi chốt
            continue
        if not (ans.startswith('có') or ans.startswith('không áp dụng')):
            bad.append(cells[0])
    if len(rows) < 11 or bad:
        sys.exit(f'Điều 9 chưa đạt: dòng {", ".join(bad) or "thiếu dòng"} (một ô "không" là chưa được vào kho)')
    preview = ep / 'goi-dang' / 'preview.png'
    if not preview.exists():
        sys.exit('thiếu goi-dang/preview.png (Opus chốt mắt, bộ máy bản 4 bước 6c)')
    final = ep / 'render' / 'final.mp4'
    sig = {'ts': rz.now(), 'by': 'opus', 'final_sha': rz.file_sha(final, 16), 'metadata_sha': rz.file_sha(ep / 'goi-dang' / 'metadata.md', 16),
           'srt_sha': rz.file_sha(ep / 'goi-dang' / 'de.srt', 16),
           'thumbs': {p.name: rz.file_sha(p, 16) for p in rz.thumbs(ep)}}
    if not sig['thumbs']:
        sys.exit('thiếu thumbnail trong goi-dang/thumb/')
    vok, vwhy = sigs.state(ep, 'thumbnail-vidiq')
    if not vok:  # vào kho bằng cờ "chưa chấm vidIQ" (v4.9 mục 5.6): ghi vào chốt, sổ kho và nhật ký
        sig['vidiq_pending'] = (rz.status(ep).get('vidiq_pending') or {}).get('reason', 'chưa chấm vidIQ')
        rz.log(ep, f"chốt với cờ chưa chấm vidIQ ({sig['vidiq_pending']}): bắt buộc chấm bù trước khi đăng, dưới 80 thì làm lại thumbnail")
    rz.save_json(ep / 'qa' / 'signoff.json', sig)
    rz.set_status(ep, step='6c-chot')
    rz.log(ep, f"Opus chốt: đủ cổng, Điều 9 đạt, khóa bản cuối {sig['final_sha']}")
    print('đã chốt; giao kho: core/scripts/deliver.py', rz.code_of(ep))


def cmd_vidiq(a):
    """Ghi điểm vidiq_score_thumbnail (Sonnet chạy lệnh vidIQ). Luật: ≥ 80 (title-thumbnail-rules), mỗi thumbnail một dòng."""
    ep = rz.episode_dir(a.episode)
    if a.pending:
        if not a.reason:
            sys.exit('--pending cần --reason (vd "hết credit vidIQ, đã báo MrBeast")')
        if not rz.thumbs(ep):
            sys.exit('chưa có thumbnail chốt trong goi-dang/thumb/')
        rz.set_status(ep, vidiq_pending={'reason': a.reason, 'thumbs_sha': sigs.thumbs_sig(ep), 'ts': rz.now()})
        rec = ep / 'qa' / 'vidiq_thumb.md'
        with rec.open('a', encoding='utf-8') as f:
            for p in rz.thumbs(ep):
                f.write(f'| {p.name}@{rz.file_sha(p, 10)} | chưa chấm vidIQ | {rz.now()} | {a.reason} |\n')
        rz.log(ep, f'thumbnail: cờ chưa chấm vidIQ ({a.reason}); chấm bù trước khi đăng (v4.9 mục 5.6)')
        print('đã ghi cờ chưa chấm vidIQ; tập được chốt và vào kho, chấm bù bắt buộc trước khi đăng')
        return
    if a.score is None or not a.thumb:
        sys.exit('cần --score và --thumb (hoặc --pending --reason)')
    th = ep / 'goi-dang' / 'thumb' / a.thumb
    if not th.exists():
        sys.exit(f'không có {th}')
    rec = ep / 'qa' / 'vidiq_thumb.md'
    with rec.open('a', encoding='utf-8') as f:
        f.write(f'| {a.thumb}@{rz.file_sha(th, 10)} | {a.score} | {rz.now()} |\n')
    rows = rec.read_text(encoding='utf-8')
    thumbs = rz.thumbs(ep)
    import re as _re
    scores = {}
    for p in thumbs:
        m = _re.findall(rf'^\| {_re.escape(p.name)}@{rz.file_sha(p, 10)} \| (\d+)', rows, _re.M)
        scores[p.name] = int(m[-1]) if m else None
    ok = all(v is not None and v >= 80 for v in scores.values()) and bool(scores)
    st0 = rz.status(ep)  # sửa bộ đếm vidIQ (E001 ghi 0 dù chấm 3 lượt)
    c0 = st0.get('cost') or {}
    c0['vidiq_calls'] = int(c0.get('vidiq_calls') or 0) + 1
    rz.set_status(ep, cost=c0)
    rz.gate_log(ep, 'thumbnail-vidiq', 'ĐẠT' if ok else 'KHÔNG ĐẠT', 'vidIQ (Sonnet)', rec, score=min([v for v in scores.values() if v] or [0]),
                note=str(scores), in_sha=sigs.current(ep, 'thumbnail-vidiq'))
    if ok and rz.status(ep).get('vidiq_pending'):
        rz.set_status(ep, vidiq_pending=None)
        rz.log(ep, f'thumbnail: đã chấm bù vidIQ {scores}, gỡ cờ chưa chấm vidIQ')
    print(scores, 'ĐẠT' if ok else 'chưa đạt (mọi thumbnail cần ≥ 80)')


def unflag_count(ep):
    """Số lần gỡ cờ dừng và ngoại lệ cổng Neon cả tập (luồng v3: trần cứng cả tập, MrBeast chốt 2026-12-06)."""
    logt = (ep / 'log.md').read_text(encoding='utf-8') if (ep / 'log.md').exists() else ''
    n = len(re.findall(r'^- [\dT:-]+ gỡ cờ dừng', logt, re.M))
    n += sum(1 for g in rz.gates(ep) if g['gate'].startswith('override:') and g.get('by') in (rz.BY_SEP, rz.BY_MRBEAST))
    return n


def cmd_upgrade_core(a):
    """Luật cứng 16: tập chạy trên bản core/ lúc mở. Đổi bản giữa tập chỉ khi MrBeast duyệt; ghi log, cổng bị ảnh hưởng tự mất ĐẠT
    theo mã băm (sigs)."""
    ep = rz.episode_dir(a.episode)
    if 'MrBeast quyết' not in a.reason:
        sys.exit('upgrade-core cần lý do ghi "MrBeast quyết <ngày>: ..."')
    old, new = rz.status(ep).get('core_ver'), rz.core_ver()
    rz.set_status(ep, core_ver=new)
    rz.log(ep, f'upgrade-core {old} → {new}: {a.reason}')
    print(f'core_ver {old} → {new}')


def stop_gate(st):
    reason = st.get('can_sep_reason') or ''
    m = re.match(r'^(\S+) quá trần', reason)
    return m.group(1) if m else ('sheet' if reason.startswith('ảnh ghép') else '')


def policy_check(ep, key, gate):
    """'' nếu mục bảng soạn sẵn áp được cho lần dừng hiện tại; ngược lại lý do phải hỏi MrBeast."""
    P = rz.load_yaml(rz.CORE / 'policy.yaml')
    m = (P.get('muc') or {}).get(key)
    st = rz.status(ep)
    reason = st.get('can_sep_reason') or ''
    if not st.get('can_sep'):
        return 'tập không dừng'
    if m is None:
        return f'không có mục {key} trong core/policy.yaml'
    if 'lỗi 2 lần' in reason:
        return 'cổng Neon High lỗi kỹ thuật: hỏi MrBeast'
    if not gate or gate.split(':')[0] != m['cong']:
        return f'mục {key} cho cổng {m["cong"]}, tập đang dừng ở {gate or "?"}'
    used = len(re.findall(rf'áp bảng mục {re.escape(key)} cho {re.escape(gate)}:', (ep / 'log.md').read_text(encoding='utf-8')))
    if used >= int(m.get('toi_da', 1)):
        return f'mục {key} đã áp {used}/{m.get("toi_da", 1)} lần cho {gate}: hỏi MrBeast'
    G = [g for g in rz.gates(ep) if g['gate'] == gate and g['verdict'] in ('ĐẠT', 'KHÔNG ĐẠT')]
    sev = [int(x) for x in re.findall(r'lỗi nặng (\d+)', G[-1].get('note') or '')] if G else []
    if key == 'chuong-loi-nhe' and (not sev or sev[0] != 0):
        return 'lượt chấm cuối còn lỗi nặng: không phải tình huống "chỉ lỗi nhẹ"'
    if key == 'chuong-xac-nhan-diem':
        if not sev or sev[0] != 0:
            return 'lượt chấm cuối còn lỗi nặng: không phải tình huống "chỉ thiếu điểm"'
        if 'có phạm vi' in (G[-1].get('note') or ''):
            return 'lượt cuối là lượt có phạm vi, không phải lượt xác nhận toàn chương'
    if key in ('chuong-loi-nang-moi', 'chuong-thieu-tu-lieu') and (not sev or sev[0] == 0):
        return 'lượt chấm cuối không có lỗi nặng: dùng chuong-loi-nhe'
    return ''


STEPS = [  # (bước, tiền tố cổng)
    ('kich-ban', ('promise', 'facts', 'script-machine', 'script')),
    ('thu-ten-giong', ('lexicon', 'voice-machine', 'voice')),
    ('ke-hoach-canh-anh-ghep', ('plan-lint', 'sheet-run', 'asset')),
    ('thumbnail-metadata', ('thumbnail', 'thumbnail-gpt', 'thumbnail-vidiq', 'meta')),
    ('cham-chuong', ('chapter:',)),
    ('ban-cuoi-chot', ('audio-master', 'render-check', 'final', 'vs-reference', 'package')),
]


def _ts(x):
    import datetime as dt  # noqa: PLC0415
    return dt.datetime.fromisoformat(x)


def metrics(ep):
    """Số đo một tập từ sổ cổng, nhật ký và lượt chạy model (bộ máy bản 5, đợt 1 phần 3). Không cần ghi tay."""
    import json  # noqa: PLC0415
    G = [g for g in rz.gates(ep) if not g['gate'].startswith('override:')]
    logl = (ep / 'log.md').read_text(encoding='utf-8').splitlines() if (ep / 'log.md').exists() else []
    lt = [(_ts(m.group(1)), m.group(2)) for l in logl if (m := re.match(r'^- (\d{4}-\d\d-\d\dT[\d:]+) (.*)', l))]
    out = {'steps': {}, 'gates': {}}
    for name, pre in STEPS:
        gs = [g for g in G if any(g['gate'] == p or (p.endswith(':') and g['gate'].startswith(p)) for p in pre)]
        if gs:
            t0, t1 = _ts(gs[0]['ts']), _ts(gs[-1]['ts'])
            out['steps'][name] = {'tu': gs[0]['ts'][11:16], 'den': gs[-1]['ts'][11:16], 'phut': round((t1 - t0).total_seconds() / 60),
                                  'luot': len(gs), 'truot': sum(g['verdict'] == 'KHÔNG ĐẠT' for g in gs)}
    for g in G:
        k = 'chapter' if g['gate'].startswith('chapter:') else g['gate']
        d = out['gates'].setdefault(k, {'luot': 0, 'truot': 0})
        d['luot'] += 1
        d['truot'] += g['verdict'] == 'KHÔNG ĐẠT'
    chs = {}
    for g in G:
        if g['gate'].startswith('chapter:'):
            c = chs.setdefault(g['gate'][8:], {'luot': 0, 'truot_luot_dau': None})
            c['luot'] += 1
            if c['truot_luot_dau'] is None:
                c['truot_luot_dau'] = g['verdict'] == 'KHÔNG ĐẠT'
    if chs:
        out['chuong'] = {'so_chuong': len(chs), 'luot': sum(c['luot'] for c in chs.values()),
                         'truot_luot_dau': sum(1 for c in chs.values() if c['truot_luot_dau']),
                         'nhieu_nhat': max(chs.items(), key=lambda kv: kv[1]['luot'])[0]}
    opened = next((t for t, x in lt if x.startswith('mở tập')), _ts(G[0]['ts']) if G else None)
    done = next((t for t, x in lt if x.startswith('giao kho')), None)
    if opened:
        end = done or (_ts(G[-1]['ts']) if G else opened)
        out['tong_phut'] = round((end - opened).total_seconds() / 60)
        out['da_giao_kho'] = bool(done)
    # dừng: mỗi lần gỡ cờ, thời gian chờ = từ lượt chấm KHÔNG ĐẠT/LỖI gần nhất trước đó tới lúc gỡ
    stops = [(t, x) for t, x in lt if x.startswith('gỡ cờ dừng')]
    waits = []
    for t, x in stops:
        prev = [_ts(g['ts']) for g in rz.gates(ep) if g['verdict'] in ('KHÔNG ĐẠT', 'LỖI') and _ts(g['ts']) <= t]
        waits.append(round((t - max(prev)).total_seconds() / 60, 1) if prev else 0)
    sep = [g for g in rz.gates(ep) if g['gate'].startswith('override:') and g.get('by') in (rz.BY_SEP, rz.BY_MRBEAST)]
    out['dung'] = {'go_co': len(stops), 'ap_bang': sum('áp bảng mục' in x for _, x in stops),
                   'cho_nguoi': sum(1 for w in waits if w >= 5) + len(sep), 'phut_cho': round(sum(w for w in waits if w >= 5)),
                   'ngoai_le_sep': len(sep)}
    # thời gian làm thật và thời gian chờ (luồng v3, việc 0.10): xếp mọi sự kiện (lượt cổng, dòng nhật ký có giờ) theo thời gian;
    # khoảng trống < 15 phút tính là làm, >= 15 phút tính là chờ/dừng (đồng hồ = làm + chờ)
    ev = sorted({_ts(g['ts']) for g in rz.gates(ep)} | {t for t, _ in lt})
    gaps = [(b - a).total_seconds() / 60 for a, b in zip(ev, ev[1:])]
    out['lam_that_phut'] = round(sum(g for g in gaps if g < 15))
    out['cho_phut'] = round(sum(g for g in gaps if g >= 15))
    tts = sum(int(m.group(1)) for _, x in lt for m in [re.search(r'\((\d+) ký tự(?: TTS)?\)|(\d+) ký tự TTS', x)] if m and m.group(1))
    tts += sum(int(m.group(1)) for _, x in lt for m in [re.search(r', (\d+) ký tự TTS', x)] if m)
    led = ep / 'qa' / 'tts_ledger.jsonl'
    if led.exists():
        tts = max(tts, sum(json.loads(l).get('chars', 0) for l in led.read_text(encoding='utf-8').splitlines() if l.strip()))
    runs = [json.loads(l) for l in (ep / 'qa' / 'gemini_runs.jsonl').read_text(encoding='utf-8').splitlines()] \
        if (ep / 'qa' / 'gemini_runs.jsonl').exists() else []
    gpt = (ep / 'qa' / 'gpt_review.jsonl').read_text(encoding='utf-8').splitlines() if (ep / 'qa' / 'gpt_review.jsonl').exists() else []
    script_chars = 0
    if (ep / 'script.de.md').exists():
        sc = rz.parse_script((ep / 'script.de.md').read_text(encoding='utf-8'))
        lex = rz.load_lexicon()
        script_chars = sum(len(rz.tts_text(rz.seg_text(it), lex)) for ch in sc['chapters'] for it in ch['items'] if it['type'] == 'seg')
    neon = sum(1 for r in runs if r.get('model') == rz.CFG['models']['gemini_high'])
    if script_chars and (ep / 'voice').is_dir() and any((ep / 'voice').glob('*.mp3')) and tts < script_chars:
        out['tts_ghi_chu'] = f'bộ đếm {tts} ký tự < kịch bản {script_chars}: giọng lượt đầu tạo ở phiên khác hoặc từ cache; tính tối thiểu = kịch bản'
        tts = script_chars
    out['dung_luong'] = {'tts_ky_tu': tts, 'tts_ky_tu_kich_ban': script_chars, 'tts_gap': round(tts / script_chars, 2) if script_chars else None,
                         'gemini_luot': len(runs), 'gemini_phut': round(sum(r.get('secs') or 0 for r in runs) / 60),
                         'neon_high_luot': neon, 'gpt_ban_ghi': len(gpt),
                         'vidiq_luot': sum(1 for g in rz.gates(ep) if g['gate'] == 'thumbnail-vidiq'),
                         'anh_ai': len(rz.load_yaml(ep / 'images.yaml') or {})}
    price = rz.CFG.get('cost_unit') or {}
    d = out['dung_luong']
    parts = {'tts': (price.get('tts_usd_per_1k_chars'), d['tts_ky_tu'] / 1000), 'gemini': (price.get('gemini_usd_per_call'), d['gemini_luot']),
             'gpt': (price.get('gpt_usd_per_record'), d['gpt_ban_ghi']), 'anh_ai': (price.get('image_usd'), d['anh_ai']),
             'vidiq': (price.get('vidiq_usd_per_call'), d['vidiq_luot'])}
    out['tien_usd'] = {k: (round(p * n, 2) if p is not None else None) for k, (p, n) in parts.items()}
    known = [v for v in out['tien_usd'].values() if v is not None]
    out['tien_usd']['tong_da_biet_gia'] = round(sum(known), 2) if known else None
    return out


def cmd_metrics(a):
    ep = rz.episode_dir(a.episode)
    m = metrics(ep)
    if a.save:
        rz.set_status(ep, metrics=m, time_min={k: v['phut'] for k, v in m['steps'].items()})
    import yaml  # noqa: PLC0415
    print(yaml.safe_dump(m, allow_unicode=True, sort_keys=False, width=140))
    miss = [k for k, v in m.get('tien_usd', {}).items() if v is None and k != 'tong_da_biet_gia']
    if miss:
        print(f'chưa có giá đơn vị cho: {", ".join(miss)} (core/config.yaml cost_unit; MrBeast điền)')


def cmd_policy(a):
    ep = rz.episode_dir(a.episode)
    st = rz.status(ep)
    if not st.get('can_sep'):
        print('tập không dừng')
        return
    gate = stop_gate(st)
    P = rz.load_yaml(rz.CORE / 'policy.yaml')
    print(f"dừng ở {gate or '?'}: {st.get('can_sep_reason')}")
    for k, m in (P.get('muc') or {}).items():
        why = policy_check(ep, k, gate)
        if not why:
            print(f'- ÁP ĐƯỢC {k}: {m["dieu_kien"]} → {m["lam"]}')
        elif m['cong'] == (gate or '').split(':')[0]:
            print(f'- không áp {k}: {why}')
    print('Ngoài bảng thì hỏi MrBeast:', '; '.join(P.get('hoi_mrbeast') or []))


def cmd_resume(a):
    ep = rz.episode_dir(a.episode)
    st = rz.status(ep)
    bonus = st.get('cap_bonus') or {}
    g = a.gate or stop_gate(st)
    if a.policy:
        why = policy_check(ep, a.policy, g)
        if why:
            sys.exit(f'không áp được bảng mục {a.policy}: {why}. Báo MrBeast (status.py resume không --policy, ghi quyết định MrBeast).')
        if len(a.reason) < 15:
            sys.exit('--reason phải ghi đã sửa gì')
    if rz.v3(ep):  # trần cứng cả tập (luồng v3): quá trần thì chỉ MrBeast gỡ, lý do ghi "MrBeast quyết", và ghi sổ lỗi
        n = unflag_count(ep)
        cap = rz.CFG['v3']['unflag_max']
        if n >= cap and 'MrBeast quyết' not in a.reason:
            sys.exit(f'tập đã gỡ cờ/ngoại lệ {n} lần, trần cả tập {cap} ("tập có vấn đề"): chỉ MrBeast gỡ tiếp, lý do ghi '
                     '"MrBeast quyết <ngày>: ...", và ghi một dòng sổ lỗi cho nguyên nhân')
    if g:
        bonus[g] = int(bonus.get(g, 0)) + 1  # cho chạy tiếp: thêm 1 lượt chấm cho cổng đó
    rz.set_status(ep, can_sep=False, can_sep_reason='', cap_bonus=bonus)
    if a.policy:
        rz.log(ep, f'gỡ cờ dừng: áp bảng mục {a.policy} cho {g}: {a.reason} (core/policy.yaml, bộ máy bản 5)')
    else:
        rz.log(ep, f'gỡ cờ dừng (thêm 1 lượt cho {g or "không cổng nào"}): {a.reason}')
    print('đã gỡ can_sep')


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('list')
    for n in ('show', 'dieu9', 'signoff', 'policy'):
        sub.add_parser(n).add_argument('episode')
    p = sub.add_parser('metrics')
    p.add_argument('episode')
    p.add_argument('--save', action='store_true', help='ghi vào status.yaml (metrics, time_min)')
    p = sub.add_parser('override')
    p.add_argument('episode')
    p.add_argument('--gate', required=True)
    p.add_argument('--reason', required=True)
    p.add_argument('--by', choices=['opus', 'sep', 'mrbeast'], default='opus',
                   help='sep: Sếp quyết; mrbeast: MrBeast quyết thay Sếp; cho qua cổng Neon High ở đúng bản đã chấm')
    p = sub.add_parser('carry', help='mang kết quả chấm chương sang bản chỉ khác mã bộ mẫu (sổ lỗi 63)')
    p.add_argument('episode')
    p.add_argument('--chapter', required=True)
    p.add_argument('--code-commit', required=True, help='commit git của core/remotion lúc chấm chương')
    p.add_argument('--from-sig', default='', help='chữ ký đã chấm ĐẠT (mặc định: bản ĐẠT gần nhất)')
    p.add_argument('--by', choices=['sep', 'mrbeast'], default='mrbeast')
    p.add_argument('--reason', required=True)
    p = sub.add_parser('upgrade-core')
    p.add_argument('episode')
    p.add_argument('--reason', required=True)
    p = sub.add_parser('vidiq')
    p.add_argument('episode')
    p.add_argument('--score', type=int)
    p.add_argument('--thumb', help='tên file trong goi-dang/thumb/')
    p.add_argument('--pending', action='store_true', help='thiếu credit: cờ "chưa chấm vidIQ" (v4.9 mục 5.6), chấm bù trước khi đăng')
    p.add_argument('--reason', default='')
    p = sub.add_parser('resume')
    p.add_argument('episode')
    p.add_argument('--gate', default='', help='cổng được thêm 1 lượt (mặc định đọc từ lý do dừng)')
    p.add_argument('--policy', default='', help='mục trong core/policy.yaml (bảng soạn sẵn); máy kiểm điều kiện và số lần áp')
    p.add_argument('--reason', required=True)
    a = ap.parse_args()
    globals()[f"cmd_{a.cmd.replace('-', '_')}"](a)


if __name__ == '__main__':
    main()
