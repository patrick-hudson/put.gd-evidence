#!/bin/bash
# kwinplace.sh CAPTION_SUBSTRING X Y W H : move and resize the first matching window (KWin scripting over gdbus, Plasma 6).
export DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$(id -u)/bus
f=$HOME/work/f2182a/kwinplace.js
cat > "$f" <<JS
for (const w of workspace.windowList()) {
  if (w.normalWindow && w.caption.indexOf("$1") >= 0) {
    w.minimized = false;
    w.frameGeometry = {x: $2, y: $3, width: $4, height: $5};
    workspace.activeWindow = w;
    break;
  }
}
JS
id=$(gdbus call --session --dest org.kde.KWin --object-path /Scripting --method org.kde.kwin.Scripting.loadScript "$f" "f2182place$RANDOM" | tr -dc 0-9)
gdbus call --session --dest org.kde.KWin --object-path "/Scripting/Script$id" --method org.kde.kwin.Script.run > /dev/null
sleep 0.5
gdbus call --session --dest org.kde.KWin --object-path "/Scripting/Script$id" --method org.kde.kwin.Script.stop > /dev/null 2>&1
echo "script $id"
