from pathlib import Path
from PIL import Image,ImageDraw
import json,shutil,hashlib,re,datetime
release=json.loads(Path('work/2440-final-release.json').read_text());assert release.get('ok')
src=Path('work/2026-12-08-scroll-colour-votes');r=Path('work/publication/2026-12-08-scroll-colour-votes')
names=[f'{phase}-{scene}-{i}' for phase,n in [('before',2),('after',3)] for scene in ['wide','crawl','zulip'] for i in range(1,(16 if scene=='crawl' else n)+1)]
for phase in ['before','after']:
 for i in range(9,17):
  name=f'{phase}-crawl-{i}'
  for suffix in ['.png','-inspect.json','-session.json','-start.png','-end.png']:shutil.copyfile(src/(name+suffix),r/(name+suffix))
for name in ['first-join-detector.json','first-join-detector.md','footer-comparison.json','footer-table.md']:shutil.copyfile(src/name,r/name)
joins=json.loads((r/'first-join-detector.json').read_text());footer=json.loads((r/'footer-comparison.json').read_text())
# Only the new first-join ROI crops are rendered here, after the lab release.
for phase in ['before','after']:
 for i in range(9,17):
  name=f'{phase}-crawl-{i}';v=joins[name]
  if not any(v['counts'].values()):continue
  bounds=v['fragmentBounds'];box=(max(219,bounds[0]-15),810,min(1397,bounds[2]+16),930)
  with Image.open(r/(name+'.png')) as image:crop=image.crop(box).convert('RGB')
  crop=crop.resize((crop.width*2,crop.height*2),Image.Resampling.NEAREST)
  out=Image.new('RGB',(crop.width,crop.height+52),(24,24,24));out.paste(crop,(0,28));d=ImageDraw.Draw(out);d.text((4,7),name,fill='white')
  d.rectangle(((bounds[0]-box[0])*2,28+(bounds[1]-810)*2,min(crop.width-1,(bounds[2]-box[0])*2+1),28+(bounds[3]-810)*2+1),outline='#ff6060',width=2)
  d.text((4,crop.height+33),'First-screen fragment' if v['fragmentSignature'] else 'Bar colour residue',fill='#ff6060')
  file=f'first-join-{name}-2x.png';out.save(r/file);v['crop']=file
(r/'first-join-detector.json').write_text(json.dumps(joins,indent=2)+'\n')
worst={}
for phase in ['before','after']:
 candidates={n:v for n,v in footer['captures'].items() if n.startswith(phase+'-')};name=max(candidates,key=lambda n:candidates[n]['changedPixels']);v=candidates[name];worst[phase]={'capture':name,'changedPixels':v['changedPixels']}
 with Image.open(r/(name+'.png')) as image:crop=image.crop((219,image.height-58,1397,image.height)).convert('RGB')
 crop=crop.resize((crop.width*2,crop.height*2),Image.Resampling.NEAREST)
 out=Image.new('RGB',(crop.width,crop.height+48),(24,24,24));out.paste(crop,(0,28));d=ImageDraw.Draw(out);d.text((8,7),f'{name}: {v["changedPixels"]:,} footer pixels differ from the live end witness',fill='white');d.rectangle((1,29,crop.width-2,28+crop.height-2),outline='#ff6060',width=2);d.text((8,crop.height+32),'Footer colour and edge',fill='#ff6060');out.save(r/f'footer-worst-{phase}-2x.png')
footer['worst']=worst;(r/'footer-comparison.json').write_text(json.dumps(footer,indent=2)+'\n')
footerrows=['| Capture | Footer pixels differing from live witness | First-join combined fragment too |','|---|---:|---|']
for phase,n in [('before',2),('after',3)]:
 for scene,count in [('wide',n),('crawl',16)]:
  for i in range(1,count+1):
   name=f'{phase}-{scene}-{i}';v=footer['captures'][name];footerrows.append(f'| {name} | {v["changedPixels"]} | {"yes" if v.get("firstJoinFragment") else "no"} |')
(r/'footer-table.md').write_text('\n'.join(footerrows)+'\n')
starts={}
for file in ['work/2440-before.log','work/2440-after.log','work/2440-extra-before.log','work/2440-extra-after.log','work/2440-alternating-captures.log']:
 for a,b,c in re.findall(r'^START (before|after) (\S+) (\S+)',Path(file).read_text(),re.M):starts[a+'-'+b]=c
manifest=json.loads((r/'run-manifest.json').read_text());rows=['| Capture | Run start UTC / US Central (CST) | Height | Placed | Skipped | Lost | End |','|---|---|---:|---:|---:|---|---|'];ids=[]
for name in names:
 j=json.loads((r/(name+'-inspect.json')).read_text());assert j['endReason']=='done' and j['framesSkipped']==0 and not j['endedLost'];assert hashlib.sha256((r/(name+'.png')).read_bytes()).hexdigest()==j['result']['sha256'];ids.append(j['id'])
 t=datetime.datetime.fromisoformat(starts[name].replace('Z','+00:00'));ct=t.astimezone(datetime.timezone(datetime.timedelta(hours=-6)))
 if name not in manifest:manifest[name]={'runStartUtc':starts[name],'runStartUSCentral':ct.isoformat(),**{k:j[k] for k in ['height','framesPlaced','framesSkipped','endedLost','endReason','rect']},'sha256':j['result']['sha256'],'firstJoin':joins[name],'footer':footer['captures'][name]}
 rows.append(f'| [{name}]({name}.png) | {t:%H:%M:%S} / {ct:%H:%M:%S} | {j["height"]:,} | {j["framesPlaced"]:,} | 0 | false | done |')
assert len(ids)==42 and len(set(ids))==42
(r/'run-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');(r/'capture-table.md').write_text('\n'.join(rows)+'\n')
for name in ['driver.py','campaign.py','first-join-detector.py','compare-footers.py','transport.py']:
 shutil.copyfile(src/name,r/name)
for n in ['2440-alternating.py','2440-offbuilder-finalize.py']:shutil.copyfile(Path('work')/n,r/n)
shutil.copyfile('work/2440-final-release.json',r/'desktop-release.json');shutil.copyfile('work/2440-final-cleanup.json',r/'desktop-cleanup.json')
print('Verified all 42 accepted PNGs and results, all unique capture IDs; updated fault and footer data.')
