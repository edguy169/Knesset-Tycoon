"""Folgeauftrag zu v61, Punkt 1 a. Yesh Atid zwischen den Wahlen. An festen Tagen 2015 bis 2018 Anteile im Land und je Milieu für Yesh Atid,
Zionistische Union (Awoda, Hatnua), Likud, Kulanu, mit Gegenproben ohne Kandidaten, ohne Bindung, ohne Laune, ohne Ausgangswert, ohne
Bonus für das Amt, ohne Kerninteressen. Stand nach jeder Probe zurückgesetzt. Nur lesen.
Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/ya_teile62.py SAAT"""
import os, sys, datetime, copy, json; sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
TAGE = [datetime.date(2015, 4, 20), datetime.date(2016, 6, 27), datetime.date(2017, 6, 26), datetime.date(2018, 6, 25), datetime.date(2018, 12, 24)]
MIL = ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Russischsprachige")
GR = {"YA": ("Yesh Atid",), "ZU": ("Zionistische Union", "Awoda", "Hatnua"), "Likud": ("Likud",), "Kulanu": ("Kulanu",), "YB": ("Yisrael Beiteinu",), "Meretz": ("Meretz",)}
class _Erst(dict):
    def __setitem__(self, k, v):
        if k not in self: dict.__setitem__(self, k, v)
def gr(p):
    return next((g for g, ps in GR.items() if p in ps), "andere")
def mess(asc=None):
    R_ = copy.deepcopy(getattr(W.M, "R", None)); MM._FANG[0] = _Erst(); land, _ = W.anteile_land(asc=asc); cap = MM._FANG[0]; MM._FANG[0] = None; W.M.R = R_
    out = {"Land": {}}
    for L, v in land.items():
        g = next((gr(p) for p in W.LISTEN.get(L, [L]) if gr(p) != "andere"), "andere"); out["Land"][g] = out["Land"].get(g, 0) + 100 * v
    out["Land"] = {g: round(v, 1) for g, v in out["Land"].items() if g != "andere"}
    for m in MIL:
        agg = {}
        for (mm, a), (pw, wts, ps) in cap.items():
            if mm != m: continue
            n = W.M.D["anteile"][m][a]
            for j, p in enumerate(ps): agg[gr(p)] = agg.get(gr(p), 0.0) + n * float(pw[j].sum())
        t = sum(agg.values()) or 1; out[m] = {g: round(100 * v / t, 1) for g, v in agg.items() if g != "andere" and v / t > 0.01}
    return out
def runde():
    r = {"datum": str(s.datum), "basis": mess()}
    cp, cc = W.V.get("cand_p"), W.V.get("cand"); W.V["cand_p"] = 0.0 * cp; W.V["cand"] = 0.0 * cc; r["ohne_kandidat"] = mess(); W.V["cand_p"] = cp; W.V["cand"] = cc
    d0 = W.P["delta"]; W.P["delta"] = 0.0; r["ohne_bindung"] = mess(); W.P["delta"] = d0
    z0 = W.ZUSATZ; W.ZUSATZ = None; r["ohne_laune"] = mess(); W.ZUSATZ = z0
    v0 = dict(W.ASC_VERSATZ); W.ASC_VERSATZ.update({k: 0.0 for k in W.ASC_VERSATZ}); r["ohne_ausgangswert"] = mess(asc={L: 0.0 for L in W.LN}); W.ASC_VERSATZ.clear(); W.ASC_VERSATZ.update(v0)
    a0 = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0; r["ohne_amt"] = mess(); W.AMT_AKTIV[0] = a0
    g0 = W.P["gamma"]; W.P["gamma"] = 0.0; r["ohne_kerninteressen"] = mess(); W.P["gamma"] = g0
    r["asc"] = {p: round(float(W.ASC_VERSATZ.get(p, 0)), 2) for p in ("Yesh Atid", "Awoda", "Hatnua", "Likud", "Kulanu")}
    r["kand"] = {L: (MM.KANDIDATEN.get(L) or ("",))[0:3] for L in W.LN if gr(W.LISTEN[L][0]) in ("YA", "ZU", "Likud")}
    r["amt"] = [(p, round(c, 2)) for p, c in (W.AMT_KAND or [])][:4]; r["amt_aktiv"] = float(W.AMT_AKTIV[0])
    return r
res = []; i = 0
while i < len(TAGE) and s.datum < datetime.date(2019, 1, 7):
    if s.datum >= TAGE[i]:
        res.append(runde()); i += 1
        print("##" + json.dumps(res[-1], ensure_ascii=False, default=str), flush=True)
    spiel.woche(s)
