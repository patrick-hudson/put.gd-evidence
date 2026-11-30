#!/bin/bash
W=$HOME/work/i2158-lab; export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
for r in 1 2; do
  R=$W/runs/dmg-r$r; mkdir -p $R/config; cp -a $W/runs/prime/config/. $R/config/
  I2158_DAMAGE=1 I2158_ARM=A100 python3 $W/run_arm.py record --run $R --build after=$W/after/usr/bin --fps 60 --seconds 12 --target region --rect 0,0,1920,920 --rounds 1 --no-notifications 2>&1 | tail -1 | cut -c1-60
  tr -d '\n' < $R/bar-damage.json | cut -c1-260; echo
done
R=$W/runs/x11clip; mkdir -p $R/subject/config; cp -a $W/runs/prime/config/. $R/subject/config/
python3 $W/bar_clip_x11.py --out $R --subject after=$W/after/usr/bin --tag a100 2>&1 | tail -8
ls -la $R
echo "== done"
