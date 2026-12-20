"""Folgeauftrag zu v60, Punkt 1. Wohin gehen die Wähler von Yesh Atid nach der Gründung der Partei Gantz. Gemessen an drei Zeitpunkten
(Woche vor der Gründung, 4 Wochen danach, Woche vor dem Ereignis Listen der ersten Wahl der Partei Gantz) die Anteile im Land und je
Milieu, dazu Gegenproben ohne Ausgangswert der Partei Gantz (Neuheitsbonus), ohne Bonus für das Amt, ohne Kandidaten und ohne Bindung.
Der Stand des Modells wird nach jeder Probe zurückgesetzt. Nur lesen. Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/gy_probe60.py SAAT"""
import os, sys, datetime, json, copy; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
MIL = ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Russischsprachige")
WER = ("Yesh Atid", "Partei Gantz", "Likud", "Awoda", "Zionistische Union", "Meretz", "Kulanu", "Yisrael Beiteinu", "Hatnua")
class _Erst(dict):
    def __setitem__(self, k, v):
        if k not in self: dict.__setitem__(self, k, v)
def name(p):
    L_ = next((k for k, ps in (getattr(s, "listen", None) or {}).items() if p in ps), p)
    return p if p in WER else "andere"
def mess(asc=None):
    R_ = copy.deepcopy(getattr(W.M, "R", None)); MM._FANG[0] = _Erst(); land, _ = W.anteile_land(asc=asc); cap = MM._FANG[0]; MM._FANG[0] = None; W.M.R = R_
    out = {"Land": {}}
    for L, v in land.items():
        for p in (W.LISTEN.get(L) if hasattr(W, "LISTEN") and L in W.LISTEN else [L]): pass
        out["Land"][L] = round(100 * v, 1)
    out["Land"] = {k: v for k, v in sorted(out["Land"].items(), key=lambda z: -z[1]) if v >= 1.0 or "Yesh" in k or "Gantz" in k}
    for m in MIL:
        agg = {}
        for (mm, a), (pw, wts, ps) in cap.items():
            if mm != m: continue
            n = W.M.D["anteile"][m][a]
            for j, p in enumerate(ps): agg[name(p)] = agg.get(name(p), 0.0) + n * float(pw[j].sum())
        t = sum(agg.values()) or 1; out[m] = {g: round(100 * v / t, 1) for g, v in sorted(agg.items(), key=lambda z: -z[1]) if v / t > 0.01}
    return out
def runde(tag):
    r = {"datum": str(s.datum), "tag": tag, "basis": mess()}
    a = dict(W.ASC_AKTUELL or W.ASC_START)
    g = [L for L in a if "Partei Gantz" in L.split("+")]
    r["asc"] = {L: round(a[L], 2) for L in a if "Gantz" in L or "Yesh" in L}
    if g:
        a0 = dict(a)
        for L in g: a0[L] = 0.0
        r["ohne_asc_gantz"] = mess(asc=a0)
    a0_ = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0; r["ohne_amt"] = mess(); W.AMT_AKTIV[0] = a0_
    cp, cc = W.V.get("cand_p"), W.V.get("cand"); W.V["cand_p"] = 0.0 * cp; W.V["cand"] = 0.0 * cc; r["ohne_kandidat"] = mess(); W.V["cand_p"] = cp; W.V["cand"] = cc
    d0 = W.P["delta"]; W.P["delta"] = 0.0; r["ohne_bindung"] = mess(); W.P["delta"] = d0
    return r
res = []; gegr = None; vor = None
while s.datum < datetime.date(2026, 1, 1):
    da = "Partei Gantz" in W.PARTEIEN
    if not da: vor = s.datum
    if not da and s.datum >= datetime.date(2016, 1, 1) and not res: pass
    t = s.termine.get("knesset")
    if da and gegr is None:
        gegr = s.datum
    if da and gegr and (s.datum - gegr).days == 28: res.append(runde("4 Wochen nach der Gründung"))
    if da and t and 49 < (t - s.datum).days <= 56: res.append(runde("Woche vor dem Ereignis Listen")); break
    if not da and t is None: pass
    spiel.woche(s)
print("##" + json.dumps({"gegruendet": str(gegr), "res": res}, ensure_ascii=False))
