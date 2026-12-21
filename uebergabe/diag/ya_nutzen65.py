"""Folgeauftrag zu v64, Punkt 1 a und b. Nutzen von Yesh Atid und Arbeitspartei je Halbjahr 2015 bis 2018 je Milieu, zerlegt in Nähe,
Bindung, Kerninteressen, Kandidat, Ausgangswert, Zusatz (Laune, Amt, Wahlkampf), Wirksamkeit und Teilung, dazu Anteil. Dazu Beliebtheit
und Bekanntheit der Chefs und Kandidaten (Lapid, Herzog, Gabbay, Chef der Arbeitspartei) und Anteile im Land.
Aufruf (im Stand-Ordner) PYTHONHASHSEED=0 python3 uebergabe/diag/ya_nutzen65.py STARTWERT"""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
D = datetime.date
fang = {}; alt = W.M.gleichgewicht; an = [False]
def gl(Q, V, *a, **k):
    r = alt(Q, V, *a, **k)
    if an[0] and "Q" not in fang and V.get("konz_f") is not None: fang.update(Q=dict(Q), V=dict(V), R=r, P=list(W.PARTEIEN), PL=np.array(MM.P_LISTE))
    return r
W.M.gleichgewicht = gl
def zeile(m, f, a, p):
    Q, V, R, PP = fang["Q"], fang["V"], fang["R"], fang["P"]; G = len(MM.GRUPPEN)
    def feld(k):
        x = Q.get(k); return np.zeros((G, len(PP))) if x is None else (lambda y: y if y.ndim == 2 else np.repeat(y[None, :], G, 0))(np.array(x, float))
    B = np.array(Q["fix_B"]); kf = V["konz_f"]; tf = Q.get("teilung_f")
    g = MM.GRUPPEN.index((m, a)); tau = float(V["tau"][g]); w = V["wts"][g, 243 * f:243 * (f + 1)]
    j = PP.index(p); l = int(fang["PL"][j])
    nae = float((V["issue"][g, j, 243 * f:243 * (f + 1)] * w).sum() / w.sum()); bind = Q["delta"] * min(V["cap"][g], B[g, j] * kf[g, j, f]) / 100
    ki = Q["gamma"] * V["ki"][g, j]; kand = float(V["cand"][g, l]) + float(np.asarray(V["cand_p"])[g, j]); asc = feld("asc_versatz")[g, j]
    zus = feld("zusatz")[g, j] + feld("wk")[g, j]; wirk = feld("wirk")[g, j]; teil = (tf[g, j, f] if tf is not None else feld("teilung")[g, j]) / tau
    return dict(Anteil=100 * float(R["share_PF"][g, f, j]), Naehe=nae, Bindung=bind, Kern=float(ki), Kandidat=kand, Ausgang=float(asc), Zusatz=float(zus), Wirk=float(wirk), Teilung=float(teil))
s = spiel.neues_spiel(int(sys.argv[1]))
def person(n):
    p = next((x for x in s.politiker if x["name"] == n), None)
    return None if p is None else (p.get("partei"), round(float(p.get("bel", 0)), 1), round(float(p.get("bek", 0)), 1))
stichtage = [D(2015, 4, 1)] + [D(y, m, 1) for y in (2016, 2017, 2018) for m in (1, 7)] + [D(2018, 12, 1)]
for st in stichtage:
    while s.datum < st: spiel.woche(s)
    chef_aw = next((x["name"] for x in s.politiker if x.get("partei") == "Awoda" and x.get("posten") == "Chef"), None)
    print("==", s.datum, "Chef Awoda", chef_aw, "Lapid", person("Yair Lapid"), "Herzog", person("Isaac Herzog"), "Gabbay", person("Avi Gabbay"), flush=True)
    fang.clear(); an[0] = True; a, _ = W.anteile_land(); an[0] = False
    print("   Land", {L: round(100 * float(v) * (1 - W.ANDERE_ANTEIL), 1) for L, v in a.items() if L in ("Yesh Atid", "Zionistische Union", "Awoda", "Likud", "Kulanu", "Meretz")}, flush=True)
    if "Q" not in fang: print("   kein Gleichgewicht gefangen"); continue
    for m in ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Russischsprachige"):
        for p in ("Yesh Atid", "Awoda"):
            if p not in fang["P"]: continue
            for a_ in ("prag", "prinz"):
                z = zeile(m, 0, a_, p)
                print(f"   {m[:14]:14s} {a_:5s} {p[:9]:9s} " + " ".join(f"{k[:6]} {v:6.2f}" for k, v in z.items()), flush=True)
