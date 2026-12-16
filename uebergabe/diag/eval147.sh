# Auswertung je Paar (Startwerte 0 und 100). Aufruf eval147.sh vA vB
W=/home/claude/werkzeug; cd $W
for v in $1 $2; do sh zeile_n.sh $v 2>&1 | head -1 | cut -c1-200; grep NEIN /tmp/aw_$v.txt | grep -v "Lauf 10" | grep -v "jeder Fall" | cut -c1-110; done
python3 absturz.py $1 $2 | cut -c1-330
python3 zwei_groesste.py $1 $2 | cut -c1-55
python3 partei_wahl.py "Partei Gantz" $1 $2; python3 partei_wahl.py Kulanu $1 $2; python3 partei_wahl.py Likud $1 $2
python3 startwahl72.py $1 $2 | cut -c1-170; python3 startpct.py $1 $2
python3 nach_netanyahu.py $1 $2 | tail -1
python3 milieu_empf.py $1 $2
