"""Stimmen je Milieu für ausgewählte Listen bei jeder Knessetwahl (in Tausend), dazu Beteiligung des Milieus.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/milieu_wahl.py Startwert bis Teilname [Teilname ...]"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, waehler as W
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-"))); T = sys.argv[3:]
s = spiel.neues_spiel(sd); alt = s.melde; neu = []
def melde(t, *a, **k):
    if t.startswith("Knessetwahl"): neu.append(t)
    return alt(t, *a, **k)
s.melde = melde
while s.datum < bis:
    spiel.woche(s)
    if neu:
        print(s.datum, neu[0][:230])
        wm = getattr(s, "wahl_milieu", {}) or {}
        for L, d in wm.items():
            if any(t in L for t in T):
                print(f"   {L[:40]:40s}", {m[:10]: round(v / 1000) for m, v in d.items() if v >= 2000}, "Summe", round(sum(d.values()) / 1000))
        print("   Beteiligung", {m[:10]: round(100 * v) for m, v in W.M.D["beteiligung"].items()} if isinstance(next(iter(W.M.D["beteiligung"].values())), (int, float)) else "")
        neu.clear()
