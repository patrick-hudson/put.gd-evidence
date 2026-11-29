#!/bin/bash
. ~/work/i2158-lab/sessenv.sh
export PUTGD_LAB_SESSION=i2158-sonnet-fd0f7fd0
W=$HOME/work/i2158-lab
for i in $(seq 1 400); do busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u $i >/dev/null 2>&1; done
sleep 2
B=$W/pkg/putgd-26.1129.7404-nightly-x86_64.AppImage; A=$W/pkg/putgd-26.1129.7406-dev+gbe7a1b20e2ff-x86_64.AppImage
cd $W/tools/lab
timeout 600 python3 $W/run_pair.py record --run $W/runs/aurora-prime --build before=$B --build after=$A --kwin-entry before --kwin-entry after --fps 60 --seconds 8 --target region --rect 0,0,1920,920 --rounds 1 --no-notifications 2>&1 | tail -3 | cut -c1-200
mkdir -p $W/runs/prime && cp -a $W/runs/aurora-prime/config $W/runs/prime/
python3 -c "
import rfb
c=rfb.RFB(5900); c.screenshot('$W/now.png'); c.close()"
