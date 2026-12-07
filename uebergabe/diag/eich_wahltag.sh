#!/bin/sh
# Eichung des Ausgangswerts auf den Wahltag in mehreren Runden. Aufruf: sh uebergabe/diag/eich_wahltag.sh [Läufe=12] [Runden=3]
export PYTHONHASHSEED=0; cd "$(dirname "$0")/../.."
N=${1:-12}; R=${2:-3}
for r in $(seq 1 $R); do
  seq 0 $((N-1)) | xargs -P 2 -I{} python3 uebergabe/diag/eich_wahltag.py lauf {} 2>/dev/null | grep "^##" > /tmp/eich_wahltag_$r.txt
  echo "Runde $r"; python3 uebergabe/diag/eich_wahltag.py sammeln /tmp/eich_wahltag_$r.txt
done
