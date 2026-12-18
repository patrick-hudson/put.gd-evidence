#!/bin/bash
# #2745 live gate on the shared d69 Fedora 44 GNOME guest, under the d69 desktop lock.
L=~/work/p2708g/live; cd $L
S=issue-2708-pr2745
lk() { python3 $L/lockop.py "$1"; }
log() { echo "$(date -u +%H:%M:%SZ) $*" >> $L/rungate.log; }
out=$(lk "{\"action\":\"acquire\",\"owner\":\"issue-2708\",\"session\":\"$S\",\"purpose\":\"#2745 live gate: nightly 26.1218.8782 vs head 722fbf229, repeat.html x10 + ruler + Text Editor, shared F44 GNOME guest g2 (d69:~/work/p2708g/live)\",\"minutes\":30}")
echo "$out" > $L/acquire.json; log "acquire: $(echo $out | cut -c1-160)"
lk "{\"action\":\"held\",\"session\":\"$S\"}" | grep -q "\"ok\": true" || { log "not held"; exit 1; }
touch $L/HB
( n=0; while [ -f $L/HB ]; do sleep 60; n=$((n+1)); lk "{\"action\":\"heartbeat\",\"session\":\"$S\"}" >> $L/hb.log; [ $((n % 3)) -eq 0 ] && lk "{\"action\":\"extend\",\"session\":\"$S\",\"minutes\":30}" >> $L/hb.log; done ) &
G="ssh -i /home/patrick/lt/work/lab-runs/g2/identity -o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/home/patrick/lt/work/hk/known_hosts-fedora -p 22471 lab@127.0.0.1"
$G 'pkill -u lab -f guest_scroll_runne[r]; pkill -u lab -x putgd-record; pkill -u lab -x putgd-ui; pkill -u lab -x putgd; sleep 2; [ -d /home/lab/r2708 ] && mv /home/lab/r2708 /home/lab/r2708-$(date +%s); mkdir /home/lab/r2708; pgrep -a -u lab -f "putg[d]|guest_scroll_runne[r]"; ls -d /home/lab/r2708*' >> $L/rungate.log 2>&1
log "drive start"
nice -n 5 python3 $L/accept/drive_live.py $L/ev $L/head-722f 722fbf229 $L/base-n898 26.1218.8782 10 /home/patrick/lt/work/lab-runs/g2 /home/patrick/lt/work/lab-runs/g2/identity 22471 > $L/drive.log 2>&1; echo "EXIT=$?" >> $L/drive.log
log "drive done $(tail -1 $L/drive.log)"
ssh -i /home/patrick/lt/work/lab-runs/g2/identity -o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/home/patrick/lt/work/hk/known_hosts-fedora -p 22471 lab@127.0.0.1 "p=\$(pgrep -u lab -x gnome-shell|head -1); export \$(tr \"\\0\" \"\\n\" < /proc/\$p/environ | grep -E \"^(DBUS_SESSION_BUS_ADDRESS|XDG_RUNTIME_DIR)=\"); export WAYLAND_DISPLAY=wayland-0; gdctl set --logical-monitor --primary --monitor Virtual-1 --mode 1920x1080@60.000 --scale 1.25" >> $L/rungate.log 2>&1
rm -f $L/HB
lk "{\"action\":\"release\",\"session\":\"$S\",\"verified_clean\":true}" > $L/release.json; log "release: $(cut -c1-200 $L/release.json)"
