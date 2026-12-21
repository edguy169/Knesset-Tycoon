"""Folgeauftrag zu v63, Punkt 2 (179). Bindung je Halbjahr 2015 bis 2022, gewichtet nach den Anteilen (pragmatisch, prinzipientreu,
kompromisslos) und je Flügel gemittelt nach dessen Größe. Aufruf (im Stand-Ordner) bindung_halbjahr64.py LAUF"""
import os, sys, datetime, json
sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W
lauf = int(sys.argv[1]); s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
ZELLEN = {"Traditionelle": ("Likud", "Shas", "Kulanu"), "Säkulare Peripherie": ("Likud", "Yisrael Beiteinu", "Awoda", "Kulanu"),
          "Russischsprachige": ("Yisrael Beiteinu", "Likud"), "Säkulares Zentrum": ("Awoda", "Yesh Atid", "Meretz", "Likud"),
          "Nationalreligiöse": ("Jüdisches Heim", "Likud")}
def fang():
    out = {}
    for m, ps in ZELLEN.items():
        FL = W.M.D["fluegel"][m]; a = W.M.D["anteile"][m]; ant = np.array([a.get(x, 0.0) for x in W.ANT]); ant = ant / (ant.sum() or 1)
        gr = np.array([float(f.get("anteil", 1.0 / len(FL))) for f in FL]); gr = gr / (gr.sum() or 1)
        out[m] = {}
        for p in ps:
            try: v = W.fl_werte(m, p)
            except Exception: continue
            out[m][p] = round(float(sum(gr[i] * (v[:, i] * ant).sum() for i in range(len(FL)))), 3)
    return out
res = []
while s.datum < datetime.date(2023, 1, 1):
    if s.datum.month in (1, 7) and s.datum.day <= 7: res.append((str(s.datum), fang()))
    spiel.woche(s)
print("##" + json.dumps(res, ensure_ascii=False))
