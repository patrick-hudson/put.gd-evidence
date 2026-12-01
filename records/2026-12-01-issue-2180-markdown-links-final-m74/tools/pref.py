import json, os, subprocess, sys
RUN = sys.argv[1]; patch = json.loads(sys.argv[2])
env = dict(os.environ, XDG_RUNTIME_DIR='/run/user/1000/pg2180', XDG_CONFIG_HOME=RUN+'/cfg', XDG_DATA_HOME=RUN+'/data', XDG_STATE_HOME=RUN+'/state', XDG_CACHE_HOME=RUN+'/cache')
def cli(m, p=None):
    return json.loads(subprocess.run(['putgd-cli', '--params-stdin', m], input=json.dumps(p or {}), capture_output=True, text=True, env=env).stdout)
rev = cli('settings.get')['result']['metadata']['observedRevision']
r = cli('settings.patch', {'patch': {'preferences': patch}, 'expectedRevision': rev})
p = cli('settings.get')['result']['document']['preferences']
print(r['ok'], 'notifications', p.get('notifications'), 'linkFormat', p.get('linkFormat'))
