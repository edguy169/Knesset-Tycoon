"""Folgeauftrag zu v63, Punkt 2. Ausgangswert und Wahlabsicht von Yesh Atid, Shas und Likud im Land je Halbjahr 2015 bis 2018.
Aufruf (im Stand-Ordner) asc_ya64.py LAUF"""
import os, sys, datetime, json
sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
s = spiel.neues_spiel(int(sys.argv[1]))
out = []
while s.datum < datetime.date(2018, 12, 31):
    if s.datum.month in (1, 7) and s.datum.day <= 7 or s.datum == datetime.date(2015, 3, 23):
        a, _ = W.anteile_land()
        asc = {p: round(W.ASC_START.get(L, 0.0) + W.PARTEI_ASC.get(p, 0.0) + W.START_VERSATZ.get(p, 0.0), 2) for L in W.LN for p in W.M.D.get("listen", {}).get(L, [L]) if p in ("Yesh Atid", "Shas", "Likud")} if hasattr(W, "LN") else {}
        out.append((str(s.datum), {L: round(100 * float(v), 1) for L, v in a.items() if L in ("Yesh Atid", "Shas", "Likud")},
                    {p: round(float(W.PARTEI_ASC.get(p, 0.0)), 2) for p in ("Yesh Atid", "Shas", "Likud")}, {L: round(float(W.ASC_START.get(L, 0.0)), 2) for L in ("Yesh Atid", "Shas", "Likud")}))
    spiel.woche(s)
print("##" + json.dumps(out, ensure_ascii=False))
