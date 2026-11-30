import numpy as np
from PIL import Image,ImageDraw
from pathlib import Path
p=str(Path(__file__).resolve().parents[1] / 'tmp' / 'pdfs')+'/'
a=np.load(p+'mount.npz');v=a['v'];f=a['f'];tris=v[f]
for name,axes in [('front',(0,2)),('side',(1,2)),('top',(0,1))]:
 q=v[:,axes];mn=q.min(0);mx=q.max(0);s=8
 im=Image.new('RGB',tuple(((mx-mn)*s+80).astype(int)), 'white');pix=im.load()
 for xx,yy in ((q-mn)*s+40).astype(int): pix[int(xx),im.height-1-int(yy)]=(30,60,75)
 im.save(p+name+'.png')
# section at x=0, x=25.4, z=19.05 and y=47
for ax,val,name,axes in [(0,0,'section_center',(1,2)),(0,25.4,'section_clamp',(1,2)),(1,47,'section_rear',(0,2))]:
 t=tris[(tris[:,:,ax].min(1)<val)&(tris[:,:,ax].max(1)>val)];edges=[]
 for t1 in t:
  pts=[]
  for i,j in [(0,1),(1,2),(2,0)]:
   if (t1[i,ax]-val)*(t1[j,ax]-val)<0:
    p1=t1[i]+(t1[j]-t1[i])*(val-t1[i,ax])/(t1[j,ax]-t1[i,ax]);pts.append(p1[list(axes)])
  if len(pts)==2:edges.append(pts)
 edges=np.array(edges);np.save(p+name+'.npy',edges)
 mn=v[:,axes].min(0);mx=v[:,axes].max(0);s=8
 im=Image.new('RGB',tuple(((mx-mn)*s+80).astype(int)), 'white');d=ImageDraw.Draw(im)
 for e in edges:
  q=(e-mn)*s+40;d.line([(x,im.height-1-y) for x,y in q],fill='black',width=2)
 im.save(p+name+'.png')
