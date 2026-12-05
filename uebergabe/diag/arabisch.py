"""Arabische Bürger bei jeder Knessetwahl. Verdruss, Empörung, Anteile, Beteiligung, Listen und Sitze der arabischen Parteien.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/arabisch.py Startwert bis"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, waehler as W
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-"))); m = "Arabische Bürger"
s = spiel.neues_spiel(sd); alt = s.melde; neu = []; vor = {}
AR = ("Hadash", "Balad", "Ta'al", "Ra'am", "Vereinte Liste")
def melde(t, *a, **k):
    if t.startswith("Knessetwahl"): neu.append(t)
    if t.startswith("Ereignis Listen") or "Boykott" in t: print(sd, s.datum, t[:200], "| Verdruss", round(getattr(s, "verdruss", {}).get(m, 0)), "Empörung", round(getattr(s, "empoerung", {}).get(m, 0)), flush=True)
    return alt(t, *a, **k)
s.melde = melde
while s.datum < bis:
    spiel.woche(s)
    if neu:
        wm = getattr(s, "wahl_milieu", {}) or {}
        st = sum(d.get(m, 0) for d in wm.values()); an = W.M.D["anteile"][m]
        teile = [x for x in neu[0].split("Knessetwahl ", 1)[1].split(", ") if any(a in x for a in AR)]
        print(sd, s.datum, "Sitze", teile, "| Stimmen Milieu", round(st / 1000), "| Wahlberechtigte", round(W.M.D.get("groesse", {}).get(m, 0) / 1000) if isinstance(W.M.D.get("groesse"), dict) else "?",
              "| Anteile", {k: round(100 * v) for k, v in an.items()}, "| Verdruss", round(getattr(s, "verdruss", {}).get(m, 0)), "Empörung", round(getattr(s, "empoerung", {}).get(m, 0)),
              "| Beteiligung", {k: round(100 * v) for k, v in W.M.D["beteiligung"][m].items()}, "| alle Stimmen", round(sum(sum(d.values()) for d in wm.values()) / 1000), flush=True)
        neu.clear()
