"""Streuung durch den Zufall am Wahltag je Liste und je Wurf (Liste, Beteiligung, Achse Sicherheit). Stand kurz vor der Wahl 2015,
die Wahl wird je Variante 150 mal gezählt, ohne das Spiel weiterzuführen. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/wahltag_wuerfe.py Startwert"""
import sys, os, datetime, statistics as st
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2015, 3, 9): spiel.woche(s)
listen = {L: list(ps) for L, ps in W._START_LISTEN.items()}
def lauf(aus, n=150):
    alt = set(spiel.AUS); spiel.AUS.update(aus); R = {}
    try:
        for _ in range(n):
            a, _b = spiel._wahltag(s, listen)
            for L, v in a.items(): R.setdefault(L, []).append(100 * v * (1 - W.ANDERE_ANTEIL))
    finally: spiel.AUS.clear(); spiel.AUS.update(alt)
    return R
V = {"alle drei Würfe": (), "nur Liste (0,1 auf den Nutzen)": ("wt_bet", "wt_sich"), "nur Beteiligung (5 % je Milieu)": ("wt_liste", "wt_sich"), "nur Achse Sicherheit (5 Punkte)": ("wt_liste", "wt_bet")}
E = {k: lauf(a) for k, a in V.items()}
namen = sorted(E["alle drei Würfe"], key=lambda L: -st.mean(E["alle drei Würfe"][L]))
print(f"{'Liste':22s} {'Mittel':>6s} " + " ".join(f"{k[:24]:>24s}" for k in V))
for L in namen: print(f"{L[:22]:22s} {st.mean(E['alle drei Würfe'][L]):6.2f} " + " ".join(f"{st.pstdev(E[k][L]):24.2f}" for k in V))
