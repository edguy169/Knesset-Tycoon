"""Folgeauftrag zu v61, Punkt 1 b. Woche der Gründung der Partei Gantz. Eine Woche vor, eine und vier Wochen nach der Gründung Anteile im Land
und je Milieu (Yesh Atid, Partei Gantz, Zionistische Union, Likud, Kulanu, Meretz) mit Gegenproben ohne Neuheitsbonus von Gantz (sein
Ausgangswert 0), ohne Kandidaten, ohne Bindung, ohne Bonus für das Amt, ohne Kerninteressen, alles davon zusammen. Nur lesen.
Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/gruendung62.py SAAT"""
import os, sys, datetime, copy, json; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
MIL = ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Russischsprachige")
GR = {"YA": ("Yesh Atid",), "Gantz": ("Partei Gantz",), "ZU": ("Zionistische Union", "Awoda", "Hatnua"), "Likud": ("Likud",), "Kulanu": ("Kulanu",), "Meretz": ("Meretz",), "YB": ("Yisrael Beiteinu",)}
class _Erst(dict):
    def __setitem__(self, k, v):
        if k not in self: dict.__setitem__(self, k, v)
def gr(p): return next((g for g, ps in GR.items() if p in ps), "andere")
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
def ohne(kand=False, bind=False, amt=False, ki=False, neu=False):
    cp, cc, d0, a0, g0 = W.V.get("cand_p"), W.V.get("cand"), W.P["delta"], W.AMT_AKTIV[0], W.P["gamma"]; v0 = W.ASC_VERSATZ.get("Partei Gantz")
    try:
        if kand: W.V["cand_p"] = 0.0 * cp; W.V["cand"] = 0.0 * cc
        if bind: W.P["delta"] = 0.0
        if amt: W.AMT_AKTIV[0] = 0
        if ki: W.P["gamma"] = 0.0
        if neu and v0 is not None: W.ASC_VERSATZ["Partei Gantz"] = 0.0
        return mess()
    finally:
        W.V["cand_p"] = cp; W.V["cand"] = cc; W.P["delta"] = d0; W.AMT_AKTIV[0] = a0; W.P["gamma"] = g0
        if v0 is not None: W.ASC_VERSATZ["Partei Gantz"] = v0
def runde(tag):
    r = {"tag": tag, "datum": str(s.datum), "basis": mess(), "ohne_neuheit": ohne(neu=True), "ohne_kandidat": ohne(kand=True), "ohne_bindung": ohne(bind=True),
         "ohne_amt": ohne(amt=True), "ohne_kerninteressen": ohne(ki=True), "ohne_neuheit_amt": ohne(neu=True, amt=True), "ohne_alles": ohne(neu=True, kand=True, amt=True, ki=True)}
    r["gantz"] = {"asc": W.ASC_VERSATZ.get("Partei Gantz"), "ziel": MM.ZIELMILIEUS.get("Partei Gantz"), "pos": W.M.D["positionen"].get("Partei Gantz"), "kand": MM.KANDIDATEN.get("Partei Gantz")}
    r["ya_pos"] = W.M.D["positionen"].get("Yesh Atid")
    print("##" + json.dumps(r, ensure_ascii=False, default=str), flush=True)
vor = None; g = None
while s.datum < datetime.date(2026, 1, 1):
    da = "Partei Gantz" in W.PARTEIEN
    if not da: vor = copy.deepcopy(mess())
    if da and g is None:
        g = s.datum; print("##" + json.dumps({"tag": "Woche vor der Gründung", "basis": vor}, ensure_ascii=False), flush=True); runde("Woche der Gründung")
    if g and (s.datum - g).days == 28: runde("4 Wochen danach"); break
    spiel.woche(s)
