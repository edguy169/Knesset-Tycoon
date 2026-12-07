"""Folgeauftrag zu v22, BK. Lage der Parteien von Mitte-links in den Flügeln eines Milieus (Standard Säkulares Zentrum). Je Flügel und
Anteil die Mitte des Flügels je Achse, je Partei der gewichtete Abstand (Summe und je Achse, kleiner ist näher), ob eine Schmerzgrenze
reißt, und der Anteil der 243 Stützstellen, an denen die Partei die nächste zulässige ist.
Aufruf: python3 uebergabe/diag/union_lage.py [Milieu] [Partei,Partei,...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np, itertools
from kern import spiel, waehler as W, modell as MM
s = spiel.neues_spiel(0); M = W.M; D = M.D; P = M.P if hasattr(M, "P") else W.E["P"]
mil = sys.argv[1] if len(sys.argv) > 1 else "Säkulares Zentrum"
PA = sys.argv[2].split(",") if len(sys.argv) > 2 else ["Awoda", "Hatnua", "Meretz", "Yesh Atid", "Kulanu", "Likud"]
print(mil, "Spannen", {x: D["spannen"][mil][x][:2] for x in MM.ACH}, "Gewichte", D["gewichte"][mil])
print("Positionen", {p: [int(D["positionen"][p][x]) for x in MM.ACH] for p in PA})
for fl in D["fluegel"][mil]:
    for a in MM.ANT:
        c = []; sd = []; lim = []; wv = []
        for x in MM.ACH:
            lo0, hi0 = D["spannen"][mil][x][:2]; t0, t1 = fl.get("teil", {}).get(x, (0.0, 1.0))
            lo, hi = lo0 + (hi0 - lo0) * t0, lo0 + (hi0 - lo0) * t1; r = fl["richtung"][x]; st = M.stufe(mil, x)
            c.append((lo + hi) / 2 if r == 0 else ((lo if r > 0 else hi) + ((hi if r > 0 else lo) - (lo if r > 0 else hi)) * MM.LAGE[a]))
            sd.append((hi - lo) * (P["sd_rand"] if st == "rand" else P["sd_kern"])); lim.append(np.inf if st == "rand" else MM.SCHMERZ[st][a])
            wv.append(D["gewichte"][mil][x] / 100 * P.get("imp_" + x, 1.0))
        c = np.array(c); sd = np.array(sd); wv = np.array(wv); lim = np.array(lim)
        pts = np.array([c + sd * np.array(k) for k in itertools.product(MM.GH_X, repeat=5)]).clip(-100, 100)
        gw = np.array([np.prod(k) for k in itertools.product(MM.GH_W, repeat=5)])
        pos = np.array([[D["positionen"][p][x] for x in MM.ACH] for p in PA])
        d = np.abs(pts[:, None, :] - pos[None]); u = ((d / 100) ** 2 * wv).sum(-1); okk = (d <= lim).all(-1)
        u2 = np.where(okk, u, np.inf); best = u2.argmin(1); nah = [float(gw[(best == j) & np.isfinite(u2.min(1))].sum()) for j in range(len(PA))]
        print(f"\n{fl['name']} ({fl['anteil']:.2f}) {a}, Mitte " + " ".join(f"{x} {v:.0f}" for x, v in zip(MM.ACH, c)))
        for j, p in enumerate(PA):
            dc = np.abs(c - pos[j]); t = (dc / 100) ** 2 * wv
            print(f"  {p[:10]:10} Abstand {100 * t.sum():5.1f} (" + " ".join(f"{x} {100 * v:4.1f}" for x, v in zip(MM.ACH, t)) + f") zulässig {100 * float(gw[okk[:, j]].sum()):3.0f} % nächste {100 * nah[j]:3.0f} %")
