# Bun 1.4.5 replay (#592 / #2378, helper 148d4c62) archival with full readback verification.
from pathlib import Path
import json, hashlib, tarfile, datetime, stat, re
work = Path('/var/home/patrick/work/r148d')
root = work / 'replay/stage'
assert (work / 'helper-proof.exit').read_text() == '0'
base = Path('/var/home/patrick/archives/proton-native-relink-148d')
base.mkdir(mode=0o700)
files = {}
def add(p, name):
    if p.is_file():
        files[name] = p.resolve()
for p in (work / 'assets').rglob('*'):
    add(p, 'source-packets/' + p.name)
add(work / 'bootstrap/bun-linux-x64/bun', 'toolchain-inputs/official-bun-1.4.5')
for p in (work / 'toolchains').glob('*.tar.xz'):
    add(p, 'toolchain-inputs/' + p.name)
for name in ('bun-profile', 'bun'):
    add(root / 'prepared/bun/build/release-local' / name, 'executables/' + name)
for name in ('putgd-proton-runtime-proof', 'stdout-proof', 'native-openpgp-proof'):
    add(root / 'helper' / name, 'executables/helper/' + name)
for folder in ('logs', 'proof', 'application-source-overlay', 'helper-proof-inputs'):
    for p in (root / folder).rglob('*'):
        if p.is_file():
            add(p, folder + '/' + str(p.relative_to(root / folder)))
for p in root.glob('*.py'):
    add(p, 'controls/' + p.name)
for name in ('SOURCES.json', 'rust-nightly-2026-09-15.toml'):
    add(root / name, 'controls/' + name)
for p in (work / 'drivers').glob('*.py'):
    add(p, 'drivers/' + p.name)
for p in (work / 'drivers').glob('*.sh'):
    add(p, 'drivers/' + p.name)
for p in work.glob('*.json'):
    add(p, 'receipts/' + p.name)
for p in work.glob('*.log'):
    add(p, 'drivers/logs/' + p.name)
add(work / 'replay/inputs.json', 'receipts/inputs.json')
def sha(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()
entries = {name: {'originalPath': str(p), 'bytes': p.stat().st_size, 'mode': stat.S_IMODE(p.stat().st_mode), 'sha256': sha(p)} for name, p in sorted(files.items())}
index = base / 'restore-index.json'
index.write_text(json.dumps({
    'schemaVersion': 1, 'host': 'aurora-amd', 'entries': entries,
    'restore': 'Verify the archive SHA-256 and each member against this index before extracting to a new private directory. Original paths describe the retained run; do not overwrite a later run.',
}, indent=2) + '\n')
archive = base / 'native-proof-148d4c62-complete.tar.gz'
with archive.open('xb') as output:
    with tarfile.open(fileobj=output, mode='w:gz', compresslevel=3) as tar:
        for name, p in sorted(files.items()):
            tar.add(p, arcname=name, recursive=False)
        tar.add(index, arcname='restore-index.json', recursive=False)
print('Archive written; verifying full readback', flush=True)
expected = {**entries, 'restore-index.json': {'bytes': index.stat().st_size, 'mode': stat.S_IMODE(index.stat().st_mode), 'sha256': sha(index)}}
seen = set()
with tarfile.open(archive, mode='r|gz') as tar:
    for item in tar:
        assert item.isfile() and item.name in expected and item.name not in seen
        target = expected[item.name]
        assert item.size == target['bytes'] and stat.S_IMODE(item.mode) == target['mode']
        assert hashlib.file_digest(tar.extractfile(item), 'sha256').hexdigest() == target['sha256']
        seen.add(item.name)
assert seen == set(expected)
tests = (root / 'logs/native-helper-tests.log').read_text()
m = re.search(r'(\d+) expect\(\) calls', tests)
receipt = {
    'schemaVersion': 1, 'host': 'aurora-amd', 'environment': 'putgd-build Toolbx',
    'archive': str(archive), 'bytes': archive.stat().st_size, 'sha256': sha(archive),
    'restoreIndex': str(index), 'restoreIndexSha256': sha(index), 'memberCount': len(seen),
    'verifiedReadback': True, 'executablesRetained': True, 'sourcePacketsRetained': True,
    'testAssertionsObserved': int(m[1]) if m else None,
    'recordedUtc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
}
(base / 'retention.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt), flush=True)
