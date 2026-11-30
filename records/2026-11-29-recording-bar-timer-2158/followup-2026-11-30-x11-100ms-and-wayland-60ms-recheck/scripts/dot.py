import subprocess, sys, json
clip, log = sys.argv[1], sys.argv[2]
raw = subprocess.run(['ffmpeg','-v','error','-i',clip,'-vf','fps=30,crop=6:6:214:753,scale=1:1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
px = [tuple(raw[i:i+3]) for i in range(0,len(raw),3)]
red = [i/30 for i,(r,g,b) in enumerate(px) if r>140 and r-g>70 and r-b>70]
print(clip, 'frames', len(px), 'red from', red[0] if red else None, 'to', red[-1] if red else None, 'n', len(red))
ev = {e['event']: e['unixMs'] for e in json.load(open(log))['events']}
t0 = ev['subject started']
print({k: round((v-t0)/1000,2) for k,v in ev.items()})
