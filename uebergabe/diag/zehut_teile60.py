"""Folgeauftrag zu v60, Punkt 2. Flügel Nationalliberale nach der Startwahl, Wahl je Milieu mit Gegenproben ohne Kandidaten, ohne Bindung
und ohne Bonus für das Amt. Nur lesen. Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/zehut_teile60.py SAAT"""
import os, sys, datetime, copy; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
def mess():
    R_ = copy.deepcopy(getattr(W.M, "R", None)); l, _ = W.anteile_land(); R = W.M.R
    out = {"Zehut": round(100 * sum(v for L, v in l.items() if "Zehut" in L.split("+")), 2)}
    for m in W.ZEHUT_FL_ANTEIL:
        fl = [f["name"] for f in W.M.D["fluegel"][m]]
        if "Nationalliberale" not in fl: continue
        f = fl.index("Nationalliberale"); agg = {}; tot = 0.0
        for an in MM.ANT:
            g = MM.GRUPPEN.index((m, an)); n = W.M.D["anteile"][m][an]
            for j, p in enumerate(W.PARTEIEN[:R["share_PF"].shape[2]]):
                agg[p] = agg.get(p, 0.0) + n * float(R["share_PF"][g, f, j]); tot += n * float(R["share_PF"][g, f, j])
        out[m] = {p[:6]: round(100 * v / tot) for p, v in sorted(agg.items(), key=lambda z: -z[1]) if v / tot >= 0.05}
    W.M.R = R_
    return out
while s.datum < datetime.date(2015, 4, 20): spiel.woche(s)
print("basis", mess())
cp, cc = W.V.get("cand_p"), W.V.get("cand"); W.V["cand_p"] = 0.0 * cp; W.V["cand"] = 0.0 * cc; print("ohne Kandidat", mess()); W.V["cand_p"] = cp; W.V["cand"] = cc
d0 = W.P["delta"]; W.P["delta"] = 0.0; print("ohne Bindung", mess()); W.P["delta"] = d0
a0 = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0; print("ohne Amt", mess()); W.AMT_AKTIV[0] = a0
print("Kandidat Zehut", MM.KANDIDATEN.get("Zehut"))
# Gegenprobe Zielmilieus, Zehut mit den Milieus, aus denen nach dem Doc seine Stimmen kommen (Russischsprachige, Peripherie, Traditionelle)
z0 = list(MM.ZIELMILIEUS.get("Zehut", []))
MM.ZIELMILIEUS["Zehut"] = sorted(set(z0) | {"Russischsprachige", "Säkulare Peripherie", "Traditionelle"}); W.setze_listen({L: list(ps) for L, ps in W.LISTEN.items()})
print("Zielmilieus vorher", z0, "Probe", MM.ZIELMILIEUS["Zehut"], mess())
MM.ZIELMILIEUS["Zehut"] = z0; W.setze_listen({L: list(ps) for L, ps in W.LISTEN.items()})
# Gegenprobe ohne Kerninteressen (gamma 0) und ohne Verhältnis der Milieus (lam_rel 0)
g0 = W.P["gamma"]; W.P["gamma"] = 0.0; print("ohne Kerninteressen", mess()); W.P["gamma"] = g0
l0 = W.P.get("lam_rel", 0.0); W.P["lam_rel"] = 0.0; print("ohne Verhältnis der Milieus", mess()); W.P["lam_rel"] = l0
