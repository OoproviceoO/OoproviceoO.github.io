import json,numpy as np
from PIL import Image,ImageDraw
S=1577/788
def w2t(x,z): return ((x+183)/S,(z+43)/S)
src=[w2t(920,616),w2t(968,1001),(205,315),(105,420),(718,400),(420,22),(430,778)]
dst=[(743,481),(779,648),(215,440),(70,470),(995,470),(430,60),(560,810)]
A=np.array([[u,v,1] for u,v in src]);B=np.array(dst)
import cv2
H,_=cv2.findHomography(np.float32(src),np.float32(dst),0)
def P2(u,v):
  q=H@[u,v,1];return q[0]/q[2],q[1]/q[2]
print([ (np.array(P2(*a))-b).round(0) for a,b in zip(src,dst)])
M=H
json.dump(M.tolist(),open('f3fit.json','w'))
im=Image.open('/mnt/user-data/uploads/e4e94206-image.png').convert('RGB');d=ImageDraw.Draw(im)
P=[p for p in json.load(open('eo_points.json')) if p['f']==3 and p['c'] in('地區','Boss')]
for p in P:
  x,y,z=[float(v) for v in p['xyz'].split(',')]
  u,v=w2t(x,z);X,Y=P2(u,v)
  d.ellipse((X-5,Y-5,X+5,Y+5),fill='red');d.text((X+6,Y-6),p['id'][3:22],fill='yellow')
im.save('f3chk.png')
