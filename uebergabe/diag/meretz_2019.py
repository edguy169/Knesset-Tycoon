"""Meretz bis Januar 2019: Anteil im Land, Bindung je Zelle und Nutzen im Friedenslager gegen die Arbeitspartei.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/meretz_2019.py Startwert"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import numpy as np
from kern import waehler as W, spiel
import kern.modell as MM
def zeige(s, titel):
    fang = {}; alt = W.M.gleichgewicht
    def gl(Q, V, *a, **k):
        if "Q" not in fang: fang["Q"] = Q; fang["V"] = V
        return alt(Q, V, *a, **k)
    W.M.gleichgewicht = gl
    try: a, _ = W.anteile_land(asc=W.setze_listen(getattr(s, "listen", None) or W._START_LISTEN))
    finally: W.M.gleichgewicht = alt
    R = W.M.R; Q, V = fang["Q"], fang["V"]
    def feld(k):
        x = Q.get(k); return np.zeros((len(MM.GRUPPEN), len(W.PARTEIEN))) if x is None else (lambda y: y if y.ndim == 2 else np.repeat(y[None, :], len(MM.GRUPPEN), 0))(np.array(x, float))
    print(titel, {L: round(100 * v * (1 - W.ANDERE_ANTEIL), 1) for L, v in a.items() if any(p in L for p in ("Meretz", "Zion", "Awoda", "Yesh"))}, "Ausgangswert Meretz", round(W.PARTEI_ASC.get("Meretz", 0), 2), "Wirksamkeit", round(W.WIRK.get("Meretz", 0), 2))
    B = np.array(Q["fix_B"]); kf = V["konz_f"]; tf = Q.get("teilung_f"); m = "Säkulares Zentrum"
    for an in MM.ANT:
        g = MM.GRUPPEN.index((m, an)); tau = float(V["tau"][g]); z = f"   Friedenslager {an:6s}"
        for p in ("Meretz", "Awoda", "Yesh Atid"):
            if p not in W.PARTEIEN: continue
            j = W.PARTEIEN.index(p); w = V["wts"][g, :243]
            nae = float((V["issue"][g, j, :243] * w).sum() / w.sum()); bind = Q["delta"] * min(V["cap"][g], B[g, j] * kf[g, j, 0]) / 100
            asc = feld("asc_versatz")[g, j]; zus = feld("zusatz")[g, j]; wirk = feld("wirk")[g, j]; teil = (tf[g, j, 0] if tf is not None else feld("teilung")[g, j]) / tau
            z += f" | {p[:6]} {100 * float(R['share_PF'][g, 0, j]):4.1f} % Nähe {nae:5.2f} Bind {bind:4.2f} Ausg {asc:5.2f} Zus {zus:5.2f} Wirk {wirk:5.2f} Teil {teil:5.2f}"
        print(z)
s = spiel.neues_spiel(int(sys.argv[1])); zeige(s, "Start")
for d in (datetime.date(2015, 6, 1), datetime.date(2017, 1, 2), datetime.date(2019, 1, 7)):
    while s.datum < d: spiel.woche(s)
    zeige(s, str(s.datum))
