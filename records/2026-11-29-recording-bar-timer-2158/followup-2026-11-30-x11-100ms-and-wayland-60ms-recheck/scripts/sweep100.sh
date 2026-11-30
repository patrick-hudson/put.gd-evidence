#!/bin/bash
# sweep33.sh ROUNDS SECONDS TAG : arms B (BEFORE), A100 (AFTER, bar visible), AH (AFTER, bar hidden); rotating order, one run each
W=$HOME/work/i2158-lab; ROUNDS=$1; SECS=$2; TAG=$3
BEFORE=$W/before/usr/bin; AFTER=$W/after/usr/bin
export PUTGD_LAB_SESSION=${PUTGD_LAB_SESSION:-i2158-sonnet-fd0f7fd0}
arms=(B A100 AH)
run_arm() {
  local arm=$1 label=$2
  local RUN=$W/runs/$TAG-$label-$arm
  mkdir -p $RUN/config; cp -a $W/runs/prime/config/. $RUN/config/
  local build=$AFTER bl=after hide=""
  case $arm in B) build=$BEFORE; bl=before;; AH) hide=1;; esac
  echo "== $label $arm $(date -u +%T)"
  I2158_ARM=$arm I2158_HIDE=$hide python3 $W/run_arm.py record --run $RUN --build $bl=$build --fps 60 --seconds $SECS --target region --rect 0,0,1920,920 --rounds 1 --frames --no-notifications 2>&1 | grep -E "distinct|failed|rror"
}
n=${#arms[@]}
for r in $(seq 1 $ROUNDS); do
  k=$(( (r-1) % n ))
  order=(${arms[@]:$k} ${arms[@]:0:$k})
  for arm in ${order[@]}; do run_arm $arm r$r; done
done
echo "== done $(date -u +%T)"
