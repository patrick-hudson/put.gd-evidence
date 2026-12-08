"""Read-only GNOME phase check; saves booleans/version only."""
from proton_accept import desktop_environment
from pathlib import Path
import os,json,subprocess,time
_,environment=desktop_environment();env=dict(os.environ);env.update(environment)
def info(name):return subprocess.run(['gnome-extensions','info',name],env=env,capture_output=True,text=True,check=True).stdout
capture=info('putgd@put.gd');tray=info('appindicatorsupport@rgcjonas.gmail.com')
r={'utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'captureActive':'State: ACTIVE' in capture,'trayActive':'State: ACTIVE' in tray,'captureVersion':next(l.split(':',1)[1].strip() for l in capture.splitlines() if l.strip().startswith('Version:'))}
p=Path(__file__).parent/'gnome-phase-checks.json';x=json.loads(p.read_text()) if p.exists() else [];x.append(r);p.write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(r));assert r['captureActive'] and r['trayActive']
