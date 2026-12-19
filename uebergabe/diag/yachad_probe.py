"""Folgeauftrag zu v58, Punkt 1 a. Am Wahltag 2015 und an den ersten drei Knessetwahlen ab 2019 Wahl je Milieu und Flügel für Yachad,
Shas, UTJ und Otzma, dazu Gegenproben am Wahltag 2015 und an der ersten Wahl ab 2019, je ein Teil des Nutzens weg (Bindung an Yachad,
Bindung insgesamt, Rabbiner, Ausgangswert von Yachad, Kandidat, Kerninteressen, Positionen von Yachad wie Shas). Nur Ausgabe, der Stand
wird nach jeder Probe zurückgesetzt. Aufruf (im Stand-Ordner) yachad_probe.py LAUF"""
import os, sys, datetime, json, copy
sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W, modell as MM
lauf = int(sys.argv[1]); s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
alt_wt = spiel._wahltag; OUT = []
MIL = ("Ultraorthodoxe", "Traditionelle", "Nationalreligiöse")
PARTEIEN = ("Yachad", "Shas", "UTJ", "Otzma")
def rs(): MM._REL_G.clear()
def fluegel(listen):
    """Anteil der Listen mit Yachad, Shas, UTJ, Otzma je Milieu und Flügel (aus share_PF), dazu im Milieu."""
    a, _ = W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R
    lv = {p: L for L, ps in listen.items() for p in ps}
    out = {}
    for m in MIL:
        FL = W.M.D["fluegel"][m]; ant = W.M.D["anteile"][m]
        d = {}
        for fi, f in enumerate(FL):
            sh = {}; tot = 0.0
            for an in W.ANT:
                g = MM.GRUPPEN.index((m, an)); w = ant.get(an, 0.0)
                if R.get("share_PF") is None or w <= 0: continue
                row = R["share_PF"][g, fi, :]; tot += w
                for j, p in enumerate(W.PARTEIEN[:row.shape[0]]):
                    L = lv.get(p, p); sh[L] = sh.get(L, 0.0) + w * float(row[j])
            d[f["name"] + f" ({f.get('anteil')})"] = {L: round(100 * v / (tot or 1), 1) for L, v in sorted(sh.items(), key=lambda x: -x[1]) if v / (tot or 1) >= 0.02}
        out[m] = d
    return out
def milieu(listen):
    a, _ = W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R; lv = {p: L for L, ps in listen.items() for p in ps}
    out = {}
    for m in MIL:
        sh = {}; tot = 0.0
        for an in W.ANT:
            g = MM.GRUPPEN.index((m, an)); w = W.M.D["anteile"][m].get(an, 0.0); tot += w
            for j, p in enumerate(W.PARTEIEN[:R["share_P"].shape[1]]):
                L = lv.get(p, p); sh[L] = sh.get(L, 0.0) + w * float(R["share_P"][g, j])
        out[m] = {L: round(100 * v / (tot or 1), 1) for L, v in sorted(sh.items(), key=lambda x: -x[1]) if v / (tot or 1) >= 0.02}
    return out
def gegen(listen):
    e = {}; P = W.P; alt = {k: P.get(k) for k in ("delta", "gamma", "eta", "zeta", "xi")}
    yb = {m: W.fl_werte(m, "Yachad").copy() for m in W.MIL if ("Yachad" in W.PARTEIEN)}
    asc0 = W.PARTEI_ASC.get("Yachad")
    try:
        e["gerechnet"] = milieu(listen)
        for m in yb: W.fl_setzen(m, "Yachad", np.zeros_like(yb[m]))
        rs(); e["ohne Bindung an Yachad"] = milieu(listen)
        for m in yb: W.fl_setzen(m, "Yachad", yb[m])
        P["delta"] = 0.0; rs(); e["ohne Bindung insgesamt"] = milieu(listen); P["delta"] = alt["delta"]
        if "Yachad" in MM.RAT:
            MM.RAT.discard("Yachad")
            try: rs(); e["ohne Rabbiner"] = milieu(listen)
            finally: MM.RAT.add("Yachad")
        if asc0 is not None:
            W.PARTEI_ASC["Yachad"] = 0.0; rs(); e["ohne Ausgangswert Yachad"] = milieu(listen); W.PARTEI_ASC["Yachad"] = asc0
        P["eta"] = 0.0; P["zeta"] = 0.0; P["xi"] = 0.0; rs(); e["ohne Kandidat"] = milieu(listen)
        for k in ("eta", "zeta", "xi"): P[k] = alt[k]
        P["gamma"] = 0.0; rs(); e["ohne Kerninteressen"] = milieu(listen); P["gamma"] = alt["gamma"]
    finally:
        for k, v in alt.items(): P[k] = v
        for m in yb: W.fl_setzen(m, "Yachad", yb[m])
        if asc0 is not None: W.PARTEI_ASC["Yachad"] = asc0
        rs(); W.setze_listen(listen)
    return e
n19 = [0]
def wt(s_, listen):
    if "Yachad" in W.PARTEIEN and (s_.datum.year == 2015 or s_.datum >= datetime.date(2019, 1, 1)) and len(OUT) < 4:
        R0 = copy.deepcopy(getattr(W.M, "R", None))
        e = {"datum": str(s_.datum), "listen": {L: ps for L, ps in listen.items() if set(ps) & set(PARTEIEN)},
             "asc_yachad": round(float(W.PARTEI_ASC.get("Yachad", 0.0)), 3), "rat": sorted(MM.RAT),
             "bindung_yachad": {m: np.round(W.fl_werte(m, "Yachad"), 3).tolist() for m in MIL},
             "fluegel": fluegel(listen)}
        ab = s_.datum >= datetime.date(2019, 1, 1)
        if s_.datum.year == 2015 or (ab and n19[0] == 0): e["gegen"] = gegen(listen)
        if ab: n19[0] += 1
        W.M.R = R0; OUT.append(e)
    return alt_wt(s_, listen)
spiel._wahltag = wt
while len(OUT) < 4 and s.datum < datetime.date(2023, 1, 1): spiel.woche(s)
print("##" + json.dumps(OUT, ensure_ascii=False))
