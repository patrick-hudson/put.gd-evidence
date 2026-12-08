# Bun 1.4.5 replay (#592 / #2378, helper 148d4c62): the parts were fetched by dl.sh
# from the catalog URLs; verify them, join, verify the transport, extract, fetch the
# official bootstrap Bun and stage with prepare.py.
import pathlib, json, urllib.request, hashlib, tarfile, zipfile, shutil, subprocess
base = pathlib.Path('/var/home/patrick/work/r148d')
src = base / 'src/tools/proton'
cat = json.loads((src / 'notices/SOURCES.json').read_text())
lock = json.loads((src / 'runtime-lock.json').read_text())
parts = []
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()
for item in cat['delivery']['parts']:
    p = base / 'dl' / item['file']
    assert p.stat().st_size == item['bytes'] and sha(p) == item['sha256'], p
    parts.append(p)
    print('verified', p.name, flush=True)
joined = base / cat['delivery']['file']
with joined.open('xb') as dst:
    for p in parts:
        with p.open('rb') as f:
            shutil.copyfileobj(f, dst)
assert sha(joined) == cat['delivery']['sha256']
print('verified', joined.name, flush=True)
assets = base / 'assets'
assets.mkdir(mode=0o700)
with tarfile.open(joined) as t:
    t.extractall(assets, filter='data')
print('EXTRACTED', [str(p.relative_to(assets)) for p in assets.iterdir()], flush=True)
for item in cat['artifacts']:
    p = next(assets.rglob(item['filename']))
    assert sha(p) == item['sha256'], p
    print('verified packet', item['filename'], flush=True)
z = base / 'bun.zip'
urllib.request.urlretrieve(lock['bunReleaseArchive']['url'], z)
assert sha(z) == lock['bunReleaseArchive']['sha256']
with zipfile.ZipFile(z) as t:
    t.extractall(base / 'bootstrap')
bun = base / 'bootstrap/bun-linux-x64/bun'
bun.chmod(0o755)
assert sha(bun) == lock['bunSha256']
print('bootstrap revision', subprocess.check_output([str(bun), '--revision'], text=True).strip(), flush=True)
pack = next(assets.rglob('putgd-proton-bun-sources-1.4.5.tar')).parent
subprocess.run(['python3', str(src / 'native_relink/prepare.py'), '--assets', str(pack), '--bootstrap', str(bun), '--output', str(base / 'replay')], check=True)
(base / 'download.done').write_text('verified and staged\n')
