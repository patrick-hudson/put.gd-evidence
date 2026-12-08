set -u
cd ~/work/p2408
run() { # label url name extra...
  label=$1; url=$2; name=$3; shift 3
  [ -d $label ] || { python3 d.py start $label "$@" | tail -1; sleep 4; for p in $(pgrep -x putgd-ui); do tr "\0" "\n" < /proc/$p/environ | grep -q "p24-$label" && kill $p; done; }
  python3 d.py browser-stop; python3 d.py browser "$url" > /dev/null; sleep 12
  python3 -c "
import d,subprocess as sp
sp.run([\"spectacle\",\"-b\",\"-n\",\"-f\",\"-o\",\"/home/patrick/work/p2408/$label-$name-pre.png\"],env=d.shell_env(),timeout=30,capture_output=True)"
  python3 d.py capture $label $name 160 111 1600 897 | tail -1
}
PAGE=file:///home/patrick/work/p2408/three-pane-1008.html
#run nb $PAGE chat
#run ca $PAGE chat APPIMAGE=/home/patrick/work/p2408/cand.AppImage
run ca "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array" mdn
cat nb-identity.json ca-identity.json
