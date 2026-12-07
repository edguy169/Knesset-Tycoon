"""Folgeauftrag zu v19, C 1. Anteil des nationalen Flügels der Ultraorthodoxen und Anteil der Ultraorthodoxen, die keine Partei mit Rat
wählen, je Stichtag. Aufruf: python3 uebergabe/diag/haredim_fluegel.py Startwert"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, waehler as W, modell as MM
sd = int(sys.argv[1]); s = spiel.neues_spiel(sd); out = []
for tag in (datetime.date(2015, 3, 9), datetime.date(2019, 4, 8), datetime.date(2021, 3, 22), datetime.date(2022, 10, 31), datetime.date(2025, 1, 6)):
    while s.datum < tag: spiel.woche(s)
    a, _ = W.anteile_land(); R = W.M.R; D = W.M.D; tot = 0.0; frei = 0.0; je = {}
    for g, (m, an) in enumerate(W.GRUPPEN):
        if m != "Ultraorthodoxe": continue
        x = D["anteile"][m].get(an, 0.0) * D["beteiligung"][m].get(an, 1.0)
        for j, p in enumerate(W.PARTEIEN[:R["share_P"].shape[1]]):
            v = x * float(R["share_P"][g, j]); tot += v
            if p not in MM.RAT: frei += v; je[p] = je.get(p, 0.0) + v
    fl = [round(f["anteil"], 3) for f in D["fluegel"]["Ultraorthodoxe"]]
    out.append(f"{tag.isoformat()[:7]} Flügel {fl} ohne Rat {100 * frei / tot:.1f} % ({', '.join(f'{p[:8]} {100 * v / tot:.1f}' for p, v in sorted(je.items(), key=lambda z: -z[1])[:4])})")
print(sd, " | ".join(out))
