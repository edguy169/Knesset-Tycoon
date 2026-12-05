"""Bedrohungen, Stimmung auf Sicherheit und Anschlagswellen je Jahr. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/bedrohung.py Startwert bis"""
import sys, os, datetime, collections; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, land as LD, waehler as W
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-")))
s = spiel.neues_spiel(sd); alt = s.melde; C = collections.Counter()
def melde(t, *a, **k):
    for key in ("Anschlagswelle", "Raketenrunde", "beginnt einen begrenzten Einsatz", "beginnt einen großen Einsatz", "Rote Linie", "Unruhen"):
        if key in t and "enden" not in t: C[key] += 1
    return alt(t, *a, **k)
s.melde = melde; jahr = s.datum.year
sp0 = {m: list(W.M.D["spannen"][m]["S"][:2]) for m in ("Säkulares Zentrum", "Traditionelle")}
while s.datum < bis:
    spiel.woche(s)
    if s.datum.year != jahr:
        sp = {m[:9]: [round(x) for x in W.M.D["spannen"][m]["S"][:2]] for m in sp0}
        print(jahr, "Bedrohung", {e[:6]: round(LD.bedrohung(s, e)) for e in ("Hamas", "Hisbollah", "Iran", "Judäa und Samaria")}, "| USA", round(LD.beziehung(s, "USA")), "PA", round(LD.beziehung(s, "Autonomiebehörde")),
              "| Spanne S", sp, "|", dict(C), flush=True)
        C.clear(); jahr = s.datum.year
print("Start Spanne S", sp0)
