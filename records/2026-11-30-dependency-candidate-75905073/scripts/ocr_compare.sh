#!/bin/bash
# usage: ocr_compare.sh COUNT  -- renders COUNT scenes once, runs both helpers over them, scores. Output under ~/work/deps1130/ocr
set -u
N=$1
K=$HOME/work/deps1130/srccand
O=$HOME/work/deps1130/ocr
mkdir -p $O
cd $K
if [ ! -d $O/scenes ]; then
  python3 tools/lab/redact_fuzz/fuzz.py render --seed d1130 --count $N --out $O/scenes --jobs 4 || { echo "RENDER FAILED"; exit 2; }
fi
for v in nightly cand; do
  B=$HOME/work/deps1130/ai-$v/squashfs-root/usr
  $B/bin/putgd-ocr --version-json > $O/build-$v.json
  sha256sum $B/share/putgd/tessdata/eng.traineddata | cut -c1-16 > $O/tessdata-$v.sha
  echo "== run $v $(date -u +%T)"
  toolbox run -c putgd-build python3 tools/lab/redact_fuzz/fuzz.py run --scenes $O/scenes --driver $HOME/work/deps1130/driver/redact_fuzz_driver --helper $B/bin/putgd-ocr --build-json $O/build-$v.json --data $B/share/putgd/tessdata --jobs 4 --batch 25 --session deps1130-lab-a1 --out $O/results-$v > $O/run-$v.log 2>&1
  echo "run $v rc=$?"
  python3 tools/lab/redact_fuzz/fuzz.py score --scenes $O/scenes --results $O/results-$v --out $O/score-$v --top 30 > $O/score-$v.txt 2>&1
  echo "score $v rc=$?"
done
echo ALLDONE
