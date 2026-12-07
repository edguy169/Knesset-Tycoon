#!/bin/sh
# Verlaufstest, N Läufe mit 2 Prozessen gleichzeitig
export PYTHONHASHSEED=0   # gleiche Läufe bei gleichem Startwert, die Reihenfolge von Mengen hängt sonst am Zufall des Hashes
N=${1:-24}; rm -rf /tmp/verlauf; mkdir -p /tmp/verlauf
cd "$(dirname "$0")/../.."
T0=$(date +%s)
seq 0 $((N-1)) | xargs -P 2 -I{} python3 tests/verlauf/lauf.py {}
echo $(( $(date +%s) - T0 )) > /tmp/verlauf/dauer.txt
python3 tests/verlauf/auswertung.py
