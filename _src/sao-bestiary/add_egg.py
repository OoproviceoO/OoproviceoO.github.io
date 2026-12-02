import json
P='dungeons_zh.json'; d=json.load(open(P,encoding='utf-8'))
x=[x for x in d if x['id']=='Labyrinthe'][0]; F=x['floors'][1]
s='🥚 彩蛋（玩家回報）：綠色區域附近水下有個洞（遊戲座標 -27 167 12），鑽進去往下潛，按鈕在 -28 155 9。座標是遊戲裡讀到的，和地圖座標系統不同。'
F['steps']=[t for t in F['steps'] if not t.startswith('🥚')]+[s]
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False); print(F['t'],len(F['steps']))
