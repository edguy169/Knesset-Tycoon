"""Beim ersten Ereignis Listen ab einem Datum für alle Paare und Dreier der Mitte den Auslöser und die Summe je Partei.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/listen_mitte.py Startwert ab"""
import sys, os, datetime, itertools; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, listenereignis as LE
B = LE.B; orig = B.ereignis; fertig = []
sd = int(sys.argv[1]); ab = datetime.date(*map(int, sys.argv[2].split("-")))
def er(seed, log=False):
    if not fertig and s.datum >= ab:
        fertig.append(1)
        print(s.datum, "Umfrage", {p: round(v, 1) for p, v in sorted(B.V.items(), key=lambda x: -x[1]) if v >= 1.5})
        gross = max(B.V, key=B.V.get)
        mitte = [p for p in ("Awoda", "Yesh Atid", "Kulanu", "Hatnua", "Meretz", "Partei Gantz", "Partei Barak") if p in B.V and B.V[p] >= 1.0]
        print("Lager untereinander", {(p[:5], q[:5]): B.LAGER[(p, q)] for p in mitte for q in mitte if p < q})
        for n in (2, 3):
            for L in itertools.combinations(mitte, n):
                au = {p: B.ausloeser(p, [q for q in L if q != p]) for p in L}
                if not any(au.values()): continue
                try: su = {p: round(B.summe(p, L, True, [], voll=True), 1) for p in L}
                except Exception as e: su = str(e)[:60]
                v = B.listenstimmen(list(L))[0]
                print("  ", "+".join(L), f"Stimmen {v:.1f}", "Auslöser", au, "Summe", su)
    return orig(seed, log) if not log else orig(seed, log)
B.ereignis = er
s = spiel.neues_spiel(sd)
while s.datum < datetime.date(2020, 6, 1) and not fertig: spiel.woche(s)
