"""Allgemeine Fassung von ya_nutzen65 (Folgeauftrag zu v64, Punkt 1 und 3). Aufruf nutzen65.py STARTWERT DATUM,DATUM PARTEI,PARTEI MILIEU,MILIEU
Ursprünglich Folgeauftrag zu v64, Punkt 1 a und b. Nutzen von Yesh Atid und Arbeitspartei je Halbjahr 2015 bis 2018 je Milieu, zerlegt in Nähe,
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
    if an[0] and "Q" not in fang and V.get("konz_f") is not None:
        fang.update(Q=dict(Q), V=dict(V), R=r, P=list(W.PARTEIEN), PL=np.array(MM.P_LISTE))
        # Teile des Zusatzes (Laune, Sog neuer Parteien, Chance zu regieren, Bonus für das Amt, Rettung), nur gelesen
        tz = {}
        try:
            if W.ZUSATZ is not None: tz["Laune"] = np.array(W.ZUSATZ, float)
            if globals().get("NEU_SOG") or getattr(W, "NEU_SOG", None): tz["Sog"] = np.array(W.neu_sog_matrix(), float)
            if W.REG_AN and W.REG_CHANCE and W.AMT_AKTIV[0]: tz["Regieren"] = float(W.AMT_AKTIV[0]) * np.array(W.reg_matrix(), float)
            if W.AMT_KAND and W.AMT_AKTIV[0]: tz["Amt"] = float(W.AMT_AKTIV[0]) * np.array(W.amt_matrix(), float)
            if W.RETT and W.RETT_K: tz["Rettung"] = np.array(W.rett_matrix(), float)
        except Exception as e: tz["fehler"] = repr(e)[:80]
        fang["TZ"] = tz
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
stichtage = [D.fromisoformat(x) for x in sys.argv[2].split(",")]
PARTEIEN = sys.argv[3].split(","); MILIEUS = sys.argv[4].split(",")
for st in stichtage:
    while s.datum < st: spiel.woche(s)
    from kern.politiker import chef as _chef
    print("==", s.datum, {p: (lambda c: (c["name"], round(float(c["bel"]), 1), c.get("bek"), c.get("sperre_bis")) if c else None)(_chef(s, p)) for p in PARTEIEN}, flush=True)
    # ohne eigenen Aufruf (der verändert den Lauf), der erste Aufruf des Spiels in der Woche wird gefangen
    fang.clear(); an[0] = True; spiel.woche(s); an[0] = False
    print("   Listen", {L: ps for L, ps in (getattr(s, "listen", None) or {}).items() if any(p in ps for p in PARTEIEN)}, flush=True)
    if "Q" not in fang: print("   kein Gleichgewicht gefangen"); continue
    for m in MILIEUS:
        for p in PARTEIEN:
            if p not in fang["P"]: continue
            for a_ in ("prag", "prinz", "kompr"):
                z = zeile(m, 0, a_, p)
                g_ = MM.GRUPPEN.index((m, a_)); j_ = fang["P"].index(p)
                tz = {k: (float(v[g_, j_]) if hasattr(v, "shape") and v.ndim == 2 else v) for k, v in fang.get("TZ", {}).items()}
                print(f"   {m[:14]:14s} {a_:5s} {p[:9]:9s} " + " ".join(f"{k[:6]} {v:6.2f}" for k, v in z.items()) + "  Zusatz aus " + " ".join(f"{k} {v:.2f}" if isinstance(v, float) else f"{k} {v}" for k, v in tz.items()), flush=True)
