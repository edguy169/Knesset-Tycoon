"""Wohin verliert der Likud bis 2019 (Folgeauftrag zu v7, Punkt 6). Stimmen je Milieu und Anteil (und Flügel, wo es sie gibt) für
Likud, Shas, Kulanu und die stärkste andere Liste, nach der Wahl 2015 und im Januar 2019, Mittel über die Startwerte.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/likud_weg.py Startwert [Startwert ...]   (läuft auch auf älteren Ständen)"""
import sys, os, datetime, json
sys.path.insert(0, os.getcwd())
import numpy as np
from kern import waehler as W, spiel
import kern.modell as MM
def bild(s):
    listen = getattr(s, "listen", None) or W._START_LISTEN
    a, bet = W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R; D = W.M.D; out = {}
    reg = D["regionen"]
    for g, (m, an) in enumerate(MM.GRUPPEN):
        gw = sum(r["wb"] * r["anteile"][m] for r in reg.values()) * D["anteile"][m].get(an, 0.0) * D["beteiligung"][m].get(an, 1.0)
        out[f"{m}|{an}"] = {"gew": gw, "anteil": {p: float(R["share_P"][g, j]) for j, p in enumerate(W.PARTEIEN) if R["share_P"][g, j] > 0.005}}
        if R.get("share_PF") is not None:
            out[f"{m}|{an}"]["fluegel"] = [{p: float(R["share_PF"][g, f, j]) for j, p in enumerate(W.PARTEIEN) if R["share_PF"][g, f, j] > 0.005} for f in range(len(D.get("fluegel", {}).get(m, [0])))]
            out[f"{m}|{an}"]["fl_anteil"] = [x["anteil"] for x in D["fluegel"][m]]
    out["_land"] = {L: float(v) for L, v in a.items()}
    return out
res = {}
for sw in sys.argv[1:]:
    s = spiel.neues_spiel(int(sw)); r = {}
    while s.datum < datetime.date(2015, 6, 1): spiel.woche(s)
    r["2015"] = bild(s)
    n0 = sum(1 for x in s.chronik if x[1].startswith("Knessetwahl"))
    while s.datum < datetime.date(2019, 1, 7): spiel.woche(s)
    r["2019"] = bild(s); r["wahlen"] = sum(1 for x in s.chronik if x[1].startswith("Knessetwahl")) - n0
    res[sw] = r
json.dump(res, open(os.environ.get("AUS", "/tmp/likud_weg.json"), "w"), ensure_ascii=False)
