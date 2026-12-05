"""Startwahl 2015, Quellen der Bewegung kleiner Parteien. Je Lauf bis zur Wahl am 17. März 2015, Stimmenanteil je Liste.
Quellen einzeln abschalten über KT_AUS (wirk Wirksamkeit an der Hürde, wahltag Zufall am Wahltag, amt Bonus für das Amt,
wahlkampf Wahlkampf und Werbung, mobil, personen). Aufruf: KT_AUS=wirk PYTHONHASHSEED=0 python3 uebergabe/diag/startwahl_quellen.py 0 36"""
import sys, os, datetime, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
out = {}
for sw in range(int(sys.argv[1]), int(sys.argv[2])):
    s = spiel.neues_spiel(sw)
    while not any(x[1].startswith("Knessetwahl") for x in s.chronik) and s.datum < datetime.date(2015, 6, 1): spiel.woche(s)
    wm = s.wahl_milieu; tot = sum(sum(d.values()) for d in wm.values()) or 1.0
    out[sw] = {L: round(100 * sum(d.values()) / tot * (1 - W.ANDERE_ANTEIL), 2) for L, d in wm.items()}
print(json.dumps(out))
