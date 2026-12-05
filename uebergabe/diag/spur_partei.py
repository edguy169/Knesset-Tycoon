"""Spur einer Partei im laufenden Spiel. Je Monat Wahlabsicht, Laune ihres größten Milieus, Koalitionsärger und die
Meldungen, in denen sie vorkommt. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/spur_partei.py Startwert von bis Partei"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, listenereignis as LE, waehler as W, milieus as MI
sd = int(sys.argv[1]); von, bis = (datetime.date(*map(int, x.split("-"))) for x in sys.argv[2:4]); P = sys.argv[4]
s = spiel.neues_spiel(sd); alt = s.melde; M = []
def melde(t, *a, **k):
    if s.datum >= von and (P in t or "Regierung" in t or "Knessetwahl" in t or "Unruhen" in t): M.append(t[:150])
    return alt(t, *a, **k)
s.melde = melde; n = 0
while s.datum < bis:
    spiel.woche(s)
    if s.datum < von: continue
    n += 1
    if n % 4 == 0 or M:
        V = LE.partei_anteile(s); L = MI.laune(s); j = W.PARTEIEN.index(P) if P in W.PARTEIEN else None
        ka = MI.koalitionsaerger(s)
        g = [i for i, (m, a) in enumerate(W.GRUPPEN) if m == "Traditionelle"]
        print(s.datum, f"{P} {V.get(P, 0):5.1f} | Laune Trad {L[('Traditionelle','prag')]:.0f}/{L[('Traditionelle','prinz')]:.0f}/{L[('Traditionelle','kompr')]:.0f} | Koalitionsärger {'' if j is None else ' '.join(f'{ka[i, j]:.2f}' for i in g)} | Koalition {'+'.join(s.regierung.get('koalition') or ())}")
        for t in M: print("      ", t)
        M.clear()
