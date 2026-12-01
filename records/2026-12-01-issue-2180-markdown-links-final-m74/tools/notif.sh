#!/bin/bash
# #2180 notification check on m74 (Cinnamon X11): minimise put.gd, watch Notify on the session bus, upload one PNG with linkFormat markdown, grab frames.
cd ~/work/f2180-desk
export DISPLAY=:0 XAUTHORITY=$HOME/.Xauthority DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus
R=~/work/f2180-desk/run; mkdir -p $R/notif
export XDG_RUNTIME_DIR=/run/user/1000/pg2180 XDG_CONFIG_HOME=$R/cfg XDG_DATA_HOME=$R/data XDG_STATE_HOME=$R/state XDG_CACHE_HOME=$R/cache
PID=$(python3 - <<PY
import json,subprocess
print(json.loads(subprocess.run(["putgd-cli","ui.snapshot"],capture_output=True,text=True).stdout)["result"]["diagnostics"]["ui"]["pid"])
PY
)
for w in $(xdotool search --onlyvisible --pid $PID); do xdotool windowminimize $w; done
sleep 1
(dbus-monitor "interface='org.freedesktop.Notifications',member='Notify'" > $R/notif/dbus.raw 2>&1 & echo $! > $R/notif/dbus.pid)
sleep 1
echo "dbus-monitor pid $(cat $R/notif/dbus.pid)"
(for i in $(seq 1 24); do import -window root $R/notif/f$(printf %02d $i).png; sleep 0.25; done) &
CAP=$!
python3 - <<PY
import json,subprocess,time
def cli(m,p):
    return json.loads(subprocess.run(["putgd-cli","--params-stdin",m],input=json.dumps(p),capture_output=True,text=True).stdout)
st=json.load(open("$R/state.json"))
r=cli("upload.files",{"paths":["$R/own/f2180-five.png"],"profileId":st["profile"]})
print("upload.files",r["ok"])
op=r["result"]["operationId"]
for _ in range(60):
    s=cli("operation.inspect",{"id":op})["result"].get("state")
    if s in ("completed","partial","failed"): print("state",s); break
    time.sleep(0.5)
PY
wait $CAP
sleep 1
kill $(cat $R/notif/dbus.pid)
echo "--- Notify strings (links dropped)"
grep -E '^\s+string "' $R/notif/dbus.raw | grep -v 'https\?://' | cut -c1-160
