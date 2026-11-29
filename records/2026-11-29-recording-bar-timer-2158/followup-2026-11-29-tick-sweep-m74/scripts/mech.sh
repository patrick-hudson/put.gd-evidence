#!/bin/bash
W=$HOME/work/i2158-lab; export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
for r in 1 2 3 4; do
  if [ $((r % 2)) -eq 1 ]; then order="B T16"; else order="T16 B"; fi
  for arm in $order; do
    R=$W/runs/m-r$r-$arm; mkdir -p $R/config; cp -a $W/runs/prime/config/. $R/config/
    if [ $arm = B ]; then bl=before; b=$W/before/usr/bin; extra=""; else bl=sweep; b=$W/sweep/usr/bin; extra="--env PUTGD_RECORD_BAR_TICK_MS=16"; fi
    echo "== r$r $arm $(date -u +%T)"
    I2158_DAMAGE_COW=1 I2158_ARM=$arm python3 $W/run_mech.py record --run $R --build $bl=$b --fps 60 --seconds 15 --target region --rect 0,0,1920,920 --rounds 1 --no-notifications $extra 2>&1 | grep -E "distinct|failed|rror" | cut -c1-120
  done
done
echo "== done"
