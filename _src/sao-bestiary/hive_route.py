from PIL import Image, ImageDraw; import numpy as np, json, heapq
from scipy import ndimage
im=Image.open('eo2/img/mazmorra-colmena.webp').convert('RGB'); a=np.asarray(im).astype(int)
m=a.max(axis=2)>60; m=ndimage.binary_closing(m,iterations=1)
dt=ndimage.distance_transform_edt(m); H,W=m.shape
cost=np.where(m,1+6/(1+dt),np.inf)
x0,z0=-372,-367
P=[(198,67),(152,72),(40,72),(-56,72),(-184,104),(-184,-56),(-104,-56),(248,-152),(296,-152)]
def path(A,B):
    s=(A[1]-z0,A[0]-x0); g=(B[1]-z0,B[0]-x0)
    D={s:0}; pr={}; pq=[(0,s)]
    while pq:
        d,u=heapq.heappop(pq)
        if u==g: break
        if d>D[u]: continue
        r,c=u
        for dr in(-1,0,1):
            for dc in(-1,0,1):
                if not(dr or dc): continue
                v=(r+dr,c+dc)
                if not(0<=v[0]<H and 0<=v[1]<W) or not m[v]: continue
                nd=d+cost[v]*(1.414 if dr and dc else 1)
                if nd<D.get(v,1e18): D[v]=nd; pr[v]=u; heapq.heappush(pq,(nd,v))
    out=[g]
    while out[-1]!=s: out.append(pr[out[-1]])
    return out[::-1]
def rdp(p,e=1.5):
    if len(p)<3: return p
    A,B=np.array(p[0],float),np.array(p[-1],float); ab=B-A; L=np.hypot(*ab) or 1
    ds=[abs(ab[0]*(A[1]-q[1])-ab[1]*(A[0]-q[0]))/L for q in p[1:-1]]
    i=int(np.argmax(ds))+1
    return rdp(p[:i+1],e)[:-1]+rdp(p[i:],e) if ds[i-1]>e else [p[0],p[-1]]
lines=[]; dr=ImageDraw.Draw(im)
for A,B in zip(P,P[1:]):
    q=rdp(path(A,B)); w=[[c+x0+0.5,r+z0+0.5] for r,c in q]; lines.append(w)
    dr.line([(c,r) for r,c in q],fill=(255,40,40),width=3)
for X,Z in P: dr.ellipse((X-x0-5,Z-z0-5,X-x0+5,Z-z0+5),outline=(0,200,255),width=2)
im.save('hive/check.png'); json.dump(lines,open('hive/lines.json','w'))
print([len(l) for l in lines])
