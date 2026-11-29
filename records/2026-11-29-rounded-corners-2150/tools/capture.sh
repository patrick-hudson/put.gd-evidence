#!/bin/bash
# i2150: open put.gd Settings from a private resident on k72's real Plasma Wayland session and grab the wall frame.
# usage: capture.sh before|after SCALE OUTDIR
set -u
which=$1; scale=$2; out=$3
mkdir -p "$out"
bin=/usr/bin; [ "$which" = after ] && bin=$HOME/work/i2150/src/build/dev
prof=$HOME/work/i2150/prof-$which
mkdir -p "$prof"/{config,data,state,cache}
rt=/run/user/1000/i2$which; mkdir -p "$rt"; chmod 700 "$rt"
export XDG_CONFIG_HOME=$prof/config XDG_DATA_HOME=$prof/data XDG_STATE_HOME=$prof/state XDG_CACHE_HOME=$prof/cache XDG_RUNTIME_DIR=$rt
export WAYLAND_DISPLAY=/run/user/1000/wayland-0 DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus XDG_CURRENT_DESKTOP=KDE XDG_SESSION_TYPE=wayland QT_QPA_PLATFORM=wayland
env WAYLAND_DISPLAY=wayland-0 XDG_RUNTIME_DIR=/run/user/1000 kscreen-doctor output.HDMI-A-1.scale.$scale >/dev/null 2>&1
sleep 3
setsid -f "$bin/putgd" > "$out/resident-$which.log" 2>&1 < /dev/null
for i in $(seq 1 40); do [ -S "$rt/putgd/session.sock" ] && break; sleep 0.5; done
theme=${THEME:-dark}
rev=$(/usr/bin/putgd-cli settings.get | python3 -c 'import json,sys
def f(o):
  if isinstance(o,dict):
    for k,v in o.items():
      if k in ("revision","observedRevision") and isinstance(v,str): return v
      r=f(v)
      if r: return r
print(f(json.load(sys.stdin)) or "")')
/usr/bin/putgd-cli settings.patch "{\"patch\":{\"appearance\":{\"theme\":\"$theme\"}},\"expectedRevision\":\"$rev\"}" > "$out/patch-$which.json" 2>&1
/usr/bin/putgd-cli ui.show '{"view":"settings"}' > "$out/show-$which.json" 2>&1
sleep 5
cat > "$out/place.js" <<JS
for (const w of workspace.windowList()) if (w.resourceClass == "putgd-ui") { w.keepAbove = true; w.frameGeometry = {x: 40, y: 40, width: 1100, height: 800}; workspace.activeWindow = w; print("i2150 placed " + w.caption); }
JS
id=$(gdbus call --session --dest org.kde.KWin --object-path /Scripting --method org.kde.kwin.Scripting.loadScript "$out/place.js" i2150place | grep -o '[0-9]\+' | head -1)
gdbus call --session --dest org.kde.KWin --object-path /Scripting/Script$id --method org.kde.kwin.Script.run >/dev/null
sleep 3
gdbus call --session --dest org.kde.KWin --object-path /Scripting --method org.kde.kwin.Scripting.unloadScript i2150place >/dev/null
python3 $HOME/work/i2150/src/tools/lab/rfb.py 5900 "$out/frame-$which-$scale-$theme.png"
/usr/bin/putgd-cli diagnostics > "$out/diag-$which.json" 2>&1
/usr/bin/putgd-cli ui.quit > /dev/null 2>&1
sleep 3
env WAYLAND_DISPLAY=wayland-0 XDG_RUNTIME_DIR=/run/user/1000 kscreen-doctor output.HDMI-A-1.scale.1 >/dev/null 2>&1
echo done $which $scale
