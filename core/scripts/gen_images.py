"""Tạo ảnh AI qua 9router (cx/gpt-image-2.6-sunburst) theo images.yaml của tập, luôn bám tham chiếu thật.

  .venv/bin/python core/scripts/gen_images.py E001 [--only ai01,ai02] [--redo ai03] [--parallel 3]
Luật (hiến pháp Điều 3 mục 3, sổ tay B.1; Sếp chốt 2026-12-04):
- Chỉ dùng khi không tìm được tư liệu thật. Ảnh phải căn cứ tham chiếu thực tế: refs (ảnh thật, sơ đồ, tài liệu)
  gửi kèm làm ảnh tham chiếu, cộng dữ kiện trong facts.md (facts: [F12]) chèn vào prompt. photoreal bắt buộc có refs.
- kind:
  photoreal    trông như ảnh thật, đúng thời đại → E001: khung dựng gắn nhãn "KI-Illustration"; từ E002 không nhãn trên hình,
               người đăng bật ô nhãn nội dung tổng hợp của YouTube (hiến pháp 4.8 Điều 3 mục 9)
  illustration minh họa, không giả ảnh chụp → không nhãn
  sabaan       vật thể đất sét trắng, nền trong suốt cho sa bàn (B.3)
- Không bịa chi tiết không có trong refs/facts; không gương mặt nhận diện được của người thật; không khoảnh khắc có người chết.
- Không ghi đè ảnh đã có (trừ --redo). Ghi media/img/<id>.png và media/img/manifest.jsonl. Không in key.
Lỗi 9router: giữ lỗi upstream, dừng; không tự chuyển sang tuyến khác (runbook 9router-images).
Sau đó: gpt_review.py asset E001 (GPT 6.2 sol so ảnh với refs và năm).
Luồng v5 (roles_v5, từ E006; model-roles-v5 mục 11.2): model đọc từ roles_v5.image_gen.model; Opus viết ý đồ + prompt trong
images.yaml, NGƯỜI CHẠY MÁY gọi lệnh này với --runner <model id> (ghi vào manifest). Người gọi phải thuộc chuỗi chạy máy của bước
tao_anh và khác người soi (GPT 6.2 sol, nên không là Codex); máy chặn người gọi sai.
"""
import argparse
import base64
import json
import os
import re
import sqlite3
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import roles
import rz

BASE = os.environ.get('NINEROUTER_BASE_URL', 'http://localhost:20128/v1')
MODEL = rz.CFG['models']['image']  # tập v5 đọc roles.image_model(ep) trong main()

STYLE = {
    'photoreal': ('Photorealistic archival-style photograph, historically accurate for the year {year}: equipment, materials, '
                  'clothing, film grain and color rendition typical of {year} photography. Match the reference images exactly '
                  'in shapes, proportions, markings and layout; invent nothing that is not visible in the references or stated '
                  'in the facts. No text, no logos except those visible in the references, no watermark. '
                  'Never show a recognizable face of a real person; people only from behind, in silhouette or out of focus.'),
    'illustration': ('Clean documentary illustration, clearly an illustration and not a photograph, muted palette on dark '
                     'navy background (#05080f), ice-blue accents (#8fd3ff). Technically accurate to the references and facts. '
                     'No text, no logos, no watermark, no recognizable faces.'),
    'sabaan': ('A single object sculpted from smooth matte white clay, like a museum model, soft studio light, isolated on a '
               'fully transparent background, nothing else in frame, the whole object inside the frame with margin. '
               'Shape and proportions exactly as in the reference images. No text, no labels.'),
}


def key():
    k = os.environ.get('NINEROUTER_API_KEY', '').strip()
    if k:
        return k
    db = Path.home() / '.9router/db/data.sqlite'
    con = sqlite3.connect(f'file:{db}?mode=ro', uri=True)
    row = con.execute('select key from apiKeys where isActive=1 order by createdAt limit 1').fetchone()
    con.close()
    return row[0] if row else ''


def facts_lines(ep, ids):
    if not ids:
        return ''
    txt = (ep / 'facts.md').read_text(encoding='utf-8') if (ep / 'facts.md').exists() else ''
    out = []
    for i in ids:
        m = re.search(rf'^.*\b{re.escape(i)}\b.*$', txt, re.M)
        if m:
            out.append(m.group(0).strip()[:400])
    return '\n'.join(out)


def gen(ep, iid, job, k, runner=''):
    out_dir = ep / 'media' / 'img'
    target = out_dir / f'{iid}.png'
    kind = job.get('kind', 'photoreal')
    refs = [ep / r for r in job.get('refs', [])]
    missing = [str(r) for r in refs if not r.exists()]
    if missing:
        return {'id': iid, 'outcome': 'error', 'error': f'thiếu ảnh tham chiếu {missing}'}
    if kind == 'photoreal' and not refs:
        return {'id': iid, 'outcome': 'error', 'error': 'photoreal phải có refs (Sếp chốt 2026-12-04)'}
    year = job.get('year', '')
    prompt = STYLE[kind].format(year=year) + '\n\nScene: ' + job['prompt'].strip()
    fl = facts_lines(ep, job.get('facts'))
    if fl:
        prompt += '\n\nVerified facts to respect (from the research file):\n' + fl
    if refs:
        prompt += f'\n\nUse the {len(refs)} attached reference image(s) as the ground truth for what the objects look like.'
    body = {'model': MODEL, 'prompt': prompt, 'size': job.get('size', '1024x1024' if kind == 'sabaan' else '1536x1024')}
    body.update({'background': 'transparent', 'output_format': 'png'} if kind == 'sabaan' else {'background': 'opaque'})
    if refs:
        body['images'] = [base64.b64encode(p.read_bytes()).decode() for p in refs]
    req = urllib.request.Request(BASE + '/images/generations', data=json.dumps(body).encode(),
                                 headers={'content-type': 'application/json', 'authorization': 'Bearer ' + k}, method='POST')
    t0 = time.monotonic()
    rec = {'id': iid, 'kind': kind, 'model': MODEL, 'runner': runner or None, 'prompt': prompt, 'refs': job.get('refs', []), 'year': year, 'ts': rz.now()}
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            payload = json.loads(r.read())
        target.write_bytes(base64.b64decode(payload['data'][0]['b64_json']))
        rec.update(outcome='success', sha=rz.file_sha(target))
    except urllib.error.HTTPError as e:
        rec.update(outcome='error', http=e.code, error=e.read()[:400].decode('utf-8', 'replace'))
    except Exception as e:  # noqa: BLE001
        rec.update(outcome='error', error=str(e)[:400])
    rec['seconds'] = round(time.monotonic() - t0, 1)
    with (out_dir / 'manifest.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    return {k2: v for k2, v in rec.items() if k2 != 'prompt'}


def mark_origin(ep, ids):
    """Mục vừa tạo thành công mà chưa khai `origin` thì khai `origin: ai`, `tool: 9router/<model>` (chạy thử E990: thiếu là
    meta_check/status cảnh báo, người chạy phải nhớ gọi images_origin.py). Chèn chữ như images_origin.py, mã băm cổng giữ nguyên."""
    import images_origin  # noqa: PLC0415
    p = ep / 'images.yaml'
    imgs = rz.load_yaml(p) or {}
    todo = [i for i in ids if isinstance(imgs.get(i), dict) and not imgs[i].get('origin')]
    if not todo:
        return []
    text, sha0 = p.read_text(encoding='utf-8'), rz.images_yaml_sha(p)
    for i in todo:
        text = images_origin.insert(text, i, [('origin', 'ai'), ('tool', f'9router/{MODEL}')])
    tmp = p.with_name(f'.{p.name}.origin.tmp')
    tmp.write_text(text, encoding='utf-8')
    got = rz.load_yaml(tmp) or {}
    if any((got.get(i) or {}).get('origin') != 'ai' for i in todo) or rz.images_yaml_sha(tmp) != sha0:
        tmp.unlink()
        print('CẢNH BÁO: không tự khai được origin, chạy images_origin.py --apply')
        return []
    tmp.replace(p)
    rz.log(ep, 'gen_images.py: khai origin ai ' + ', '.join(todo) + f' (9router/{MODEL})')
    return todo


def runner_problem(runner: str) -> str:
    """'' nếu người gọi hợp lệ cho bước tao_anh (thuộc chuỗi, khác người soi); ngược lại lý do."""
    ok = roles.chain('tao_anh')
    if not runner:
        return f'luồng v5: thiếu --runner (người chạy máy gọi 9router; chuỗi bước tao_anh: {" → ".join(ok)})'
    if runner in roles.graders('tao_anh'):
        return f'{runner} là người soi ảnh AI (gpt_review.py asset): không được tự gọi tạo ảnh (người làm không tự chấm)'
    if runner not in ok:
        return f'{runner} không thuộc chuỗi người chạy máy của bước tao_anh ({" → ".join(ok)})'
    return ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    ap.add_argument('--only', default='')
    ap.add_argument('--redo', default='')
    ap.add_argument('--parallel', type=int, default=3)
    ap.add_argument('--runner', default=os.environ.get('RZ_RUNNER', ''), help='luồng v5: model id người chạy máy gọi lệnh (bắt buộc từ E006)')
    a = ap.parse_args()
    ep = rz.episode_dir(a.episode)
    rz.guard(ep)
    global MODEL  # noqa: PLW0603
    MODEL = roles.image_model(ep)
    if roles.applies(ep):
        why = runner_problem(a.runner)
        if why:
            raise SystemExit(why)
    jobs = rz.load_yaml(ep / 'images.yaml')
    (ep / 'media' / 'img').mkdir(parents=True, exist_ok=True)
    only = set(filter(None, a.only.split(',')))
    redo = set(filter(None, a.redo.split(',')))
    # chỉ mục ảnh AI có prompt; ảnh thật cắt nền / mô hình 3D NASA (origin real_cutout, nasa3d) không bao giờ tạo bằng 9router
    jobs = {i: v for i, v in jobs.items() if isinstance(v, dict) and v.get('prompt') and rz.image_origin(i, v)[0] == 'ai'}
    todo = [i for i in jobs if (not only or i in only) and (i in redo or not (ep / 'media' / 'img' / f'{i}.png').exists())]
    if not todo:
        print('không có ảnh cần tạo')
        return
    k = key()
    with ThreadPoolExecutor(a.parallel) as ex:
        res = list(ex.map(lambda i: gen(ep, i, jobs[i], k, a.runner), todo))
    ok = [r for r in res if r.get('outcome') == 'success']
    mark_origin(ep, [r['id'] for r in ok])
    st = rz.status(ep)
    cost = st.get('cost') or {}
    cost['images'] = int(cost.get('images') or 0) + len(ok)
    rz.set_status(ep, cost=cost)
    for r in res:
        print(json.dumps(r, ensure_ascii=False))
    if len(ok) < len(res):
        raise SystemExit(f'{len(res) - len(ok)} ảnh lỗi; giữ lỗi upstream, không tự đổi tuyến (runbook 9router-images)')


if __name__ == '__main__':
    main()
