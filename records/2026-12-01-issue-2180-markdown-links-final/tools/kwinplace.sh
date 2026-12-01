#!/bin/bash
# kwinplace.sh X Y W H : place the put.gd window with a temporary KWin script (Plasma Wayland gives clients no window positions)
export XDG_RUNTIME_DIR=/run/user/1000 DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus WAYLAND_DISPLAY=wayland-0
N=f2180-place-$$
F=$HOME/work/f2180-final/$N.js
echo "for (const w of workspace.windowList()) { if (w.resourceClass == \"${5:-putgd-ui}\" && w.normalWindow) { w.frameGeometry = {x: $1, y: $2, width: $3, height: $4}; workspace.activeWindow = w; } }" > $F
ID=$(dbus-send --session --print-reply --dest=org.kde.KWin /Scripting org.kde.kwin.Scripting.loadScript string:$F string:$N | sed -n 's/.*int32 \([0-9]*\).*/\1/p')
dbus-send --session --print-reply --dest=org.kde.KWin /Scripting/Script$ID org.kde.kwin.Script.run >/dev/null
sleep 2
dbus-send --session --print-reply --dest=org.kde.KWin /Scripting org.kde.kwin.Scripting.unloadScript string:$N >/dev/null
rm -f $F
echo placed
