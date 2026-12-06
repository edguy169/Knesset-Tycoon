"""Bindung je Zelle (Anteil mal Flügel) beim Start, nach der Wahl 2015 und vor der Wahl 2019 (Folgeauftrag zu v7, Punkt 2).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/bindung_zellen.py Startwert"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import waehler as W, spiel
PAARE = [("Säkulares Zentrum", p) for p in ("Awoda", "Meretz", "Yesh Atid", "Hatnua")] + [("Traditionelle", p) for p in ("Likud", "Shas")] + [("Nationalreligiöse", p) for p in ("Jüdisches Heim", "Tkuma", "Likud", "Otzma")]
def zeige(titel):
    print(titel)
    for m, p in PAARE:
        w = W.fl_werte(m, p); print(f"   {m[:14]:14s} {p:15s} " + " | ".join("/".join(f"{x:.2f}" for x in w[:, f]) for f in range(w.shape[1])))
s = spiel.neues_spiel(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
zeige("Start (je Flügel pragmatisch/prinzipientreu/kompromisslos)")
n = 0
while s.datum < datetime.date(2019, 1, 7):
    spiel.woche(s)
    w = sum(1 for x in s.chronik if x[1].startswith("Knessetwahl"))
    if w > n: n = w; zeige(f"nach der Wahl am {s.datum}")
zeige(f"Stand {s.datum}")
