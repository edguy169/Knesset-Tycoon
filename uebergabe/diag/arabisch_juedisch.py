"""Messskript zu CJ (8. Dezember 2026). Anteil der Stimmen arabischer Bürger (ohne Drusen) für jüdische Parteien. Ohne Angabe am Starttag
(Wahl 2015, echt 9,4 %), mit LAUF ein Lauf bis Ende 2020 mit dem Wert an jeder Knessetwahl (echt April 2019 20,5 %, September 2019
11,2 %, März 2020 6,2 %). Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/arabisch_juedisch.py [LAUF]"""
import sys, datetime; sys.path.insert(0, ".")
import numpy as np
from kern import spiel, waehler as W, themen as TH
ARAB = {"Hadash", "Ra'am", "Balad", "Ta'al"}
def wert(s, tag):
    W.anteile_land(); ma = TH.milieu_anteile()["Arabische Bürger"]
    j = {p: 100 * ma[i] for i, p in enumerate(W.PARTEIEN) if p not in ARAB and ma[i] > 0.002}
    bet = TH.beteiligung(s) if hasattr(s, "verdruss") else {}
    b = np.mean([bet.get(("Arabische Bürger", a), 0) for a in ("prag", "prinz", "kompr")]) if bet else 0
    print("##", tag, s.datum, "jüdische Parteien %.1f %%" % sum(j.values()), {k: round(v, 1) for k, v in sorted(j.items(), key=lambda x: -x[1])[:6]}, "| Verdruss %.0f" % getattr(s, "verdruss", {}).get("Arabische Bürger", 0), "| Beteiligung %.2f" % b, "| Listen", [L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if set(ps) & ARAB], flush=True)
s = spiel.neues_spiel(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
W.AMT_AKTIV[0] = True; wert(s, "Start"); W.AMT_AKTIV[0] = False
if len(sys.argv) > 1:
    alt = spiel.knessetwahl
    def kw(s_):
        if s_.datum.year >= 2016: wert(s_, "Wahl")
        return alt(s_)
    spiel.knessetwahl = kw
    while s.datum < datetime.date(2020, 12, 31): spiel.woche(s)
