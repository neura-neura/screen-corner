import zipfile,xml.etree.ElementTree as E,numpy as np,json,sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'tmp' / 'pdfs'
WORK.mkdir(parents=True, exist_ok=True)
if len(sys.argv) != 2:
 raise SystemExit('Usage: python scripts/analyze.py /path/to/project.3mf')
z=zipfile.ZipFile(sys.argv[1])
if E.fromstring(z.read('3D/3dmodel.model')).get('unit') != 'millimeter':
 raise ValueError('Expected millimeter units')
ns={'c':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
for name,key in [('object_1.model','mount'),('object_2.model','screw')]:
 r=E.fromstring(z.read('3D/Objects/'+name))
 v=np.array([[float(e.get(c)) for c in ['x','y','z']] for e in r.findall('.//c:vertex',ns)])
 f=np.array([[int(e.get(c)) for c in ['v1','v2','v3']] for e in r.findall('.//c:triangle',ns)],dtype=np.int32)
 np.savez(WORK / (key+'.npz'),v=v,f=f)
 print(key, 'vertices',len(v),'faces',len(f),'min',v.min(0),'max',v.max(0),'size',np.ptp(v,axis=0))
 for i in range(3):
  a,c=np.unique(v[:,i].round(3),return_counts=True); ix=np.argsort(c)[-16:];print('axis',i,sorted(zip(a[ix].tolist(),c[ix].tolist())))
