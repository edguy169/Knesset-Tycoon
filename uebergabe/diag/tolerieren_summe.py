"""Diagnose (Folgeauftrag zu v13, Punkt 2). Warum Parteien des eigenen Lagers nur tolerieren. Für jeden Tolerierer der ersten Regierung die
Summe als Tolerierer und die Summe als Partner derselben Regierung (mit dem Standardangebot), nach Zeilen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/tolerieren_summe.py LAUF"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel
from kern.regierung import _V as V, REGELN
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2015, 3, 23): spiel.woche(s)
koal = tuple(s.regierung.get("koalition") or ()); tol = tuple(s.regierung.get("tolerierer") or ()); kopf = koal[0] if koal else None
print("## Regierung", koal, "Tolerierer", tol, "Sitze", {f: V.SITZE.get(f) for f in koal + tol})
alt = sys.argv; sys.argv = ["vtest.py", "1"] + REGELN
def zeilen(f, combo, halter, als_tol):
    T = [x for x in tol if x != f] if als_tol else []
    P = combo
    r = V.summe(f, kopf, P + ((f,) if als_tol else ()), halter, None, tol=((f,) if als_tol else ()), tolq=T)[0] if als_tol else V.summe(f, kopf, P, halter, None)[0]
    ae = -5 * V.aerger_sitze(f, [q for q in P if q != f]) * (0.5 if als_tol else 1) * V.tg(f, 2)
    prog = V.programm(f, halter, kopf) * V.tg(f, 0)
    meine = [x for x, h in halter.items() if h == f]; sa = V.SITZE[f] / sum(V.SITZE[x] for x in P); gew = sum(V.GEWICHT[x] for x in meine if x in V.GEWICHT)
    res = 0.0 if als_tol else 5 * (gew - sa * 20) * V.tg(f, 1)
    bw = (V.BW[(f, kopf)] - V.BWMITTE) / 5 + sum(V.BW[(f, q)] / 5 for q in P if q not in (f, kopf) and V.BW[(f, q)] < 0) - V.groll(f, kopf) / 4
    return f"Summe {r:.1f} | Ärger {ae:.1f} | Programm {prog:.1f} | Ressorts {meine} gegen Sitzanteil {res:.1f} | Verhältnis und Groll {bw:.1f} | Rest (Wille, Wünsche) {r - ae - prog - res - bw:.1f}"
for f in tol:
    h0 = dict(s.regierung.get("ressorts") or {})
    print("##", f, V.CH[f]["typ"], "Grenze", V.grenze(f), "als Tolerierer:", zeilen(f, koal, h0, True))
    voll = koal + tol; ang = V.standardangebot(kopf, voll, mit_gesetz=False)
    print("##", f, "als Partner in", "+".join(voll), ":", zeilen(f, voll, ang["halter"], False))
