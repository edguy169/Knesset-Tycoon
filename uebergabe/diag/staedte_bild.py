"""Folgeauftrag zu v22, BK Schritt 3. Je Stadt und Sektor das echte Ergebnis 2015 gegen das Modell, einmal wie im Spiel und einmal als
Wahlabsicht ohne Ausgangswert, Altlast und Bonus für das Amt, dazu die Milieus der Stadt. Zeigt, in welchen Milieus die Union fehlt.
Aufruf: python3 uebergabe/diag/staedte_bild.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from kern import spiel, waehler as W, modell as MM
s = spiel.neues_spiel(0); D = W.M.D; LN = list(W.LN); Z = ("Zionistische Union", "Yesh Atid", "Meretz", "Likud", "Kulanu", "Shas", "Yisrael Beiteinu")
def orte():
    out = {}
    for c, R in MM.STAEDTE.items():
        mix = {m: R["wb"] * D["regionen"][c]["anteile"][m] for m in MM.MIL}; st, _ = W.M.region(mix, ort=c); out[c] = dict(zip(LN, MM.anteile(st)))
    for k, R in MM.SEKTOREN.items():
        mix = {m: R["wb"] * f for m, f in MM.SEKTOR_MIX[k].items()}; st, _ = W.M.region(mix, ort=k); out["Sektor " + k] = dict(zip(LN, MM.anteile(st)))
    return out
W.anteile_land(); A = orte()
v = dict(W.ASC_VERSATZ)
for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
W.AMT_AKTIV[0] = 0; W.anteile_land(asc={L: 0.0 for L in LN}); B = orte(); W.ASC_VERSATZ.update(v); W.AMT_AKTIV[0] = True
print("echt / Spiel / Wahlabsicht ohne alles, in %. Milieus: SZ Säkulares Zentrum, SP Säkulare Peripherie, T Traditionelle, R Russischsprachige")
print(f"{'Ort':26} {'SZ SP  T  R':>12}  " + "  ".join(f"{L[:9]:>14}" for L in Z))
for c in A:
    R = MM.STAEDTE.get(c) or MM.SEKTOREN[c[7:]]; e = dict(zip(LN, MM.anteile(np.array([R[L] for L in LN], float))))
    an = D["regionen"][c]["anteile"] if c in MM.STAEDTE else MM.SEKTOR_MIX[c[7:]]
    mi = " ".join(f"{100 * an.get(m, 0):2.0f}" for m in ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Russischsprachige"))
    print(f"{c[:26]:26} {mi:>12}  " + "  ".join(f"{100 * e[L]:4.0f}/{100 * A[c][L]:4.0f}/{100 * B[c][L]:4.0f}" for L in Z))
