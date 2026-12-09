"""Tạo lại nền sơ đồ cắt lớp (Ảnh 3 E006) không chữ/nét chú thích cũ, qua 9router (cùng model vai tạo ảnh của core).
Chỉ dùng cho khung thử v5.9. Ảnh tham chiếu = ảnh chụp màn hình Sếp gửi."""
import base64, json, os, sqlite3, sys, urllib.request
from pathlib import Path
ref, out = sys.argv[1], sys.argv[2]
k = os.environ.get('NINEROUTER_API_KEY', '').strip()
if not k:
    con = sqlite3.connect(f"file:{Path.home() / '.9router/db/data.sqlite'}?mode=ro", uri=True)
    k = con.execute('select key from apiKeys where isActive=1 order by createdAt limit 1').fetchone()[0]
prompt = ("Recreate the attached reference image as a clean, sharp, high-resolution frame with the SAME composition, camera angle, "
          "lighting, matte white clay material and the same deep navy studio backdrop: a clay cut-away model of a rocket engine "
          "turbopump on a clay base: upper-left a horizontal gas generator chamber (cut open, small injector and a soft clay flame "
          "inside, two short vertical stub pipes on top), its duct bends down into the central turbine wheel housing; the turbine "
          "sits on one straight shaft between two cut-open pump housings; two light-blue pipes run from the pump housings to the "
          "cut-open combustion chamber with a clay flame on the right. REMOVE every overlay: no text, no letters, no labels, no "
          "dashed circle, no thin blue annotation lines, no logo, no timeline bar. Keep the two light-blue propellant pipes. "
          "Leave generous empty dark backdrop above the model. Pure studio product shot, no people.")
body = {'model': 'cx/gpt-image-2.6-sunburst', 'prompt': prompt, 'size': '1536x1024', 'background': 'opaque',
        'images': [base64.b64encode(Path(ref).read_bytes()).decode()]}
req = urllib.request.Request('http://localhost:20128/v1/images/generations', data=json.dumps(body).encode(),
                             headers={'content-type': 'application/json', 'authorization': 'Bearer ' + k}, method='POST')
with urllib.request.urlopen(req, timeout=900) as r:
    payload = json.loads(r.read())
Path(out).write_bytes(base64.b64decode(payload['data'][0]['b64_json']))
print('ok', out)
