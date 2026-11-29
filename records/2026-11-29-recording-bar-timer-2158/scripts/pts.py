import subprocess, sys, collections, statistics
f = sys.argv[1]
out = subprocess.run(['ffprobe','-v','error','-f','matroska','-select_streams','v','-show_entries','frame=pts_time','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()
t = sorted(float(x) for x in out)
c = collections.Counter(int(x) for x in t)
print(f.split('/')[-1], len(t), 'frames; per second', [c.get(i, 0) for i in range(int(t[-1]) + 1)])
d = [b - a for a, b in zip(t, t[1:]) if b - a < 0.1]
print(' median dt while updating ms', round(statistics.median(d) * 1000, 1), 'n', len(d))
