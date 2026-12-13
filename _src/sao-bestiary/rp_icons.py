"""從遊戲資源包（sao.zip）補圖示：只收規則對得上的，其他留給之後。"""
import json, os, re, math
RP = '/tmp/rpx/assets/'
from PIL import Image
TEX = {os.path.basename(p.strip())[:-4]: RP + p.strip()[2:] for p in open('rp_tex.txt')}

MAT = {'訓練': 'entrainement', '基礎之': 'entrainement_basique', '銅': 'cuivre', '鐵': 'fer', '廢鐵': 'ferraille', '鋁土礦': 'bauxite', '不純縞瑪瑙': 'onyx_impur',
       '粗粒銅': 'cuivre_granuleux', '粒狀銅': 'cuivre_granuleux', '鐵鋼': 'fer_acier', '鋼鐵': 'fer_acier', '紫水晶': 'amethyste', '純縞瑪瑙': 'onyx_pur'}
ROLE = {'獵人': 'archer', '死神': 'assassin', '兇猛': 'guerrier', '魔法': 'mage', '野性': 'shaman'}
BEE = {'女獵人': 'archer', '刺客': 'assassin', '神秘蜂蜜': 'mage'}
miss = [x[0] for x in json.load(open('miss_icons.json', encoding='utf-8'))]
pick = {}
for n in miss:
    m = re.fullmatch(r'(.+?)弓', n)
    if m and m.group(1) in MAT: pick[n] = 'arc_' + MAT[m.group(1)]
    m = re.fullmatch(r'紫水晶(獵人|死神|兇猛|魔法|野性)(頭盔|之靴)', n)
    if m: pick[n] = 'casque_amethyste_' + ROLE[m.group(1)] if m.group(2) == '頭盔' else 'bottes_amethyste'
    m = re.fullmatch(r'(女獵人|刺客|神秘蜂蜜)頭盔', n)
    if m: pick[n] = 'casque_abeille_' + BEE[m.group(1)]
for n, (fr, p) in json.load(open('rp_icon_match.json', encoding='utf-8')).items(): pick.setdefault(n, os.path.basename(p)[:-4])
pick['古林箭袋'] = 'carquois_boisancien'; pick['熊之腰帶'] = 'ceinture_ours'
# 實測：弓、長劍、頭盔、箭袋在資源包裡是 3D 模型貼圖（展開圖），不能當圖示，只留這四種
OK = {'bague_bouleau', 'bottes_amethyste', 'ceinture_ours', 'gants_ours'}
pick = {n: s for n, s in pick.items() if s in OK}
im = json.load(open('icon_map.json', encoding='utf-8')); os.makedirs('dl/icons2', exist_ok=True); added = {}
for n, stem in pick.items():
    if stem not in TEX: print('沒有貼圖', n, stem); continue
    img = Image.open(TEX[stem]).convert('RGBA')
    w, h = img.size
    if h > w and h % w == 0: img = img.crop((0, 0, w, w))          # 動畫貼圖只取第一格
    img = img.resize((32, 32), Image.NEAREST); fn = 'rp_' + stem + '.png'; img.save('dl/icons2/' + fn)
    im[n] = fn; added[n] = fn
json.dump(im, open('icon_map.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('補了', len(added)); print(added)
