"""Zählt, wie oft der Auslöser Platz 1 beim Ereignis Listen überhaupt greift (auch wenn die Liste dann nicht zustande kommt), und
zeigt für diese Fälle die Summen der Beteiligten. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/platz1_zaehlen.py Startwert"""
import sys, os, datetime, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, listenereignis as LE
B = LE.B; alt = B.ausloeser; C = collections.Counter(); F = {}
def neu(p, partner):
    r = alt(p, partner); C[str(r)] += 1
    if r == "Platz 1":
        L = tuple(sorted([p] + list(partner), key=lambda x: -B.V[x]))
        if L not in F: F[L] = {x: (round(B.V[x], 1), B.CH[x]["typ"], round(B.summe(x, L, True, None), 1), round(B.summe(x, L, True, None, voll=True), 1)) for x in L}
    return r
B.ausloeser = neu
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2022, 12, 1): spiel.woche(s)
print(dict(C))
for L, d in list(F.items())[:8]: print("+".join(L), d)
