import sys; sys.path.insert(0, ".")
import numpy as np
from kern import waehler as W, modell as MM, spiel
s = spiel.neues_spiel(0)
for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
W.AMT_AKTIV[0] = 0
NULL = {L: 0.0 for L in W.LN}; D = W.M.D; reg = D["regionen"]; P = list(W.PARTEIEN); G = list(MM.GRUPPEN)
gw = np.array([sum(r["wb"] * r["anteile"][m] for r in reg.values()) * D["anteile"][m].get(an, 0.0) * D["beteiligung"][m].get(an, 1.0) for m, an in G])
def bild(t):
    a, _ = W.anteile_land(asc=NULL); sh = W.M.R["share_P"]; st = gw[:, None] * sh
    gi = [g for g, (mm, an) in enumerate(G) if mm == "Traditionelle"]; tt = st[gi].sum()
    tr = {p: 100 * st[gi][:, P.index(p)].sum() / tt for p in ("Likud", "Shas", "Kulanu", "Yesh Atid", "Awoda", "Jüdisches Heim", "Yachad")}
    print("%-58s Land: " % t + " ".join("%s %.1f" % (L[:6], 100 * float(v)) for L, v in a.items() if L in ("Likud", "Shas", "Kulanu", "Zionistische Union", "Yesh Atid", "Jüdisches Heim", "Yachad", "UTJ")) + " | Traditionelle: " + " ".join("%s %.0f" % (p[:6], v) for p, v in tr.items()), flush=True)
print("Shas", W.fl_werte("Traditionelle", "Shas").round(2).tolist(), "Likud", W.fl_werte("Traditionelle", "Likud").round(2).tolist())
bild("Standard")
L0 = W.fl_werte("Traditionelle", "Likud").copy(); S0 = W.fl_werte("Traditionelle", "Shas").copy()
def setz(lik_soz, shas_nat, shas_soz, t):
    L = L0.copy(); S = S0.copy()
    if lik_soz is not None: L[:, 1] = lik_soz
    if shas_nat is not None: S[:, 0] = S0[:, 0] * shas_nat
    if shas_soz is not None: S[:, 1] = shas_soz
    W.fl_setzen("Traditionelle", "Likud", L); W.fl_setzen("Traditionelle", "Shas", S); bild(t)
setz(1.0, None, None, "Likud im Sozialen Flügel 1,0")
setz(1.0, None, 0.65, "dazu Shas im Sozialen Flügel 0,65")
setz(1.0, None, 0.5, "dazu Shas im Sozialen Flügel 0,5")
setz(1.0, 0.75, 0.5, "dazu Shas im Nationalen Flügel mal 0,75")
setz(1.0, 0.5, 0.5, "dazu Shas im Nationalen Flügel mal 0,5")
setz(1.0, 0.5, 0.35, "Shas sozial 0,35, national mal 0,5")
