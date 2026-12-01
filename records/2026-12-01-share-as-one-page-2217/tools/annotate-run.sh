#!/bin/sh
# #2217 pictures: draw the call-outs with put.gd's own editor in a headless private resident of the build under test.
# usage: annotate-run.sh BUILD_BIN IN_DIR OUT_DIR SPEC     (BUILD_BIN: /usr/bin for the installed package)
B=$1; IN=$2; OUT=$3; SPEC=$4
R=$HOME/work/p2217/annotate
mkdir -p $R/cfg $R/data $R/state $R/cache $R/rt && chmod 700 $R $R/rt
export XDG_CONFIG_HOME=$R/cfg XDG_DATA_HOME=$R/data XDG_STATE_HOME=$R/state XDG_CACHE_HOME=$R/cache XDG_RUNTIME_DIR=$R/rt
export QT_QPA_PLATFORM=offscreen
unset DISPLAY WAYLAND_DISPLAY
rm -f $R/rt/putgd/session.sock
setsid dbus-run-session -- sh -c 'exec '$B'/putgd --background' > $R/resident.log 2>&1 < /dev/null &
i=0; while [ ! -S $R/rt/putgd/session.sock ] && [ $i -lt 100 ]; do sleep 0.2; i=$((i+1)); done
[ -S $R/rt/putgd/session.sock ] || { echo "resident did not start"; exit 3; }
sleep 4
python3 "$(dirname "$0")/annotate2217.py" --cli $B/putgd-cli --in "$IN" --out "$OUT" --spec "$SPEC"
status=$?
echo "annotate exit=$status"
$B/putgd-cli ui.quit > /dev/null 2>&1
sleep 2
exit $status
