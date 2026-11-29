#!/bin/bash
# arms.sh ROUNDS SECONDS TAG : B (before), AV (after, bar visible), AH (after, bar hidden), rotating order, one run each
W=$HOME/work/i2158-lab; ROUNDS=$1; SECS=$2; TAG=$3
B=$W/before/usr/bin; A=$W/after/usr/bin
export PUTGD_LAB_SESSION=${PUTGD_LAB_SESSION:-i2158-sonnet-fd0f7fd0}
arms=(B AV AH)
run_arm() { # arm label
  local arm=$1 label=$2
  local RUN=$W/runs/$TAG-$label-$arm
  mkdir -p $RUN/config; cp -a $W/runs/prime/config/. $RUN/config/
  local build=$B; [ $arm != B ] && build=$A
  echo "== $label $arm $(date -u +%T)"
  local hide=""; if [ "$arm" = AH ]; then hide=1; fi
  I2158_ARM=$arm I2158_HIDE=$hide python3 $W/run_arm.py record --run $RUN --build $( [ $arm = B ] && echo before || echo after )=$build --fps 60 --seconds $SECS --target region --rect 0,0,1920,920 --rounds 1 --frames --no-notifications 2>&1 | grep -E "distinct|failed|rror"
}
for r in $(seq 1 $ROUNDS); do
  k=$(( (r-1) % 3 ))
  order=(${arms[@]:$k} ${arms[@]:0:$k})
  for arm in ${order[@]}; do run_arm $arm r$r; done
done
if [ -n "" ]; then echo "== idle  s 20:26:00"; sleep ; for arm in B AV AH; do run_arm  idle; done; fi
if [ -n "${IDLE:-}" ]; then echo "== idle $IDLE s $(date -u +%T)"; sleep $IDLE; for arm in B AV AH; do run_arm $arm idle; done; fi
echo "== done $(date -u +%T)"
