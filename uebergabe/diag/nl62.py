"""Folgeauftrag zu v61, Punkt 2 a. Flügel Nationalliberale nach der Startwahl (20. April 2015), je Milieu und Anteil die Wahl im Flügel
(Zehut, Yisrael Beiteinu, Likud, Jüdisches Heim) und die Bindung je Partei in den Zellen des Flügels (Anteil an der Obergrenze mal 100),
mit Gegenproben einzeln und zusammen (ohne Bindung, ohne Wirksamkeit, ohne Kerninteressen, ohne Kandidaten). Nur lesen.
Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/nl62.py SAAT"""
import os, sys, datetime, copy; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2015, 4, 20): spiel.woche(s)
PP = ("Zehut", "Yisrael Beiteinu", "Likud", "Jüdisches Heim", "Yesh Atid")
K = {"Zehut": "Zehut", "Yisrael Beiteinu": "YB", "Likud": "Likud", "Jüdisches Heim": "JH", "Yesh Atid": "YA"}
def mess():
    R_ = copy.deepcopy(getattr(W.M, "R", None)); l, _ = W.anteile_land(); R = W.M.R; out = {}
    for m in W.ZEHUT_FL_ANTEIL:
        fl = [f["name"] for f in W.M.D["fluegel"][m]]; f = fl.index("Nationalliberale")
        for an in MM.ANT:
            g = MM.GRUPPEN.index((m, an)); tot = float(R["share_PF"][g, f, :].sum()) or 1
            out[(m, an)] = {K[p]: round(100 * float(R["share_PF"][g, f, W.PARTEIEN.index(p)]) / tot) for p in PP if p in W.PARTEIEN}
    out["Zehut Land"] = round(100 * sum(v for L, v in l.items() if "Zehut" in L.split("+")), 2)
    W.M.R = R_; return out
def ohne(bind=False, wirk=False, ki=False, kand=False):
    cp, cc, d0, g0, w0 = W.V.get("cand_p"), W.V.get("cand"), W.P["delta"], W.P["gamma"], dict(W.WIRK)
    try:
        if kand: W.V["cand_p"] = 0.0 * cp; W.V["cand"] = 0.0 * cc
        if bind: W.P["delta"] = 0.0
        if ki: W.P["gamma"] = 0.0
        if wirk: W.WIRK.clear()
        return mess()
    finally:
        W.V["cand_p"] = cp; W.V["cand"] = cc; W.P["delta"] = d0; W.P["gamma"] = g0; W.WIRK.clear(); W.WIRK.update(w0)
P = {"alles an": ohne(), "ohne Bindung": ohne(bind=True), "ohne Wirksamkeit": ohne(wirk=True), "ohne Kerninteressen": ohne(ki=True), "ohne Kandidaten": ohne(kand=True),
     "ohne Bindung, Wirksamkeit, Kerninteressen": ohne(bind=True, wirk=True, ki=True)}
print("Zehut im Land", {k: v["Zehut Land"] for k, v in P.items()}, "Wirksamkeit", {K[p]: round(W.WIRK.get(p, 0), 2) for p in PP})
for m in W.ZEHUT_FL_ANTEIL:
    fl = [f["name"] for f in W.M.D["fluegel"][m]]; f = fl.index("Nationalliberale")
    for ai, an in enumerate(MM.ANT):
        b = {K[p]: round(100 * float(W.fl_werte(m, p)[ai, f]), 1) for p in PP if (m, p) in W.PAARE}
        print(f"{m} {an} | Bindung {b}")
        for k, v in P.items(): print(f"      {k:42} {v[(m, an)]}")
