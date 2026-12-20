"""Folgeauftrag zu v60, Punkt 2 c. Wahl des Flügels Nationalliberale je Milieu und Partei in der Woche vor der 1. Knessetwahl ab 2019
(und nach der Startwahl 2015), dazu Zehut im Land. Nur lesen. Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/zehut_probe60.py SAAT"""
import os, sys, datetime, copy; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
def mess(tag):
    R_ = copy.deepcopy(getattr(W.M, "R", None)); l, _ = W.anteile_land(); R = W.M.R
    out = {"tag": tag, "datum": str(s.datum), "Zehut": round(100 * sum(v for L, v in l.items() if "Zehut" in L.split("+")), 2)}
    for m in W.ZEHUT_FL_ANTEIL:
        fl = [f["name"] for f in W.M.D["fluegel"][m]]
        if "Nationalliberale" not in fl: continue
        f = fl.index("Nationalliberale"); agg = {}; tot = 0.0
        for an in MM.ANT:
            g = MM.GRUPPEN.index((m, an)); n = W.M.D["anteile"][m][an]
            for j, p in enumerate(W.PARTEIEN[:R["share_PF"].shape[2]]):
                agg[p] = agg.get(p, 0.0) + n * float(R["share_PF"][g, f, j]); tot += n * float(R["share_PF"][g, f, j])
        out[m] = {p: round(100 * v / tot, 1) for p, v in sorted(agg.items(), key=lambda z: -z[1]) if v / tot >= 0.03}
    W.M.R = R_
    print(out, flush=True)
n = 0
while s.datum < datetime.date(2024, 1, 1):
    t = s.termine.get("knesset")
    if s.datum >= datetime.date(2015, 4, 20) and n == 0: mess("nach der Startwahl"); n = 1
    if s.datum >= datetime.date(2016, 1, 1) and t and 0 < (t - s.datum).days <= 7: mess("Woche vor der 1. Wahl ab 2016"); break
    spiel.woche(s)
