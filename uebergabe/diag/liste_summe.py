"""Diagnose (Folgeauftrag zu v11, Punkt 1 D). Summe von Arbeitspartei und Hatnua für die alte gemeinsame Liste beim Ereignis Listen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/liste_summe.py LAUF"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel, listenereignis as LE, politiker as PO
B = LE.B; alt = B.summe; gesehen = set(); s = spiel.neues_spiel(int(sys.argv[1]))
def su(p, L, fraktion, listen_rest, spitze=None, voll=False):
    r = alt(p, L, fraktion, listen_rest, spitze, voll)
    if p in ("Awoda", "Hatnua") and set(L) == {"Awoda", "Hatnua"} and (p, voll) not in gesehen and not voll:
        gesehen.add((p, voll)); P = B.P
        allein, _ = B.sitze([[x] for x in P if x not in L] + [[x] for x in L]); mit, st = B.sitze([[x] for x in P if x not in L] + [list(L)])
        ges, eig = B.listenstimmen(L); sk = B.SCHL_AKTIV.get(tuple(sorted(L)))
        ant = sk[p] if sk and p in sk else eig[p] / sum(eig.values())
        ch = PO.chef(s, p)
        print(f"## {s.datum} {p} Chef {ch['name'] if ch else None} ({B.CH[p]['typ']}) Summe {r:.1f} | eigene Umfrage % {B.V[p]:.1f} | allein Sitze {allein[(p,)]} Chance zu scheitern {B.pfall(B.V[p], p):.2f} | Liste Sitze {mit[tuple(L)]} Stimmen % {ges:.1f} (getrennt zusammen {sum(B.V[x] for x in L):.1f}) | Anteil nach altem Schlüssel {ant:.2f}, nach Stimmen {eig[p] / sum(eig.values()):.2f} | Zeile Sitze {(mit[tuple(L)] * ant - allein[(p,)]) * 5 * B.tg(p, 2):.1f} | Verdruss alt {B._verdruss_faktor(list(L)):.3f} getrennt {B._verdruss_faktor([p]):.3f} | Spitze {max(L, key=lambda x: B.V[x])}")
    return r
B.summe = su
while s.datum < datetime.date(2019, 2, 1): spiel.woche(s)
print("##", [(str(d), x[:120]) for d, x in s.chronik if x.startswith("Knessetwahl") or "Liste" in x and ("Awoda" in x or "Hatnua" in x or "Union" in x)][-6:])
