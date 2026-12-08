from pathlib import Path
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parent
names=['before-zulip-1','before-zulip-2','after-zulip-1','after-zulip-2','after-zulip-3']
for part in ['left','right','blank','footer']:
 panels=[]
 for name in names:
  im=Image.open(root/(name+'.png')).convert('RGB')
  box=(325,1000,390,1600) if part=='left' else (1240,1000,1300,1600) if part=='right' else (1000,2500,1255,2800) if part=='blank' else (344,im.height-65,1262,im.height)
  crop=im.crop(box);crop=crop.resize((crop.width*2,crop.height*2),Image.Resampling.NEAREST)
  panel=Image.new('RGB',(crop.width,crop.height+28),(24,24,24));panel.paste(crop,(0,28));ImageDraw.Draw(panel).text((4,6),name,fill='white');panels.append(panel)
 if part in ['left','right']:
  out=Image.new('RGB',(sum(p.width for p in panels)+12*4,max(p.height for p in panels)),(24,24,24));x=0
  for p in panels:out.paste(p,(x,0));x+=p.width+12
 elif part=='footer':
  out=Image.new('RGB',(panels[0].width,sum(p.height for p in panels)+12*4),(24,24,24));y=0
  for p in panels:out.paste(p,(0,y));y+=p.height+12
 else:
  w,h=panels[0].size;out=Image.new('RGB',(w*2+12,h*3+24),(24,24,24))
  for i,p in enumerate(panels):out.paste(p,((i%2)*(w+12),(i//2)*(h+12)))
 out.save(root/f'zulip-all-{part}-2x.png')
