"""Read-only quiet pre-check, numeric/process identity only."""
import os,time,json,sys
from pathlib import Path
def check(own=None):
 busy=[];other=[]
 for p in Path('/proc').iterdir():
  if not p.name.isdigit():continue
  try:
   a=(p/'stat').read_text().split(') ',1)[1].split();comm=(p/'comm').read_text().strip()
   if a[0]=='Z':continue
   row={'pid':int(p.name),'comm':comm}
   if comm in ('ninja','cmake','ctest','cc1','cc1plus','clang','clang++','gcc','g++','rustc') or comm.startswith(('clang-','cc1')):busy.append(row)
   if comm.startswith('putgd') and int(p.name)!=own:other.append(row)
  except OSError:pass
 load=os.getloadavg()
 return {'utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'load':load,'ownResident':own,'builders':busy,'otherPutgd':other,'passed':load[0]<1 and not busy and not other}
if __name__=='__main__':
 r=check(int(sys.argv[1]) if len(sys.argv)>1 else None);print(json.dumps(r));sys.exit(0 if r['passed'] else 2)
