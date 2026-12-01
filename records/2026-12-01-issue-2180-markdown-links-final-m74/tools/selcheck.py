import json, os, re, subprocess, sys
RUN = sys.argv[1]; names = sys.argv[2:]
env = dict(os.environ, XDG_RUNTIME_DIR='/run/user/1000/pg2180', XDG_CONFIG_HOME=RUN+'/cfg', XDG_DATA_HOME=RUN+'/data', XDG_STATE_HOME=RUN+'/state', XDG_CACHE_HOME=RUN+'/cache')
def cli(m, p):
    return json.loads(subprocess.run(['putgd-cli', '--params-stdin', m], input=json.dumps(p), capture_output=True, text=True, env=env).stdout)['result']
got = subprocess.run(['xclip', '-selection', 'clipboard', '-o'], capture_output=True, text=True).stdout
d = {}
for r in cli('history.list', {'limit': 50})['records']:
    x = cli('history.detail', {'id': r['id']}); d[x['name']] = x
lines = got.split('\n')
exp = []
for n in names:
    x = d[n]; exp.append(('![' if x['mime'].startswith('image/') else '[') + n + '](' + x['link'] + ')')
short = lambda t: re.sub(r'\?[^\s)]*', '?…', t)
ok = sorted(lines) == sorted(exp)
print('PASS' if ok else 'FAIL', len(lines), 'lines'); print(short(got))
