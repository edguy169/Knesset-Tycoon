"""Folgeauftrag zu v56, Punkt 4. Falken des Säkularen Zentrums in der Woche vor der ersten Knessetwahl ab 2019, Wahl je Partei wie
fluegel_probe.py, dazu Gegenproben ohne Bonus für das Amt (AMT_AKTIV 0) und ohne Regierungs- und Spitzenwirkung (AKT aus). Der Stand des
Modells wird nach jeder Probe zurückgesetzt. Nur lesen. Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/falken_cf.py LAUF"""
import os, sys, datetime, json, copy; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]) + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
class _Erst(dict):
    def __setitem__(self, k, v):
        if k not in self: dict.__setitem__(self, k, v)
def grp(p):
    L_ = next((k for k, ps in (getattr(s, "listen", None) or {}).items() if p in ps), p); ps = (getattr(s, "listen", None) or {}).get(L_, [p])
    for name, mem in (("Likud", ("Likud",)), ("Blau-Weiß", ("Partei Gantz", "Yesh Atid")), ("Union", ("Awoda", "Hatnua", "Zionistische Union", "Meretz"))):
        if any(q in ps for q in mem): return name
    return "andere"
def falken():
    R_ = copy.deepcopy(getattr(W.M, "R", None)); MM._FANG[0] = _Erst(); W.anteile_land(); cap = MM._FANG[0]; MM._FANG[0] = None; W.M.R = R_
    m = "Säkulares Zentrum"; FL = W.M.D["fluegel"][m]; fi = next(i for i, f in enumerate(FL) if f["name"] == "Falken"); agg = {}
    for (mm, a), (pw, wts, ps) in cap.items():
        if mm != m: continue
        n = W.M.D["anteile"][m][a]; sl = slice(243 * fi, 243 * (fi + 1))
        for j, p in enumerate(ps): agg[grp(p)] = agg.get(grp(p), 0.0) + n * float(pw[j, sl].sum())
    t = sum(agg.values()) or 1; return {g: round(100 * v / t, 1) for g, v in sorted(agg.items())}
while s.datum < datetime.date(2023, 1, 1):
    spiel.woche(s); t = s.termine.get("knesset")
    if s.datum >= datetime.date(2019, 1, 1) and t and 0 < (t - s.datum).days <= 7: break
out = {"datum": str(s.datum), "regierung_2015": next((x[1][:45] for x in s.chronik if "Regierung" in str(x[1])), ""), "basis": falken()}
a0 = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0; out["ohne_amt"] = falken(); W.AMT_AKTIV[0] = a0
k0 = W.AKT; W.AKT = False; out["ohne_akt"] = falken(); W.AKT = k0
print("##" + json.dumps(out, ensure_ascii=False))
