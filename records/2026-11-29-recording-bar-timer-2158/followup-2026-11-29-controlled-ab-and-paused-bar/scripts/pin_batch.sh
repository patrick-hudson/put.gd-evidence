#!/bin/bash
W=$HOME/work/i2158-lab
trap '$W/cpupin.sh off > $W/runs/cpupin-off.log 2>&1' EXIT
$W/cpupin.sh on > $W/runs/cpupin-on.log 2>&1
$W/arms.sh 10 15 p
