"""Wer bringt das Auflösungsgesetz ein und warum. Je Auflösung der Zeitraum, der Einbringer, ob er in der Regierung sitzt, die Sitze
der Regierung und die Fraktionen mit Anreiz über 10 (Anreiz, Sitze jetzt, Sitze laut Umfrage).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/aufloesung.py Startwert"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, koalition as KO
alt = KO._aufloesung; E = []
def neu(s, von, *a, **k):
    sz = KO.sitze_f(s); koal = s.regierung.get("koalition") or ()
    poll = {}
    for L, n in s.umfragen[-1][1].items():
        f = KO.FRAKTION_DER_LISTE.get(L)
        if f: poll[f] = poll.get(f, 0) + n
    w = sorted(((round(a_), f, sz.get(f, 0), poll.get(f, 0), f in koal) for f, a_ in (s.anreiz or {}).items() if a_ > 10 and sz.get(f, 0)), reverse=True)
    E.append((str(s.datum), von, von in koal, sum(sz.get(x, 0) for x in koal), len(koal), w))
    return alt(s, von, *a, **k)
KO._aufloesung = neu
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2026, 12, 28): spiel.woche(s)
for e in E: print(e[0], "von", e[1], "(Regierung)" if e[2] else "(Opposition)", "Regierung hat", e[3], "Sitze,", e[4], "Fraktionen | will:", [(a, f, f"{n} auf {p}", "Reg" if k else "Opp") for a, f, n, p, k in e[5]])
