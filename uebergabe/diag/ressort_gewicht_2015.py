"""Folgeauftrag zu v21, Punkt 4 (BE). Erste Regierungsbildung 2015, Summen jeder Partei in den beiden Koalitionen (echte Koalition und
Likud mit Union und Kulanu), mit und ohne KT_AN=kopf_mp. Je Koalition die letzte Rechnung jeder Partei ohne Tolerierer, zerlegt wie in
bildung_summe.py. Aufruf: PYTHONHASHSEED=0 [KT_AN=kopf_mp] python3 uebergabe/diag/ressort_gewicht_2015.py LAUF"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel
from kern.regierung import _V
V = _V; s = spiel.neues_spiel(int(sys.argv[1])); alt = V.summe; letzt = {}
ECHT = frozenset({'Likud', 'Kulanu', 'JH', 'Shas', 'UTJ'}); GROSS = frozenset({'Likud', 'ZU', 'Kulanu'})
def su(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    r = alt(f, kopf, combo, halter, gesetz, tol, tolq)
    c = frozenset(combo)
    if kopf == 'Likud' and c in (ECHT, GROSS) and not tol and not V.SOND[0] and r[0] > -900:
        prog = V.programm(f, halter, kopf) * V.tg(f, 0)
        meine = sorted(x for x, h in halter.items() if h == f); sa = V.SITZE[f] / sum(V.SITZE[x] for x in combo)
        gew = sum(V.GEWICHT[x] for x in meine if x in V.GEWICHT); res = 5 * (gew - sa * 20) * V.tg(f, 1)
        letzt[(c, f)] = (r[0], prog, gew, sa * 20, res, len(meine), ", ".join(x[:6] for x in meine))
    return r
V.summe = su
while s.datum < datetime.date(2015, 3, 23): spiel.woche(s)
import os
print("##", "mit kopf_mp" if "kopf_mp" in os.environ.get("KT_AN", "") else "ohne Schalter", "| Lauf", sys.argv[1], "| Sitze", {f: V.SITZE[f] for f in sorted(ECHT | GROSS)}, "|", [x[:90] for d, x in s.chronik if x.startswith(("Regierung", "Keine Regierung"))][:1])
for c, name in ((ECHT, "echte Koalition"), (GROSS, "Likud, Union, Kulanu")):
    for f in sorted(c, key=lambda x: -V.SITZE[x]):
        if (c, f) in letzt:
            r, prog, gew, an, res, n, m = letzt[(c, f)]
            print(f"## {name:22} {f:7} Summe {r:6.1f} Grenze {V.grenze(f):5.1f} | Programm {prog:6.1f} | Ressorts {n} Gewicht {gew:4.1f} gegen Anspruch {an:4.1f} macht {res:6.1f} | {m}")
