"""Folgeauftrag zu v21, Punkt 2 b. Startbild 2015 je Milieu, einmal mit Ausgangswert und einmal ohne (ohne Bonus für das Amt), als
Anteil an allen Stimmen in %. Zeigt, wohin die Wähler der Mitte gehen, wenn der Ausgangswert abklingt.
Aufruf: python3 uebergabe/diag/struktur.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from kern import spiel, waehler as W
s = spiel.neues_spiel(0); W.AMT_AKTIV[0] = "amt" in sys.argv   # mit amt zählt der Bonus für das Amt wie im Wahlkampf
ML = ("Zionistische Union", "Yesh Atid", "Meretz")
def bild(asc):
    a, _ = W.anteile_land(asc=asc); R = W.M.R; reg = W.M.D["regionen"]; out = {}; tot = 0.0
    for g, (m, an) in enumerate(W.GRUPPEN):
        x = sum(r["wb"] * r["anteile"][m] for r in reg.values()) * W.M.D["anteile"][m].get(an, 0.0) * W.M.D["beteiligung"][m].get(an, 1.0)
        verf = float(R["verf"][g]) if "verf" in R else 1.0
        for l, L in enumerate(W.LN): out.setdefault(m, {}).setdefault(L, 0.0); out[m][L] += x * float(R["share_L"][g, l])
        tot += x
    return {m: {L: 100 * v / tot for L, v in d.items()} for m, d in out.items()}
A = bild(W.ASC_START)
_v = dict(W.ASC_VERSATZ)
for _p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[_p] = 0.0   # ohne heißt auch ohne Versatz auf der Liste (er gehört zum Ausgangswert der Partei)
B = bild({L: 0.0 for L in W.LN}); W.ASC_VERSATZ.update(_v)
print("Anteil an allen Stimmen in %, mit Ausgangswert / ohne. Mitte-links ist Union, Yesh Atid und Meretz")
print(f"{'Milieu':22} {'Größe':>6} {'Mitte-links':>13}   " + "  ".join(f"{L[:9]:>11}" for L in W.LN))
sa = sb = 0
for m in W.MIL:
    gr = sum(A[m].values()); ma = sum(A[m][L] for L in ML); mb = sum(B[m][L] for L in ML); sa += ma; sb += mb
    print(f"{m[:22]:22} {gr:6.1f} {ma:6.1f}/{mb:<6.1f}   " + "  ".join(f"{A[m][L]:5.1f}/{B[m][L]:<5.1f}" for L in W.LN))
print(f"{'Summe':22} {'':6} {sa:6.1f}/{sb:<6.1f}   " + "  ".join(f"{sum(A[m][L] for m in A):5.1f}/{sum(B[m][L] for m in B):<5.1f}" for L in W.LN))
