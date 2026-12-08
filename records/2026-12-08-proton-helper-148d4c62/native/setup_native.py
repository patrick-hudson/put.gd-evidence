# Bun 1.4.5 replay (#592 / #2378, helper 148d4c62) in Aurora putgd-build Toolbx.
from pathlib import Path
import json, hashlib, tarfile, subprocess, os
base = Path('/var/home/patrick/work/r148d')
replay = base / 'replay'
stage = replay / 'stage'
chain = base / 'toolchains'
chain.mkdir(mode=0o700)
for name, item in json.loads((replay / 'image/rust-components.json').read_text()).items():
    archive = chain / (name + '.tar.xz')
    subprocess.run(['curl', '-fLsS', '--retry', '3', item['url'], '-o', str(archive)], check=True)
    with archive.open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == item['sha256']
    unpack = chain / name
    unpack.mkdir()
    with tarfile.open(archive) as t:
        t.extractall(unpack, filter='data')
    source = next(unpack.iterdir())
    subprocess.run(['sh', str(source / 'install.sh'), '--prefix=' + str(base / 'rust'), '--disable-ldconfig'], cwd=source, check=True)
for name in ('home', 'tmp', 'logs', 'proof'):
    (stage / name).mkdir(exist_ok=True)
assert not Path('/p3').exists()
subprocess.run(['sudo', '-n', 'ln', '-s', str(stage), '/p3'], check=True)
for name in ('run_build.py', 'install_std_vendor.py'):
    p = stage / name
    s = p.read_text().replace('/opt/rust', str(base / 'rust')).replace('/usr/lib/llvm-23', '/usr')
    if name == 'run_build.py':
        s = s.replace("CMAKE_BUILD_PARALLEL_LEVEL='2'", "CMAKE_BUILD_PARALLEL_LEVEL='4'").replace("'-j2'", "'-j4'")
    p.write_text(s)
env = {**os.environ, 'HOME': '/p3/home', 'TMPDIR': '/p3/tmp', 'PATH': str(base / 'rust/bin') + ':/usr/bin:/bin',
       'HTTP_PROXY': 'http://127.0.0.1:9', 'HTTPS_PROXY': 'http://127.0.0.1:9', 'ALL_PROXY': 'http://127.0.0.1:9', 'NO_PROXY': ''}
with (base / 'native-driver.log').open('x') as out:
    r = subprocess.run(['nice', '-n', '10', 'python3', '/p3/run_build.py'], stdout=out, stderr=subprocess.STDOUT, env=env)
(base / 'native-build.exit').write_text(str(r.returncode))
