#!/bin/bash
# runpairs_app.sh TAG BEFORE_APPIMAGE AFTER_APPIMAGE TARGET PAIRS SECONDS [extra args]
set -u
TAG=$1; B=$2; A=$3; TARGET=$4; PAIRS=$5; SECS=$6; shift 6
W=$HOME/work/i2158-lab
. $W/sessenv.sh >/dev/null 2>&1
for i in $(seq 1 $PAIRS); do
  RUN=$W/runs/$TAG-$TARGET-p$i
  mkdir -p $RUN/config
  cp -a $W/runs/aurora-trial/config/. $RUN/config/
  if [ $((i % 2)) -eq 1 ]; then ORDER="--build before=$B --build after=$A"; else ORDER="--build after=$A --build before=$B"; fi
  echo "== pair $i $(date -u +%T) order: $ORDER"
  python3 $W/run_pair.py record --run $RUN $ORDER --kwin-entry before --kwin-entry after --fps 60 --seconds $SECS --target $TARGET --rounds 1 --frames --no-notifications "$@" 2>&1 | grep -E "^\{|failed|error|Error|distinct"
done
echo "== done $(date -u +%T)"
