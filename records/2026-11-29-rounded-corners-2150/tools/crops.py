import sys
from PIL import Image, ImageDraw, ImageFont
shots='/home/patrick/work/i2150/shots'
# logical top-left corners (1x frame coords), found in the 1x dark frame
els={'card':(288,343),'button':(1006,201),'combo':(568,566),'checkbox':(1011,357)}
SIZE=18; TILE=216
def tile(which,scale,theme,el):
    im=Image.open(f'{shots}/frame-{which}-{scale}-{theme}.png').convert('RGB')
    s=float(scale); x,y=els[el]
    box=(round((x-3)*s),round((y-3)*s),round((x-3+SIZE)*s),round((y-3+SIZE)*s))
    return im.crop(box).resize((TILE,TILE),Image.NEAREST)
def sheet(theme,out):
    cols=[('before','1'),('after','1'),('before','1.25'),('after','1.25')]
    font=ImageFont.load_default(size=16)
    W=150+len(cols)*(TILE+8); H=40+len(els)*(TILE+8)
    bg=(30,30,30) if theme=='dark' else (235,235,235); fg=(230,230,230) if theme=='dark' else (20,20,20)
    sh=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(sh)
    for c,(w,s) in enumerate(cols): d.text((150+c*(TILE+8),10),f'{w} {s}x',fill=fg,font=font)
    for r,el in enumerate(els):
        d.text((10,40+r*(TILE+8)+TILE//2),el,fill=fg,font=font)
        for c,(w,s) in enumerate(cols): sh.paste(tile(w,s,theme,el),(150+c*(TILE+8),40+r*(TILE+8)))
    sh.save(out)
for th in ('dark','light'): sheet(th,f'{shots}/corners-{th}.png')
