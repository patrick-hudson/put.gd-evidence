#!/bin/bash
. ~/work/i2158-lab/sessenv.sh
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0-fix
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
W=~/work/i2158-lab; cd $W
for r in 1 2; do
  R=runs/k72-st33-$r; mkdir -p $R/subject/config; cp -a runs/k72-prime/subject/config/. $R/subject/config/
  timeout 100 python3 pause_strace.py --out $R --build after=$W/after/usr/bin 2>&1 | tail -1 | cut -c1-400
done
