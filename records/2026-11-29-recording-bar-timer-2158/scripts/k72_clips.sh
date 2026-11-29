#!/bin/bash
. ~/work/i2158-lab/sessenv.sh
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
W=~/work/i2158-lab; cd $W
for v in before after; do
  R=runs/k72-bar-$v
  mkdir -p $R/subject/config $R/capture/config
  cp -a runs/k72-bar-trial2/subject/config/. $R/subject/config/
  cp -a runs/k72-bar-trial2/capture/config/. $R/capture/config/
  timeout 300 python3 bar_clip.py --out $R --subject sub=$W/$v/usr/bin --capture cap=$W/before/usr/bin --tag $v --wayland-kde 2>&1 | tail -12
done
