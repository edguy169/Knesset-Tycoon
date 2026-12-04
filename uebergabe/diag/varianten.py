"""Varianten im Bild ohne Ausgangswert vergleichen. Jede Variante ist eine Funktion, die Schalter setzt."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np, copy
from kern import waehler as W, modell as MM
LN = list(W.LN)
REL0 = copy.deepcopy(MM.REL_MIL)
def amt_an():
    from kern import wahl
    ziel = {L: MM.ECHT_STIMMEN[L] / sum(MM.ECHT_STIMMEN.values()) for L in LN}
    W.amt_setzen(wahl.knessetwahl(ziel, W.ANDERE_ANTEIL, []), W._START_LISTEN)
def bild(tag, zeigen=()):
    W.V = W.vorb(W.P); W.ASC_VERSATZ.clear(); W.ASC_ZIEL.clear()
    W.anteile_land(asc={L: 0.0 for L in LN}); st, _, mil = W.M.land(); v = st / st.sum()
    e = float(((v - MM.ECHT_V) ** 2).sum()) * 1e4
    print(f"{tag:28} Fehler {e:6.1f} " + " ".join(f"{L[:4]}{100*x:5.1f}" for L, x in zip(LN, v)), flush=True)
    for m in zeigen: print(f"    {m[:14]:14} " + " ".join(f"{L[:4]}{100*x:5.1f}" for L, x in zip(LN, MM.anteile(mil[m]))))
    return e, v, mil
if __name__ == "__main__":
    print(f"{'echt':28}               " + " ".join(f"{L[:4]}{100*x:5.1f}" for L, x in zip(LN, MM.ECHT_V)))
    Z = ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Russischsprachige")
    MM.W_MITTE[0] = False; bild("alt", Z)
    MM.W_MITTE[0] = True; bild("W Mitte", Z)
    for m in MM.MIL: MM.REL_MIL[m][m] = 2.0
    bild("W Mitte, eigenes Milieu 2", Z)
    MM.W_MITTE[0] = False; bild("nur eigenes Milieu 2")
    MM.W_MITTE[0] = True; amt_an(); bild("beides plus Amt", Z)
    for m in MM.MIL: MM.REL_MIL[m][m] = 0.0
    bild("W Mitte plus Amt")
