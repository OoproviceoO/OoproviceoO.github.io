import re,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
t=open('raw/eo/map-D9YEbzcO.js',encoding='utf-8').read()
R={}
for v in ['te','se','le','de','ce','me']:
    m=[m for m in re.finditer(r'[,\s;]'+v+r'=(\[\[[^;]*?\]\])[,;]',t)][-1]; R[v]=json.loads(m.group(1))
cols={'te':(226,48,48),'se':(0,150,200),'le':(220,160,0),'de':(40,160,60),'ce':(150,80,200),'me':(240,120,20)}
X0,Z0,X1,Z1=215,112,1000,430; S=2
mw,mh=(X1-X0)*S,(Z1-Z0)*S; LH=150
base=Image.open('aincrad-3.webp').convert('RGBA').crop((X0+183,Z0+43,X1+183,Z1+43)).resize((mw,mh),Image.LANCZOS)
base=Image.alpha_composite(base,Image.new('RGBA',base.size,(255,255,255,70)))
im=Image.new('RGBA',(mw,mh+LH),(246,250,240,255)); im.paste(base,(0,0))
d=ImageDraw.Draw(im)
W=lambda x,z:((x-X0)*S,(z-Z0)*S)
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s)
def arrows(pts):
    P=np.array(pts);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for tt in np.arange(60,L[-1]-30,110):
        i=max(1,np.searchsorted(L,tt));a=P[i-1];b=P[min(i+1,len(P)-1)];v=b-a
        if np.linalg.norm(v)==0: continue
        v=v/np.linalg.norm(v);n=np.array([-v[1],v[0]]);c=P[i]
        d.polygon([tuple(c+v*10),tuple(c-v*7+n*8),tuple(c-v*7-n*8)],fill='white')
order=['te','me','ce','de','le','se']
for k in order:
    pts=[W(x,z) for x,y,z in R[k]]
    d.line(pts,fill='white',width=13,joint='curve'); d.line(pts,fill=cols[k]+(255,),width=7,joint='curve'); arrows(pts)
def mark(x,z,num,col,label,sub,dx=20,dy=-40):
    px,py=W(x,z)
    f1,f2=F(24),F(17); tw=max(d.textlength(label,font=f1),d.textlength(sub,font=f2))
    bx,by=px+dx,py+dy
    d.rounded_rectangle((bx,by,bx+tw+22,by+60),9,fill=(255,255,255,242),outline=col,width=3)
    d.text((bx+11,by+3),label,font=f1,fill=(35,55,35)); d.text((bx+11,by+35),sub,font=f2,fill=(90,100,90))
    d.ellipse((px-17,py-17,px+17,py+17),fill=col,outline='white',width=4)
    f=F(21); w=d.textlength(num,font=f); d.text((px-w/2,py-15),num,font=f,fill='white')
mark(393,326,'入',(226,48,48),'入口（打倒 Furacas 後出現）','393 71 326',dx=-60,dy=34)
mark(785,335,'門',(60,60,60),'島嶼之門（交任務）','785 82 335',dx=-330,dy=30)
mark(880,260,'1',cols['se'],'① 嫩芽','880 78 260',dx=26,dy=-20)
mark(749,185,'2',cols['le'],'② 樹液滴','749 82 185',dx=-190,dy=-74)
mark(391,232,'3',cols['de'],'③ 千年樹根','391 76 232',dx=26,dy=-74)
mark(261,297,'4',cols['ce'],'④ 老樹枝','261 78 297',dx=-30,dy=36)
mark(840,286,'★',(200,150,0),'古林寶箱（用古林之鑰開）','約 840 286',dx=40,dy=40)
mark(411,275,'★',(200,150,0),'古林寶箱','約 411 275（發光大樹下）',dx=24,dy=-8)
y0=mh+14
d.text((20,y0),'第 3 層 任務 19／19 bis：迷宮　照顏色順序走，白箭頭是方向，▲北在上',font=F(26),fill=(30,60,30))
lg=[('te','入口 → 島嶼之門'),('se','門 → ① 嫩芽'),('le','① → ② 樹液滴'),('de','② → ③ 千年樹根'),('ce','③ → ④ 老樹枝'),('me','④ → 回入口，再走紅線到門')]
for i,(k,s) in enumerate(lg):
    x=20+(i%3)*500; y=y0+50+(i//3)*40
    d.line((x,y+14,x+44,y+14),fill=cols[k],width=9); d.text((x+56,y),s,font=F(21),fill=(40,50,40))
im.convert('RGB').save('route3/f3-maze-quest.png')
im.convert('RGB').save('ooproviceoo.github.io/sao-bestiary/dg/route-f3-maze.webp',quality=88)
