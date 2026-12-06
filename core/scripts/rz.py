"""Thư viện dùng chung của bộ máy Raumzeugen. Các script khác import file này; không gọi trực tiếp.

Cấu trúc một tập (docs/pipeline.md mục "Khung file"):
  episodes/<E001_slug>/
    status.yaml, log.md                 trạng thái, trần vòng, nhật ký
    brief.md, raw.md, facts.md          brief, số liệu thô, dữ kiện có nguồn
    footage.yaml, oton.yaml, images.yaml  kho tư liệu của tập (giấy phép từng nguồn), tiếng gốc, ảnh AI
    promise.md                          phiếu lời hứa (skill dong-goi)
    script.de.md, script.vi.md          kịch bản tiếng Đức và bản lược tiếng Việt
    edl.json, HANDOFF.md                kế hoạch cảnh (Pha 1)
    voice/                              giọng theo đoạn + mốc từng từ
    media/                              tư liệu tải về, ảnh, tiếng gốc (không vào Git)
    build/                              thư mục public của Remotion, cache cảnh, bản trộn âm (không vào Git)
    qa/                                 kết quả máy kiểm và người chấm (gates.jsonl là sổ cổng duy nhất)
    render/                             bản cuối (không vào Git)
    goi-dang/                           gói đăng: metadata.md, thumb/, de.srt, quellen.txt, preview.png
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]          # repo niche Raumfahrt
HUB = Path(os.environ['RZ_HUB']) if os.environ.get('RZ_HUB') else ROOT.parents[2]  # thư mục IDOHART UNIVERSE; worktree Orca: đặt RZ_HUB
CORE = ROOT / 'core'
EPISODES = ROOT / 'episodes'
CFG = yaml.safe_load((CORE / 'config.yaml').read_text(encoding='utf-8'))


# ---------- tập ----------
AI_LABEL_LAST_LEGACY = 1  # E001 giữ nhãn KI-Illustration, Symbolbild và câu báo AI; từ E002 không có (Sếp chốt 2026-12-05)


def ai_label_legacy(ep: Path) -> bool:
    """True nếu tập thuộc luật cũ (E001): còn nhãn KI-Illustration trên hình và câu nói rõ giọng tổng hợp/ảnh AI.
    Từ E002 (hiến pháp 4.8 Điều 3 mục 9): lời đọc, chữ và nhãn trên hình không có câu hay nhãn nào báo AI; chỉ ghi ở mô tả."""
    m = re.match(r'E(\d{3})', Path(ep).name)
    return bool(m) and int(m.group(1)) <= AI_LABEL_LAST_LEGACY


def symbolbild_legacy(ep: Path) -> bool:
    """True nếu tập còn nhãn \"Symbolbild\" trên hình (E001). Từ E002 không có nhãn ảnh minh họa nào trên hình (Sếp chốt 2026-12-05
    sau khi xem E001); tư liệu đứng thay khai nội bộ bằng trường stand_in trong edl.json, lời không được khẳng định hình là chính sự kiện."""
    return ai_label_legacy(ep)


def ep_num(ep: Path) -> int:
    m = re.match(r'E(\d{3})', Path(ep).name)
    return int(m.group(1)) if m else 0


def v3(ep: Path) -> bool:
    """True nếu tập theo luồng v3 (research/pipeline-v3-proposal.md, docs/decisions.md 2026-12-06): tư liệu thật 75% cả tập và
    6 phút đầu, minh họa, sa bàn trước 2:00, không chữ nguồn trên hình, không màn hình QUELLEN. Tập E9xx (tập giả để thử) cũng theo v3."""
    n = ep_num(ep)
    return n >= int(CFG.get('v3', {}).get('from', 3))


def pace(ep: Path) -> bool:
    """True nếu tập theo luật nhịp cảnh Sếp chốt 2026-12-06 (config pace, áp từ E002 bản dựng lại): cấm cảnh dưới 1 s, không quá
    3 cảnh dưới 2 s liền nhau (trừ montage_ok), chuyển cảnh đầu trong giây 5-8; kèm sa bàn có chiều sâu trước 2:00 và bỏ màn QUELLEN."""
    return ep_num(ep) >= int(CFG.get('pace', {}).get('from', 2))


def episode_dir(arg: str | Path) -> Path:
    """Nhận E001, E001_slug hoặc đường dẫn; trả thư mục tập."""
    p = Path(arg)
    if p.is_dir():
        return p.resolve()
    code = str(arg).split('_')[0].upper()
    hits = sorted(EPISODES.glob(f'{code}_*')) + sorted(EPISODES.glob(code))
    if not hits:
        sys.exit(f'không thấy tập {arg} trong {EPISODES}')
    return hits[0].resolve()


def code_of(ep: Path) -> str:
    return ep.name.split('_')[0]


def load_yaml(p: Path, default=None):
    if not p.exists():
        return {} if default is None else default
    return yaml.safe_load(p.read_text(encoding='utf-8')) or ({} if default is None else default)


def save_yaml(p: Path, data) -> None:
    p.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=120), encoding='utf-8')


def load_json(p: Path, default=None):
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding='utf-8'))


def save_json(p: Path, data) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


# ---------- băm ----------
def sha(*parts, n: int = 12) -> str:
    h = hashlib.sha1()
    for p in parts:
        h.update(p if isinstance(p, bytes) else json.dumps(p, sort_keys=True, ensure_ascii=False).encode())
    return h.hexdigest()[:n]


def file_sha(p: Path, n: int = 12) -> str:
    p = Path(p)
    if not p.exists():
        return 'missing'
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()[:n]


# ---------- lệnh ngoài ----------
def ff(*args, quiet=True) -> None:
    cmd = ['ffmpeg', '-nostdin', '-y'] + (['-loglevel', 'error'] if quiet else []) + [str(a) for a in args]
    subprocess.run(cmd, check=True)


def duration(p: Path) -> float:
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)],
                         capture_output=True, text=True).stdout.strip()
    return float(out) if out else 0.0


def now() -> str:
    return dt.datetime.now().isoformat(timespec='seconds')


# ---------- sổ cổng (qa/gates.jsonl) ----------
# Mỗi dòng: {ts, gate, round, verdict: ĐẠT|KHÔNG ĐẠT|LỖI, score?, by, out, out_sha, note}
# Chỉ script chấm (gemini_run.py, gpt_review.py, script/plan/meta check) ghi dòng này. Người làm không tự ghi ĐẠT.
NO_OVERRIDE = ('script', 'voice', 'chapter', 'final', 'thumbnail-vidiq')  # 4 cổng Neon High: quá trần thì can_sep → Sếp, không có ngoại lệ
BY_SEP = 'sep (chủ kênh)'  # ngoại lệ cổng Neon High chỉ bằng quyết định của Sếp (status.py override --by sep), gắn đúng một bản
BY_MRBEAST = 'mrbeast (thay Sếp)'  # MrBeast quyết thay Sếp (quyền giao 2026-12-05); sổ ghi đúng người quyết (sổ lỗi 59)


def gate_log(ep: Path, gate: str, verdict: str, by: str, out: Path | None = None, score=None, note: str = '', rnd=None,
             in_sha: str | None = None):
    """Ghi một lượt chấm. in_sha = mã băm của ĐÚNG bản được chấm (sigs.py); đổi bản sau đó thì ĐẠT mất hiệu lực."""
    q = ep / 'qa'
    q.mkdir(parents=True, exist_ok=True)
    if rnd is None:
        rnd = 1 + sum(1 for g in gates(ep) if g['gate'] == gate and g['verdict'] != 'LỖI')
    rec = {'ts': now(), 'gate': gate, 'round': rnd, 'verdict': verdict, 'score': score, 'by': by,
           'out': str(out.relative_to(ep)) if out else None, 'out_sha': file_sha(out) if out else None,
           'in_sha': in_sha, 'note': note}
    with (q / 'gates.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    cap = CFG['caps'].get(gate.split(':')[0])
    if cap:
        cap += int((status(ep).get('cap_bonus') or {}).get(gate, 0))  # Sếp gỡ can_sep: thêm 1 lượt cho cổng đó
    if verdict == 'KHÔNG ĐẠT' and 'xác nhận toàn chương' in (note or ''):
        # lượt xác nhận không tính trần (MrBeast chốt 2026-12-06); trượt thì dừng để áp bảng chuong-xac-nhan-diem hoặc hỏi MrBeast
        set_status(ep, can_sep=True, can_sep_reason=f'{gate} quá trần (lượt xác nhận toàn chương trượt)')
        print(f'DỪNG: {gate} lượt xác nhận toàn chương trượt → can_sep. status.py policy {code_of(ep)}')
        return rec
    if verdict == 'KHÔNG ĐẠT' and cap and rnd >= cap:
        set_status(ep, can_sep=True, can_sep_reason=f'{gate} quá trần {cap} lượt chấm')
        print(f'DỪNG: {gate} đã {rnd}/{cap} lượt không đạt → can_sep: true. Xem bảng soạn sẵn: status.py policy {code_of(ep)}; '
              'ngoài bảng thì báo MrBeast.')
    return rec


def thumbs(ep: Path) -> list[Path]:
    """Thumbnail của tập (render_thumb.py xuất JPG; chấp nhận cả PNG), bỏ tờ kiểm *-check."""
    d = ep / 'goi-dang' / 'thumb'
    return sorted(p for p in d.glob('*') if p.suffix.lower() in ('.jpg', '.jpeg', '.png') and not p.stem.endswith('-check'))


def gates(ep: Path) -> list[dict]:
    p = ep / 'qa' / 'gates.jsonl'
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]


# người chấm được phép theo cổng (chống tự ghi ĐẠT): bản ghi có "by" khác danh sách này bị bỏ qua
def allowed_by(gate: str):
    m = CFG['models']
    g = gate.split(':')[0]
    return {
        'script-machine': ['script_check.py'], 'voice-machine': ['voice.py'], 'plan-lint': ['plan_lint.py'],
        'audio-master': ['mix_audio.py'], 'render-check': ['render.py'], 'meta': ['meta_check.py'],
        'script': [m['gemini_high']], 'voice': [m['gemini_high']], 'chapter': [m['gemini_high']], 'final': [m['gemini_high']],
        'facts': [m['gemini_med'], m['carbon']], 'promise': [m['gemini_med'], m['carbon']], 'package': [m['gemini_med'], m['carbon']],
        'thumbnail': [m['carbon']], 'asset': [m['gpt_review']], 'thumbnail-gpt': [m['gpt_review']],
        'thumbnail-vidiq': ['vidIQ (Sonnet)'], 'vs-reference': [m['gemini_high']], 'lexicon': [m['gemini_high']], 'coverage': [m['gpt_review']], 'coverage-machine': ['coverage.py'],
    }.get(g, [])


def _record_valid(ep: Path, g: dict) -> str:
    """'' nếu bản ghi hợp lệ; ngược lại lý do."""
    ok_by = allowed_by(g['gate'])
    if ok_by and g['by'] not in ok_by:
        return f"người ghi '{g['by']}' không phải người chấm của cổng"
    if g.get('out'):
        f = ep / g['out']
        if not f.exists() or file_sha(f) != g.get('out_sha'):
            return 'báo cáo chấm đã bị sửa hoặc mất'
    if g['by'] in (CFG['models']['gemini_high'], CFG['models']['gemini_med'], CFG['models']['carbon']):
        log = ep / 'qa' / 'gemini_runs.jsonl'
        outs = {json.loads(l).get('out') for l in log.read_text(encoding='utf-8').splitlines()} if log.exists() else set()
        if not any(str(o).endswith('/' + g['out']) for o in outs if o):  # so theo đường dẫn tương đối trong tập
            return 'không có lượt chạy Gemini tương ứng trong qa/gemini_runs.jsonl'
    return ''


def gate_state(ep: Path, gate: str, in_sha: str | None = None) -> tuple[bool, str]:
    ok, why = _gate_state(ep, gate, in_sha)
    if ok and v3(ep) and gate.startswith('chapter:') and 'ngoại lệ' not in why:
        # luồng v3: chương qua bằng lượt có phạm vi phải có lượt xác nhận toàn chương (0 lỗi nặng, >= pass.chapter_min) cùng bản
        G = [g for g in gates(ep) if g['gate'] == gate and g['verdict'] == 'ĐẠT' and not _record_valid(ep, g)
             and (not in_sha or g.get('in_sha') == in_sha)]
        if G and 'có phạm vi' in (G[-1].get('note') or ''):
            return False, 'qua lượt có phạm vi; cần lượt xác nhận toàn chương (gemini_run.py --full), 0 lỗi nặng và >= 85'
    return ok, why


def _gate_state(ep: Path, gate: str, in_sha: str | None = None) -> tuple[bool, str]:
    """(ĐẠT?, lý do). ĐẠT khi lượt chấm hợp lệ cuối cùng ĐẠT và chấm đúng bản hiện tại (in_sha);
    hoặc Opus ghi ngoại lệ SAU lượt chấm cuối, cho đúng bản hiện tại (không áp cho 4 cổng Neon High);
    hoặc Sếp quyết ngoại lệ (BY_SEP) cho đúng cổng đó và đúng bản đã chấm (in_sha bắt buộc khớp)."""
    G = gates(ep)
    idx_last, last = -1, None
    for k, g in enumerate(G):
        if g['gate'] == gate and g['verdict'] != 'LỖI' and not _record_valid(ep, g):
            idx_last, last = k, g
    ov = [(k, g) for k, g in enumerate(G) if g['gate'] == f'override:{gate}']
    if ov:
        k, o = ov[-1]
        if gate.split(':')[0] not in NO_OVERRIDE:
            if k > idx_last and (not in_sha or o.get('in_sha') == in_sha):
                return True, 'ngoại lệ Opus'
        elif o.get('by') in (BY_SEP, BY_MRBEAST) and k > idx_last and in_sha and o.get('in_sha') == in_sha:
            return True, 'ngoại lệ Sếp quyết'
    if last is None:
        bad = [g for g in G if g['gate'] == gate and _record_valid(ep, g)]
        return False, ('bản ghi không hợp lệ: ' + _record_valid(ep, bad[-1])) if bad else 'chưa chấm'
    if in_sha and last.get('in_sha') != in_sha:
        # Sổ lỗi 52: bản hiện tại trùng một bản đã chấm trước đó (vd trả kế hoạch về bản đã ĐẠT sau một lượt thử sửa trượt):
        # xét lượt chấm cuối CỦA ĐÚNG in_sha này; lượt trượt cùng in_sha mới hơn vẫn tính trượt.
        same = [g for g in G if g['gate'] == gate and g['verdict'] != 'LỖI' and not _record_valid(ep, g) and g.get('in_sha') == in_sha]
        if same and same[-1]['verdict'] == 'ĐẠT':
            return True, f"ĐẠT (lượt {same[-1]['round']}, đúng bản hiện tại)"
    if last['verdict'] != 'ĐẠT':
        return False, f"lượt {last['round']} {last['verdict']}"
    if in_sha and last.get('in_sha') != in_sha:
        return False, 'bản đã đổi sau lượt chấm ĐẠT (chấm lại)'
    return True, 'ĐẠT'


def gate_ok(ep: Path, gate: str, in_sha: str | None = None) -> bool:
    return gate_state(ep, gate, in_sha)[0]


CORE_VER_PARTS = ('scripts', 'remotion/src', 'remotion/render_chunks.mjs', 'templates', 'config.yaml', 'policy.yaml')
DATA_SHARED = ('lexicon.yaml', 'lexicon-heard.yaml')  # dữ liệu dùng chung: không tính vào core_ver (sửa giữa tập được)


def core_ver() -> str:
    """Băm code và bộ mẫu của core/ (luồng v3, đóng băng theo tập). Không gồm dữ liệu dùng chung (từ điển phát âm) và các dòng
    lớp logo mang dấu [logo] (worker logo E002: logo nằm ngoài chữ ký cổng), không gồm __pycache__."""
    files = []
    for part in CORE_VER_PARTS:
        p = CORE / part
        files += [p] if p.is_file() else sorted(f for f in p.rglob('*') if f.is_file() and '__pycache__' not in f.parts
                                                  and f.name not in DATA_SHARED and f.suffix != '.pyc')
    blobs = []
    for f in files:
        b = f.read_bytes()
        if f.suffix in ('.ts', '.tsx') and b'[logo]' in b:
            b = b''.join(l for l in b.splitlines(keepends=True) if b'[logo]' not in l)
        if f.name == 'LogoBug.tsx':
            continue
        blobs.append(str(f.relative_to(CORE)).encode() + b'\0' + b)
    return sha(*blobs)


def guard(ep: Path) -> None:
    """Dừng mọi script khi tập đang có cờ can_sep (chờ Sếp). Luồng v3: dừng khi core/ khác bản tập đã mở (core_ver)."""
    st = status(ep)
    if st.get('can_sep'):
        sys.exit(f"tập {ep.name} đang dừng chờ Sếp (can_sep): {st.get('can_sep_reason')}. "
                 'Sếp quyết xong thì: status.py resume <mã> --reason "..."')
    if v3(ep) and st.get('core_ver') and st.get('core_ver') != core_ver() and not os.environ.get('RZ_CORE_ANY'):
        sys.exit(f"core/ đã đổi so với bản tập {ep.name} mở ({st['core_ver']} → {core_ver()}): một tập chạy trên một bản core/ "
                 '(luật cứng 16). Trả core/ về bản cũ, hoặc MrBeast duyệt: status.py upgrade-core <mã> --reason "MrBeast quyết ..."')


# ---------- status.yaml ----------
def status(ep: Path) -> dict:
    return load_yaml(ep / 'status.yaml')


def set_status(ep: Path, **kw) -> dict:
    st = status(ep)
    for k, v in kw.items():
        st[k] = v
    st['updated'] = now()
    save_yaml(ep / 'status.yaml', st)
    return st


def log(ep: Path, line: str) -> None:
    with (ep / 'log.md').open('a', encoding='utf-8') as f:
        f.write(f'- {now()} {line}\n')


# ---------- kịch bản ----------
MARK = re.compile(r'^\[(KAPITEL|O-TON|PAUSE)\s*:?\s*([^\]]*)\]\s*$', re.I)


def parse_script(text: str) -> dict:
    """Đọc script.de.md (sổ tay A.11).

    - Phần đầu tới dòng `---` đầu tiên là ghi chú cho người làm (kiểu cấu trúc, thang câu hỏi...), không đọc.
    - Sau đó: mỗi câu một dòng; đoạn văn cách nhau một dòng trống (mỗi đoạn văn là một lượt TTS, nên 3-8 câu). `[KAPITEL: Tên]` mở chương; lời trước chương đầu là mở đầu (ch00, không hiện tên chương).
      `[O-TON o01]` chèn tiếng gốc khai trong oton.yaml. `[PAUSE 1.5s]` thêm khoảng lặng. `[RẼ]` đánh dấu cú rẽ (bỏ khi đọc).
      `<!-- ... -->` là ghi chú, bỏ khi đọc.
    Trả về {chapters: [{id, num, title, items: [{type: seg|oton|pause, ...}]}]}; mỗi seg là một lượt TTS.
    """
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    parts = re.split(r'^---\s*$', text, maxsplit=1, flags=re.M)
    body = parts[1] if len(parts) == 2 else parts[0]
    chapters = [{'id': 'ch00', 'num': 0, 'title': '', 'items': []}]
    buf: list[str] = []

    def flush():
        if buf:
            ch = chapters[-1]
            n = sum(1 for i in ch['items'] if i['type'] == 'seg') + 1
            lines = [l for l in buf if l.strip()]
            ch['items'].append({'type': 'seg', 'id': f"{ch['id']}_{n}", 'lines': lines})
            buf.clear()

    for raw in body.splitlines():
        line = raw.strip()
        if not line:  # dòng trống = hết một đoạn văn = một lượt TTS (sửa một từ chỉ tạo lại đoạn đó)
            flush()
            continue
        if line.startswith('#'):
            continue
        m = MARK.match(line)
        if m:
            kind, arg = m.group(1).upper(), m.group(2).strip()
            flush()
            if kind == 'KAPITEL':
                num = len(chapters)
                chapters.append({'id': f'ch{num:02d}', 'num': num, 'title': arg, 'items': []})
            elif kind == 'O-TON':
                chapters[-1]['items'].append({'type': 'oton', 'id': arg.split()[0]})
            else:
                sec = float(re.sub(r'[^\d.,]', '', arg).replace(',', '.') or 1.0)
                chapters[-1]['items'].append({'type': 'pause', 'sec': sec})
            continue
        buf.append(line)
    flush()
    if not chapters[0]['items']:
        chapters.pop(0)
    return {'chapters': chapters}


def spoken(line: str) -> str:
    """Bỏ thẻ [RẼ] và ghi chú trong một dòng lời."""
    return re.sub(r'\[R[ẼE]\]', '', line).strip()


def seg_text(seg: dict) -> str:
    return ' '.join(spoken(l) for l in seg['lines'])


def load_lexicon() -> list[tuple[re.Pattern, str]]:
    lx = load_yaml(CORE / 'lexicon.yaml', default={}).get('entries', {})
    out = []
    for written, say in lx.items():
        out.append((re.compile(r'(?<![\w-])' + re.escape(str(written)) + r'(?![\w-])'), str(say)))
    return out


def tts_text(text: str, lex=None) -> str:
    """Chữ gửi TTS: áp từ điển phát âm (core/lexicon.yaml). Whisper so với chữ này."""
    for pat, say in (lex if lex is not None else load_lexicon()):
        text = pat.sub(say, text)
    return text


def norm_word(w: str) -> str:
    return re.sub(r'[^\wäöüß]', '', w.lower())
