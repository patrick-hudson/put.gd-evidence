#!/bin/bash
# m74 (Cinnamon X11) full rerun of every #2180 step and picture, as a script on the host (run under the desktop lock).
cd ~/work/f2180-desk
export DISPLAY=:0 XAUTHORITY=$HOME/.Xauthority DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus
PKG=~/work/f2180-desk/pkg
mark() { echo "=== $(date -u +%H:%M:%SZ) $*"; }
quit_resident() { # $1 run dir
  local R=$1
  XDG_RUNTIME_DIR=/run/user/1000/pg2180 XDG_CONFIG_HOME=$R/cfg XDG_DATA_HOME=$R/data XDG_STATE_HOME=$R/state XDG_CACHE_HOME=$R/cache putgd-cli ui.quit >/dev/null 2>&1
  sleep 4
}
mark "purge the first (tainted) pass: delete its uploads through put.gd, stop its resident"
python3 desk2180.py --desktop cinnamon --run ~/work/f2180-desk/run cleanup
quit_resident ~/work/f2180-desk/run
kill 650787 2>/dev/null
sleep 1
pgrep -a putgd | cut -c1-80; ls /run/user/1000/pg2180/putgd 2>&1 | head -2

# ---- before: the latest published nightly
mark "install nightly 26.1130.7495 (before)"
sudo -n apt-get install -y --allow-downgrades $PKG/putgd-26.1130.7495-nightly-ubuntu24.04-x86_64.deb 2>&1 | tail -1
putgd-cli --version-json | grep -E '"version"|gitCommit'
B=~/work/f2180-desk/run-before2; mkdir -p $B
python3 desk2180.py --desktop cinnamon --run $B --before start && python3 desk2180.py --desktop cinnamon --run $B --before one
BENV="XDG_RUNTIME_DIR=/run/user/1000/pg2180 XDG_CONFIG_HOME=$B/cfg XDG_DATA_HOME=$B/data XDG_STATE_HOME=$B/state XDG_CACHE_HOME=$B/cache"
env $BENV putgd-cli ui.show '{"view":"settings"}' >/dev/null
env $BENV putgd-cli ui.settingsPage '{"action":"show","page":"Output"}' >/dev/null
sleep 1; python3 x11.py $B win; python3 x11.py $B park; python3 x11.py $B shot before-settings-output
env $BENV putgd-cli ui.show '{"view":"history"}' >/dev/null; sleep 1.5; python3 x11.py $B park
python3 x11.py $B click 700 276 1; sleep 0.8; python3 x11.py $B click 700 276 3; sleep 1.2; python3 x11.py $B shot before-history-row-menu
python3 x11.py $B key Escape; sleep 0.5
python3 desk2180.py --desktop cinnamon --run $B --before cleanup
quit_resident $B
pgrep -a putgd | cut -c1-80

# ---- after: the PR build
mark "install PR build"
sudo -n apt-get install -y $PKG/putgd_26.1201.7513~dev+g49fbadb61109_amd64.deb 2>&1 | tail -1
putgd-cli --version-json | grep -E '"version"|gitCommit'
R=~/work/f2180-desk/run2; mkdir -p $R
D="python3 desk2180.py --desktop cinnamon --run $R"
mark "start and CLI checks"
$D start && $D uploads && $D history
RENV="XDG_RUNTIME_DIR=/run/user/1000/pg2180 XDG_CONFIG_HOME=$R/cfg XDG_DATA_HOME=$R/data XDG_STATE_HOME=$R/state XDG_CACHE_HOME=$R/cache"
mark "pictures: Settings, Link format opened"
env $RENV putgd-cli ui.show '{"view":"settings"}' >/dev/null
env $RENV putgd-cli ui.settingsPage '{"action":"show","page":"Output"}' >/dev/null
sleep 1; python3 x11.py $R win; python3 x11.py $R park
python3 x11.py $R click 760 464 1; sleep 1; python3 x11.py $R park; sleep 0.3; python3 x11.py $R shot m74-settings-link-format-open
python3 x11.py $R key Escape; sleep 0.6
mark "pictures: History row menu (real right-click), Copy as Markdown, Copy link"
env $RENV putgd-cli ui.show '{"view":"history"}' >/dev/null
env $RENV putgd-cli ui.history '{"action":"clearSelection"}' >/dev/null; sleep 1.5; python3 x11.py $R park
python3 x11.py $R click 700 504 1; sleep 0.8; python3 x11.py $R click 700 504 3; sleep 1.2; python3 x11.py $R shot m74-history-row-menu
$D clipsentinel
python3 x11.py $R click 800 558 1; sleep 1.5
$D clipcheck --format markdown --label 5b-real-rowmenu-copy-as-markdown
$D clipsentinel
python3 x11.py $R click 700 504 3; sleep 1; python3 x11.py $R click 775 526 1; sleep 1.5
$D clipcheck --format link --label 5b-real-rowmenu-copy-link
$D clipsentinel
python3 x11.py $R click 700 504 3; sleep 1; python3 x11.py $R click 800 558 1; sleep 1.5
$D clipcheck --format markdown --label 6c-copy-as-markdown-before-paste
mark "picture: paste into xed"
gsettings set org.x.editor.preferences.editor wrap-mode none
(setsid -f xed --new-window >/dev/null 2>&1 </dev/null &)
sleep 3
W=$(xdotool search --onlyvisible --name "Unsaved Document" | head -1)
echo "xed pid $(pgrep -x xed)  window $W"
xdotool windowsize $W 900 420 windowmove $W 400 300 windowactivate $W; sleep 1.2
xdotool mousemove 800 450 click 1; sleep 0.4; xdotool key ctrl+v; sleep 0.8; xdotool key ctrl+Home; sleep 0.6; xdotool mousemove 1900 1060; sleep 0.6
python3 x11.py $R frameshot m74-pasted-markdown $W
mark "done"
