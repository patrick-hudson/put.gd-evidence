from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,sys,os
root=Path(__file__).resolve().parent
code=(root/'first-join-detector.py').read_text();g={'np':np,'X0':219,'Y0':0};exec(code[code.index('def rgb'):code.index('for f in sorted')],g)
joins=json.loads((root/'first-join-detector.json').read_text());out=json.loads((root/'footer-comparison.json').read_text())['captures'] if len(sys.argv)>1 and (root/'footer-comparison.json').exists() else {};worst={};rows=[]
for phase in ['before','after']:
 for scene,n in [('wide',2 if phase=='before' else 3),('crawl',16)]:
  for i in range(1,n+1):
   name=f'{phase}-{scene}-{i}'
   if len(sys.argv)>1 and name not in sys.argv[1:]:continue
   p=root/(name+'.png');w=root/(name+'-end.png')
   if not p.exists() or not w.exists():continue
   a=np.asarray(Image.open(p).convert('RGB'));b=np.asarray(Image.open(w).convert('RGB'));h=len(a);y0=h-58
   actual=a[y0:h,219:1397];expected=b[956:1014,379:1557]
   mask=np.any(actual!=expected,axis=2);count=int(mask.sum());j=joins.get(name,{})
   parts=g['components'](mask,219,y0)
   entry={'changedPixels':count,'actualRoiInclusive':[219,y0,1396,h-1],'expectedDesktopRoiInclusive':[379,956,1556,1013],'firstJoinFragment':j.get('fragmentSignature'),'componentsAtLeast8Pixels':parts}
   out[name]=entry
   rows.append(f'| {name} | {count} | {"yes" if j.get("fragmentSignature") else "no"} |')
   if phase not in worst or count>worst[phase][0]:worst[phase]=(count,name,actual,mask)
for phase,(count,name,a,mask) in (worst.items() if not os.environ.get('NO_CROPS') else []):
 crop=Image.fromarray(a).resize((a.shape[1]*2,a.shape[0]*2),Image.Resampling.NEAREST)
 result=Image.new('RGB',(crop.width,crop.height+48),(24,24,24));result.paste(crop,(0,28));d=ImageDraw.Draw(result);d.text((8,7),f'{name}: {count:,} footer pixels differ from the live end witness',fill='white')
 yy,xx=np.where(mask)
 if len(xx):d.rectangle((int(xx.min()*2),int(yy.min()*2+28),int(xx.max()*2+1),int(yy.max()*2+29)),outline='#ff6060',width=2)
 d.text((8,crop.height+32),'Footer colour and edge',fill='#ff6060');result.save(root/f'footer-worst-{phase}-2x.png')
rows=[]
for name,v in sorted(out.items()):rows.append(f'| {name} | {v["changedPixels"]} | {"yes" if v.get("firstJoinFragment") else "no"} |')
(root/'footer-comparison.json').write_text(json.dumps({'roi':'fixed final footer: local last-screen y845..902, x219..1396; expected from full desktop end witness x379..1556,y956..1013','captures':out,'worst':{p:{'capture':v[1],'changedPixels':v[0]} for p,v in worst.items()}},indent=2)+'\n')
(root/'footer-table.md').write_text('| Capture | Footer pixels differing from live witness | First-join combined fragment too |\n|---|---:|---|\n'+'\n'.join(rows)+'\n')
print((root/'footer-table.md').read_text())
