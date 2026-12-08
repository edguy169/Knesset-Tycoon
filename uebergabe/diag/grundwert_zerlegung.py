import sys; sys.path.insert(0, ".")
import numpy as np
from kern import waehler as W, modell as MM, spiel
s = spiel.neues_spiel(0)
for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
W.AMT_AKTIV[0] = 0
NULL = {L: 0.0 for L in W.LN}
def bild(t):
    a, _ = W.anteile_land(asc=NULL)
    print("%-42s" % t, " ".join("%s %.1f" % (L[:7], 100 * float(v)) for L, v in a.items()))
bild("Grundwert")
g0 = W.P["gamma"]; W.P["gamma"] = 0.0; bild("ohne Kerninteressen (gamma 0)"); W.P["gamma"] = g0
e0 = W.P["eta"]; W.P["eta"] = 0.0; bild("ohne Kandidaten (eta 0)"); W.P["eta"] = e0
x0 = W.P.get("xi"); W.P["xi"] = 0.0; bild("ohne xi"); W.P["xi"] = x0
d0 = W.P["delta"]; W.P["delta"] = d0 * 1.5; bild("Bindung mal 1,5 (delta)"); W.P["delta"] = d0
i0 = W.P.get("imp_S"); W.P["imp_S"] = 1.0; bild("Wichtigkeit Sicherheit 1 statt 2"); W.P["imp_S"] = i0
print(W.P.get("lam_rel"), W.P.get("lam_neg"), W.P.get("bel_rel"), {k: W.P[k] for k in ("beta", "gamma", "delta", "eta", "xi")})
