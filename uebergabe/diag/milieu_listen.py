import sys; sys.path.insert(0, ".")
import numpy as np
from kern import waehler as W, modell as MM
def tab(asc, titel):
    W.anteile_land(asc=asc); R = W.M.R; D = W.M.D; reg = D["regionen"]; print(titel)
    print(f"{'Milieu':20} {'Größe':>5} " + " ".join(f"{L[:6]:>6}" for L in W.LN))
    for m in MM.MIL:
        v = np.zeros(len(W.LN)); tot = 0
        for g, (mm, an) in enumerate(W.GRUPPEN):
            if mm != m: continue
            x = sum(r["wb"] * r["anteile"][m] for r in reg.values()) * D["anteile"][m].get(an, 0.0) * D["beteiligung"][m].get(an, 1.0)
            v += x * np.array(R["share_L"][g], float); tot += x
        print(f"{m[:20]:20} {tot:5.2f} " + " ".join(f"{100 * y / tot:6.1f}" for y in v))
v = dict(W.ASC_VERSATZ)
for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
W.AMT_AKTIV[0] = 0; tab({L: 0.0 for L in W.LN}, "Wahlabsicht ohne Ausgangswert und ohne Bonus, Anteil im Milieu in %"); W.ASC_VERSATZ.update(v); W.AMT_AKTIV[0] = True; tab(W.ASC_START, "mit Ausgangswert")
