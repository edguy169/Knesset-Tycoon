"""Folgeauftrag zu v56, Punkt 4. Wie naehe_achsen55.py, für die Falken des Säkularen Zentrums, dazu die erste Regierung 2015. Nur lesen.
Gewicht des Milieus mal Wichtigkeit mal beta, dieselbe Rechnung wie kern/modell.py _geometrie), im Mittel über die Stützstellen des
Flügels, in der Woche vor der ersten Knessetwahl ab 2019. Negativ heißt fern. Nur lesen.
Aufruf (im Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/naehe_achsen55.py LAUF"""
import os, sys, datetime; sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W, modell as MM
s = spiel.neues_spiel(int(sys.argv[1]) + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
while s.datum < datetime.date(2023, 1, 1):
    spiel.woche(s); t = s.termine.get("knesset")
    if s.datum >= datetime.date(2019, 1, 1) and t and 0 < (t - s.datum).days <= 7: break
M = W.M; D = M.D; P_ = W.P
PART = [p for p in ("Likud", "Shas", "Kulanu", "Partei Gantz", "Yesh Atid") if p in D["positionen"]]
print("##", s.datum, "beta", round(P_["beta"], 3), "Wichtigkeit", {x: round(P_.get("imp_" + x, 1.0), 2) for x in MM.ACH},
      "Faktor je Achse", getattr(MM, "POS_ACHSE", {}), "Positionen", {p: {x: round(D["positionen"][p][x]) for x in MM.ACH} for p in PART})
print("## Regierung 2015", getattr(s, "regierung_2015", None) or [x for x in getattr(s, "chronik", []) if "Regierung" in str(x[1])][:1])
for m, fname in (("Säkulares Zentrum", "Falken"),):
    FL = D["fluegel"][m]; f = next((i for i, x in enumerate(FL) if x.get("name") == fname), None)
    if f is None: continue
    fl = FL[f]; tot = {p: {x: 0.0 for x in MM.ACH} for p in PART}
    for a in MM.ANT:
        for p in PART:
            pos = D["positionen"][p]
            for x in MM.ACH:
                lo0, hi0 = D["spannen"][m][x][:2]; t0, t1 = fl.get("teil", {}).get(x, (0.0, 1.0))
                lo, hi = lo0 + (hi0 - lo0) * t0, lo0 + (hi0 - lo0) * t1
                if x in fl.get("bereich", {}): lo, hi = fl["bereich"][x]
                w = hi - lo; st_ = M.stufe(m, x); r = fl["richtung"][x]
                c = (lo + hi) / 2 if r == 0 else ((lo if r > 0 else hi) + ((hi if r > 0 else lo) - (lo if r > 0 else hi)) * MM.LAGE[a])
                sd = w * (P_["sd_rand"] if st_ == "rand" else P_["sd_kern"])
                wv = D["gewichte"][MM._verwandt(D, m, f) or m][x] / 100 * P_.get("imp_" + x, 1.0) * getattr(MM, "POS_ACHSE", {}).get(x, 1.0)
                pts = np.clip(c + sd * MM.GH_X, -100, 100)
                tot[p][x] += -P_["beta"] * wv * float((MM.GH_W * ((pts - pos[x]) / 100) ** 2).sum()) / len(MM.ANT)
    print(f"## {m} | {fname} | " + " | ".join(f"{p} {sum(b.values()):+.2f} (" + " ".join(f"{x}{v:+.2f}" for x, v in b.items()) + ")" for p, b in tot.items()))
