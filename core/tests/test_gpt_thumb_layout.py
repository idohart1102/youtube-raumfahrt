"""Câu dặn GPT soi thumbnail: mỗi tập nhận đúng một chuẩn bố cục (v2.1 thay hẳn E008 từ thumb_v2.from). Không gọi GPT.
Lỗi gốc (E013): tập v2 nhận cả hai chuẩn, GPT loại oan thumbnail vì thiếu mũi tên của khuôn E009-E010.

  .venv/bin/python core/tests/test_gpt_thumb_layout.py
"""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
import gpt_review as g  # noqa: E402
import rz  # noqa: E402

R = []
OLD = ('MŨI TÊN TRẮNG', 'mũi tên bên trái', 'đồ họa chuyển đổi', 'đồ họa + mũi tên', 'mốc năm', 'THAY mọi câu')
LOAI = ('sai sự thật', 'sai thời đại hay sai vật', 'bịa chi tiết', 'mặt người AI', 'chữ rác', 'logo', 'nhãn AI', 'tông sốc / chết chóc',
        'chữ đè lên chi tiết chính của chủ thể', 'chữ nằm ở góc dưới phải')
MIEN = ('chữ vàng / cam hoặc viền đen', 'chủ thể lớn chạm đáy, mép phải', 'chữ gần mép dưới')
# sha256 câu dặn trước khi tách chuẩn (core d8ea482): tập cũ phải giữ nguyên từng chữ
GOLD = {'E006': 'a003723d7ee6ea77ed7896b52b1c1c68859b311548be8762a187add340fa1802', 'E008': 'fe23bd6e6a76305875ac76aa9037d2386663ab39509f15f53bdb11d42d8728c9', 'E009': '7b7427ce118e506932c997c2890baf1b9159bf22ceab38f3db11209ce2636c8c', 'E010': '7b7427ce118e506932c997c2890baf1b9159bf22ceab38f3db11209ce2636c8c'}


def case(name, ok, detail=''):
    R.append(bool(ok))
    print(f"[{'ĐẠT' if ok else 'KHÔNG ĐẠT'}] {name}{': ' + str(detail)[:200] if detail else ''}")


def prompt(code):
    return g.asset_prompt(Path(f'{code}_x'), {'kind': 'thumbnail'}, True, 'LUẬT THỬ')


def check_v2(label, p):
    nhac = p[p.find('NHẮC LẠI (thắng mọi câu xung đột'):p.find('CÁCH LÀM:')]
    case(f'{label}: chỉ có THUMB_V2, ở cả đầu lời nhắc lẫn khối NHẮC LẠI',
         p.count(g.THUMB_V2) == 2 and g.THUMB_V2 in nhac and g.THUMB_E008 not in p)
    left = [x for x in OLD if x.lower() in p.lower()]
    case(f'{label}: không còn câu của khuôn cũ', not left, left)
    case(f'{label}: đủ tiêu chí LOẠI', not (m := [x for x in LOAI if x not in nhac[nhac.find('Vẫn LOẠI khi'):]]), m)
    case(f'{label}: đủ câu miễn trừ còn đúng', not (m := [x for x in MIEN if x not in nhac]), m)


for code, want in GOLD.items():
    case(f'{code}: câu dặn giống hệt trước khi sửa', hashlib.sha256(prompt(code).encode()).hexdigest() == want)
for code in ('E011', 'E013'):
    check_v2(code, prompt(code))
rz.CFG['thumb_v2'] = {**(rz.CFG.get('thumb_v2') or {}), 'from': 1}  # như studio-profile kênh EN
check_v2('EN E001', prompt('E001'))

print(f'\n{sum(R)}/{len(R)} ĐẠT')
sys.exit(0 if all(R) else 1)
