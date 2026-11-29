#!/bin/bash
. ~/work/i2158-lab/sessenv.sh
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
W=~/work/i2158-lab; cd $W
export GS_PIPELINE="jpegenc quality=90 ! queue ! matroskamux"
PREV=$(gsettings get org.gnome.desktop.notifications show-banners)
echo "show-banners was $PREV"
gsettings set org.gnome.desktop.notifications show-banners false
for i in $(seq 1 100); do gdbus call --session --dest org.freedesktop.Notifications --object-path /org/freedesktop/Notifications --method org.freedesktop.Notifications.CloseNotification $i >/dev/null 2>&1; done
sleep 1
for v in before after; do
  R=runs/f44-bar2-$v
  mkdir -p $R/subject/config
  cp -a runs/f44-bar-trial/subject/config/. $R/subject/config/
  APP=$(ls $W/pkg/*.AppImage | grep -E "$([ $v = before ] && echo nightly || echo dev)")
  timeout 400 python3 bar_clip_gnome.py --out $R --subject $v=$APP --tag $v 2>&1 | tail -10
done
gsettings set org.gnome.desktop.notifications show-banners $PREV
echo "show-banners now $(gsettings get org.gnome.desktop.notifications show-banners)"
