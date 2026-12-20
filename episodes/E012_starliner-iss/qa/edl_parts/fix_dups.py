import json, sys, subprocess
sys.path.insert(0, 'core/scripts')
import rz, checks, shots
ep = rz.episode_dir('E012')
foot = rz.load_yaml(ep / 'footage.yaml')
sdb = rz.load_json(ep / 'qa/shots.json', {})
edl = json.load(open(ep / 'edl.json'))
cuts = rz.load_json(ep / 'build/cuts.json', [])
epi = rz.load_json(ep / 'build/episode.json', {})
by_id_cut = {c['id']: c for c in cuts}
by_id_edl = {s['id']: s for s in edl['scenes']}
pos = {s['id']: (k, s['start']) for k, s in enumerate(epi['scenes'])}

# Build candidate spans from shots.json (sorted by src)
spans = []
for src in sorted(set(v['src'] for v in sdb.values())):
    seq = sorted((v['start'], v['end'], k, v) for k, v in sdb.items() if v['src'] == src and 'vat' in v)
    cur = []
    for st, en, k, v in seq:
        if cur and shots._same_shot(cur[-1][3], v):
            cur[-1] = (cur[-1][0], max(cur[-1][1], en), cur[-1][2], v)
        else:
            cur.append((st, en, k, v))
    for a, b, k, _ in cur:
        spans.append({'src': src, 'a': a, 'b': b, 'len': b - a, 'shot_id': k})

# First run checks.dhashes on current cuts
hashes = checks.dhashes(ep, cuts, foot)
dups = checks.copies(cuts, hashes, same_src=True)
bad_ids = set()
for x, y, r in dups:
    bad_ids.add(y)

# Also check A-B-A
rows = sorted((pos[c['id']][1], pos[c['id']][0], c['id'], shots.within(sdb, c['src'], *rz.src_span(c)))
              for c in cuts if c['id'] in pos)
for i, (t, k, a, sh) in enumerate(rows):
    if not sh: continue
    for t2, k2, b2, sh2 in rows[i + 1:]:
        if t2 - t > 120: break
        if sh2 == sh and k2 - k > 1:
            bad_ids.add(b2)

print(f"Found {len(bad_ids)} bad scenes (dHash dup or A-B-A): {sorted(bad_ids)}")

# Also track unused stills we can use! (Zero dHash collision, zero A-B-A, 100% real NASA PD!)
used_stills = {s['img'] for s in edl['scenes'] if s['kind'] in ('still', 'doc') and s.get('img')}
avail_stills = [k for k in sorted(foot) if k.startswith('I') and k not in used_stills]
print("Available unused stills:", avail_stills)

# Compute current kept cuts & their used intervals and hashes
kept_cuts = [c for c in cuts if c['id'] not in bad_ids]
used_int = {}
for c in kept_cuts:
    t0, t1 = rz.src_span(c)
    used_int.setdefault(c['src'], []).append((t0, t1))

# Helper: test if a candidate (src, t0, dur) for scene sid has 0 dHash collision with all kept cuts, 0 overlap, and 0 A-B-A
def ok_cand(sid, src, t0, dur):
    if not shots.within(sdb, src, t0, t0 + dur):
        return False
    for b0, b1 in used_int.get(src, []):
        if not (t0 + dur <= b0 - 0.5 or t0 >= b1 + 0.5):
            return False
    # Check A-B-A
    sh = shots.within(sdb, src, t0, t0 + dur)
    my_k, my_t = pos[sid]
    for c in kept_cuts:
        ck, ct = pos[c['id']]
        if abs(ct - my_t) <= 125 and abs(ck - my_k) > 1:
            if shots.within(sdb, c['src'], *rz.src_span(c)) == sh:
                return False
    # Check dHash
    fake = {'id': sid, 'src': src, 'in': t0, 'dur': dur, 'speed': 1.0}
    h = checks.dhashes(ep, [fake], foot)
    if sid not in h:
        return False
    test_hashes = {c["id"]: hashes[c["id"]] for c in kept_cuts if c["id"] in hashes}; test_hashes[sid] = h[sid]
    test_cuts = kept_cuts + [fake]
    for x, y, r in checks.copies(test_cuts, test_hashes, same_src=True):
        if x == sid or y == sid:
            return False
    return True

# Also detect fresh diverse slices if needed
# First try replacing each bad_id
still_i = 0
failed = []
# Sort spans preferring srcs with few uses
for sid in sorted(bad_ids):
    c = by_id_cut[sid]
    dur = rz.src_span(c)[1] - rz.src_span(c)[0]
    s = by_id_edl[sid]
    placed = False
    # Try spans from different srcs first
    ordered_spans = sorted(spans, key=lambda sp: (sp['src'] == c['src'], len(used_int.get(sp['src'], [])), -sp['len']))
    for sp in ordered_spans:
        if sp['len'] + 0.4 < dur: continue
        cand = round(sp['a'], 2)
        if cand + dur > sp['b'] + 0.25: continue
        if ok_cand(sid, sp['src'], cand, dur):
            s['src'] = sp['src']
            s['in'] = cand
            s['year'] = int(foot[sp['src']].get('year') or 2024)
            s.pop('stand_in', None)
            used_int.setdefault(sp['src'], []).append((cand, cand + dur))
            fake = {'id': sid, 'src': sp['src'], 'in': cand, 'dur': dur, 'speed': 1.0}
            h = checks.dhashes(ep, [fake], foot)
            hashes[sid] = h[sid]
            kept_cuts.append(fake)
            print(f"FIXED {sid:10s} ({dur:.1f}s): {c['src']}@{c['in']} -> {sp['src']}@{cand}")
            placed = True
            break
    if not placed:
        # Try unused still
        if still_i < len(avail_stills):
            st_id = avail_stills[still_i]; still_i += 1
            for k in ('src', 'in', 'push', 'stand_in'): s.pop(k, None)
            s.update({'kind': 'still', 'img': st_id, 'year': int(foot[st_id].get('year') or 2024), 'motion': 'in'})
            print(f"FIXED {sid:10s} ({dur:.1f}s) -> still {st_id}")
            placed = True
        else:
            failed.append((sid, dur, c['src']))
            print(f"FAILED {sid:10s} ({dur:.1f}s, was {c['src']})")

open(ep / 'edl.json', 'w').write(json.dumps(edl, ensure_ascii=False, indent=2))
print(f"Done. Remaining failed: {len(failed)} -> {failed}")
