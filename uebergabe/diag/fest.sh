# Feste Tests in einer Kopie mit Umgebung. Aufruf fest.sh KOPIE NAME [VAR=wert ...]
S=$1; N=$2; shift 2; for a in "$@"; do export "$a"; done; export PYTHONHASHSEED=0
cd $S; : > /tmp/fest_$N.txt
for t in tests/test_*.py; do timeout 1500 python3 -m pytest -q -x $t > /tmp/fest_${N}_$(basename $t .py).txt 2>&1; echo "$(basename $t) $?" >> /tmp/fest_$N.txt; done
echo fertig >> /tmp/fest_$N.txt
