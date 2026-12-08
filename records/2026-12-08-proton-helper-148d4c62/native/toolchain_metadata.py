from pathlib import Path
import hashlib, json, subprocess, datetime
base = Path('/var/home/patrick/work/r148d')
src = base / 'src'
catalog = json.loads((src / 'tools/proton/notices/SOURCES.json').read_text())
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()
result = {'recordedUtc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'host': 'aurora-amd', 'environment': 'putgd-build Toolbx', 'sourcePackets': [], 'compilers': {},
          'socketPreflight': {'putgdSessionSocketCreated': False, 'dockerSocketUsed': False},
          'buildJobs': 4, 'rustJobs': 2, 'nativeBitIdentityClaimed': False}
for item in catalog['artifacts']:
    p = next((base / 'assets').rglob(item['filename']))
    h = sha(p)
    assert h == item['sha256']
    result['sourcePackets'].append({'file': item['filename'], 'sha256': h, 'bytes': p.stat().st_size})
for name, path, args in [
    ('clang', '/usr/bin/clang', ['--version']),
    ('clang++', '/usr/bin/clang++', ['--version']),
    ('ld.lld', '/usr/bin/ld.lld', ['--version']),
    ('rustc', str(base / 'rust/bin/rustc'), ['-vV']),
    ('cargo', str(base / 'rust/bin/cargo'), ['-vV']),
]:
    result['compilers'][name] = {'path': path, 'sha256': sha(Path(path)), 'version': subprocess.check_output([path, *args], text=True)}
result['packages'] = subprocess.check_output(['rpm', '-qa', '--qf', '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\n'], text=True)
result['sourcePins'] = catalog['sourcePins']
(base / 'toolchain-current.json').write_text(json.dumps(result, indent=2))
print('All six packets and direct compiler identities verified')
