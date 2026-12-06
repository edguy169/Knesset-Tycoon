"""Verhältnis Likud zu Shas bei den Traditionellen am Startbild 2015 gegen echte Werte (Folgeauftrag zu v7, Punkt 6).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/likud_shas.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import numpy as np
from kern import waehler as W, modell as MM
D = W.M.D; LN = list(W.LN); MIL = list(MM.MIL)
W.anteile_land(asc=W.ASC_START); st, bet, mil = W.M.land()
print("Traditionelle im Modell 2015 (Anteil der Stimmen des Milieus in %):", {L: round(100 * float(v), 1) for L, v in zip(LN, MM.anteile(mil["Traditionelle"])) if v > 0.01})
R = W.M.R; m = "Traditionelle"
for f, fl in enumerate(D["fluegel"][m]):
    for an in MM.ANT:
        g = MM.GRUPPEN.index((m, an)); print(f"   {fl['name']:18s} {an:6s} " + "  ".join(f"{p[:8]} {100 * float(R['share_PF'][g, f, j]):4.1f}" for j, p in enumerate(W.PARTEIEN) if R['share_PF'][g, f, j] > 0.03))
print(f"{'Ort':22s} {'Trad. %':>7s} | Likud echt Modell | Shas echt Modell | Kulanu echt Modell | Likud durch Shas echt Modell")
def zeile(name, mix, R_):
    s, _ = W.M.region(mix, ort=name); mo = MM.anteile(s); y = MM.anteile(np.array([R_[L] for L in LN], float))
    tr = mix.get("Traditionelle", 0) / sum(mix.values()); i, j, k = LN.index("Likud"), LN.index("Shas"), LN.index("Kulanu")
    print(f"{name[:22]:22s} {100 * tr:7.0f} | {100 * y[i]:5.1f} {100 * mo[i]:5.1f}      | {100 * y[j]:5.1f} {100 * mo[j]:5.1f}     | {100 * y[k]:5.1f} {100 * mo[k]:5.1f}       | {y[i] / max(y[j], 1e-9):5.1f} {mo[i] / max(mo[j], 1e-9):5.1f}")
for k, R_ in MM.SEKTOREN.items(): zeile("Sektor " + k, {mm: R_["wb"] * f for mm, f in MM.SEKTOR_MIX[k].items()}, R_)
for c, R_ in MM.STAEDTE.items(): zeile(c, {mm: R_["wb"] * D["regionen"][c]["anteile"][mm] for mm in MIL}, R_)
y = MM.ECHT_V; mo = MM.anteile(st); i, j = LN.index("Likud"), LN.index("Shas")
print(f"Land: Likud echt {100 * y[i]:.1f} Modell {100 * mo[i]:.1f}, Shas echt {100 * y[j]:.1f} Modell {100 * mo[j]:.1f}")
