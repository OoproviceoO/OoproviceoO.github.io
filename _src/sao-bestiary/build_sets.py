# 從阿爾戈攻略本的 sets.js / zhnames.js / equip.js 產生 sets_zh.json（套裝效果＋防具部位），給配裝頁用
import json, subprocess, re
w = json.loads(subprocess.check_output(['node', 'jsload.js', 'argo/sets.js', 'argo/zhnames.js', 'argo/equip.js']))
Z = w['SAO_ZHNAMES']
m = {}
for it in Z['items']:
    for k in ('fr', 'en'):
        if it.get(k): m[it[k].lower()] = it['zh']
EO = json.load(open('eo_points.json'))
for p in EO:
    for i in p.get('items', []):
        if i.get('en'): m.setdefault(i['en'].lower(), i['n'])
TERMS = [('Crit Chance', '暴擊率'), ('Crit Damage', '暴擊傷害'), ('Skill Crit Damage', '技能暴擊傷害'), ('Attack Damage', '攻擊傷害'),
         ('Attack Speed', '攻擊速度'), ('Ability Haste', '技能急速'), ('Health/s', '生命回復'), ('Healing Received', '受到的治療'),
         ('Damage Reduction', '傷害減免'), ('Physical Damage', '物理傷害'), ('Magic Damage', '魔法傷害'), ('Projectile Damage', '投射物傷害'),
         ('Movement Speed', '移動速度'), ('Lifesteal', '生命竊取'), ('Max Health', '最大生命'), ('Health', '最大生命'), ('Defense', '防禦'),
         ('Max Mana', '最大魔力'), ('Mana', '最大魔力'), ('Dodge', '閃避'), ('Stamina', '耐力'), ('Skill Damage', '技能傷害')]
def tr(t):
    t = t.replace('爆擊', '暴擊').replace('HP/秒', '生命回復').replace('爆擊', '暴擊')
    for a, b in sorted(TERMS, key=lambda x: -len(x[0])):
        t = re.sub(r'(?i)\b' + re.escape(a) + r'\b', b, t)
    return t.replace(', ', '、')
sets = []
for s in w['SAO_SETS']['sets']:
    name = s['name'] if s.get('zh') else Z['sets'].get(s['name'], s['name'])
    mem = [x if re.search(r'[一-鿿]', x) else m.get(x.lower()) for x in s['members']]
    mem = sorted(set(x for x in mem if x))
    sets.append({'n': name, 't': [[k, tr(v)] for k, v in s['tiers']], 'm': mem})
SLOT = {'head': '頭盔', 'chest': '胸甲', 'legs': '護腿', 'feet': '靴子'}
slot = {}
for e in w['SAO_EQUIP']:
    if e[9] and e[1].lower() in m: slot[m[e[1].lower()]] = SLOT[e[9]]
json.dump({'sets': sets, 'slot': slot}, open('sets_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(sets), len(slot))
