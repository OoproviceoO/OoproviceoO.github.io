"""把 dl/icons2 裡還沒進 atlas 的圖示接到 atlas.png 後面，並更新 template.html 的 ATLAS / ICON_MAP 與 .sp 背景比例。"""
import json, re, math, sys
from PIL import Image
R = 'ooproviceoo.github.io/'
T = open('template.html', encoding='utf-8').read()
A = json.loads(re.search(r'const ATLAS = (\{.*?\});\n', T).group(1))
im = json.load(open('icon_map.json', encoding='utf-8'))
new = sorted({f for f in im.values() if f not in A['k']})
atl = Image.open(R + 'sao-bestiary/atlas.png').convert('RGBA'); C = A['C']; n0 = max(A['k'].values()) + 1
rows = math.ceil((n0 + len(new)) / C)
out = Image.new('RGBA', (C * 32, rows * 32)); out.paste(atl, (0, 0))
for i, f in enumerate(new):
    try: ic = Image.open('dl/icons2/' + f).convert('RGBA').resize((32, 32), Image.NEAREST)
    except Exception as e: print('skip', f, e); continue
    p = n0 + i; out.paste(ic, ((p % C) * 32, (p // C) * 32)); A['k'][f] = p
A['R'] = rows
out.save(R + 'sao-bestiary/atlas.png')
T = re.sub(r'const ATLAS = \{.*?\};\n', lambda m: 'const ATLAS = ' + json.dumps(A, ensure_ascii=False, separators=(',', ':')) + ';\n', T, count=1)
T = re.sub(r'const ICON_MAP = \{.*?\};\n', lambda m: 'const ICON_MAP = ' + json.dumps(im, ensure_ascii=False, separators=(',', ':')) + ';\n', T, count=1)
T = re.sub(r'(background:url\(atlas\.png\) 0 0/)\d+% \d+%', lambda m: f'{m.group(1)}{C*100}% {rows*100}%', T)
open('template.html', 'w', encoding='utf-8').write(T)
json.dump(A, open(R + '_src/sao-bestiary/atlas.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('新增', len(new), '格；rows', rows)
