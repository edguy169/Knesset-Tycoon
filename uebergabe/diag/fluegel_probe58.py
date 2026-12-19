"""Folgeauftrag zu v57, Punkte 3 bis 5 (aus fluegel_probe.py, mehr Parteifamilien). Wahl je Milieu und Flügel (Stützstellen des Flügels), in der Woche vor der Startwahl 2015 und vor der ersten
Knessetwahl ab 2019. Aufruf (im Stand-Ordner) fluegel_probe.py LAUF"""
import os, sys, datetime, json
sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W
import kern.modell as MM
lauf = int(sys.argv[1]); s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
class _Erst(dict):
    def __setitem__(self, k, v):
        if k not in self: dict.__setitem__(self, k, v)
def grp(p):
    L_ = next((k for k, ps in (getattr(s, "listen", None) or {}).items() if p in ps), p); ps = (getattr(s, "listen", None) or {}).get(L_, [p])
    for name, mem in (("Likud", ("Likud",)), ("Blau-Weiß", ("Partei Gantz",)), ("YA", ("Yesh Atid",)), ("YB", ("Yisrael Beiteinu",)), ("Kulanu", ("Kulanu",)), ("Union", ("Awoda", "Hatnua", "Zionistische Union", "Meretz")), ("Haredim", ("Shas", "UTJ")), ("Yachad", ("Yachad",)), ("rechts", ("Jüdisches Heim", "Tkuma", "Otzma", "Partei Bennett"))):
        if any(q in ps for q in mem): return name
    return "andere"
def fang():
    import copy; _R = copy.deepcopy(getattr(W.M, "R", None))   # Folgeauftrag zu v54, Punkt 3 b, die Probe ändert den Lauf nicht mehr
    MM._FANG[0] = _Erst(); W.anteile_land(); cap = MM._FANG[0]; MM._FANG[0] = None
    W.M.R = _R
    out = {}
    for m in ("Ultraorthodoxe", "Russischsprachige", "Säkulares Zentrum", "Traditionelle"):
        FL = W.M.D["fluegel"][m]; agg = {f["name"]: {} for f in FL}
        for (mm, a), (pw, wts, ps) in cap.items():
            if mm != m: continue
            n = W.M.D["anteile"][m][a]
            for fi, f in enumerate(FL):
                sl = slice(243 * fi, 243 * (fi + 1))
                for j, p in enumerate(ps):
                    agg[f["name"]][grp(p)] = agg[f["name"]].get(grp(p), 0.0) + n * float(pw[j, sl].sum())
        out[m] = {fn: {g: round(100 * v / (sum(d.values()) or 1), 1) for g, v in sorted(d.items())} for fn, d in agg.items()}
    return out
res = {"lauf": lauf}
while s.datum < datetime.date(2015, 3, 10): spiel.woche(s)
res["2015"] = fang()
while s.datum < datetime.date(2023, 1, 1):
    spiel.woche(s); t = s.termine.get("knesset")
    if s.datum >= datetime.date(2019, 1, 1) and t and 0 < (t - s.datum).days <= 7: break
res["ab2019"] = fang(); res["datum"] = str(s.datum)
print("##" + json.dumps(res, ensure_ascii=False))
