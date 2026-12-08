"""Khám nhanh bộ máy Raumzeugen (luồng v4, V13). Chạy đầu mỗi phiên điều phối và trong kiểm thử khô; chỉ đọc, không sửa gì.

  .venv/bin/python core/scripts/doctor.py            # máy + bảng làn tập + lint chữ luật cũ + vai Gemini
  .venv/bin/python core/scripts/doctor.py --strict   # mã thoát 1 khi còn chữ luật cũ hoặc vai Gemini trỏ file không có

1. Máy: RAM trống, swap, ổ, số tiến trình claude/codex/agy, ai đang giữ hàng đợi nặng (heavy.py), có đủ chỗ cho việc nặng không.
2. Bảng làn: mọi tập trên mọi worktree của repo (git worktree list): bước, cờ dừng, core_ver, hạn xóa media. Mỗi tập lấy bản
   status.yaml mới nhất (một tập có thể có bản chép cũ ở worktree khác).
3. Lint chữ luật cũ (config v4.retired): câu của luật đã thay còn sót trong AGENTS.md, docs/, skill. Dòng ghi rõ là luật cũ
   (có "thay", "luật cũ", "E001"...) thì bỏ qua.
4. Vai Gemini (gemini_run.ROLES): mọi file luật đưa vào lời nhắc phải có thật (sổ lỗi 65: thiếu dấu phẩy làm người chấm chương
   và bản cuối không nhận tờ luật).
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

import rz

LEGACY_HINTS = ('thay luật', 'đã thay', 'luật cũ', 'E001', 'thay 3 giây', 'thay cho', 'trước đó', 'thay min_scene', '(thay ', 'v3 cũ')


def procs() -> dict:
    out = {'claude': 0, 'codex': 0, 'agy': 0, 'remotion': 0}
    try:
        ps = subprocess.run(['ps', '-Ao', 'command='], capture_output=True, text=True, timeout=5).stdout.splitlines()
    except (OSError, subprocess.SubprocessError):
        return out
    for l in ps:
        if '/bin/claude' in l or l.startswith('claude '):
            out['claude'] += 1
        elif 'codex' in l.lower():
            out['codex'] += 1
        elif re.search(r'(^|/)agy(\s|$)', l):
            out['agy'] += 1
        elif 'render_chunks.mjs' in l:
            out['remotion'] += 1
    return out


def worktrees() -> list[Path]:
    try:
        txt = subprocess.run(['git', '-C', str(rz.ROOT), 'worktree', 'list', '--porcelain'], capture_output=True, text=True, timeout=10).stdout
    except (OSError, subprocess.SubprocessError):
        return [rz.ROOT]
    return [Path(l[9:]) for l in txt.splitlines() if l.startswith('worktree ')] or [rz.ROOT]


STAGES = [  # (tiền tố cổng, bước) theo thứ tự luồng; bước của tập = bước xa nhất đã có lượt chấm (ô step trong status.yaml hay bị cũ)
    (('promise', 'facts', 'script', 'coverage', 'hook'), '3-kich-ban'),
    (('lexicon', 'voice'), '4a-giong'),
    (('plan-lint', 'reuse'), '4b-ke-hoach'),
    (('prep-assets', 'asset', 'sheet'), '4c-4d-dung'),
    (('audio-master', 'frame-check:', 'chapter:'), '4e-chuong'),
    (('render-check', 'final', 'vs-reference', 'package', 'meta'), '6-ban-cuoi'),
]


def heavy_phase_warning(rows: list[dict] | None = None) -> str:
    """F5 v5.2: cảnh báo khi phát hiện ≥ 2 tập đang cùng ở bước nặng 4c–4e (nhắc chạy lệch pha 5–6 giờ)."""
    rows = board() if rows is None else rows
    heavy = [r for r in rows if not r.get('can_sep') and re.match(r'^4[cde](?:\b|-)', str(r.get('buoc') or ''))]
    if len(heavy) >= 2:
        who = ', '.join(f"{r['ma']} ({r['buoc']})" for r in heavy)
        return (f'CẢNH BÁO lệch pha (F5 v5.2): {len(heavy)} tập đang cùng ở bước nặng 4c–4e ({who}) — '
                'chạy lệch pha 5–6 giờ (tập B chỉ vào render khi tập A đã qua chấm chương; xem heavy.py status)')
    return ''


def step_of(ep: Path, st: dict) -> str:
    if str(st.get('step', '')).startswith('trong-kho') or st.get('published'):
        return str(st.get('step') or 'trong-kho')
    best = -1
    try:
        for g in rz.gates(ep):
            for i, (pre, _) in enumerate(STAGES):
                if any(g['gate'].startswith(x) for x in pre):
                    best = max(best, i)
    except Exception:  # noqa: BLE001
        pass
    return STAGES[best][1] if best >= 0 else str(st.get('step', '') or '2-tu-lieu')


def setup_misses() -> list[str]:
    """Worktree thiếu nối tắt .venv hoặc core/remotion/node_modules (V15): script không chạy được hoặc phải cài lại (tốn ổ)."""
    miss = []
    wts = worktrees()
    active = {r['worktree'] for r in board() if not str(r['buoc']).startswith('trong-kho')}
    for wt in wts[1:]:  # wts[0] là repo chính (git worktree list in trước), nơi giữ bản .venv/node_modules gốc
        if wt.name not in active:
            continue
        if not (wt / '.venv' / 'bin' / 'python').exists():
            miss.append(f'{wt.name}: thiếu .venv (nối tắt: ln -s "<repo chính>/.venv" .venv)')
        nm = wt / 'core' / 'remotion' / 'node_modules'
        if (wt / 'core' / 'remotion').exists() and not nm.exists():
            miss.append(f'{wt.name}: thiếu core/remotion/node_modules (nối tắt tới bản ở repo chính)')
        elif nm.exists() and not nm.is_symlink():
            miss.append(f'{wt.name}: core/remotion/node_modules là bản riêng (tốn ổ), nên nối tắt')
    return miss


def board() -> list[dict]:
    best = {}
    for wt in worktrees():
        for st_p in sorted((wt / 'episodes').glob('E[0-9][0-9][0-9]_*/status.yaml')):
            try:
                st = rz.load_yaml(st_p)
            except Exception:  # noqa: BLE001  một file hỏng không làm hỏng cả bảng
                continue
            code = st_p.parent.name[:4]
            row = {'ma': code, 'buoc': step_of(st_p.parent, st), 'can_sep': bool(st.get('can_sep')), 'core_ver': st.get('core_ver', ''),
                   'purge_at': '' if st.get('purged') else st.get('purge_at', ''), 'updated': str(st.get('updated', '')), 'worktree': wt.name}
            if code not in best or row['updated'] > best[code]['updated']:
                best[code] = row
    return [best[k] for k in sorted(best)]


def retired_hits() -> list[str]:
    pats = [(re.compile(r['pat'], re.I), r['note']) for r in ((rz.CFG.get('v4') or {}).get('retired') or [])]
    files = [rz.ROOT / 'AGENTS.md'] + sorted((rz.ROOT / 'docs').glob('*.md')) + sorted((rz.ROOT / '.agents' / 'skills').glob('*/SKILL.md'))
    hits = []
    for f in files:
        if f.name in ('decisions.md', 'error-log.md'):  # sổ ghi lịch sử: được nhắc luật cũ
            continue
        for n, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
            if any(h in line for h in LEGACY_HINTS) or re.match(r'\s*- \d+\.\d+ \(\d{4}-', line):  # dòng lịch sử phiên bản
                continue
            for p, note in pats:
                if p.search(line):
                    hits.append(f'{f.relative_to(rz.ROOT)}:{n}: {note}: "{line.strip()[:110]}"')
    return hits


def script_refs() -> list[str]:
    """Tên script .py được nhắc trong luật, skill, brief, cấu hình và code mà không có file (audit trước E006: render.py nhắc
    script dựng tập không tồn tại). Sổ lịch sử (decisions, error-log) được nhắc tên cũ."""
    have = {p.name for d in ('core/scripts', 'core/tests') for p in (rz.ROOT / d).glob('*.py')} | \
        {p.name for p in (rz.ROOT / '.agents' / 'skills').rglob('*.py')}
    files = [rz.ROOT / 'AGENTS.md', rz.CORE / 'config.yaml', rz.CORE / 'runner_perms.yaml'] + sorted((rz.ROOT / 'docs').glob('*.md')) + \
        sorted((rz.ROOT / '.agents' / 'skills').glob('*/SKILL.md')) + sorted((rz.CORE / 'templates' / 'briefs').glob('*.md')) + \
        sorted((rz.CORE / 'scripts').glob('*.py'))
    out = []
    for f in files:
        if f.name in ('decisions.md', 'error-log.md') or not f.exists():
            continue
        for n, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
            for m in re.finditer(r'\b([a-z][a-z0-9_]+\.py)\b', line):
                if m.group(1) not in have:
                    out.append(f'{f.relative_to(rz.ROOT)}:{n}: nhắc {m.group(1)} (không có file)')
    return out


def role_misses() -> list[str]:
    import gemini_run  # noqa: PLC0415
    miss = []
    for role, spec in gemini_run.ROLES.items():
        for sp in spec[2]:
            path = sp.partition('#')[0]
            if path.startswith('@'):
                continue
            if not (rz.ROOT / path).exists():
                miss.append(f'{role}: {path}')
            elif '#' in sp and '## ' + sp.partition('#')[2] not in (rz.ROOT / path).read_text(encoding='utf-8'):
                miss.append(f'{role}: {path} không có mục "## {sp.partition("#")[2]}" (người chấm nhận cả file, sổ lỗi 65)')
    return miss


def auto_purge(ms: dict | None = None, dry: bool = False) -> list[str]:
    """A9 (tổng kết E001-E005): ổ trống dưới v4.heavy.disk_low_gb (30) thì tự chạy deliver.py --purge-due ở mọi worktree có tập
    đã giao kho chưa dọn. deliver.py xóa tập đến hạn 12 giờ, và (B7, Sếp duyệt 2026-12-08) tập chưa đến hạn khi video đã trên
    Drive và đối chiếu md5 xong. Ổ dưới v4.heavy.disk_free_min_gb (10) sau khi dọn thì hàng đợi nặng chặn cứng. Trả các dòng đã làm."""
    k = (rz.CFG.get('v4') or {}).get('heavy') or {}
    ms = ms or rz.machine_state()
    low = k.get('disk_low_gb', 30)
    if ms['disk_free_gb'] >= low:
        return []
    today = dt.datetime.now().isoformat(timespec='minutes')
    done = []
    for wt in {r['worktree']: r for r in board() if r['purge_at']}:  # B7: cả tập chưa đến hạn (deliver.py tự xét md5 + ổ)
        root = next((w for w in worktrees() if w.name == wt), None)
        py = root / '.venv' / 'bin' / 'python' if root else None
        if not py or not py.exists():
            done.append(f'{wt}: bỏ qua, thiếu .venv')
            continue
        cmd = [str(py), str(root / 'core' / 'scripts' / 'deliver.py'), '--purge-due'] + (['--dry-run'] if dry else [])
        r = subprocess.run(cmd, cwd=root, capture_output=True, text=True, timeout=1800)
        done.append(f'{wt}: deliver.py --purge-due{" --dry-run" if dry else ""} → ' + (r.stdout.strip().replace(chr(10), '; ') or r.stderr[-200:]))
    if done:
        print(f'ổ trống {ms["disk_free_gb"]} GB < {low} GB: tự dọn media đến hạn')
        for d in done:
            print('  ' + d)
    return done


def tmp_leak(limit_gb: float = 1.0) -> str:
    """Thư mục rz-* do test/script để lại trong thư mục tạm (audit trước E006: ~4 GB sót, ổ còn 16 GB). Chỉ báo, không xóa."""
    import tempfile  # noqa: PLC0415
    tot, n = 0, 0
    for d in Path(tempfile.gettempdir()).glob('rz-*'):
        if d.is_dir():
            n += 1
            tot += sum(f.stat().st_size for f in d.rglob('*') if f.is_file() and not f.is_symlink())
    gb = tot / 2 ** 30
    return f'{n} thư mục rz-* trong {tempfile.gettempdir()} chiếm {gb:.1f} GB (> {limit_gb} GB): xem rồi xóa tay' if gb > limit_gb else ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--strict', action='store_true')
    ap.add_argument('--no-board', action='store_true')
    ap.add_argument('--no-purge', action='store_true', help='ổ thấp: chỉ chạy thử --purge-due, không xóa')
    a = ap.parse_args()
    ms = rz.machine_state()
    why = rz.heavy_ready(ms)
    print('== Máy')
    print(f"RAM trống {ms['ram_free_gb']} GB, swap {ms['swap_used_gb']} GB, ổ trống {ms['disk_free_gb']} GB; tiến trình {procs()}")
    low = ((rz.CFG.get('v4') or {}).get('heavy') or {}).get('disk_low_gb', 30)
    if ms['disk_free_gb'] < low:
        print(f'CẢNH BÁO ổ trống {ms["disk_free_gb"]} GB < {low} GB (A9): dọn media đến hạn' + (' (chạy thử)' if a.no_purge else ''))
        auto_purge(ms, dry=a.no_purge)
    print(f"hàng đợi nặng: {rz.heavy_holder() or 'trống'}; việc nặng mới: {'CHỜ (' + why + ')' if why else 'chạy được'}")
    if not a.no_board:
        print('\n== Bảng làn tập (mọi worktree)')
        today = dt.datetime.now().isoformat(timespec='minutes')
        rows = board()
        for r in rows:
            due = ' XÓA MEDIA ĐẾN HẠN' if r['purge_at'] and str(r['purge_at']) <= today else ''
            print(f"{r['ma']}  {r['buoc'] or '-':<14} {'DỪNG ' if r['can_sep'] else ''}core {r['core_ver'] or '-'}  [{r['worktree']}]{due}")
        hpw = heavy_phase_warning(rows)
        if hpw:
            print(hpw)
    hits = retired_hits()
    print(f'\n== Chữ luật cũ còn sót: {len(hits)}')
    for h in hits:
        print('  ' + h)
    sm = setup_misses()
    print(f'\n== Worktree thiếu nối tắt: {len(sm)}')
    for m in sm:
        print('  ' + m)
    sr = script_refs()
    print(f'\n== Nhắc script không có file: {len(sr)}')
    for m in sr:
        print('  ' + m)
    miss = role_misses()
    print(f'\n== Vai Gemini trỏ file không có: {len(miss)}')
    for m in miss:
        print('  ' + m)
    import roles  # noqa: PLC0415
    import runner  # noqa: PLC0415
    rp = roles.check() + runner.check()
    print(f'\n== Phân vai v5 (roles_v5, runner_perms): {len(rp)} vấn đề')
    for m in rp:
        print('  ' + m)
    import errlog  # noqa: PLC0415
    ec = errlog.clashes(errlog.sources(), home_from=('origin/main', f'worktree {rz.ROOT.name}', 'worktree'))
    print(f'\n== Sổ lỗi trùng số giữa main và nhánh tập: {len(ec)}')
    for num, ks in ec:
        print(f'  số {num}: ' + ' | '.join(f'"{k[:60]}" ở {", ".join(w)}' for k, w in ks.items()))
    import undef_names  # noqa: PLC0415
    un = undef_names.check() + undef_names.check(sorted((rz.CORE / 'tests').glob('*.py')))
    print(f'\n== Tên dùng mà không định nghĩa trong core/scripts, core/tests: {len(un)}')
    for m in un:
        print('  ' + m)
    tl = tmp_leak()
    if tl:
        print(f'\nCẢNH BÁO thư mục thử sót: {tl}')
    if a.strict and (hits or miss or rp or ec or sr or un):
        sys.exit(1)


if __name__ == '__main__':
    main()
