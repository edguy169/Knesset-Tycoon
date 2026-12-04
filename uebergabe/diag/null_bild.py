"""Bild 2015 mit und ohne Ausgangswert, je Milieu und Anteil. Aufruf: python3 uebergabe/diag/null_bild.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from kern import waehler as W, modell as MM
LN = list(W.LN); PART = list(MM.PARTEIEN)
def bild(null, titel):
    if null:
        W.ASC_VERSATZ.clear(); W.ASC_ZIEL.clear(); W.anteile_land(asc={L: 0.0 for L in LN})
    else: W.anteile_land()
    st, bet, mil = W.M.land(); v = st / st.sum()
    print("==", titel, f"Fehler {float(((v - MM.ECHT_V) ** 2).sum()) * 1e4:.0f} Beteiligung {bet:.3f}")
    print(f"{'':16}" + "".join(f"{L[:6]:>7}" for L in LN) + "  Stimmen%")
    print(f"{'echt':16}" + "".join(f"{100*x:7.1f}" for x in MM.ECHT_V))
    print(f"{'Land':16}" + "".join(f"{100*x:7.1f}" for x in v))
    tot = sum(m.sum() for m in mil.values())
    for m in MM.MIL: print(f"{m[:16]:16}" + "".join(f"{100*x:7.1f}" for x in MM.anteile(mil[m])) + f"  {100*mil[m].sum()/tot:5.1f}")
    sp = W.M.R["share_L"]
    for g, (m, a) in enumerate(MM.GRUPPEN): print(f"  {m[:9]:9} {a:5}" + "".join(f"{100*x:7.1f}" for x in sp[g] / max(sp[g].sum(), 1e-9)))
if __name__ == "__main__":
    bild(False, "mit Ausgangswert"); bild(True, "ohne Ausgangswert")
