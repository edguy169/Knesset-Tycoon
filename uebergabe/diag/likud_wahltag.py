"""Nutzen des Likud am Wahltag 2015 und am ersten Wahltag ab 2019, je Gruppe der Traditionellen und der Peripherie
(Folgeauftrag zu v7, Punkt 6). Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/likud_wahltag.py Startwert"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import numpy as np
from kern import waehler as W, spiel
import kern.modell as MM
fang = {}; an_ = [False]; alt = W.M.gleichgewicht; altw = spiel._wahltag
def gl(Q, V, *a, **k):
    if an_[0] and "Q" not in fang: fang["Q"] = Q; fang["V"] = V
    return alt(Q, V, *a, **k)
def wt(s, *a, **k):
    an_[0] = True; fang.clear()
    try: return altw(s, *a, **k)
    finally: an_[0] = False
W.M.gleichgewicht = gl; spiel._wahltag = wt
def zeige(s):
    Q, V = fang["Q"], fang["V"]; R = W.M.R
    def feld(k):
        x = Q.get(k); return np.zeros((len(MM.GRUPPEN), len(W.PARTEIEN))) if x is None else (lambda y: y if y.ndim == 2 else np.repeat(y[None, :], len(MM.GRUPPEN), 0))(np.array(x, float))
    B = np.array(Q["fix_B"]); kf = V["konz_f"]; tf = Q.get("teilung_f")
    print("Wahltag", s.datum, "Amt", [(p, round(c, 2)) for p, c in W.AMT_KAND][:3], "Knappheit", round(W.AMT_KNAPP[0], 2), "aktiv", W.AMT_AKTIV[0])
    for m, an, f in (("Traditionelle", "prinz", 0), ("Traditionelle", "prag", 0), ("Säkulare Peripherie", "prinz", 0)):
        g = MM.GRUPPEN.index((m, an)); tau = float(V["tau"][g]); w = V["wts"][g, 243 * f:243 * (f + 1)]
        for p in ("Likud", "Kulanu", "Awoda"):
            if p not in W.PARTEIEN: continue
            j = W.PARTEIEN.index(p); l = int(MM.P_LISTE[j])
            nae = float((V["issue"][g, j, 243 * f:243 * (f + 1)] * w).sum() / w.sum()); bind = Q["delta"] * min(V["cap"][g], B[g, j] * kf[g, j, f]) / 100
            print(f"   {m[:14]:14s} {an:5s} {p:7s} Anteil {100 * float(R['share_PF'][g, f, j]):5.1f} Nähe {nae:5.2f} Bind {bind:4.2f} Kern {Q['gamma'] * V['ki'][g, j]:5.2f} Kand {float(V['cand'][g, l]) + float(V['cand_p'][g, j]):5.2f} Ausg {feld('asc_versatz')[g, j]:5.2f} Zusatz {feld('zusatz')[g, j]:5.2f} Wahlk {feld('wk')[g, j]:5.2f} Wirk {feld('wirk')[g, j]:5.2f} Teil {(tf[g, j, f] if tf is not None else feld('teilung')[g, j]) / tau:5.2f}")
s = spiel.neues_spiel(int(sys.argv[1])); n = 0; gezeigt = 0
while s.datum < datetime.date(2020, 1, 1) and gezeigt < 2:
    spiel.woche(s)
    w = sum(1 for x in s.chronik if x[1].startswith("Knessetwahl"))
    if w > n:
        n = w
        if (gezeigt == 0 or s.datum.year >= 2019) and "Q" in fang: zeige(s); gezeigt += 1
