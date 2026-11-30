#!/bin/bash
. ~/work/i2158-lab/sessenv.sh
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
W=~/work/i2158-lab; cd $W
R=runs/k72-bar-a60
mkdir -p $R/subject/config $R/capture/config
cp -a runs/k72-prime/subject/config/. $R/subject/config/
cp -a runs/k72-prime/capture/config/. $R/capture/config/
timeout 300 python3 bar_clip.py --out $R --subject sub=$W/after/usr/bin --capture cap=$W/before/usr/bin --tag a60 --wayland-kde 2>&1 | tail -9
kbuildsycoca6 --noincremental >/dev/null 2>&1
