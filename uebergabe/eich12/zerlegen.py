"""Eichrunde 1.2, ein Lauf mit Zerlegung. Schreibt jedes halbe Jahr für ausgewählte Parteien Anteil, Bindung, Kopf und die Teile der
Zufriedenheit je Milieu. python zerlegen.py <Startwert> <Zieldatei> <Partei,Partei> [Ende]"""
import json, os, sys, datetime, warnings
warnings.filterwarnings("ignore")
WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, WURZEL); os.chdir(WURZEL)
saat, ziel, wer = int(sys.argv[1]), sys.argv[2], sys.argv[3].split(","); ende = datetime.date.fromisoformat(sys.argv[4] if len(sys.argv) > 4 else "2027-12-31")
import numpy as np
from kern import spiel, waehler as W, milieus as MI, themen as TH, politiker as PO, wahlneu as WN
TEIL = {}
def huelle(mod, n):
    f = getattr(mod, n)
    def g(s, *a, **k): z = f(s, *a, **k); TEIL[n] = z; return z
    setattr(mod, n, g)
for n in ("koalitionsaerger", "gespraech_aerger", "ressort_haftung", "koalitionserwartung", "regionales_personal"): huelle(MI, n)
huelle(TH, "nutzen")
s = spiel.neues_spiel(saat); aus = []; w = 0
def schnitt(Z, m, j):
    an = W.M.D["anteile"][m]; gs = [g for g, x in enumerate(W.GRUPPEN) if x[0] == m]; t = sum(an.get(W.GRUPPEN[g][1], 0.0) for g in gs) or 1.0
    return float(sum(an.get(W.GRUPPEN[g][1], 0.0) * Z[g, j] for g in gs) / t)
while s.datum < ende:
    spiel.woche(s); w += 1
    if w % 26: continue
    R = W.M.R; e = {"datum": str(s.datum), "koal": list(s.regierung.get("koalition") or ()), "partei": {}}
    for p in wer:
        if p not in W.PARTEIEN or p in W.AUS_PARTEIEN: continue
        j = W.PARTEIEN.index(p); c = PO.chef(s, p); d = {"typ": WN.typ(p), "chef": [c["name"], round(c["bek"])] if c else None, "pos": {a: round(float(W.M.D["positionen"][p][a])) for a in W.ACH}, "mitglieder": 0, "milieu": {}}
        for m in W.MIL:
            gs = [g for g, x in enumerate(W.GRUPPEN) if x[0] == m]
            x = {"anteil": round(100 * schnitt(R["share_P"], m, j), 1), "bind": round(float(np.mean(W.fl_werte(m, p))), 3), "bel": round(WN.beliebtheit(c, m)) if c else None,
                 "summe": round(schnitt(W.ZUSATZ, m, j), 2) if W.ZUSATZ is not None and W.ZUSATZ.shape[1] == len(W.PARTEIEN) else None}
            rest = x["summe"] or 0.0
            for n, Z in TEIL.items():
                if getattr(Z, "shape", (0, 0))[-1] == len(W.PARTEIEN): v = schnitt(Z, m, j); x[n] = round(v, 2); rest -= v
            x["laune_reize"] = round(rest, 2); d["milieu"][m] = x
        d["leute"] = sorted([(q[0], round(q[1])) for q in WN.LEUTE.get(p, []) if q[1] > 25], key=lambda q: -q[1])[:8]
        e["partei"][p] = d
    e["umfrage"] = {L: n for L, n in s.umfragen[-1][1].items() if n} if s.umfragen else {}
    aus.append(e); json.dump(aus, open(ziel, "w"), ensure_ascii=False)
