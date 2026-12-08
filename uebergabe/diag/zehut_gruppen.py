"""Messskript zu CL (8. Dezember 2026). Ein Lauf bis in den Wahlkampf vor der ersten Wahl 2019. Zeigt je Gruppe, ob Zehut in der Vorauswahl
ist, den Anteil von Zehut dort, die Haltung des Milieus zum Thema der Partei und das Gewicht des Themas. Aufruf:
PYTHONHASHSEED=0 python3 uebergabe/diag/zehut_gruppen.py LAUF"""
import sys, datetime; sys.path.insert(0, ".")
import numpy as np
from kern import spiel, waehler as W, themen as TH
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed)
while s.datum < datetime.date(2019, 12, 31):
    spiel.woche(s)
    if getattr(s, "wk", None) and any(t[0] == "Cannabis" for t in getattr(s, "themen", [])): break
print("##", seed, s.datum, "Themen", [(t[0], t[1], str(t[2])) for t in s.themen], "| Listen mit Zehut", [L for L, ps in (s.listen or {}).items() if "Zehut" in ps])
a, _ = W.anteile_land(); R = W.M.R; j = W.PARTEIEN.index("Zehut")
print("## Zehut im Land %.2f %%" % (100 * sum(v for L, v in a.items() if "Zehut" in L)))
sp = np.array(R["share_P"]); V = getattr(W, "_V_LETZT", None)
Z = TH.nutzen(s)
for g, (m, an) in enumerate(W.GRUPPEN):
    if an != "prag" and "alle" not in sys.argv: continue
    top = int(np.argmax(sp[g])); 
    print("   %-22s %-6s Zehut %5.2f %% | vorn %-16s %4.1f %% | Haltung Milieu Cannabis %s Gewicht %.2f | Themenbonus Zehut %.3f" % (m, an, 100 * sp[g, j], W.PARTEIEN[top], 100 * sp[g, top], TH.haltung_milieu(m, "Cannabis"), TH.gewicht_milieu(m, "Cannabis"), Z[g, j]))
import sys as _s; A = _s.modules["abgeleitet"]
print("## Haltung der Parteien zu Cannabis", {p: A.haltung(p, "Cannabis") for p in W.PARTEIEN if p in A.POS and A.haltung(p, "Cannabis")})
print("## Gesetz", {k: (str(v)[:160]) for k, v in A.G["Cannabis"].items()})
