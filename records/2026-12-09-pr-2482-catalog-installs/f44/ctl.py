import subprocess,os,json,sys,pathlib
r=pathlib.Path('/home/patrick/work/p2482/native');e=json.loads((r/'env.json').read_text());x=subprocess.run(['putgd-cli',*sys.argv[1:]],env=e,capture_output=True,text=True);(r/(sys.argv[1]+'.ctl.json')).write_text(x.stdout);print(x.stdout);print(x.stderr,file=sys.stderr);sys.exit(x.returncode)
