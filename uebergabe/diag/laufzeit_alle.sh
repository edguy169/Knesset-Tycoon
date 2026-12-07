#!/bin/sh
# lz.sh Wurzel Ausgabeordner
export PYTHONHASHSEED=0; mkdir -p $2; t=$(date +%s)
seq 0 35 | xargs -P 2 -I{} python3 uebergabe/diag/laufzeit_alle.py $1 {} $2
echo $(( $(date +%s) - t )) > $2/dauer.txt
