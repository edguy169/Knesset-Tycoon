# 352. Eichung zu einem Faktor der Bindung in einer Kopie. Aufruf eich_bf.sh FAKTOR KOPIE [weitere Umgebung, z. B. KT_AMT_BETA=2]
F=$1; S=$2; shift 2; export KT_BIND_FAKTOR=$F; for a in "$@"; do export "$a"; done
L=/tmp/eich_bf${F}_$(basename $S).log; : > $L
cd $S
if [ "$F" != "1" ]; then echo "Startbindung $(date)" >> $L
PYTHONHASHSEED=0 python3 uebergabe/diag/eich_bindung.py beta_fest schreiben > /tmp/eich_bf${F}_$(basename $S)_bindung.txt 2>&1
fi
echo "Startbindung fertig $(date) $(grep -c geschrieben /tmp/eich_bf${F}_$(basename $S)_bindung.txt)" >> $L
for r in 1 2 3 4 5 6 7 8; do
  sh /home/claude/werkzeug/eich_runde.sh /tmp/eich_bf${F}_$(basename $S)_r$r.txt
  if [ $r -le 3 ]; then SCH=0.7; else SCH=0.3; fi
  python3 uebergabe/diag/eich_wahltag.py sammeln /tmp/eich_bf${F}_$(basename $S)_r$r.txt mitte schritt=$SCH > /tmp/eich_bf${F}_$(basename $S)_r$r.aus
  grep -E "^(Likud|Kulanu|Meretz|Zionistische Union) " /tmp/eich_bf${F}_$(basename $S)_r$r.aus >> $L; echo "Runde $r fertig $(date)" >> $L
done
