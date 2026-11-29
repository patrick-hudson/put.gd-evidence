#!/bin/bash
. ~/work/i2158-lab/sessenv.sh
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
W=~/work/i2158-lab; cd $W
for r in 1 2 3; do
  if [ $((r % 2)) -eq 1 ]; then order="before after"; else order="after before"; fi
  for v in $order; do
    R=runs/k72-st-$r-$v
    mkdir -p $R/subject/config; cp -a runs/k72-bar-after/subject/config/. $R/subject/config/
    echo "== round $r $v $(date -u +%T)"
    timeout 100 python3 pause_strace.py --out $R --build $v=$W/$v/usr/bin 2>&1 | tail -1 | cut -c1-600
  done
done
echo "== done"
