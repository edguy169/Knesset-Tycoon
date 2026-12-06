"""Flügel und erwartete Koalition, einzeln und zusammen. Meretz und Arbeitspartei je Gruppe im Säkularen Zentrum, ohne Ausgangswert,
eine Woche nach dem Start (damit der Zusatznutzen gerechnet ist), Listen wie 2015.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/zentrum_koal.py fluegel|ohne  koal|ohne"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
if sys.argv[2] == "ohne": os.environ["KT_AUS"] = (os.environ.get("KT_AUS", "") + ",koal_erw").strip(",")
import kern.modell as MM
if sys.argv[1] == "ohne":
    alt = {"Säkulares Zentrum": {"W": 0, "R": -1, "S": 0, "F": -1, "N": 0}, "Nationalreligiöse": {"W": 0, "R": 1, "S": 1, "F": 0, "N": 1}, "Traditionelle": {"W": 0, "R": 1, "S": 1, "F": 0, "N": 1}}
    for m, r in alt.items(): MM.D0["fluegel"][m] = [{"name": "einziger", "anteil": 1.0, "richtung": r}]
from kern import waehler as W, spiel
s = spiel.neues_spiel(0); spiel.woche(s)
listen = {L: list(ps) for L, ps in W._START_LISTEN.items()}
for p in W.PARTEI_ASC:
    if W.PARTEI_ASC[p] > -40: W.PARTEI_ASC[p] = 0.0
a, _ = W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R; f = 100 * (1 - W.ANDERE_ANTEIL)
print(f"Flügel {sys.argv[1]:7s} Koalition {sys.argv[2]:5s} | im Land Meretz {f * a['Meretz']:.2f} % Zionistische Union {f * a['Zionistische Union']:.2f} Yesh Atid {f * a['Yesh Atid']:.2f} Likud {f * a['Likud']:.2f} Kulanu {f * a['Kulanu']:.2f} Shas {f * a['Shas']:.2f}")
for an in MM.ANT:
    g = MM.GRUPPEN.index(("Säkulares Zentrum", an))
    print(f"      {an:6s}", " ".join(f"{p[:9]} {100 * float(R['share_P'][g, W.PARTEIEN.index(p)]):4.1f}" for p in ("Meretz", "Awoda", "Hatnua", "Yesh Atid", "Kulanu")))
