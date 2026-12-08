from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,hashlib
root=Path(__file__).resolve().parent
results={}
for f in sorted(root.glob('*-inspect.json')):
 if not any(f.stem.startswith(p+'-'+s+'-') for p in ['before','after'] for s in ['wide','crawl','zulip']):continue
 if 'partial' in f.stem:continue
 name=f.name.removesuffix('-inspect.json');png=root/(name+'.png')
 if not png.exists():continue
 j=json.loads(f.read_text());a=np.asarray(Image.open(png).convert('RGB'));h,w=a.shape[:2]
 entry={k:j.get(k) for k in ['endReason','framesPlaced','framesSkipped','endedLost','height','rect']};entry['sha256']=hashlib.sha256(png.read_bytes()).hexdigest()
 assert entry['sha256']==j['result']['sha256']
 if 'zulip' not in name:
  # Content columns only, excluding actual topic and input rows.
  counts={}
  for label,c in [('topic/input',(38,42,48)),('field',(44,48,56)),('left-pane',(58,63,70)),('right-pane',(26,34,48))]:
   mask=np.all(a[35:h-58,219:1397]==c,axis=2);yy,xx=np.where(mask)
   counts[label]={'pixels':int(mask.sum()),'bbox':[int(xx.min()+219),int(yy.min()+35),int(xx.max()+219),int(yy.max()+35)] if len(xx) else None}
  for label,c in [('topic/input',(38,42,48)),('field',(44,48,56))]:
   mask=np.all(a[35:h-58,219:1397]==c,axis=2)
   def runs(ids,offset):
    if not len(ids):return []
    groups=np.split(ids,np.where(np.diff(ids)>1)[0]+1)
    return [[int(g[0]+offset),int(g[-1]+offset)] for g in groups]
   counts[label]['rows']=runs(np.where(mask.any(axis=1))[0],35)
   counts[label]['columns']=runs(np.where(mask.any(axis=0))[0],219)
   counts[label]['beside_left_pane']=int(mask[:,:13].sum())
   counts[label]['beside_right_pane']=int(mask[:,-12:].sum())
  # Wallpaper colours from the deliberately included right desktop strip.
  witness=root/(name+'-start.png')
  if witness.exists():
   wi=np.asarray(Image.open(witness).convert('RGB'))
   rgb=lambda z:(z[...,0].astype(np.uint32)<<16)|(z[...,1].astype(np.uint32)<<8)|z[...,2]
   palette=np.unique(rgb(wi[111:1000,1761:1764]))
   # A blank margin of log has only page or highlight fill (no message ink).
   known=np.unique(rgb(wi[146:956,379:1556]))
   foreign=np.setdiff1d(palette,known)
   mask=np.isin(rgb(a[35:h-58,219:1397]),foreign);yy,xx=np.where(mask)
   counts['desktop-palette-outside-known-page']={'pixels':int(mask.sum()),'bbox':[int(xx.min()+219),int(yy.min()+35),int(xx.max()+219),int(yy.max()+35)] if len(xx) else None}
   gutter=rgb(a[35:h-58,220:232]);mask=np.isin(gutter,palette);yy,xx=np.where(mask)
   counts['desktop-in-blank-gutter']={'pixels':int(mask.sum()),'bbox':[int(xx.min()+220),int(yy.min()+35),int(xx.max()+220),int(yy.max()+35)] if len(xx) else None}
  entry['unexpected_colour_candidates']=counts
 results[name]=entry
(root/'pixel-counts.json').write_text(json.dumps(results,indent=2)+'\n')
cropcoords={}
# Matched content rows in representative replicate1, native 1x crops.
for scene in ['wide','crawl','zulip']:
 fa=root/f'before-{scene}-1.png';fb=root/f'after-{scene}-1.png'
 if not fa.exists() or not fb.exists():continue
 a,b=[Image.open(f).convert('RGB') for f in [fa,fb]]
 mh=min(a.height,b.height)
 boxes={'end':(210,mh-250,1410,mh),'blank':(215,2500,600,2800),'left-edge':(205,1000,265,1600),'right-edge':(1370,1000,1430,1600)}
 if scene!='zulip':
  aa,bb=[np.asarray(im) for im in [a,b]]
  mm=(np.all(aa[:mh,:1600]==(38,42,48),axis=2) & (np.all(bb[:mh,:1600]==(31,34,40),axis=2)|np.all(bb[:mh,:1600]==(40,44,51),axis=2)))
  mm[:900]=False;mm[mh-100:]=False;mm[:,:219]=False;mm[:,1397:]=False
  ys=np.convolve(mm.sum(axis=1),np.ones(180,dtype=int),mode='valid');y=int(ys.argmax())
  xs=np.convolve(mm[y:y+180].sum(axis=0),np.ones(340,dtype=int),mode='valid');x=max(219,min(1057,int(xs.argmax())))
  boxes['blank']=(x,y,x+340,y+180)
 if scene=='zulip':boxes={'end':(330,mh-250,1250,mh),'blank':(1000,2500,1255,2800),'left-edge':(325,1000,390,1600),'right-edge':(1240,1000,1300,1600)}
 for part,box in boxes.items():
  cropcoords[scene+'-'+part]=list(box)
  crops=[im.crop(box) for im in [a,b]]
  if part in ('left-edge','right-edge') or scene=='zulip':crops=[c.resize((c.width*2,c.height*2),Image.Resampling.NEAREST) for c in crops]
  cw,ch=crops[0].size
  out=Image.new('RGB',(cw*2+12,ch+66),(24,24,24));d=ImageDraw.Draw(out)
  for i,crop in enumerate(crops):
   x=i*(cw+12);out.paste(crop,(x,28));d.text((x+5,6),['BEFORE','AFTER'][i],fill='white')
   focus=(10,40,cw-10,ch-15) if part=='blank' else (max(1,cw//3-12),max(1,ch-78),min(cw-2,cw//3+85),ch-30) if part=='end' else (1,10,50,160) if part=='right-edge' else (28,10,cw-6,160)
   if part=='blank' and scene!='zulip':
    x0,y0,x1,y1=box;yy,xx=np.where(mm[y0:y1,x0:x1])
    if len(xx):focus=(max(0,int(xx.min())-2),max(0,int(yy.min())-2),min(cw-1,int(xx.max())+2),min(ch-1,int(yy.max())+2))
   d.rectangle((x+focus[0],28+focus[1],x+focus[2],28+focus[3]),outline='#ff6060',width=2)
   d.text((x+4,ch+38),{'end':'Input bar and foot','blank':'Page colour check','left-edge':'Page beside pane','right-edge':'Page beside pane'}[part],fill='#ff6060')
  out.save(root/f'{scene}-{part}-comparison.png')
(root/'crop-coordinates.json').write_text(json.dumps(cropcoords,indent=2)+'\n')
print(json.dumps(results,indent=2))
# Static count comparison for the published PNG record; labels retain tiny residuals.
chart=Image.new('RGB',(1000,980),(248,248,248));d=ImageDraw.Draw(chart)
d.text((18,12),'Topic / input bar colour pixels in the page columns',fill=(20,20,20))
y=50
for scene in ['wide','crawl']:
 d.text((18,y),scene.upper(),fill=(20,20,20));y+=25
 for phase,n in [('before',2 if scene=='wide' else 8),('after',3 if scene=='wide' else 8)]:
  for i in range(1,n+1):
   key=f'{phase}-{scene}-{i}'
   if key not in results:continue
   val=results[key]['unexpected_colour_candidates']['topic/input']['pixels']
   d.text((20,y),f'{phase} {i}',fill=(20,20,20))
   width=round(val/600000*680)
   if width:d.rectangle((130,y,130+width,y+18),fill=(180,90,30) if phase=='before' else (0,125,145))
   d.text((max(145,140+width),y),f'{val:,}',fill=(20,20,20));y+=35
 y+=15
chart.save(root/'colour-count-chart.png')

# Retain the valid crawl repeat3 regression at the first screen join.
ims=[Image.open(root/f).convert('RGB').crop((350,800,850,950)).resize((1000,300),Image.Resampling.NEAREST) for f in ['before-crawl-1.png','after-crawl-3.png']]
o=Image.new('RGB',(2012,366),(24,24,24));d=ImageDraw.Draw(o)
for i,im in enumerate(ims):
 x=i*1012;o.paste(im,(x,28));d.text((x+8,7),['BEFORE crawl1','AFTER crawl3'][i],fill='white');d.rectangle((x+160,130,x+740,208),outline='#ff6060',width=3);d.text((x+8,340),['Page at first join','Input fragment over text'][i],fill='#ff6060')
o.save(root/'crawl-repeat3-first-join-comparison.png')

# Existing first-screen fragment, reproduced in both packages. Each crop is 2x
# nearest-neighbour around that capture's own affected columns, same page rows.
left=Image.open(root/'before-crawl-5.png').convert('RGB').crop((209,810,410,930))
right=Image.open(root/'after-crawl-3.png').convert('RGB').crop((422,810,730,930))
ims=[im.resize((im.width*2,im.height*2),Image.Resampling.NEAREST) for im in [left,right]]
o=Image.new('RGB',(ims[0].width+ims[1].width+12,306),(24,24,24));d=ImageDraw.Draw(o)
for i,im in enumerate(ims):
 x=0 if i==0 else ims[0].width+12;o.paste(im,(x,28));d.text((x+8,7),['BEFORE crawl5','AFTER crawl3'][i],fill='white')
 d.rectangle((x+19,96,x+im.width-21,213),outline='#ff6060',width=2)
 d.text((x+8,278),'Existing first-screen fragment',fill='#ff6060')
o.save(root/'existing-fragment-both-builds-2x.png')

coords=json.loads((root/'crop-coordinates.json').read_text())
coords['existing-fragment-both-builds']={'before':[209,810,410,930],'after':[422,810,730,930],'scale':2}
coords['crawl-repeat3-first-join']={'before':[350,800,850,950],'after':[350,800,850,950],'scale':2}
(root/'crop-coordinates.json').write_text(json.dumps(coords,indent=2)+'\n')
