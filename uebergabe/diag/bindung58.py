"""Folgeauftrag zu v57, Punkt 2. Bindung der Traditionellen, Russischsprachigen und des Säkularen Zentrums an Likud und Nachbarn je
Flügel, kurz vor jeder Knessetwahl ab 2015. Aufruf (im Stand-Ordner) bindung58.py LAUF"""
import os, sys, datetime, json
sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W
lauf = int(sys.argv[1]); s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
PART = ("Likud", "Shas", "Yisrael Beiteinu", "Partei Gantz", "Jüdisches Heim", "Kulanu")
def fang():
    out = {}
    for m in ("Traditionelle", "Russischsprachige", "Säkulares Zentrum"):
        FL = W.M.D["fluegel"][m]; a = W.M.D["anteile"][m]; ant = np.array([a.get(x, 0.0) for x in W.ANT]); ant = ant / (ant.sum() or 1)
        out[m] = {p: [round(float((W.fl_werte(m, p)[:, i] * ant).sum()), 2) for i in range(len(FL))] for p in PART}
    return out
res = []; n = 0
while s.datum < datetime.date(2023, 1, 1):
    spiel.woche(s); t = s.termine.get("knesset")
    if t and 0 < (t - s.datum).days <= 7: res.append((str(s.datum), fang())); n += 1
print("##" + json.dumps(res, ensure_ascii=False))
