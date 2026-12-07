#!/bin/sh
# Läufe des Verlaufstests nur bis zu einem Stichtag, für Messungen. Aufruf: sh uebergabe/diag/kurz.sh 36 2019-04-16
export PYTHONHASHSEED=0
N=${1:-36}; export VERLAUF_BIS=${2:-2019-04-16}; rm -rf /tmp/verlauf; mkdir -p /tmp/verlauf
cd "$(dirname "$0")/../.."
seq 0 $((N-1)) | xargs -P 2 -I{} python3 tests/verlauf/lauf.py {} > /dev/null 2>&1
