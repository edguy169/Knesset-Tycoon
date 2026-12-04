import sys, math, itertools; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
import numpy as np
from kern import waehler as W, modell as MM
LN = list(W.LN); NULL = {L: 0.0 for L in LN}; PART = list(MM.PARTEIEN); G = MM.GRUPPEN
def bild(tag):
    W.V = W.vorb(W.P); W.ASC_VERSATZ.clear(); W.ASC_ZIEL.clear()
    W.anteile_land(asc=NULL); st, _, mil = W.M.land(); v = st / st.sum()
    e = float(((v - MM.ECHT_V) ** 2).sum()) * 1e4
    pk = {m[:6]: round(100 * float(MM.anteile(mil[m])[LN.index("Kulanu")]), 0) for m in MM.MIL}
    print(f"{tag:22} Fehler {e:6.1f}", " ".join(f"{L[:5]}{100*x:4.1f}" for L, x in zip(LN, v)), "Kulanu je Milieu", pk, flush=True)
d0 = W.P["delta"]
for d in (0.9, 1.5, 2.5, 4.0):
    W.P["delta"] = d; bild(f"delta {d}")
W.P["delta"] = d0
l0 = dict(MM.LAGE)
for lp in (0.35, 0.5):
    MM.LAGE["prag"] = lp; MM._GEO.clear(); bild(f"Lage prag {lp}")
MM.LAGE.update(l0); MM._GEO.clear()
e0 = W.P["eta"]
for e in (0.0, 1.0):
    W.P["eta"] = e; bild(f"eta {e}")
