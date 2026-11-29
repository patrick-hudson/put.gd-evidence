#!/bin/bash
# static desktop (no fixture): what does the compositor repaint when only the bar updates?
W=$HOME/work/i2158-lab; export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
for r in 1 2; do
  for arm in T16 B AH; do
    R=$W/runs/ms-r$r-$arm; mkdir -p $R/config; cp -a $W/runs/prime/config/. $R/config/
    hide=""
    if [ $arm = B ]; then bl=before; b=$W/before/usr/bin; extra=""; elif [ $arm = AH ]; then bl=sweep; b=$W/sweep/usr/bin; extra=""; hide=1; else bl=sweep; b=$W/sweep/usr/bin; extra="--env PUTGD_RECORD_BAR_TICK_MS=16"; fi
    echo "== r$r $arm $(date -u +%T)"
    I2158_HIDE=$hide I2158_DAMAGE_COW=1 I2158_ARM=$arm python3 $W/run_mech.py record --run $R --build $bl=$b --fps 60 --seconds 15 --target region --rect 0,0,1920,920 --rounds 1 --static --no-notifications $extra 2>&1 | grep -E "failed|rror" | cut -c1-160
  done
done
echo "== done"
