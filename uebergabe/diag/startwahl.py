"""Startwahl 2015 im Spiel gegen das echte Ergebnis, Stimmen in % je Liste am Wahltag (Folgeauftrag zu v8, Punkt 5).
Aufruf: PYTHONHASHSEED=0 [KT_AUS=...] python3 uebergabe/diag/startwahl.py Startwert [Startwert ...]"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
import kern.modell as MM
fang = {}; alt = spiel._wahltag
def wt(s, *a, **k):
    r = alt(s, *a, **k); fang["r"] = r; return r
spiel._wahltag = wt
echt = {L: 100 * float(v) * (1 - W.ANDERE_ANTEIL) for L, v in zip(W.LN, MM.ECHT_V)}
summe = {}; n = 0
for sw in sys.argv[1:]:
    s = spiel.neues_spiel(int(sw))
    while s.datum < datetime.date(2015, 3, 24): spiel.woche(s)
    a = getattr(s, "wahl_anteile", None) or (fang.get("r")[0] if isinstance(fang.get("r"), tuple) else fang.get("r"))
    if not isinstance(a, dict): print("kein Ergebnis gefunden", type(fang.get("r"))); continue
    n += 1
    for L, v in a.items(): summe[L] = summe.get(L, 0.0) + 100 * float(v) * (1 - W.ANDERE_ANTEIL)
print(f"{'Liste':22s} {'echt':>6s} {'Spiel':>6s} {'Diff':>6s}   (Mittel über {n} Läufe)")
for L in echt: print(f"{L:22s} {echt[L]:6.2f} {summe.get(L, 0) / max(n, 1):6.2f} {summe.get(L, 0) / max(n, 1) - echt[L]:+6.2f}")
