"""Diagnose (Folgeauftrag zu v15, Punkt 1). Wohin die Wähler der Union 2016 bis 2018 gehen. Anteile je Milieu, Flügel und Anteil im April 2015
und im Juni 2018, Änderung der Union (Arbeitspartei und Hatnua) und der Parteien, die am meisten gewinnen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/union_fluesse.py LAUF"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
def bild():
    listen = getattr(s, "listen", None)
    W.anteile_land(asc=W.setze_listen(listen)) if listen else W.anteile_land()
    R = W.M.R; out = {}
    for m in MM.MIL:
        for f, fl in enumerate(W.M.D["fluegel"][m]):
            for an in MM.ANT:
                g = MM.GRUPPEN.index((m, an)); out[(m, fl["name"], an)] = {p: 100 * float(R["share_PF"][g, f, j]) for j, p in enumerate(W.PARTEIEN)}
    return out
a = None
while s.datum < datetime.date(2018, 6, 4):
    spiel.woche(s)
    if a is None and s.datum >= datetime.date(2015, 4, 13): a = bild()
b = bild(); U = ("Awoda", "Hatnua")
print("## Regierung", s.regierung.get("koalition"), "Wahlen", [str(d) for d, x in s.chronik if x.startswith("Knessetwahl")])
zeilen = []
for k in a:
    u0 = sum(a[k].get(p, 0) for p in U); u1 = sum(b[k].get(p, 0) for p in U)
    if u0 < 8: continue
    gew = sorted(((b[k].get(p, 0) - a[k].get(p, 0), p) for p in b[k] if p not in U), reverse=True)[:3]
    zeilen.append((u1 - u0, k, u0, u1, gew))
for d, k, u0, u1, gew in sorted(zeilen)[:14]:
    print(f"## {k[0][:18]:18s} {k[1][:16]:16s} {k[2]:5s} Union {u0:5.1f} auf {u1:5.1f} ({d:+.1f}) | gewinnen: " + ", ".join(f"{p} {x:+.1f}" for x, p in gew))
