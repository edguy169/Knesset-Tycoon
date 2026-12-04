import sys, math, itertools; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
import numpy as np
from kern import waehler as W, modell as MM
LN = list(W.LN); NULL = {L: 0.0 for L in LN}; PART = list(MM.PARTEIEN); G = MM.GRUPPEN
def bild():
    W.ASC_VERSATZ.clear(); W.ASC_ZIEL.clear()
    W.anteile_land(asc=NULL); st, _, mil = W.M.land(); v = st / st.sum()
    e = float(((v - MM.ECHT_V) ** 2).sum()) * 1e4
    return v, e, mil
for b, pk, pr in itertools.product((2.6, 6, 12), (80, 50, 35), (60, 40)):
    W.P["beta"] = b; MM.SCHMERZ["kern"].update(prag=pk, prinz=pr); W.V = W.vorb(W.P)
    v, e, mil = bild()
    print(f"b{b} p{pk} pr{pr} Fehler {e:6.1f}", " ".join(f"{L[:5]}{100*x:4.1f}" for L, x in zip(LN, v)), flush=True)
