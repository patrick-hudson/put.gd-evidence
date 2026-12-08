#!/bin/bash
# #592 / #2378 native relink pipeline for helper 148d4c62 on aurora-amd.
set -euo pipefail
B=/var/home/patrick/work/r148d; D=$B/drivers
cleanup() {
  toolbox run -c putgd-build sudo -n rm -f /p3 || true
  toolbox run -c putgd-build rm -rf /tmp/pg148dp || true
}
trap cleanup EXIT
step(){ echo "$(date -u +%FT%TZ) START $1"; }
step dl; $D/dl.sh > $B/dl.log 2>&1
step download_native; python3 $D/download_native.py > $B/download-native.log 2>&1
step setup_native; toolbox run -c putgd-build python3 $D/setup_native.py > $B/setup-native.log 2>&1
echo "native-build.exit=$(cat $B/native-build.exit)"; test "$(cat $B/native-build.exit)" = 0
step toolchain_metadata; toolbox run -c putgd-build python3 $D/toolchain_metadata.py > $B/toolchain-metadata.log 2>&1
step run_current_proof; toolbox run -c putgd-build python3 $D/run_current_proof.py > $B/run-proof.log 2>&1
echo "helper-proof.exit=$(cat $B/helper-proof.exit)"; test "$(cat $B/helper-proof.exit)" = 0
step archive_native; python3 $D/archive_native.py > $B/archive-native.log 2>&1
step done
