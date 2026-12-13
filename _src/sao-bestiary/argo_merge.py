# 阿爾戈的攻略本（cheng-1001.github.io/ArgoStrategyGuide）資料併入：收購價、世界王、職業。
# 在 build_eo.py 之後、build.py 之前執行。
import json, re, sys, chompjs
sys.argv = ['x']; ns = {}
src = open('/home/claude/build_eo.py', encoding='utf-8').read()
src = src[:src.index('\n# ---- main')] if '\n# ---- main' in src else src
exec(compile(src, 'build_eo', 'exec'), ns)
item = ns['item']
R = json.load(open('/home/claude/rename.json', encoding='utf-8'))
A = '/home/claude/argo/'
def load(f, var):
    t = open(A + f, encoding='utf-8').read(); i = t.index(var); return chompjs.parse_js_object(t[t.index('=', i) + 1:])
O = json.load(open('/home/claude/raw/eo/objetos.json', encoding='utf-8'))
byen = {x[1].lower(): x for x in O if isinstance(x[1], str)}
Z = json.load(open(A + 'zh.json', encoding='utf-8'))
zen = {(it.get('en') or '').lower(): it['zh'] for it in Z['items'] if it.get('en')}
def zh(en):
    if en.lower() in zen: return zen[en.lower()]
    x = byen.get(en.lower())
    if x: n = item(x[0])[0]; return R.get(n, n)
    return None

eo = json.load(open('/home/claude/eo_points.json', encoding='utf-8'))
# 未翻譯的 NPC 名稱
FIX = {'Comprador de botín de la mazmorra del Laberinto': '墮落者迷宮戰利品收購商', 'Comprador de botín de la Mina de Geldorack': '蓋爾多拉克礦坑戰利品收購商', 'Minero': '礦工'}
for p in eo:
    if p['o'] in FIX: p['n'] = FIX[p['o']]
    p['n'] = R.get(p['n'], p['n'])
SHOP = {'Starting Merchant': 'Ciudad de inicio Mercader', 'Mizunari Loot Buyer': 'Mizunari - Comprador de botín', 'Cursed Ruins - Loot Buyer': 'Ruinas Malditas - Comprador de botín',
        'Cursed Ruins - Loot Buyer (2)': 'Ruinas Malditas - Comprador de botín', 'Labyrinth of the Fallen - Loot Buyer': 'Comprador de botín de la mazmorra del Laberinto',
        'Labyrinth of the Fallen (2) - Loot Buyer': 'Comprador de botín de la mazmorra del Laberinto', 'Hanaka - Loot Buyer': 'Comprador de botín de Hanaka',
        'Vallhat - Loot Buyer': 'Comprador de botín de Vallhatt', 'Magical & Icy Loot Buyer': 'Comprador de botín de Tolbana', 'Local Farmer': 'Agricultor de la Ciudad de inicio',
        'Virelune - Loot Buyer': 'Comprador de botín de Virelune', 'Candelia': 'Comprador de botín de Candelia', 'Local Lumberjack': 'Leñador Local - Cerca de la Ciudad Inicial',
        'Local Miner': 'Minero de la Ciudad de inicio', 'Geldorak Mine Dungeon - Loot Buyer': 'Comprador de botín de la Mina de Geldorack'}
bb = load('buyback.js', 'window.SAO_BUYBACK')
added = miss = 0; missing = set()
for shop, rows in bb['items'].items():
    o = SHOP.get(shop)
    pts = [p for p in eo if p['o'] == o and p['f'] == 1]
    if not pts: continue
    for en, price, _ in rows:
        n = zh(en)
        if not n: miss += 1; missing.add(en); continue
        for p in pts:
            p.setdefault('buy', [])
            if not any(b['n'] == n for b in p['buy']): p['buy'].append({'n': n, 'price': f'{price} col'}); added += 1
def walk(o):
    if isinstance(o, str): return R.get(o, o)
    if isinstance(o, list): return [walk(x) for x in o]
    if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
    return o
eo = walk(eo)
# 遊戲截圖確認（2026/11/27）：第 2 層鍊金術師的「品質」藥水一次做 3 瓶
for p in eo:
    if p['n'] == '鍊金術師' and p['f'] == 2: p['n'] = '第 2 層鍊金術師'
    for it in p.get('items') or []:
        if p['f'] == 2 and re.match(r'品質 (生命|魔力|耐力)藥水', it['n']) and it.get('r'): it['r']['qty'] = 3

# 古林獵人套（弓箭手 6 件）— 使用者遊戲截圖 2026-11-30；製作站位置未知；名稱除了弓都是暫譯
if not any(p['id'] == 'p3-user-guling' for p in eo):
    def _it(n, en, m, stats=None, lv=''):
        return {'n': n, 'en': en, 'r': {'cost': '', 'time': '', 'rar': '', 'lv': lv, 'mats': [['毀滅樹枝', m[0]], ['肆虐樹皮', m[1]], ['冷杉原木', m[2]], ['肆虐之心', m[3]]], 'stats': stats or []}}
    eo.append({'id': 'p3-user-guling', 'f': 3, 'c': '商店・製作', 'n': '鍛造：古林獵人套（弓箭手）', 'o': 'Forge des Bois Anciens et Chasseurs', 'xyz': '',
        'note': '資料來自玩家遊戲截圖（2026/11/30）。製作站位置還不確定；除了古林之弓，其他名稱是暫譯。古林之弓：限弓箭手、19 級、攻擊傷害 33、攻擊速度 1.2/s，製作獎勵 +7 XP。',
        'items': [
            _it('古林之弓', 'Arc des Bois Ancien', (12, 7, 12, 2), ['職業 弓箭手', '33 攻擊傷害', '1.2 攻擊速度（每秒）'], 19),
            _it('古林箭袋', 'Carquois des Bois Anciens', (8, 5, 8, 1), ['職業 弓箭手', '+4.75% 暴擊率', '+7.5% 投射物傷害', '+15 最大耐力'], 19),
            _it('古林獵人頭盔（暫譯）', 'Casque des Bois Ancien et Chasseurs', (14, 8, 10, 1)),
            _it('古林獵人胸甲（暫譯）', 'Plastron des Bois Ancien et Chasseurs', (18, 10, 14, 2)),
            _it('古林獵人護腿（暫譯）', 'Jambières des Bois Ancien et Chasseurs', (14, 8, 10, 1)),
            _it('古林獵人之靴（暫譯）', 'Bottes des Bois Ancien et Chasseurs', (10, 6, 8, 1)),
        ]})


# EXILED 後來補的位置說明（map js 裡的 {id, nota} 補丁）
_NOTE = {'p3-tiendas-occulte-artefacts': '在尊弗特底下的 Ellesar 礦坑裡；礦坑入口在 939 30 512。',
         'p3-tiendas-fabricacion-sangre-de-bestia-corrupta': '在懷斯倫的大樹底下：從 717 72 593 的洞跳下去。'}
for p in eo:
    if p['id'] in _NOTE: p['note'] = _NOTE[p['id']] + (p.get('note') or '')

# 盜賊飾品鐵匠（EXILED 沒有；Argo npcs.js：1191 62 750，遊戲視窗「P3 - 製作飾品 強盜」）
if not any(p['id'] == 'p3-argo-bandit-acc' for p in eo):
    _m = [['中型錢袋', 8], ['小錢袋', 64], ['強盜金幣', 32]]
    eo.append({'id': 'p3-argo-bandit-acc', 'f': 3, 'c': '商店・製作', 'n': '製作：盜賊飾品', 'o': 'P3 - Craft Accessoires Bandit', 'xyz': '1191, 62, 750',
        'note': '怎麼進去（玩家實測 2026/11/30）：到強盜營地，找一扇關起來的鐵門，直接穿過去；再從裡面的煉藥鍋跳下去，就到這個地下區域。製作站（遊戲內名稱：P3 - 製作飾品 強盜），在強盜收購商旁邊。位置來自阿爾戈攻略本。名稱、品質照遊戲畫面（玩家截圖 2026/11/30）；5 件都是中型錢袋 ×8、小錢袋 ×64、強盜金幣 ×32，55 col、5 分鐘。竊賊頭套、盜賊手套、盜賊戒指、盜賊護符加上竊賊面具是「盜賊套裝」（第 1 層另有 Lv5 的盜賊手套、盜賊兜帽，是不同的東西）（2 件 +2 攻擊傷害；3 件 +0.5/秒 移動速度、+10% 攻擊速度；4 件 +7.5% 暴擊率、+7.5% 暴擊傷害）。',
        'items': [{'n': n, 'en': en, 'r': {'cost': '55 col', 'time': '5m', 'rar': rar, 'lv': lv, 'mats': _m, 'stats': st}} for n, en, rar, lv, st in [
            ('竊賊頭套', 'Cagoule du Voleur', '史詩', '', []),
            ('盜賊手套', 'Gants du Voleur', '稀有', '', []),
            ('盜賊手環', 'Bracelet du Voleur', '稀有', '', []),
            ('盜賊戒指', 'Anneau du Voleur', '稀有', 15, ['+7.5% 暴擊率', '+7.5% 暴擊傷害', '+2.5% 閃避']),
            ('盜賊護符', 'Amulette du Voleur', '稀有', '', [])]]})
    # 遊戲裡第 3 層這件就叫「盜賊手套」（玩家截圖 2026/11/30）；第 1 層 Lv5 那件改名避免混在一起
    for p in eo:
        if p['f'] == 1:
            for it in p.get('items') or []:
                if it['n'] == '盜賊手套': it['n'] = '盜賊手套（第 1 層）'


# 強盜營地地下區（Y 62）：入口是營地裡關起來的鐵門（可直接穿過）→ 裡面的煉藥鍋跳下去（玩家實測 2026/11/30）
_BANDIT_UG = '怎麼進去（玩家實測）：到強盜營地，穿過一扇關起來的鐵門，再從裡面的煉藥鍋跳下去。'
for p in eo:
    if p['id'] in ('p3-tiendas-fabricacion-bottes-bandit', 'p3-tiendas-fabricacion-billete-de-los-bosques-antiguos', 'p3-compradores-comprador-de-botin-bandits',
                   'p3-tiendas-fabricacion-ficha-oculta', 'p3-tiendas-fabricacion-billete-de-los-bandidos'):
        p['note'] = _BANDIT_UG + (p.get('note') or '')
    if p['id'] == 'p3-regiones-camps-de-bandit':
        p['note'] = (p.get('note') or '') + '。營地底下有一個地下區（盜賊飾品、盜賊靴、票券、神祕代幣製作和強盜收購商）：穿過關起來的鐵門，從裡面的煉藥鍋跳下去。'

# 「票券」其實是開寶箱的鑰匙（Clé des Bois Anciens / Clé des Bandits：「可以打開古林寶箱／盜賊寶箱」）
_KEYS = {'古森林票券': ('古林之鑰', '用來打開「古林寶箱」（Crate des Bois Anciens）。寶箱在第 3 層迷宮森林，目前知道兩個：迷宮塔旁邊大約 840 286，以及西半部發光大樹底下大約 411 275（玩家回報，2026/11/30）；開出什麼還沒有資料。'),
         '盜賊票券': ('盜賊之鑰', '用來打開「盜賊寶箱」（Crate des Bandits）。寶箱在哪、開出什麼還沒有資料。')}
for p in eo:
    for it in p.get('items') or []:
        if it['n'] in _KEYS:
            k = it['n']; it['n'] = _KEYS[k][0]; it['en'] = it['en'].replace('Ticket', 'Key')
            p['n'] = p['n'].replace(k, _KEYS[k][0]); p['note'] = _KEYS[k][1] + (p.get('note') or '')

# 古林寶箱位置（玩家回報 2026/11/30，從他的地圖截圖對位換算）
if not any(p['id'] == 'p3-user-crate-bois' for p in eo):
    eo.append({'id': 'p3-user-crate-bois', 'f': 3, 'c': '地標', 'n': '古林寶箱', 'o': 'Crate des Bois Anciens', 'xyz': '840, 80, 286',
        'note': '用「古林之鑰」打開（鑰匙在強盜營地地下區做，強盜金幣 ×16）。位置是玩家回報、從地圖截圖換算的，可能差幾格；高度是估的。在迷宮塔西邊，就在任務 19 bis「嫩芽」那段路旁邊。迷宮森林西半部（約 411 275，發光大樹底下）也有一個。開出什麼還沒有資料。'})
    eo.append({'id': 'p3-user-crate-bois-2', 'f': 3, 'c': '地標', 'n': '古林寶箱（西）', 'o': 'Crate des Bois Anciens', 'xyz': '411, 77, 275',
        'note': '用「古林之鑰」打開。在迷宮森林西半部的樹林裡，大約 411 275（玩家地圖截圖 2026/11/30；高度是估的），在任務 19 bis「千年樹根」南邊一點。箱子在一棵發光的大樹底下：深色木頭箱子，正面有發光的黃綠色圖案。另一個在迷宮塔旁邊。'})
# Occulte — X 商人 → 神秘商人（X）（公告裡的「神秘商人」；原名留在 o 欄可搜尋）
_OCC = {'Gants': '手套', 'Bracelet': '手環', 'Artefacts': '神器', 'Anneau': '戒指', 'Amulette': '護身符'}
for p in eo:
    if p['n'].startswith('Occulte — '):
        k = p['n'].split('— ')[1]
        p['n'] = '神秘商人（%s）' % _OCC.get(k, k)
        if p['f'] == 3: p['note'] = (p.get('note') or '') + '。官方公告說的「神秘商人」就是這些；每天最多買 1 個、每週最多 2 個。'
# 神祕符文工匠（玩家截圖 2026/12/10）：遊戲內叫「P3 - 符文工匠 Occultes」，三種符文都叫「神祕符文」（祕，不是秘）。
# 網站以名稱區分物品，所以加上（暴擊）（防禦）（輔助）分開；第三種補上攻擊速度。
_RUNE = ['神祕符文（暴擊）', '神祕符文（防禦）', '神祕符文（輔助）']
for p in eo:
    if p['id'] == 'p3-tiendas-fabricacion-artisan-de-runes-occultes':
        p['n'] = '製作：神祕符文工匠'; p['o'] = 'P3 - 符文工匠 Occultes'
        p['note'] = '製作站（遊戲內名稱：P3 - 符文工匠 Occultes）。三種在遊戲裡都叫「神祕符文」，網站加上括號分開。每個用 1 個神祕代幣＋15 col，5 秒。符文要拖曳到裝備的空符文欄位才會加屬性；每個都會 -1.5/秒 生命回復（神秘系列的代價）。拍賣場參考價（2026/12/10）：暴擊約 1.5～2 萬、防禦約 1.2～1.6 萬、輔助約 1.5～1.7 萬 col。'
        for it, n in zip(p['items'], _RUNE):
            it['n'] = n
            if n.endswith('（輔助）') and not any('攻擊速度' in x for x in it['r']['stats']):
                it['r']['stats'].insert(0, '+0.1/s 攻擊速度')
# 2026/12/12 聖誕更新的平衡調整（官方更新說明）：網站有收錄的幾件先改
def _bal(pid, item, fn):
    for p in eo:
        if p['id'] == pid:
            for it in p.get('items') or []:
                if it['n'] == item: it['r']['stats'] = fn(it['r']['stats']); it['r']['bal'] = '2026/12/12 平衡調整後'
_bal('p3-tiendas-fabricacion-anillo-draconico-corrupto', '腐化龍族之戒',
     lambda st: [x.replace('+10% 暴擊率', '+7.5% 暴擊率') for x in st] + [y for y in ['+10% 魔法傷害', '+3% 技能暴擊率'] if y not in st])
_bal('p3-tiendas-fabricacion-guantes-goblin', '哥布林手套', lambda st: [x.replace('+4% 魔法傷害', '+7% 魔法傷害') for x in st])
_bal('p3-tiendas-fabricacion-cuchillo-de-diente-de-lobo', '狼牙小刀', lambda st: [y for y in ['+5 攻擊傷害', '+0.1/s 攻擊速度'] if y not in ' '.join(st)] + st)
# 2026 聖誕活動（12/12～12/31）雪怪區：官方更新說明的座標。每把鑰匙要三區各一個碎片，到第 1 層「聖誕老人的鍛造爐」右鍵兌換
_SNOW = [('xmas-snow-1', '❄️ 聖誕雪怪區 ①', 'Zone de monstres des neiges 1', '2984, 29, 4334', '狼熊（Ours-garou）、雪羊（Bélier des neiges）；Boss：Krampus。掉「狼熊之牙」（沉沒地城鑰匙）、「雪羊毛」（聖誕團戰鑰匙）。'),
         ('xmas-snow-2', '❄️ 聖誕雪怪區 ②', 'Zone de monstres des neiges 2', '2649, 38, 2074', '雪怪（Yéti）、冰小鬼（Ice-Chibi）；Boss：冰霜巨人 Frimas（有機率掉「Frimas Jr. 卷軸」，右鍵得到傳說 Echo Frimas Jr.）。掉「雪怪毛皮」（沉沒地城鑰匙）、「冰小鬼碎片」（聖誕團戰鑰匙）。'),
         ('xmas-snow-3', '❄️ 聖誕雪怪區 ③', 'Zone de monstres des neiges 3', '392, 29, 2243', '冰凍樹人（Ent gelé）、掠奪者指揮官（Commandant pillard）；Boss：Nanook。掉「冰凍樹皮」（沉沒地城鑰匙）、「冰凍指揮官徽章」（聖誕團戰鑰匙）。')]
for pid, n, o, xyz, note in _SNOW:
    if not any(p['id'] == pid for p in eo):
        eo.append({'id': pid, 'f': 1, 'c': '地區', 'n': n, 'o': o, 'xyz': xyz,
                   'note': '聖誕活動限定（12/12～12/31）。' + note + '這三區其中一區會短暫出現「聖誕哥布林」或更少見的「黃金哥布林」，打倒掉袋子，可能有節慶水晶、被詛咒的聖誕水晶（黃金哥布林最多）。' + '沉沒地城鑰匙＝狼熊之牙＋雪怪毛皮＋冰凍樹皮；聖誕團戰鑰匙＝雪羊毛＋冰小鬼碎片＋冰凍指揮官徽章，三區各打一個，到第 1 層「聖誕老人的鍛造爐」右鍵兌換。'})
json.dump(eo, open('/home/claude/eo_points.json', 'w', encoding='utf-8'), ensure_ascii=False)

# 世界王、UNIT 首領
B = load('bosses.js', 'window.SAO_BOSSES')
def rw(lst): return [[zh(re.sub(r'\s*[×x]\s*\d+$|（.*?）', '', a)) or a, a, pct] for a, fr, pct in lst]
bosses = []
for b in B['world'] + B['unique']:
    bosses.append({'n': b.get('zh') or b['name'], 'en': b['name'], 'kind': 'world' if b in B['world'] else 'unique', 'f': b.get('floor'), 'lv': b.get('level'),
                   'price': b.get('price'), 'max': b.get('maxPlayers'), 'sch': b.get('schedule', []), 'g': b.get('guaranteed'), 'rolls': b.get('rolls'),
                   'rw': rw(b.get('roulette', [])), 'atk': [a[0] for a in b.get('attacks', [])], 'unit': b.get('unit'), 'ok': b.get('available', True)})
# 職業：只取事實（定位、難度、能力星等、專精、技能名稱與解鎖等級、可用武器）
C = load('classes.js', 'window.SAO_CLASSES')
classes = [{'n': c['zh'], 'en': c['name'], 'ic': c.get('ic', ''), 'role': c['role'], 'diff': c['diff'], 'stars': c['stars'], 'subs': [s[0] for s in c['subs']],
            'sk': [[s[0], s[1], s[2]] for s in c['skills']], 'sure': c.get('skillsSure', True), 'wp': c.get('weapons')} for c in C]
alias = {}
for old, new in R.items(): alias.setdefault(new, []).append(old)
json.dump({'wikiWorld': B.get('wikiWorld', []), 'bosses': bosses, 'classes': classes, 'alias': alias}, open('/home/claude/argo_data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('buyback added', added, 'unmatched', miss, sorted(missing)[:15]); print('bosses', len(bosses), 'classes', len(classes), 'alias', len(alias))
print(json.dumps(classes[0]['wp'], ensure_ascii=False)[:300])
