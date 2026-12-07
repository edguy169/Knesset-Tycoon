"""Folgeauftrag zu v22, BK. Zerlegt den Nutzen je Partei in einem Milieu in seine Teile (Nähe, Bindung, Kerninteressen, Verhältnis,
Kandidat, Zusatz, Wahlkampf, Wirkung, Versatz auf der Liste, Teilung), je Anteil und Flügel, ohne Ausgangswert. Zeigt, woran eine
Partei im Startbild 2015 gewinnt oder verliert. Aufruf: python3 uebergabe/diag/nutzen_teile.py [Milieu] [Partei,Partei,...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from kern import waehler as W, modell as MM
mil = sys.argv[1] if len(sys.argv) > 1 else "Säkulares Zentrum"
PA = sys.argv[2].split(",") if len(sys.argv) > 2 else ["Awoda", "Hatnua", "Meretz", "Yesh Atid", "Kulanu", "Likud"]
fang = {}
kl = type(W.M)
orig = kl._gleichgewicht
def neu(self, P, V, it_max=200, tol=0.02, GRUPPEN_=None):
    r = orig(self, P, V, it_max, tol, GRUPPEN_)
    if "P" not in fang and any(m == mil for m, a in (GRUPPEN_ or MM.GRUPPEN)) and V["issue"].shape[2] >= 243 * len(W.M.D["fluegel"][mil]) and np.abs(V["issue"]).sum() > 0: fang["P"] = P; fang["V"] = V; fang["G"] = GRUPPEN_ or MM.GRUPPEN; fang["R"] = r
    return r
kl._gleichgewicht = neu
W.anteile_land(asc={L: 0.0 for L in W.LN}); P, V, GR = fang["P"], fang["V"], fang["G"]; R = fang["R"]
G = len(GR); Pn = len(MM.PARTEIEN); B = np.array(P["fix_B"]) if P.get("fix_B") is not None else None
def feld(x, g, j):
    if x is None: return 0.0
    x = np.asarray(x, float)
    if x.ndim == 0: return float(x)
    if x.ndim == 1: return float(x[j])
    return float(x[g, j])
nf = len(W.M.D["fluegel"][mil])
print(mil, "ohne Ausgangswert. Nutzen je Partei, Teile (Nähe ist das gewogene Mittel der Stützstellen des Flügels)")
for g, (m, a) in enumerate(GR):
    if m != mil: continue
    for f in range(nf):
        w = V["wts"][g, 243 * f:243 * (f + 1)]
        if w.sum() <= 0: continue
        print(f"\n{a}, {W.M.D['fluegel'][mil][f]['name']}")
        print(f"  {'Partei':10} {'Nähe':>6} {'Bind':>6} {'Kern':>6} {'Verh':>6} {'Kand':>6} {'Zusatz':>6} {'Wahlk':>6} {'Wirk':>6} {'Versatz':>7} {'Teil':>6} {'Summe':>6} {'zul %':>5} {'Anteil %':>8}")
        for p in PA:
            j = MM.PARTEIEN.index(p)
            nah = float((V["issue"][g, j, 243 * f:243 * (f + 1)] * w).sum() / w.sum()); ok = float((V["ok"][g, j, 243 * f:243 * (f + 1)] * w).sum() / w.sum())
            kf = V.get("konz_f"); b = 0.0
            if B is not None:
                k = float(kf[g, j, f]) if isinstance(kf, np.ndarray) and kf.ndim == 3 else 1.0
                b = P["delta"] * min(float(V["cap"][g]), float(B[g, j]) * k) / 100
            ki = P["gamma"] * feld(V["ki"], g, j); rel = P.get("lam_rel", 0.0) * feld(V["rel"], g, j) + P.get("lam_neg", 0.0) * min(feld(V["rel"], g, j), 0.0)
            ka = feld(V.get("cand_p"), g, j); zu = feld(P.get("zusatz"), g, j); wk = feld(P.get("wk"), g, j); wi = feld(P.get("wirk"), g, j)
            ve = feld(P.get("asc_versatz"), g, j); tf = P.get("teilung_f"); te = 0.0
            if tf is not None and np.ndim(tf) == 3: te = float(np.asarray(tf)[g, j, f]) / float(V["tau"][g])
            elif P.get("teilung") is not None: te = feld(P["teilung"], g, j) / float(V["tau"][g])
            su = nah + b + ki + rel + ka + zu + wk + wi + ve + te
            spf = R.get("share_PF"); an = 100 * float(spf[g, f, j]) if spf is not None else float("nan")
            print(f"  {p[:10]:10} {nah:6.2f} {b:6.2f} {ki:6.2f} {rel:6.2f} {ka:6.2f} {zu:6.2f} {wk:6.2f} {wi:6.2f} {ve:7.2f} {te:6.2f} {su:6.2f} {100 * ok:5.0f} {an:8.1f}")
print("\nStreuung tau je Anteil", {a: float(V["tau"][g]) for g, (m, a) in enumerate(GR) if m == mil})
