"""Zerlegt jede Abstimmung über den Chef einer Partei. Je Gruppe Zustimmung zum Chef und zum Herausforderer mit ihren Teilen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/sturz.py Startwert bis Partei"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, politiker as PO
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-"))); P = sys.argv[3]
s = spiel.neues_spiel(sd); orig = PO.abstimmung
def ab(s_, partei, a, b, rnd, abzug=True):
    r = orig(s_, partei, a, b, rnd, abzug)
    if partei == P and abzug:
        f = PO.FRAKTION_DER_PARTEI.get(partei); bil = max(-15.0, min(15.0, PO._sitz_bilanz(s_, partei)))
        print(s_.datum, f"Chef {a['name']} ({a['typ']}, {a['milieu'][:8]}, {a['anteil'][:5]}) bek {a['bek']:.0f} bel {a['bel']:.0f} Wert {PO.pw(a)/5:.0f} Bilanz {bil:+.0f} | gegen {b['name'][:28]} ({b['typ']}, {b['milieu'][:8]}, {b['anteil'][:5]}) bek {b['bek']:.0f} bel {b['bel']:.0f} Wert {PO.pw(b)/5:.0f} | gewinnt {r}")
        ges = sum(w for _, _, w in PO.gruppen(f)) or 1
        for m, an, w in sorted(PO.gruppen(f), key=lambda x: -x[2])[:9]:
            gg = s_.gruppen_groll.get((f, m, an), 0.0)
            print(f"     {m[:14]:14s} {an:5s} Gewicht {100*w/ges:4.0f} %  Groll {gg:4.0f}  Chef {PO.zustimmung(a, m, an, gg) + bil:5.1f}  Herausforderer {PO.zustimmung(b, m, an, 0, b['typ'] == 'Strippenzieher'):5.1f}")
    return r
PO.abstimmung = ab
while s.datum < bis: spiel.woche(s)
