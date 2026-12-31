"""Eichrunde 1.2, Gegenprobe. Woran verliert eine Partei? Zu Stichtagen wird die Wahl mit je einer Zutat vom Start 2015 oder ohne sie
nachgerechnet. python gegenprobe.py <Startwert> <Partei> <Datum,Datum,…>"""
import os, sys, datetime, copy, warnings
warnings.filterwarnings("ignore")
WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, WURZEL); os.chdir(WURZEL)
import numpy as np
from kern import spiel, waehler as W, wahlneu as WN
saat, P, tage = int(sys.argv[1]), sys.argv[2], [datetime.date.fromisoformat(x) for x in sys.argv[3].split(",")]
LETZT = {}; _r = WN.rechne
def huelle(Q, V):
    if "__probe__" not in W.PARTEIEN: LETZT["x"] = (Q, V)
    return _r(Q, V)
WN.rechne = huelle
s = spiel.neues_spiel(saat); START = None
def anteil(Q, V):
    R = _r(Q, V); g = WN.gewicht_land(); t = np.zeros(len(W.PARTEIEN)); D = W.M.D
    for i, (m, a) in enumerate(W.GRUPPEN): t += g[m] * D["anteile"][m].get(a, 0) * D["beteiligung"][m].get(a, 1) * R["share_P"][i]
    return 100 * t[W.PARTEIEN.index(P)] / t.sum()
B0 = {}
for d in tage:
    while s.datum < d: 
        spiel.woche(s)
        if not B0 and "x" in LETZT: j = W.PARTEIEN.index(P); B0["B"] = np.array(LETZT["x"][0]["fix_B"], float)[:, j].copy()
    if P not in W.PARTEIEN: print(d, "weg"); break
    Q, V = LETZT["x"]; j = W.PARTEIEN.index(P); out = [("jetzt", anteil(Q, V))]
    if len(np.array(Q["fix_B"])[0]) != len(W.PARTEIEN): print(d, "andere Parteien"); continue
    q = copy.deepcopy(Q); b = np.array(q["fix_B"], float); b[:, j] = B0["B"]; q["fix_B"] = b; out.append(("Bindung 2015", anteil(q, V)))
    q = copy.deepcopy(Q); z = np.array(q.get("zusatz"), float) if q.get("zusatz") is not None else np.zeros((len(W.GRUPPEN), len(W.PARTEIEN))); z2 = z.copy(); z2[:, j] = 0; q["zusatz"] = z2; out.append(("Zufriedenheit 0", anteil(q, V)))
    b = np.array(q["fix_B"], float); b[:, j] = B0["B"]; q["fix_B"] = b; out.append(("beides", anteil(q, V)))
    neu = [p for p in W.PARTEIEN if p in W._mm.NEUE_PARTEIEN and p not in W.AUS_PARTEIEN]; alt = set(W.AUS_PARTEIEN); W.AUS_PARTEIEN.update(neu); out.append((f"ohne neue Parteien ({len(neu)})", anteil(Q, V))); W.AUS_PARTEIEN.clear(); W.AUS_PARTEIEN.update(alt)
    pos = dict(W.M.D["positionen"][P]); sp = copy.deepcopy(W.M.D["spannen"]); s0 = getattr(s, "spannen0", None)
    if s0:
        for m in W.MIL:
            for a in "SNRWF": W.M.D["spannen"][m][a] = list(s0[m][a]) + list(sp[m][a][2:])
        out.append(("Spannen vom Start", anteil(Q, V))); W.M.D["spannen"].update(sp)
    L = WN.LEUTE.get(P); c = next((x for x in L if x[4]), None); print(d, P, c and (c[0], round(c[1])), " | ".join(f"{n} {x:.1f}" for n, x in out), flush=True)
