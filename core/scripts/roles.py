"""Phân vai model v5 (Sếp chốt 2026-12-07; research/model-roles-v5.md mục 4.2, 11; docs/pipeline.md mục 12): đọc core/config.yaml
khối roles_v5 thay cho model gán cứng trong từng script. Tập trước roles_v5.from (E004, E005) giữ cách cũ (luật cứng 16).

  .venv/bin/python core/scripts/roles.py show [E006]                 # bảng vai của tập (hoặc của luồng hiện hành)
  .venv/bin/python core/scripts/roles.py runner dung [--skip 1]      # người chạy máy của bước (--skip n: sau n lần lui)
  .venv/bin/python core/scripts/roles.py orchestrator brief [--vidiq] [--gemini-down]
  .venv/bin/python core/scripts/roles.py check                       # bước nào không còn người chạy máy khác người chấm

Luật máy giữ (không quyết nội dung): người chạy máy và người điều phối của một bước luôn khác model với mọi người chấm của bước đó;
Neon High chỉ chấm (không bao giờ có trong chuỗi chạy máy); Opus không có trong chuỗi chạy máy (Opus quyết nội dung, phiên riêng).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import rz

R = rz.CFG.get('roles_v5') or {}
M = rz.CFG['models']
NEVER_RUN = {M['gemini_high'], M['claude_opus']}  # Neon High chỉ chấm; Opus chỉ quyết nội dung (phiên riêng)


def applies(ep: Path | None) -> bool:
    """True nếu tập chạy theo phân vai v5. Việc không gắn tập (quét sóng, lọc đề) theo luồng hiện hành: v5."""
    if ep is None:
        return True
    if (rz.status(ep) or {}).get('phan_vai') == 'v5':  # ngoại lệ theo tập: status.py phan-vai (MrBeast/Sếp quyết)
        return True
    return rz.ep_num(ep) >= int(R.get('from', 6)) or rz.ep_num(ep) >= 900  # E9xx: tập giả để thử


def step_cfg(step: str) -> dict:
    steps = R.get('steps') or {}
    if step not in steps:
        sys.exit(f'bước "{step}" không có trong roles_v5.steps ({", ".join(steps)})')
    return steps[step]


def graders(step: str) -> list[str]:
    return list(step_cfg(step).get('graders') or [])


def chain(step: str) -> list[str]:
    """Chuỗi người chạy máy của bước: chuỗi chung (hoặc chuỗi riêng như thumbnail) trừ người chấm của bước và trừ Neon High/Opus."""
    mr = R.get('machine_runner') or {}
    base = mr.get(step_cfg(step).get('chain') or 'chain') or []
    bad = set(graders(step)) | NEVER_RUN
    return [m for m in base if m not in bad]


def effort_of(model: str) -> str:
    """Mức của người chạy máy: Codex theo machine_runner.codex.effort, Sonnet theo efforts.sonnet, Gemini theo tên model."""
    mr = R.get('machine_runner') or {}
    if model == (mr.get('codex') or {}).get('model'):
        return str((mr.get('codex') or {}).get('effort', 'medium'))
    if model == M['claude_sonnet']:
        return str((R.get('efforts') or {}).get('sonnet', 'medium'))
    if model.startswith('gemini-'):
        return 'theo tên model'
    return 'medium'


def runner(step: str, skip: int = 0) -> dict:
    """Người chạy máy thứ (skip+1) của bước. skip = số lần đã lui (hỏng 2 lần cùng việc thì lui một bậc, ghi log.md)."""
    c = chain(step)
    if not c:
        sys.exit(f'bước {step}: không còn người chạy máy nào khác người chấm ({graders(step)}); báo MrBeast')
    if skip >= len(c):
        sys.exit(f'bước {step}: đã lui hết chuỗi ({" → ".join(c)}); báo MrBeast')
    m = c[skip]
    return {'step': step, 'model': m, 'effort': effort_of(m), 'chain': c, 'skip': skip}


def orchestrator(step: str | None = None, vidiq: bool = False, gemini_down: bool = False) -> dict:
    """Điều phối tập (mục 11.1): Neon Medium mặc định; Sonnet 5.5 Medium khi Gemini hết hạn mức/hỏng 2 lần cùng việc, bước cần vidIQ,
    hoặc Neon Medium là người chấm của chính bước đó (điều phối kiêm chạy máy thì khác model với người chấm)."""
    o = R.get('orchestrator') or {}
    d, fb = o.get('default') or {}, o.get('fallback') or {}
    why = ''
    if vidiq:
        why = 'bước cần vidIQ (vidIQ chỉ nối vào Claude)'
    elif gemini_down:
        why = 'Gemini hết hạn mức hoặc hỏng 2 lần cùng việc'
    elif step and d.get('model') in graders(step):
        why = f'{d.get("model")} là người chấm của bước {step}'
    pick = fb if why else d
    return {'model': pick.get('model'), 'effort': pick.get('effort', 'medium'), 'why': why or 'mặc định'}


def gemini_model(role: str, ep: Path | None, legacy: str) -> str:
    """Model của vai gemini_run.py: tập v5 đọc roles_v5.gemini_roles; tập cũ giữ model của bảng ROLES (legacy)."""
    if not applies(ep):
        return legacy
    key = (R.get('gemini_roles') or {}).get(role)
    if not key:
        return legacy
    return M.get(key, key)


def gpt(ep: Path | None = None) -> tuple[str, str]:
    """(model, effort) của GPT soi hình."""
    if ep is not None and not applies(ep):
        return M['gpt_review'], 'medium'
    return M['gpt_review'], str((R.get('efforts') or {}).get('gpt_review', 'medium'))


def fallback_review_chain(ep: Path | None = None) -> list[str]:
    """F2 v5.2 (Sếp duyệt 2026-12-09): chuỗi dự phòng cho vai soi hình/kiểm chéo (cx/gpt-6.2-sol → gemini-4-neon-high).
    Áp từ v52.from (E008); tập trước E008 giữ nguyên 1 model chính (không tự chuyển)."""
    primary = gpt(ep)[0]
    if ep is not None and not rz.v52(ep):
        return [primary]
    raw = list((rz.CFG.get('v52') or {}).get('fallback_review') or [primary, M['gemini_high']])
    return raw if raw else [primary]


def fallback_review_model(ep: Path | None = None) -> str | None:
    """Model dự phòng khi model soi hình chính (cx/gpt-6.2-sol) lỗi 2 lần liên tiếp, hoặc None nếu không có."""
    c = fallback_review_chain(ep)
    return c[1] if len(c) > 1 else None


def image_model(ep: Path | None = None) -> str:
    if ep is not None and not applies(ep):
        return M['image']
    return str((R.get('image_gen') or {}).get('model') or M['image'])


def opus_effort(session: str) -> str:
    s = R.get('opus_sessions') or {}
    if session not in s:
        sys.exit(f'phiên Opus "{session}" không có trong roles_v5.opus_sessions ({", ".join(s)})')
    return str(s[session])


def session_spec(session: str) -> dict:
    """Thông tin model + effort của một phiên gói pack.py (v5.1: 9 phiên Opus medium + 2 phiên Neon Medium)."""
    os_ = R.get('opus_sessions') or {}
    if session in os_:
        return {'session': session, 'model': M['claude_opus'], 'effort': str(os_[session]), 'source': 'roles_v5.opus_sessions', 'step': ''}
    ns = R.get('neon_sessions') or {}
    if session in ns:
        c = ns[session] or {}
        return {'session': session, 'model': str(c.get('model', M['gemini_med'])), 'effort': str(c.get('effort', 'medium')),
                'source': 'roles_v5.neon_sessions', 'step': str(c.get('step', ''))}
    all_k = list(os_) + list(ns)
    sys.exit(f'phiên "{session}" không có trong roles_v5.opus_sessions / neon_sessions ({", ".join(all_k)})')


def check() -> list[str]:
    """Vấn đề cấu hình: bước không còn người chạy máy, người chạy máy trùng người chấm, Neon High/Opus trong chuỗi,
    phiên pack.py (opus_sessions / neon_sessions) trùng khóa hoặc vi phạm Điều 8."""
    P = []
    steps = R.get('steps') or {}
    for st in steps:
        c = chain(st)
        if not c:
            P.append(f'bước {st}: không còn người chạy máy khác người chấm')
        if set(c) & set(graders(st)):
            P.append(f'bước {st}: người chạy máy trùng người chấm')
    for k in ('chain', 'thumbnail_chain'):
        bad = set((R.get('machine_runner') or {}).get(k) or []) & NEVER_RUN
        if bad:
            P.append(f'machine_runner.{k} có {bad} (Neon High chỉ chấm, Opus chỉ quyết nội dung)')
    for role, key in (R.get('gemini_roles') or {}).items():
        if key not in M:
            P.append(f'gemini_roles.{role}: khóa models "{key}" không có')
    os_ = R.get('opus_sessions') or {}
    ns = R.get('neon_sessions') or {}
    dup = set(os_) & set(ns)
    if dup:
        P.append(f'opus_sessions và neon_sessions trùng phiên: {sorted(dup)}')
    for k, v in os_.items():
        if str(v) == 'high':
            P.append(f'opus_sessions.{k}: mức high (v5.1 hạ toàn bộ Opus về medium)')
    if (R.get('efforts') or {}).get('opus', {}).get('high'):
        P.append('efforts.opus.high còn phần tử (v5.1 hạ toàn bộ Opus về medium)')
    for k, cfg in ns.items():
        m = (cfg or {}).get('model', '')
        st = (cfg or {}).get('step', '')
        if not m:
            P.append(f'neon_sessions.{k}: thiếu model')
        elif m == M['gemini_high']:
            P.append(f'neon_sessions.{k}: {m} chỉ chấm, không làm phiên (Điều 8)')
        if not st or st not in steps:
            P.append(f'neon_sessions.{k}: step "{st}" không có trong roles_v5.steps')
        elif m in graders(st):
            P.append(f'neon_sessions.{k}: model {m} trùng người chấm bước {st} (vi phạm Điều 8)')
    return P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['show', 'runner', 'orchestrator', 'check'])
    ap.add_argument('arg', nargs='?')
    ap.add_argument('--skip', type=int, default=0)
    ap.add_argument('--vidiq', action='store_true')
    ap.add_argument('--gemini-down', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'runner':
        r = runner(a.arg or 'giao_kho', a.skip)
        print(f"{r['model']} ({r['effort']}); chuỗi {' → '.join(r['chain'])}")
    elif a.cmd == 'orchestrator':
        o = orchestrator(a.arg, a.vidiq, a.gemini_down)
        print(f"{o['model']} ({o['effort']}): {o['why']}")
    elif a.cmd == 'check':
        P = check()
        print('\n'.join(P) or 'roles_v5: không có vấn đề')
        sys.exit(1 if P else 0)
    else:
        ep = rz.episode_dir(a.arg) if a.arg else None
        if ep is not None and not applies(ep):
            print(f'{ep.name}: trước roles_v5.from ({R.get("from")}), giữ phân vai cũ (luật cứng 16)')
            return
        print(f"Điều phối: {orchestrator()['model']} (mặc định); dự phòng {orchestrator(vidiq=True)['model']}")
        for st in (R.get('steps') or {}):
            print(f"  {st:<10} chạy máy {' → '.join(chain(st)) or '-':<60} chấm {', '.join(graders(st)) or '-'}")
        print(f"GPT soi: {' / '.join(gpt(ep))}; ảnh AI: {image_model(ep)}")
        print('Opus: ' + ', '.join(f'{k} {v}' for k, v in (R.get('opus_sessions') or {}).items()))
        if R.get('neon_sessions'):
            print('Neon (pack): ' + ', '.join(f"{k} {v.get('model')}/{v.get('effort', 'medium')}" for k, v in (R.get('neon_sessions') or {}).items()))


if __name__ == '__main__':
    main()
