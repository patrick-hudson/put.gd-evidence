#!/bin/bash
# cpupin.sh on|off : governor and energy_performance_preference of every cpu; "on" saves the current values to ~/work/i2158-lab/cpupin.saved
W=$HOME/work/i2158-lab; SAVE=$W/cpupin.saved
case $1 in
on)
  : > $SAVE
  for c in /sys/devices/system/cpu/cpu[0-9]*/cpufreq; do echo "$c $(cat $c/scaling_governor) $(cat $c/energy_performance_preference)" >> $SAVE; done
  for c in /sys/devices/system/cpu/cpu[0-9]*/cpufreq; do echo performance | sudo -n tee $c/energy_performance_preference >/dev/null; echo performance | sudo -n tee $c/scaling_governor >/dev/null; done ;;
off)
  while read c gov epp; do echo $epp | sudo -n tee $c/energy_performance_preference >/dev/null; echo $gov | sudo -n tee $c/scaling_governor >/dev/null; done < $SAVE ;;
esac
for c in /sys/devices/system/cpu/cpu[0-9]*/cpufreq; do echo "$c $(cat $c/scaling_governor) $(cat $c/energy_performance_preference) $(cat $c/scaling_cur_freq)"; done
