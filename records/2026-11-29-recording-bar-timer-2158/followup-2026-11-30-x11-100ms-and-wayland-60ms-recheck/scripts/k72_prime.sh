#!/bin/bash
. ~/work/i2158-lab/sessenv.sh
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
W=~/work/i2158-lab; cd $W
timeout 300 python3 bar_clip.py --out runs/k72-prime --subject sub=$W/after/usr/bin --capture cap=$W/before/usr/bin --tag prime --wayland-kde 2>&1 | tail -3
