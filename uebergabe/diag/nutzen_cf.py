"""Folgeauftrag zu v57, Punkte 2 bis 5. In der Woche vor der 1. und 3. Knessetwahl ab 2019 Wahl je Milieu nach Parteigruppen, dazu
Gegenproben ohne Bonus für das Amt (AMT_AKTIV 0), ohne Kandidaten (cand und cand_p 0) und ohne Bindung (delta 0). Der Stand des Modells wird nach
jeder Probe zurückgesetzt. Nur lesen. Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/nutzen_cf.py LAUF"""
import os, sys, datetime, json, copy; sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]) + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
MIL = ("Traditionelle", "Säkulare Peripherie", "Russischsprachige", "Säkulares Zentrum", "Ultraorthodoxe")
class _Erst(dict):
    def __setitem__(self, k, v):
        if k not in self: dict.__setitem__(self, k, v)
def gr(p):
    L_ = next((k for k, ps in (getattr(s, "listen", None) or {}).items() if p in ps), p); ps = (getattr(s, "listen", None) or {}).get(L_, [p])
    for name, mem in (("Likud", ("Likud",)), ("Blau-Weiß", ("Partei Gantz", "Yesh Atid")), ("Haredim", ("Shas", "UTJ")), ("YB", ("Yisrael Beiteinu",)), ("rechts", ("Jüdisches Heim", "Tkuma", "Otzma", "Partei Bennett", "Yachad")), ("Kulanu", ("Kulanu",)), ("links", ("Awoda", "Meretz", "Hatnua", "Zionistische Union"))):
        if any(q in ps for q in mem): return name
    return "andere"
def mess():
    R_ = copy.deepcopy(getattr(W.M, "R", None)); MM._FANG[0] = _Erst(); W.anteile_land(); cap = MM._FANG[0]; MM._FANG[0] = None; W.M.R = R_
    out = {}
    for m in MIL:
        agg = {}
        for (mm, a), (pw, wts, ps) in cap.items():
            if mm != m: continue
            n = W.M.D["anteile"][m][a]
            for j, p in enumerate(ps): agg[gr(p)] = agg.get(gr(p), 0.0) + n * float(pw[j].sum())
        t = sum(agg.values()) or 1; out[m] = {g: round(100 * v / t, 1) for g, v in sorted(agg.items()) if v / t > 0.005}
    return out
def runde():
    r = {"datum": str(s.datum), "basis": mess()}
    a0 = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0; r["ohne_amt"] = mess(); W.AMT_AKTIV[0] = a0
    cp, cc = W.V.get("cand_p"), W.V.get("cand"); W.V["cand_p"] = 0.0 * cp; W.V["cand"] = 0.0 * cc; r["ohne_kandidat"] = mess(); W.V["cand_p"] = cp; W.V["cand"] = cc
    d0 = W.P["delta"]; W.P["delta"] = 0.0; r["ohne_bindung"] = mess(); W.P["delta"] = d0
    return r
res = {}; n = 0
while s.datum < datetime.date(2024, 1, 1) and n < 3:
    spiel.woche(s); t = s.termine.get("knesset")
    if s.datum >= datetime.date(2019, 1, 1) and t and 0 < (t - s.datum).days <= 7:
        n += 1
        if n in (1, 3): res[str(n)] = runde()
        while s.termine.get("knesset") == t and s.datum < datetime.date(2024, 1, 1): spiel.woche(s)
print("##" + json.dumps(res, ensure_ascii=False))
