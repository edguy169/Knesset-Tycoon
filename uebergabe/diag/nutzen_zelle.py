"""Zerlegt den Nutzen je Partei in einer Zelle (Milieu, Flügel, Anteil) im Bild der festen Prüfung (ohne Ausgangswert, jede Partei
allein). Spalten: Nähe (Mittel über die Stützstellen), Bindung, Kerninteressen, Verhältnis, Kandidat, Zusatz (Laune, Amt, Rettung),
Wirksamkeit, Teilung, Summe mal Streuung. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/nutzen_zelle.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import numpy as np
from kern import waehler as W, spiel
import kern.modell as MM
s = spiel.neues_spiel(0)
start = {L: list(ps) for L, ps in W._START_LISTEN.items()}; listen = {p: [p] for ps in start.values() for p in ps}
for p in W.PARTEI_ASC:
    if W.PARTEI_ASC[p] > -40: W.PARTEI_ASC[p] = 0.0
fang = {}
alt = W.M.gleichgewicht
def gl(Q, V, *a, **k):
    if "Q" not in fang: fang["Q"] = Q; fang["V"] = V
    return alt(Q, V, *a, **k)
W.M.gleichgewicht = gl
W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R; Q, V = fang["Q"], fang["V"]
def feld(k):
    x = Q.get(k); return np.zeros((len(MM.GRUPPEN), len(W.PARTEIEN))) if x is None else (lambda y: y if y.ndim == 2 else np.repeat(y[None, :], len(MM.GRUPPEN), 0))(np.array(x, float))
ZELLEN = [("Säkulares Zentrum", 0, "kompr", ["Meretz", "Awoda", "Hatnua"]), ("Säkulares Zentrum", 1, "prag", ["Yesh Atid", "Awoda", "Hatnua", "Kulanu", "Meretz"]),
          ("Nationalreligiöse", 0, "kompr", ["Jüdisches Heim", "Tkuma", "Otzma", "Likud"]), ("Nationalreligiöse", 1, "prag", ["Otzma", "Jüdisches Heim", "Tkuma", "Likud"]),
          ("Nationalreligiöse", 1, "prinz", ["Otzma", "Jüdisches Heim", "Tkuma", "Likud"]), ("Traditionelle", 1, "prinz", ["Shas", "Likud", "Kulanu"])]
B = np.array(Q["fix_B"]); kf = V["konz_f"]
print("Parameter: beta", W.P["beta"], "delta", Q["delta"], "gamma", Q["gamma"], "lam_rel", Q.get("lam_rel"), "lam_neg", Q.get("lam_neg"))
for m, f, an, ps in ZELLEN:
    g = MM.GRUPPEN.index((m, an)); tau = float(V["tau"][g]); w = V["wts"][g, 243 * f:243 * (f + 1)]
    print(f"{m} / {W.M.D['fluegel'][m][f]['name']} / {an} (Streuung {tau})")
    print(f"   {'':15s} {'Anteil':>6s} {'Nähe':>6s} {'ok %':>5s} {'Bind':>6s} {'Kern':>6s} {'Verh':>6s} {'Kand':>6s} {'Zusatz':>6s} {'Wirk':>6s} {'Teil':>6s} {'Summe':>6s}")
    for p in ps:
        j = W.PARTEIEN.index(p); l = int(MM.P_LISTE[j])
        nae = float((V["issue"][g, j, 243 * f:243 * (f + 1)] * w).sum() / w.sum()); ok = float((V["ok"][g, j, 243 * f:243 * (f + 1)] * w).sum() / w.sum())
        bind = Q["delta"] * min(V["cap"][g], B[g, j] * kf[g, j, f]) / 100
        ki = Q["gamma"] * V["ki"][g, j]; rel = Q.get("lam_rel", 0.0) * V["rel"][g, j] + Q.get("lam_neg", 0.0) * min(V["rel"][g, j], 0.0)
        kand = float(V["cand"][g, l]) + float(V["cand_p"][g, j]); zus = feld("zusatz")[g, j] + feld("wk")[g, j]; wirk = feld("wirk")[g, j]; teil = feld("teilung")[g, j] / tau
        summe = nae + bind + ki + rel + kand + zus + wirk + teil
        print(f"   {p:15s} {100 * float(R['share_PF'][g, f, j]):6.1f} {nae:6.2f} {100 * ok:5.0f} {bind:6.2f} {ki:6.2f} {rel:6.2f} {kand:6.2f} {zus:6.2f} {wirk:6.2f} {teil:6.2f} {summe:6.2f}")
