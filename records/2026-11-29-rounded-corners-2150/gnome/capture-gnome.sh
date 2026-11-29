#!/bin/bash
# i2150 on f44 GNOME Wayland: open put.gd Settings from a private resident and grab the wall frame (VNC 5901).
# usage: capture-gnome.sh before|after OUTDIR TAG
set -u
which=$1; out=$2; tag=$3
mkdir -p "$out"
if [ "$which" = after ]; then root=$HOME/work/i2150/x; bin=$root/usr/bin; export LD_LIBRARY_PATH=$root/usr/lib64; else bin=/usr/bin; fi
prof=$HOME/work/i2150/prof-$which
mkdir -p "$prof"/{config,data,state,cache}
rt=/run/user/1000/i2$which; mkdir -p "$rt"; chmod 700 "$rt"
export XDG_CONFIG_HOME=$prof/config XDG_DATA_HOME=$prof/data XDG_STATE_HOME=$prof/state XDG_CACHE_HOME=$prof/cache XDG_RUNTIME_DIR=$rt
export WAYLAND_DISPLAY=/run/user/1000/wayland-0 DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus XDG_CURRENT_DESKTOP=GNOME XDG_SESSION_TYPE=wayland QT_QPA_PLATFORM=wayland
setsid -f "$bin/putgd" > "$out/resident-$which-$tag.log" 2>&1 < /dev/null
for i in $(seq 1 40); do [ -S "$rt/putgd/session.sock" ] && break; sleep 0.5; done
"$bin/putgd-cli" ui.show '{"view":"settings"}' > "$out/show-$which-$tag.json" 2>&1
sleep 6
python3 $HOME/work/i2150/rfb.py 5901 "$out/frame-$which-$tag.png"
"$bin/putgd-cli" diagnostics > "$out/diag-$which.json" 2>&1
"$bin/putgd-cli" ui.quit > /dev/null 2>&1
sleep 3
echo done $which $tag
