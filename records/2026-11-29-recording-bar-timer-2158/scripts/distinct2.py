import subprocess, sys
# frames per second whose bar crop differs from the previous frame by more than THRESH pixels (anything below is encoder noise)
def run(clip, ts, fps_filter='fps=60'):
    raw = subprocess.run(['ffmpeg','-v','error','-i',clip,'-vf',fps_filter+',crop=900:90:180:712','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n = 900*90*3
    frames = [raw[i:i+n] for i in range(0, len(raw)-n+1, n)]
    res = {}
    for name, a, b in (('counting1', .3, 3.8), ('paused', 4.4, 7.8), ('counting2', 8.4, 11.9)):
        i0, i1 = int((ts+a)*60), int((ts+b)*60)
        big = 0; small = 0
        for x, y in zip(frames[i0:i1], frames[i0+1:i1]):
            if x != y:
                diffpx = sum(1 for k in range(0, n, 3) if x[k:k+3] != y[k:k+3])
                if diffpx > 40: big += 1
                else: small += 1
        sec = (i1-i0)/60
        res[name] = {'changedFramesPerSec(>40px)': round(big/sec,1), 'noiseFramesPerSec(<=40px)': round(small/sec,1)}
    return res
for clip, ts in (('k72/before-capture.mp4',5.7),('k72/after-capture.mp4',5.67),('f44/before-gnome.mkv',3.77),('f44/after-gnome.mkv',3.77)):
    print(clip, run(clip, ts), flush=True)
