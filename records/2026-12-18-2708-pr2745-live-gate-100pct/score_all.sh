#!/bin/bash
# Score every capture under ev/ that has no score.json yet: 4 nice jobs. score_cmd.json holds the d69 argv; paths are rewritten to here.
cd ~/work/p2708g/score; export OMP_THREAD_LIMIT=1
find ev -name score_cmd.json | while read c; do d=$(dirname $c); [ -s $d/score.json ] || echo $d; done | xargs -P 4 -I{} bash -c 'd={}; python3 -c "import json,sys; a=json.load(open(\"$d/score_cmd.json\")); a=[x.replace(\"/home/patrick/work/p2708g/live/accept/\",\"accept/\") for x in a]; a[1]=\"$d/capture.png\"; print(\"\\0\".join(a),end=\"\")" | xargs -0 nice -n 10 python3 > $d/score.json.tmp 2>$d/score.err && mv $d/score.json.tmp $d/score.json'
echo done
