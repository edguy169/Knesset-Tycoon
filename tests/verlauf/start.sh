#!/bin/sh
# Verlaufstest, N Läufe mit 2 Prozessen gleichzeitig
N=${1:-24}; rm -rf /tmp/verlauf; mkdir -p /tmp/verlauf
cd "$(dirname "$0")/../.."
seq 0 $((N-1)) | xargs -P 2 -I{} python3 tests/verlauf/lauf.py {}
python3 tests/verlauf/auswertung.py
