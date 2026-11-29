#!/bin/bash
. ~/work/i2158-lab/sessenv.sh
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
W=~/work/i2158-lab; cd $W
export GS_PIPELINE="jpegenc quality=90 ! queue ! matroskamux"
APP=$(ls $W/pkg/*.AppImage)
PREV=$(gsettings get org.gnome.desktop.notifications show-banners)
echo "show-banners was $PREV"
gsettings set org.gnome.desktop.notifications show-banners false
for i in $(seq 1 100); do gdbus call --session --dest org.freedesktop.Notifications --object-path /org/freedesktop/Notifications --method org.freedesktop.Notifications.CloseNotification $i >/dev/null 2>&1; done
sleep 1
echo "-- priming run"
timeout 400 python3 bar_clip_gnome.py --out runs/f44-prime --subject after=$APP --tag prime 2>&1 | tail -3
for i in $(seq 1 100); do gdbus call --session --dest org.freedesktop.Notifications --object-path /org/freedesktop/Notifications --method org.freedesktop.Notifications.CloseNotification $i >/dev/null 2>&1; done
R=runs/f44-bar-a33
mkdir -p $R/subject/config; cp -a runs/f44-prime/subject/config/. $R/subject/config/
echo "-- clip"
timeout 400 python3 bar_clip_gnome.py --out $R --subject after=$APP --tag a33 2>&1 | tail -8
gsettings set org.gnome.desktop.notifications show-banners $PREV
echo "show-banners now $(gsettings get org.gnome.desktop.notifications show-banners)"
