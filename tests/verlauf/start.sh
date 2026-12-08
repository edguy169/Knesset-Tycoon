#!/bin/sh
# Verlaufstest, N Läufe, so viele gleichzeitig, wie die Maschine Kerne hat
export PYTHONHASHSEED=0   # gleiche Läufe bei gleichem Startwert, die Reihenfolge von Mengen hängt sonst am Zufall des Hashes
N=${1:-24}; rm -rf /tmp/verlauf; mkdir -p /tmp/verlauf
cd "$(dirname "$0")/../.."
T0=$(date +%s)
# Laufzeit: alle.py lädt das Spiel einmal und startet jeden Lauf als Kindprozess, so viele gleichzeitig, wie die Maschine Kerne hat
python3 tests/verlauf/alle.py $N $(nproc)
echo $(( $(date +%s) - T0 )) > /tmp/verlauf/dauer.txt
python3 tests/verlauf/auswertung.py
