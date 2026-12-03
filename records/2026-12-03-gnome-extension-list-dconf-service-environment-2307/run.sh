#!/bin/bash
# #2307 lab step on f44: start one put.gd resident with private XDG directories on
# the real GNOME session bus, watch org.gnome.shell enabled-extensions, ask the
# resident for its setup state, stop it by PID.
# usage: run.sh LABEL PUTGD PUTGD_CLI [private-home]
set -u
label=$1 putgd=$2 cli=$3 privateHome=${4:-}
run=$HOME/work/i2307/run-$label
mkdir -p "$run/config" "$run/data" "$run/runtime" "$run/home"
chmod 700 "$run/runtime"
export DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus
list(){ gsettings get org.gnome.shell enabled-extensions; }
log(){ echo "$(date -u +%H:%M:%S.%3N)  $*"; }
log "binary: $putgd ($("$putgd" --version 2>/dev/null))"
log "env: XDG_CONFIG_HOME=$run/config XDG_DATA_HOME=$run/data XDG_RUNTIME_DIR=$run/runtime${privateHome:+ HOME=$run/home}"
before=$(list)
log "enabled-extensions before: $before"
extra=()
[ -n "$privateHome" ] && extra=(HOME="$run/home")
env XDG_CONFIG_HOME="$run/config" XDG_DATA_HOME="$run/data" XDG_RUNTIME_DIR="$run/runtime" \
    WAYLAND_DISPLAY=/run/user/1000/wayland-0 XDG_SESSION_TYPE=wayland XDG_CURRENT_DESKTOP=GNOME \
    "${extra[@]}" setsid "$putgd" --background >"$run/resident.log" 2>&1 </dev/null &
pid=$!
log "resident started, pid $pid"
last=$before
for _ in $(seq 1 24); do
  sleep 0.5
  now=$(list)
  if [ "$now" != "$last" ]; then log "enabled-extensions CHANGED: $now"; last=$now; fi
done
log "enabled-extensions after 12 s: $last"
state=$(env XDG_RUNTIME_DIR="$run/runtime" "$cli" desktop.setup 2>&1 | python3 -c 'import json,sys
try: d=json.load(sys.stdin); print(json.dumps(d.get("result",d)))
except Exception as e: print("no reply",e)')
log "desktop.setup: $state"
state=$(env XDG_RUNTIME_DIR="$run/runtime" "$cli" desktop.setup.recheck 2>&1 | python3 -c 'import json,sys
try: d=json.load(sys.stdin); print(json.dumps(d.get("result",d)))
except Exception as e: print("no reply",e)')
log "desktop.setup.recheck: $state"
log "enabled-extensions after recheck: $(list)"
kill "$pid"
for _ in $(seq 1 20); do kill -0 "$pid" 2>/dev/null || break; sleep 0.25; done
kill -0 "$pid" 2>/dev/null && log "resident $pid still running" || log "resident $pid stopped"
left=$(ps -o pid= -s "$pid" 2>/dev/null | tr -s ' \n' ' ')
[ -n "${left// /}" ] && log "left in its session: $left"
for uuid in appindicatorsupport@rgcjonas.gmail.com putgd@put.gd; do
  log "$uuid: $(gnome-extensions info "$uuid" | grep -E 'Enabled|State' | tr -s ' \n' ' ')"
done
