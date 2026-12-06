"""Nutzen einer Partei Gantz Ende 2018 gegen Arbeitspartei, Yesh Atid, Kulanu und Likud, je Milieu, Flügel und Anteil, zerlegt in
Nähe, Bindung, Kerninteressen, Kandidat, Ausgangswert, Zusatz (Laune, Amt), Wirksamkeit und Teilung mit Sichtbarkeit (Folgeauftrag zu
v8, Punkt 2). Dazu Kulanu im Startbild 2015 als neue Partei mit bekanntem Gründer.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/gantz_nutzen.py Startwert [kulanu]"""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, politiker as PO
import kern.modell as MM
D = datetime.date
fang = {}; alt = W.M.gleichgewicht; bed = [lambda: "__probe__" in W.PARTEIEN]
def gl(Q, V, *a, **k):
    r = alt(Q, V, *a, **k)
    if bed[0]() and "Q" not in fang and V.get("konz_f") is not None: fang.update(Q=dict(Q), V=dict(V), R=r, P=list(W.PARTEIEN), PL=np.array(MM.P_LISTE), LN=list(W.LN))
    return r
W.M.gleichgewicht = gl
def zeige(parteien, zellen, name=lambda p: p):
    Q, V, R, PP = fang["Q"], fang["V"], fang["R"], fang["P"]; G = len(MM.GRUPPEN)
    def feld(k):
        x = Q.get(k); return np.zeros((G, len(PP))) if x is None else (lambda y: y if y.ndim == 2 else np.repeat(y[None, :], G, 0))(np.array(x, float))
    B = np.array(Q["fix_B"]); kf = V["konz_f"]; tf = Q.get("teilung_f")
    print(f"   {'':34s} {'Partei':10s} {'Anteil':>6s} {'Nähe':>6s} {'Bind':>6s} {'Kern':>6s} {'Kand':>6s} {'Ausg':>6s} {'Zusatz':>6s} {'Wirk':>6s} {'Teil':>6s} {'Summe':>6s}")
    for m, f, an in zellen:
        g = MM.GRUPPEN.index((m, an)); tau = float(V["tau"][g]); w = V["wts"][g, 243 * f:243 * (f + 1)]
        for p in parteien:
            if p not in PP: continue
            j = PP.index(p); l = int(fang["PL"][j])
            nae = float((V["issue"][g, j, 243 * f:243 * (f + 1)] * w).sum() / w.sum()); bind = Q["delta"] * min(V["cap"][g], B[g, j] * kf[g, j, f]) / 100
            ki = Q["gamma"] * V["ki"][g, j]; kand = float(V["cand"][g, l]) + float(np.asarray(V["cand_p"])[g, j]); asc = feld("asc_versatz")[g, j]
            zus = feld("zusatz")[g, j] + feld("wk")[g, j]; wirk = feld("wirk")[g, j]; teil = (tf[g, j, f] if tf is not None else feld("teilung")[g, j]) / tau
            print(f"   {m[:14] + ' ' + W.M.D['fluegel'][m][f]['name'][:12] + ' ' + an:34s} {name(p)[:10]:10s} {100 * float(R['share_PF'][g, f, j]):6.1f} {nae:6.2f} {bind:6.2f} {ki:6.2f} {kand:6.2f} {asc:6.2f} {zus:6.2f} {wirk:6.2f} {teil:6.2f} {nae + bind + ki + kand + asc + zus + wirk + teil:6.2f}")
ZELLEN = [("Säkulares Zentrum", f, an) for f in (0, 1) for an in MM.ANT] + [("Säkulare Peripherie", 0, an) for an in MM.ANT] + [("Traditionelle", 0, an) for an in MM.ANT]
s = spiel.neues_spiel(int(sys.argv[1]))
if "kulanu" in sys.argv:
    bed[0] = lambda: True
    a, _ = W.anteile_land(asc=W.ASC_START); print("Startbild 2015", {L: round(100 * v * (1 - W.ANDERE_ANTEIL), 1) for L, v in a.items()})
    zeige(["Kulanu", "Likud", "Yesh Atid", "Awoda"], ZELLEN); sys.exit(0)
g_ = next(p for p in s.politiker if p["name"] == "Benny Gantz")
while s.datum < D(2018, 12, 3): spiel.woche(s)
fang.clear()
ls_ = {L: list(ps) for L, ps in s.listen.items()}
sitze = W.probeumfrage(g_["pos"], PO.ziele_aus_chef(g_), (g_["name"], g_["bek"], g_["bel"], g_["milieu"]), None, (), ls_)
print("Stand", s.datum, "Gantz Position", g_["pos"], "Bekanntheit", g_["bek"], "Ansehen", round(g_["bel"]), "Zielmilieus", PO.ziele_aus_chef(g_))
print("Probeumfrage", round(sitze, 1), "Sitze. Listen:", {L: len(ps) for L, ps in ls_.items()}, "Amt", [(p, round(c, 2)) for p, c in W.AMT_KAND][:3], "aktiv", W.AMT_AKTIV[0])
zeige(["__probe__", "Awoda", "Yesh Atid", "Kulanu", "Likud"], ZELLEN, lambda p: "Gantz" if p == "__probe__" else p)
