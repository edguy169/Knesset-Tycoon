"""Messskript zum Bericht v25 (Folgeauftrag zu v24, Punkt D1). Nähe (Sachfragen) der Milieus zu ausgewählten Parteien je Achse am
Starttag, Beitrag jeder Achse mit Gewicht, im Mittel über die Stützstellen jedes Flügels (dieselbe Rechnung wie kern/modell.py
_geometrie, hier je Achse getrennt ausgegeben). Negativ heißt fern. Nur lesen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/naehe_achsen.py [Milieu ...]"""
import sys; sys.path.insert(0, ".")
import numpy as np
from kern import spiel as _sp, waehler as W, modell as MM
_s = _sp.neues_spiel(0)
M = W.M; D = M.D; P_ = W.P
MIL_ = sys.argv[1:] or ["Säkulare Peripherie", "Traditionelle"]
PART = ["Likud", "Kulanu", "Yesh Atid"]
for m in MIL_:
    FL = D["fluegel"][m]
    print(f"== {m}, Gewichte", {x: D["gewichte"][m][x] for x in MM.ACH}, "Spannen", {x: D["spannen"][m][x][:2] for x in MM.ACH})
    for f, fl in enumerate(FL):
        for a in MM.ANT:
            zeilen = {}
            for p in PART:
                pos = D["positionen"][p]; beitr = {}
                for x in MM.ACH:
                    lo0, hi0 = D["spannen"][m][x][:2]; t0, t1 = fl.get("teil", {}).get(x, (0.0, 1.0))
                    lo, hi = lo0 + (hi0 - lo0) * t0, lo0 + (hi0 - lo0) * t1
                    if x in fl.get("bereich", {}): lo, hi = fl["bereich"][x]
                    w = hi - lo; st_ = M.stufe(m, x); r = fl["richtung"][x]
                    c = (lo + hi) / 2 if r == 0 else ((lo if r > 0 else hi) + ((hi if r > 0 else lo) - (lo if r > 0 else hi)) * MM.LAGE[a])
                    sd = w * (P_["sd_rand"] if st_ == "rand" else P_["sd_kern"])
                    wv = D["gewichte"][MM._verwandt(D, m, f) or m][x] / 100 * P_.get("imp_" + x, 1.0)
                    pts = np.clip(c + sd * MM.GH_X, -100, 100)
                    beitr[x] = -P_["beta"] * wv * float((MM.GH_W * ((pts - pos[x]) / 100) ** 2).sum())
                zeilen[p] = beitr
            print(f"   Flügel {fl.get('name', f)} ({fl.get('anteil', 0):.2f}) {a}: " + " | ".join(f"{p[:8]} {sum(b.values()):+.2f} (" + " ".join(f"{x}{v:+.2f}" for x, v in b.items()) + ")" for p, b in zeilen.items() if p in ("Likud", "Kulanu", "Yesh Atid")))
