"""Sicherheit im Säkularen Zentrum als Nebenachse (Vorschlag des anderen Claude), mit neu geeichten Ausgangswerten.
Die Stufe wird vor dem Laden des Wählermodells gesetzt, die Eichung der Startwahl läuft danach neu.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/zentrum_stufe.py basis|neben15|neben20"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import kern.modell as MM
var = sys.argv[1]; K = [c for c in vars(MM).values() if isinstance(c, type) and hasattr(c, "stufe")][0]
_alt = K.stufe
if var != "basis":
    def stufe(self, m, a):
        if m == "Säkulares Zentrum" and a == "S": return "neben"
        return _alt(self, m, a)
    K.stufe = stufe
if os.environ.get("MERETZ_W"): MM.D0["positionen"]["Meretz"]["W"] = float(os.environ["MERETZ_W"])   # nur Messung, Position der Partei auf der Wirtschaft
if os.environ.get("MERETZ_S"): MM.D0["positionen"]["Meretz"]["S"] = float(os.environ["MERETZ_S"])
from kern import waehler as W
if var == "neben20": W.M.D["gewichte"]["Säkulares Zentrum"]["S"] = 20.0
from kern import spiel
s = spiel.neues_spiel(0)
listen = {L: list(ps) for L, ps in W._START_LISTEN.items()}
f = 100 * (1 - W.ANDERE_ANTEIL)
a, _ = W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R
PS = ["Meretz", "Awoda", "Hatnua", "Yesh Atid", "Kulanu"]
print(var, "Stufe", W.M.stufe("Säkulares Zentrum", "S"), "Gewicht", W.M.D["gewichte"]["Säkulares Zentrum"]["S"])
print("   Ausgangswert nach der Eichung:", {p: round(W.PARTEI_ASC[p], 2) for p in PS + ["Likud"]})
print("   Startwahl %:", {L: round(f * v, 2) for L, v in a.items() if L in ("Meretz", "Zionistische Union", "Yesh Atid", "Kulanu", "Likud")})
for g, (m, an) in enumerate(MM.GRUPPEN):
    if m == "Säkulares Zentrum": print(f"   {an:6s}", " ".join(f"{p[:9]} {100 * float(R['share_P'][g, W.PARTEIEN.index(p)]):4.1f}" for p in PS))
alt = W.PARTEI_ASC["Meretz"]
for k in (0.5, 0.25, 0):
    W.PARTEI_ASC["Meretz"] = alt * k; a, _ = W.anteile_land(asc=W.setze_listen(listen)); print(f"   Meretz mit Ausgangswert mal {k}: {f * a['Meretz']:.2f} %")
W.PARTEI_ASC["Meretz"] = alt
