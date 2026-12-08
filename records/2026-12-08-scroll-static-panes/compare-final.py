"""Generate full before/after pairs and annotated 1x pane crops from the original PNGs."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json,sys,os
root=Path(__file__).resolve().parent
out=root/os.environ.get('OUTPUT_DIR','final-pictures')
out.mkdir(exist_ok=True)
manifest=json.loads((root/'run-manifest.json').read_text())
notes_path=root/'annotation-notes.json'
notes=json.loads(notes_path.read_text()) if notes_path.exists() and os.environ.get('ANNOTATE','1')=='1' else {}
try: font=ImageFont.truetype('DejaVuSans.ttf',13)
except OSError: font=ImageFont.load_default()
red=(255,70,70); white=(244,244,244); bg=(26,27,30)
def wrap(draw,s,w):
    result=[]; line=''
    for word in s.split():
        test=(line+' '+word).strip()
        if line and draw.textlength(test,font=font)>w:
            result.append(line);line=word
        else: line=test
    if line: result.append(line)
    return result
def pair(a,b,path,ann=None):
    margin=12; header=30; footer=64 if ann else 0
    outim=Image.new('RGB',(a.width+b.width+margin,max(a.height,b.height)+header+footer),bg)
    xoffset=[0,a.width+margin]
    d=ImageDraw.Draw(outim)
    for i,im in enumerate((a,b)):
        x=xoffset[i];outim.paste(im,(x,header))
        d.text((x+5,6),(os.environ.get('LABEL_A','BEFORE'),os.environ.get('LABEL_B','AFTER'))[i],font=font,fill=white)
        if ann:
            box,label=ann[i]
            if box is not None:
                for x0,y0,x1,y1 in (box if isinstance(box[0],list) else [box]):
                    d.rectangle((x+max(x0,0),header+max(y0,0),x+min(x1,im.width-1),header+min(y1,im.height-1)),outline=red,width=2)
            for row,line in enumerate(wrap(d,label,im.width-12)):
                d.text((x+6,header+max(a.height,b.height)+8+16*row),line,font=font,fill=red)
    outim.save(path)
for page,p in manifest['pages'].items():
    if page in ('zulip-d','zulip-e'): continue
    if len(sys.argv)>1 and page not in sys.argv[1:]: continue
    def image(label):
        name=label+'-'+page+'.png'
        f=next(p for p in (root/name,root/'raw'/name,root/'prior'/name) if p.exists())
        return Image.open(f).convert('RGB')
    a,b=[image(label) for label in (os.environ.get('BEFORE_LABEL','before'),os.environ.get('AFTER_LABEL','after'))]
    height=p['rect'][3]
    scale=min(1,5970/max(a.height,b.height))
    pair(*[im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS) if scale<1 else im for im in (a,b)],out/(page+'-full.png'))
    for pane,width in zip(('left','right'),p['paneWidths']):
        for part in ('first','middle','last'):
            crops=[]
            for im in (a,b):
                y=0 if part=='first' else max(0,(im.height-height)//2) if part=='middle' else max(0,im.height-height)
                x=0 if pane=='left' else im.width-width
                crops.append(im.crop((x,y,x+width,min(im.height,y+height))))
            n=page+'-'+pane+'-'+part
            pair(*crops,out/(n+'.png'),notes.get(n))
    print(page,'scale',scale)
