"""Meretz ohne Ausgangswert. Woher kommen die Stimmen, wie hoch ist die Bindung, und welche Größe müsste sich wie stark ändern, damit
Meretz ohne Ausgangswert über 3,25 % bleibt. Stand Start 2015, die anderen Parteien behalten ihren Ausgangswert.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/meretz_heimat.py"""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import waehler as W, spiel
import kern.modell as MM
s = spiel.neues_spiel(0)
listen = {L: list(ps) for L, ps in W._START_LISTEN.items()}
f = 100 * (1 - W.ANDERE_ANTEIL); j = W.PARTEIEN.index("Meretz")
def meretz(): a, _ = W.anteile_land(asc=W.setze_listen(listen)); return f * a["Meretz"]
def je_milieu():
    R = W.M.R; out = {}
    for g, (m, a) in enumerate(MM.GRUPPEN):
        out.setdefault(m, []).append((a, round(100 * float(R["share_P"][g, j]), 1)))
    return out
print("Start, Meretz", round(meretz(), 2), "%, Anteil je Gruppe in %:")
for m, v in je_milieu().items(): print("   ", m, v)
print("Bindung (VG) Meretz:", {m: round(float(W.VG[i]), 2) for i, (m, p) in enumerate(W.PAARE) if p == "Meretz"})
print("Bindung im Säkularen Zentrum:", {p: round(float(W.VG[i]), 2) for i, (m, p) in enumerate(W.PAARE) if m == "Säkulares Zentrum"})
print("Kandidaten:", {p: MM.KANDIDATEN.get(L) for L, ps in listen.items() for p in ps if p in ("Meretz", "Awoda", "Yesh Atid", "Hatnua")})
alt = W.PARTEI_ASC["Meretz"]; W.PARTEI_ASC["Meretz"] = 0.0
print("ohne Ausgangswert", round(meretz(), 2), "%")
vg0 = np.array(W.VG, float)
for fak in (1.5, 2, 3):
    vg = vg0.copy()
    for i, (m, p) in enumerate(W.PAARE):
        if p == "Meretz": vg[i] = min(1.0, vg0[i] * fak)
    W.VG = vg; print(f"   Bindung mal {fak} (höchstens 1): {meretz():.2f} %", {m: round(float(vg[i]), 2) for i, (m, p) in enumerate(W.PAARE) if p == "Meretz"})
W.VG = vg0
i_z = next((i for i, (m, p) in enumerate(W.PAARE) if p == "Meretz" and m == "Säkulares Zentrum"), None)
for wert in (0.3, 0.5, 0.75, 1.0):
    vg = vg0.copy()
    if i_z is not None: vg[i_z] = wert
    W.VG = vg; print(f"   Bindung im Säkularen Zentrum {wert}: {meretz():.2f} %")
W.VG = vg0
for a in (0.2, 0.39, 0.6, 0.78): W.PARTEI_ASC["Meretz"] = a; print(f"   Ausgangswert {a}: {meretz():.2f} %")
W.PARTEI_ASC["Meretz"] = alt
