#!/bin/bash
# #2708 repeating-page comparison: base d1f169d8f x3, then exact head 6b18c2084 x3 plus two ruler smokes, under the desktop lock.
A=$HOME/work/p2708/accept5698; P=$HOME/work/p2708
S=mcp:6cae1757-be2b-4fc0-bc6f-75786043d8f2
L="python3 $P/lockop.py"
log() { echo "$(date -u +%H:%M:%SZ) $*" >> $A/runner4.log; }
log start
until grep -q "^EXIT=" $P/fc44-head6b18-build.log 2>/dev/null; do sleep 20; done
grep -q "^EXIT=0" $P/fc44-head6b18-build.log && grep -q BUILD_AND_AUDIT_OK $P/fc44-head6b18-build.log || { log "head build failed"; exit 1; }
log "build ok"
for i in $(seq 1 240); do
  st=$($L "{\"action\":\"status\"}" 2>/dev/null)
  echo "$st" | grep -q "\"state\": \"free\"" && break
  sleep 30
done
out=$($L "{\"action\":\"acquire\",\"owner\":\"issue-2708\",\"session\":\"$S\",\"purpose\":\"#2708 repeating-page comparison base d1f169d8f vs exact head 6b18c2084 + ruler smokes, Fedora 44 GNOME guest (notes f44:~/work/p2708/accept5698)\",\"minutes\":30}" 2>&1)
echo "$out" > $A/acquire4.json; log "acquire: $(echo $out | cut -c1-200)"
$L "{\"action\":\"held\",\"session\":\"$S\"}" >/dev/null 2>&1 || { log "not held after acquire"; exit 1; }
touch $A/HB
( n=0; while [ -f $A/HB ]; do sleep 60; n=$((n+1)); $L "{\"action\":\"heartbeat\",\"session\":\"$S\"}" >> $A/hb4.log 2>&1; echo >> $A/hb4.log
  if [ $((n % 3)) -eq 0 ]; then $L "{\"action\":\"extend\",\"session\":\"$S\",\"minutes\":30}" >> $A/hb4.log 2>&1; echo >> $A/hb4.log; fi; done ) &
log "base start"
nice -n 5 python3 $A/drive_repeat.py $P/packages/base-d1f1/release-packages d1f169d8f $P/evidence/repeat_base_d1f1_fc44 3 > $A/repeat_base.log 2>&1; echo "EXIT=$?" >> $A/repeat_base.log
log "head start"
nice -n 5 python3 $A/drive_repeat.py $HOME/work/i2708-f44-pkg/build/release-packages 6b18c2084 $P/evidence/repeat_6b18_fc44 3 smoke > $A/repeat_head.log 2>&1; echo "EXIT=$?" >> $A/repeat_head.log
log "all done"
