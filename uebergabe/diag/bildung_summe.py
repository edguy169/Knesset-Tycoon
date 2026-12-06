"""Diagnose (Folgeauftrag zu v11, F zweiter Teil). Warum Partner des rechten Blocks 2015 nur tolerieren. Kleinste Summe je Partner für die
echte Koalition während der ersten Regierungsbildung, nach Zeilen. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/bildung_summe.py LAUF"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel
from kern.regierung import _V
V = _V; s = spiel.neues_spiel(int(sys.argv[1])); alt = V.summe; mini = {}; R = {'Likud', 'Kulanu', 'JH', 'Shas', 'UTJ'}
def su(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    r = alt(f, kopf, combo, halter, gesetz, tol, tolq)
    if kopf == 'Likud' and set(combo) == R and f != kopf and not tol and not V.SOND[0] and r[0] > -900 and (f not in mini or r[0] < mini[f][0]):
        prog = V.programm(f, halter, kopf) * V.tg(f, 0); ae = -5 * V.aerger_sitze(f, [q for q in combo if q != f]) * V.tg(f, 2)
        bwk = (V.BW[(f, kopf)] - V.BWMITTE) / 5; bwp = sum(V.BW[(f, q)] / 5 for q in combo if q not in (f, kopf) and V.BW[(f, q)] < 0); gr = -V.groll(f, kopf) / 4
        meine = [x for x, h in halter.items() if h == f]; sa = V.SITZE[f] / sum(V.SITZE[x] for x in combo); gew = sum(V.GEWICHT[x] for x in meine if x in V.GEWICHT)
        res = 5 * (gew - sa * 20) * V.tg(f, 1)
        mini[f] = (r[0], f"Summe {r[0]:.1f} | Programm {prog:.1f} | Ärger der Wähler {ae:.1f} | Kopf {bwk:.1f} | Partner {bwp:.1f} | Groll {gr:.1f} | Ressorts {meine} {res:.1f} | Rest (Wille, Wünsche, Gesetz, Umfrage) {r[0] - prog - ae - bwk - bwp - gr - res:.1f} | Gesetz {gesetz} | Umfrage gegen Sitze {V.UMFRAGE_SITZE.get(f)} zu {V.SITZE.get(f)} | letzter Versuch {V.LETZTER[0]}")
    return r
V.summe = su
while s.datum < datetime.date(2015, 3, 23): spiel.woche(s)
for f, (_, t) in mini.items(): print("##", f, V.CH[f]["typ"], "Grenze", V.grenze(f), t)
print("##", [x[:150] for d, x in s.chronik if x.startswith(("Regierung", "Keine Regierung"))], "Tolerierer", s.regierung.get("tolerierer"))
