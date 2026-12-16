cd /tmp/s474; export KT_AUS=amt_ansehen,amt_partner
for r in 1 2 3 4 5 6 7 8; do
  sh /home/claude/werkzeug/eich_runde.sh /tmp/eich147_r$r.txt
  if [ $r -le 3 ]; then T=uebergabe/diag/eich_wahltag.py; else T=uebergabe/diag/eich_d3.py; fi
  python3 $T sammeln /tmp/eich147_r$r.txt mitte > /tmp/eich147_r$r.aus
  grep -E "^(Likud|Kulanu|Meretz) " /tmp/eich147_r$r.aus >> /tmp/eich147.log; echo "Runde $r fertig $(date)" >> /tmp/eich147.log
done
