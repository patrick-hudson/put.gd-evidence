#!/bin/bash
# Fetch both transport parts from the catalog URLs (#592 / #2378).
set -euo pipefail
cd /var/home/patrick/work/r148d/dl
python3 -c 'import json;[print(p["url"]) for p in json.load(open("/var/home/patrick/work/r148d/src/tools/proton/notices/SOURCES.json"))["delivery"]["parts"]]' | while read -r u; do curl -fLsS --retry 3 -O "$u"; echo "fetched $u"; done
