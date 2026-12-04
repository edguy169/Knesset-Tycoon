"""Zerlegung des Nutzens im Startbild 2015 (ohne Spiel). Aufruf: python3 uebergabe/diag/zerlege.py Milieu [null]
Zeigt je Anteil und Partei die Teile des Nutzens, den Anteil der Punkte in Reichweite (ok) und den Stimmenanteil."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from kern import waehler as W, modell as MM
def zerlege(mil, null=False, nur=None):
    CAP = {}
    orig = W.M.gleichgewicht
    def cap(Q, V, *a, **k):
        if "Q" not in CAP: CAP["Q"], CAP["V"] = Q, V
        return orig(Q, V, *a, **k)
    W.M.gleichgewicht = cap
    try:
        if null: W.ASC_VERSATZ.clear(); W.ASC_ZIEL.clear(); W.anteile_land(asc={L: 0.0 for L in W.LN})
        else: W.anteile_land()
    finally: W.M.gleichgewicht = orig
    Q, V = CAP["Q"], CAP["V"]; G, Pn = len(MM.GRUPPEN), len(MM.PARTEIEN); sp = W.M.R["share_P"]
    def g_(k):
        x = Q.get(k)
        if x is None: return np.zeros((G, Pn))
        x = np.array(x); return np.broadcast_to(x[None, :] if x.ndim == 1 else x, (G, Pn))
    B = np.array(Q["fix_B"])
    for g, (m, a) in enumerate(MM.GRUPPEN):
        if m != mil: continue
        print(f"-- {m} {a} tau {V['tau'][g]}")
        for j, p in enumerate(MM.PARTEIEN):
            if nur and p not in nur: continue
            if sp[g, j] < 0.01 and not nur: continue
            L = W.LN[MM.P_LISTE[j]]; l = W.LN.index(L); w = V["wts"][g]; ok = V["ok"][g, j]
            iss = float((V["issue"][g, j] * w * ok).sum() / max(1e-9, (w * ok).sum()))
            c = dict(pos=iss, ki=Q["gamma"] * V["ki"][g, j], bind=Q["delta"] * B[g, j] / 100, neg=Q.get("lam_neg", 0) * min(V["rel"][g, j], 0),
                     laune=g_("zusatz")[g, j], wk=g_("wk")[g, j], wirk=g_("wirk")[g, j], vers=g_("asc_versatz")[g, j],
                     teil=g_("teilung")[g, j] / V["tau"][g], kand=V["cand"][g, l] + V["cand_p"][g, j], asc=Q.get("asc", {}).get(L, 0.0))
            print(f"  {p[:14]:14} {100*sp[g, j]:5.1f}% ok {float((w*ok).sum()):.2f} " + " ".join(f"{k} {v:+.2f}" for k, v in c.items()) + f" SUM {sum(c.values()):+.2f}")
if __name__ == "__main__":
    zerlege(sys.argv[1], null=len(sys.argv) > 2 and sys.argv[2] == "null", nur=sys.argv[3].split(",") if len(sys.argv) > 3 else None)
