from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,sys,os
root=Path(__file__).resolve().parent
# Inclusive page ROI x219..1396,y840..902. Original input bar y845..896,
# field y854..887, edge y897, wallpaper y898..902 (capture-local pixels).
X0,X1,Y0,Y1=219,1397,840,903
out=json.loads((root/'first-join-detector.json').read_text()) if len(sys.argv)>1 and (root/'first-join-detector.json').exists() else {};rows=[]
def rgb(z):return (z[...,0].astype(np.uint32)<<16)|(z[...,1].astype(np.uint32)<<8)|z[...,2]
def components(mask,x0=X0,y0=Y0):
 m=mask.copy();parts=[]
 for sy,sx in zip(*np.where(mask)):
  if not m[sy,sx]:continue
  m[sy,sx]=False;stack=[(int(sy),int(sx))];xs=[];ys=[]
  while stack:
   y,x=stack.pop();xs.append(x);ys.append(y)
   for yy,xx in [(y-1,x),(y+1,x),(y,x-1),(y,x+1)]:
    if 0<=yy<m.shape[0] and 0<=xx<m.shape[1] and m[yy,xx]:m[yy,xx]=False;stack.append((yy,xx))
  if len(xs)>=8:parts.append({'pixels':len(xs),'x':[min(xs)+x0,max(xs)+x0],'y':[min(ys)+y0,max(ys)+y0]})
 return parts
for f in sorted(root.glob('*-inspect.json')):
 name=f.name.removesuffix('-inspect.json')
 if len(sys.argv)>1 and name not in sys.argv[1:]:continue
 if not any(name.startswith(p+'-'+s+'-') for p in ['before','after'] for s in ['wide','crawl']):continue
 try:int(name.rsplit('-',1)[1])
 except ValueError:continue
 png=root/(name+'.png');witness=root/(name+'-start.png')
 if not png.exists() or not witness.exists():continue
 a=np.asarray(Image.open(png).convert('RGB'));src=np.asarray(Image.open(witness).convert('RGB'))[111:1014,160:1764]
 ar=a[Y0:Y1,X0:X1];codes=rgb(ar)
 edge=np.unique(rgb(src[897:898,X0:X1]));wp=np.setdiff1d(np.unique(rgb(src[898:903,X0:X1])),edge)
 masks={'field':np.all(ar==(44,48,56),axis=2),'bar':np.all(ar==(38,42,48),axis=2),'edge':np.isin(codes,edge),'wallpaper':np.isin(codes,wp)}
 j=json.loads(f.read_text());counts={k:int(m.sum()) for k,m in masks.items()}
 signature=counts['field']>=32 and counts['edge']+counts['wallpaper']>0
 entry={'roiInclusive':[X0,Y0,X1-1,Y1-1],'counts':counts,'fragmentSignature':signature,'componentsAtLeast8Pixels':{k:components(m) for k,m in masks.items()},'framesPlaced':j['framesPlaced'],'framesSkipped':j['framesSkipped'],'endedLost':j['endedLost'],'endReason':j['endReason'],'result':j}
 if any(counts.values()):
  mask=masks['field']|masks['bar']|masks['edge']|masks['wallpaper'];yy,xx=np.where(mask)
  box=[max(X0,int(xx.min()+X0)-15),810,min(X1,int(xx.max()+X0)+16),930]
  entry['fragmentBounds']=[int(xx.min()+X0),int(yy.min()+Y0),int(xx.max()+X0),int(yy.max()+Y0)]
  if not os.environ.get('NO_CROPS'):
   crop=Image.fromarray(a).crop(box);crop=crop.resize((crop.width*2,crop.height*2),Image.Resampling.NEAREST)
   crop.save(root/('first-join-'+name+'-2x.png'));entry['crop']=f'first-join-{name}-2x.png'
 out[name]=entry
 rows.append(f'| {name} | {j["framesPlaced"]} | {j["framesSkipped"]} | {counts["field"]} | {counts["bar"]} | {counts["edge"]} | {counts["wallpaper"]} | {"yes" if signature else "no"} |')
rows=[]
for name,j in sorted(out.items()):
 c=j['counts'];rows.append(f'| {name} | {j["framesPlaced"]} | {j["framesSkipped"]} | {c["field"]} | {c["bar"]} | {c["edge"]} | {c["wallpaper"]} | {"yes" if j["fragmentSignature"] else "no"} |')
(root/'first-join-detector.json').write_text(json.dumps(out,indent=2)+'\n')
(root/'first-join-detector.md').write_text('| Capture | Placed | Skipped | Field | Bar | Edge | Wallpaper | Combined fragment |\n|---|---:|---:|---:|---:|---:|---:|---|\n'+'\n'.join(rows)+'\n')
print((root/'first-join-detector.md').read_text())
