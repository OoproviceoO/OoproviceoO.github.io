import json, shutil
P='dungeons_zh.json'; d=json.load(open(P,encoding='utf-8'))
x0,z0,L=-372,-367,752
def pt(n,X,Z,note,k='poi'): return {"n":n,"note":note,"k":k,"x":round((X-x0)/L*100,2),"y":round((Z-z0)/L*100,2)}
hon='敲它會冒出一群女工蜂（Ouvrière），清掉再走。遊戲會幫你數已經敲了幾個。'
order=[(152,72,'入口往西第一個'),(40,72,'沿同一排繼續往西'),(-56,72,'同一排最西邊'),(-184,104,'西南角'),(-184,-56,'西北角'),(-104,-56,'最後一個，在北邊這排')]
pois=[pt('地城入口',198,67,'進來時出現的地方，在蜂巢東邊。從這裡開始計時 45 分鐘。')]
for i,(X,Z,w) in enumerate(order,1): pois.append(pt(f'蜂蜜庫 {i}',X,Z,f'{w}（{X}, {Z}）。'+hon))
pois.append(pt('巨型皇家毒刺',248,-152,'Lv 18 · 2,100 血。6 個蜂蜜庫都敲完、蜂巢甦醒後，牠們會在女王房門口等你。打倒後蜂蜜簾幕會融化，女王房就開了。','mobs'))
pois.append(pt('蜂巢女王 Melisara',296,-152,'Lv 20 · 6,000 血。睡在房間正中間的皇家之卵裡：敲蛋叫醒她。打倒後打開皇家寶箱，30 秒後副本就會關閉。','jefes'))
F={"t":"蜂巢","lab":"","img":"dg/mazmorra-colmena.webp","routes":[],"pois":pois,"steps":[
 "你會出現在蜂巢東邊，限時 45 分鐘。",
 "敲掉 6 個蜂蜜庫，每敲一個都會冒出女工蜂。照地圖上 1→6 的順序走最順：先沿入口西邊那一排（1、2、3），再去西邊兩個角落（4、5），最後是北邊的 6。",
 "6 個都敲完，蜂巢就會甦醒，巨型皇家毒刺會在女王房門口等你。打倒牠們，蜂蜜簾幕就會融化。",
 "女王房正中間有一顆皇家之卵：敲它叫醒蜂巢女王 Melisara。",
 "打倒女王後馬上打開皇家寶箱：30 秒後副本就會關閉。"]}
for x in d:
    if x['id']=='RucheMelliona':
        x['floors']=[F]
        x['desc']='三位守護者封印的蜂巢。敲掉六個蜂蜜庫，打倒門口的巨型皇家毒刺融化蜂蜜簾幕，再敲皇家之卵叫醒女王。'
        x['key']['shop']='蜂巢考古學家（520 74 -712）賣 1,758.72 col'
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False)
shutil.copy('eo2/img/mazmorra-colmena.webp','ooproviceoo.github.io/sao-bestiary/dg/')
print('ok')
