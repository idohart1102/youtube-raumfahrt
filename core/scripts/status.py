"""Trạng thái tập, trần vòng, ngoại lệ của Opus và chốt cuối (bộ máy bản 4, bước 6c).

  .venv/bin/python core/scripts/status.py list                       # mọi tập: bước, cờ dừng, cổng còn thiếu
  .venv/bin/python core/scripts/status.py show E001                  # chi tiết cổng, số vòng/trần, chi phí
  .venv/bin/python core/scripts/status.py override E001 --gate sheet --reason "..."   # chỉ Opus: ngoại lệ có lý do
  .venv/bin/python core/scripts/status.py override E001 --gate chapter:ch08 --by sep --reason "Sếp quyết ..."  # cổng Neon: chỉ khi Sếp quyết
  .venv/bin/python core/scripts/status.py dieu9 E001                 # tạo qa/dieu9.md (bảng kiểm hiến pháp Điều 9) để Opus điền
  .venv/bin/python core/scripts/status.py signoff E001               # chỉ Opus: kiểm đủ cổng + Điều 9, khóa sha bản cuối → bật cờ giao
  .venv/bin/python core/scripts/status.py resume E001 --reason "Sếp cho chạy tiếp"     # gỡ can_sep sau khi Sếp quyết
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
    return [g for g in needed(ep) if not sigs.state(ep, g)[0]]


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
        ok, why = sigs.state(ep, g)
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
    if a.by == 'sep':
        return override_sep(a, ep, neon)
    if neon:
        sys.exit(f'cổng {a.gate} là cổng Neon High: không có ngoại lệ. Quá trần thì can_sep → Sếp quyết (docs/pipeline.md mục 6).')
    if a.gate in ('sheet', 'asset'):
        sys.exit('ngoại lệ ảnh ghép/ảnh AI ghi theo từng cảnh ở qa/asset_override.md (cảnh, h0, lý do), không ghi cả cổng')
    rz.gate_log(ep, f'override:{a.gate}', 'ĐẠT', 'opus (ngoại lệ)', note=a.reason, in_sha=sigs.current(ep, a.gate))
    rz.log(ep, f'Opus cho ngoại lệ cổng {a.gate}: {a.reason}')
    print('đã ghi ngoại lệ')


def override_sep(a, ep, neon):
    """Ngoại lệ cổng Neon High do Sếp quyết (MrBeast chuyển lời). Hẹp: một cổng, đúng bản đã chấm ở lượt cuối
    (in_sha của lượt đó phải khớp bản hiện tại), lý do phải ghi "Sếp quyết". Sửa bản sau đó thì ngoại lệ mất hiệu lực."""
    if not neon:
        sys.exit('--by sep chỉ dùng cho cổng Neon High; cổng khác dùng ngoại lệ Opus thường')
    if 'Sếp quyết' not in a.reason:
        sys.exit('ngoại lệ --by sep phải ghi rõ "Sếp quyết <ngày>: ..." trong lý do')
    G = [g for g in rz.gates(ep) if g['gate'] == a.gate and g['verdict'] != 'LỖI' and not rz._record_valid(ep, g)]
    if not G:
        sys.exit(f'cổng {a.gate} chưa có lượt chấm hợp lệ: không có bản nào để Sếp cho qua')
    last, cur = G[-1], sigs.current(ep, a.gate)
    if last.get('in_sha') != cur:
        sys.exit(f'bản hiện tại ({cur}) khác bản đã chấm ở lượt {last["round"]} ({last.get("in_sha")}): '
                 'đưa về đúng bản đã chấm hoặc chấm lại')
    note = f'{a.reason} | bản chấm lượt {last["round"]}, {last.get("score")} điểm, {last["verdict"]}'
    rz.gate_log(ep, f'override:{a.gate}', 'ĐẠT', rz.BY_SEP, note=note, in_sha=cur)
    rz.log(ep, f'Sếp quyết ngoại lệ cổng {a.gate} (in_sha {cur}): {note}')
    print(f'đã ghi ngoại lệ Sếp quyết cho {a.gate}, gắn bản {cur}')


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
    rz.save_json(ep / 'qa' / 'signoff.json', sig)
    rz.set_status(ep, step='6c-chot')
    rz.log(ep, f"Opus chốt: đủ cổng, Điều 9 đạt, khóa bản cuối {sig['final_sha']}")
    print('đã chốt; giao kho: core/scripts/deliver.py', rz.code_of(ep))


def cmd_vidiq(a):
    """Ghi điểm vidiq_score_thumbnail (Sonnet chạy lệnh vidIQ). Luật: ≥ 80 (title-thumbnail-rules), mỗi thumbnail một dòng."""
    ep = rz.episode_dir(a.episode)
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
    rz.gate_log(ep, 'thumbnail-vidiq', 'ĐẠT' if ok else 'KHÔNG ĐẠT', 'vidIQ (Sonnet)', rec, score=min([v for v in scores.values() if v] or [0]),
                note=str(scores), in_sha=sigs.current(ep, 'thumbnail-vidiq'))
    print(scores, 'ĐẠT' if ok else 'chưa đạt (mọi thumbnail cần ≥ 80)')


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
    if key in ('chuong-loi-nang-moi', 'chuong-thieu-tu-lieu') and (not sev or sev[0] == 0):
        return 'lượt chấm cuối không có lỗi nặng: dùng chuong-loi-nhe'
    return ''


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
    p = sub.add_parser('override')
    p.add_argument('episode')
    p.add_argument('--gate', required=True)
    p.add_argument('--reason', required=True)
    p.add_argument('--by', choices=['opus', 'sep'], default='opus',
                   help='sep: Sếp quyết cho qua cổng Neon High ở đúng bản đã chấm (MrBeast chuyển lời)')
    p = sub.add_parser('vidiq')
    p.add_argument('episode')
    p.add_argument('--score', type=int, required=True)
    p.add_argument('--thumb', required=True, help='tên file trong goi-dang/thumb/')
    p = sub.add_parser('resume')
    p.add_argument('episode')
    p.add_argument('--gate', default='', help='cổng được thêm 1 lượt (mặc định đọc từ lý do dừng)')
    p.add_argument('--policy', default='', help='mục trong core/policy.yaml (bảng soạn sẵn); máy kiểm điều kiện và số lần áp')
    p.add_argument('--reason', required=True)
    a = ap.parse_args()
    globals()[f'cmd_{a.cmd}'](a)


if __name__ == '__main__':
    main()
