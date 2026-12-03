#!/bin/bash
# Fetch both transport parts from the catalog URLs (#2317).
set -euo pipefail
cd /var/home/patrick/work/r2317/dl
python3 -c "import json;[print(p[\"url\"]) for p in json.load(open(\"/var/home/patrick/work/r2317/src/tools/proton/notices/SOURCES.json\"))[\"delivery\"][\"parts\"]]" | while read u; do curl -fLsS --retry 3 -O "$u"; echo fetched "$u"; done
