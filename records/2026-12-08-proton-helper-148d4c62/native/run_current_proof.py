# Bun 1.4.5 replay (#592 / #2378, helper 148d4c62): canonical private TMPDIR from the start.
from pathlib import Path
import os, json, datetime, subprocess, hashlib
base = Path('/var/home/patrick/work/r148d')
root = base / 'replay/stage'
assert (base / 'native-build.exit').read_text() == '0'
private = Path('/tmp/pg148dp')
private.mkdir(mode=0o700)
assert private.resolve() == private
example = str(private / 'putgd/session.sock')
assert len(example.encode()) <= 107
receipt = {
    'host': 'aurora-amd',
    'environment': 'putgd-build Toolbx',
    'startedUtc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'sourceBuiltRuntimeReused': False,
    'sourceBuildCompleted': True,
    'sourceBuildCommit': 'a7733435cf40429e3b35c36072769df2052b80f1',
    'scope': 'Fresh Bun 1.4.5 native source build and current overlay helper relink; no Proton account or external-service calls. Synthetic local transport fixtures only.',
    'temporaryDirectory': str(private),
    'socketPreflight': {'exampleSessionPath': example, 'utf8Bytes': len(example.encode()), 'sessionSocketCreated': False},
}
env = {k: v for k, v in os.environ.items() if k.lower() not in ('http_proxy', 'https_proxy', 'all_proxy', 'no_proxy')}
env.update(HOME=str(root / 'home'), TMPDIR=str(private), PUTGD_PROTON_PROOF_TIMEOUT_SECONDS='300')
(base / 'proof-command.json').write_text(json.dumps({
    'argv': ['nice', '-n', '10', 'python3', '/p3/run_helper_proof.py'],
    'TMPDIR': str(private),
    'socketPreflightBytes': len(example.encode()),
}, indent=2))
with (base / 'helper-proof-driver.log').open('x') as log:
    r = subprocess.run(['nice', '-n', '10', 'python3', '/p3/run_helper_proof.py'], env=env, stdout=log, stderr=subprocess.STDOUT)
receipt.update(finishedUtc=datetime.datetime.now(datetime.timezone.utc).isoformat(), exitCode=r.returncode, passed=r.returncode == 0)
if r.returncode == 0:
    receipt['result'] = json.loads((root / 'proof/native-proof-results.json').read_text())
receipt['controlsSha256'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (root / 'run_helper_proof.py', root / 'proof_command.py', root / 'SOURCES.json')}
(base / 'native-proof-execution.json').write_text(json.dumps(receipt, indent=2))
(base / 'helper-proof.exit').write_text(str(r.returncode))
