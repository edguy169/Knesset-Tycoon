"""Meretz im Säkularen Zentrum je Teilgruppe, mit und ohne Ausgangswert, dazu Awoda, Hatnua, Yesh Atid, Kulanu. Stand zum Start 2015.
Zweites Argument ist das Gewicht der Sicherheit im Säkularen Zentrum (15 Randachse, 20 Nebenachse).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/zentrum_sicherheit.py Startwert Gewicht"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import waehler as W
import kern.modell as MM
gew = float(sys.argv[2]); W.M.D["gewichte"]["Säkulares Zentrum"]["S"] = gew
from kern import spiel
s = spiel.neues_spiel(int(sys.argv[1]))
print("Gewicht Sicherheit im Zentrum", W.M.D["gewichte"]["Säkulares Zentrum"]["S"], "Stufe", W.M.stufe("Säkulares Zentrum", "S"))
PS = ["Meretz", "Awoda", "Hatnua", "Yesh Atid", "Kulanu", "Likud"]
listen = {L: list(ps) for L, ps in W._START_LISTEN.items()}
def tabelle(titel):
    W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R
    print(titel)
    for g, (m, a) in enumerate(MM.GRUPPEN):
        if m != "Säkulares Zentrum": continue
        print(f"   {a:6s} " + "  ".join(f"{p[:9]} {100 * float(R['share_P'][g, W.PARTEIEN.index(p)]):4.1f}" for p in PS))
tabelle("mit Ausgangswert (Anteil der Stimmen der Gruppe in %)")
print("Ausgangswert:", {p: round(W.PARTEI_ASC.get(p, 0), 2) for p in PS})
alt = dict(W.PARTEI_ASC)
for p in W.PARTEI_ASC:
    if W.PARTEI_ASC[p] > -40: W.PARTEI_ASC[p] = 0.0
tabelle("ohne Ausgangswert")
W.PARTEI_ASC.update(alt)
a, _ = W.anteile_land(asc=W.setze_listen(listen)); print("Startwahl, Anteile in %:", {L: round(100 * v * (1 - W.ANDERE_ANTEIL), 2) for L, v in a.items() if L in ("Meretz", "Zionistische Union", "Yesh Atid", "Kulanu", "Likud")})
