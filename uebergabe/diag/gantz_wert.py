"""Woraus besteht der Wert einer Partei Gantz bei den Wählern Ende 2018, gegen Arbeitspartei und Yesh Atid, je Gruppe im Säkularen Zentrum
und in der Peripherie. Probeumfrage des Spiels, die Teile des Nutzens werden während der Probe abgegriffen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/gantz_wert.py Startwert [Bekanntheit]"""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, politiker as PO
import kern.modell as MM
D = datetime.date
s = spiel.neues_spiel(int(sys.argv[1]))
g_ = next(p for p in s.politiker if p["name"] == "Benny Gantz")
while s.datum < D(2018, 12, 3): spiel.woche(s)
bek = float(sys.argv[2]) if len(sys.argv) > 2 else g_["bek"]
print("Stand", s.datum, "Gantz Partei", g_.get("partei"), "Bekanntheit", g_["bek"], "gerechnet mit", bek, "Beliebtheit", round(g_["bel"]))
ls_ = {L: list(ps) for L, ps in s.listen.items()}; fang = {}; alt_ant = W.anteile_land
def ant(*a, **k):
    r = alt_ant(*a, **k)
    if "__probe__" in W.PARTEIEN and "V" not in fang:
        fang["V"] = {k_: (np.array(v) if isinstance(v, np.ndarray) else v) for k_, v in W.V.items()}; fang["R"] = {k_: np.array(v) for k_, v in W.M.R.items() if isinstance(v, np.ndarray)}
        fang["P"] = list(W.PARTEIEN); fang["PL"] = np.array(MM.P_LISTE); fang["a"] = dict(r[0]); fang["Z"] = None if W.ZUSATZ is None else np.array(W.ZUSATZ); fang["delta"] = W.P["delta"]
    return r
W.anteile_land = ant
try: sitze = W.probeumfrage(g_["pos"], PO.ziele_aus_chef(g_), (g_["name"], bek, g_["bel"], g_["milieu"]), None, (), ls_)
finally: W.anteile_land = alt_ant
V, R, PP = fang["V"], fang["R"], fang["P"]; f = 120 * (1 - W.ANDERE_ANTEIL)
print("Probeumfrage", round(sitze, 1), "Sitze | größte:", sorted(((round(f * v, 1), L) for L, v in fang["a"].items()), reverse=True)[:6])
for m in ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle"):
    for an in MM.ANT:
        g = MM.GRUPPEN.index((m, an)); out = []
        for p in ("__probe__", "Awoda", "Yesh Atid", "Kulanu", "Likud"):
            if p not in PP: continue
            j = PP.index(p); l = fang["PL"][j]
            cp = float(np.asarray(V["cand_p"])[g, j]) if np.ndim(V.get("cand_p", 0.0)) == 2 else 0.0
            out.append(f"{'Gantz' if p == '__probe__' else p[:6]} Nähe {float((V['issue'][g, j] * V['wts'][g]).sum()):+.2f} Bind {fang['delta'] * float(R['B'][g, j]) / 100:+.2f} Kand {float(V['cand'][g, l]) + cp:+.2f} zul {float((V['ok'][g, j] * V['wts'][g]).sum()):.2f} = {100 * float(R['share_P'][g, j]):.0f} %")
        print("  ", m[:12], an, " | ".join(out))
