"""Eichrunde 1.2, Ziel 3. Was bewegt mehr, Inhalte oder Köpfe. Gleiche Lage, je Partei eine Änderung, Anteil im Land vorher und nachher in Punkten.
python inhalt_kopf.py [Startwert] [Datum]"""
import os, sys, datetime, warnings, statistics as st
warnings.filterwarnings("ignore")
WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, WURZEL); os.chdir(WURZEL)
from kern import spiel, waehler as W, wahlneu as WN, politiker as PO
saat = int(sys.argv[1]) if len(sys.argv) > 1 else 1; ende = datetime.date.fromisoformat(sys.argv[2] if len(sys.argv) > 2 else "2016-01-10")
s = spiel.neues_spiel(saat)
while s.datum < ende: spiel.woche(s)
li = {p: [p] for p in W.PARTEIEN if p not in W.AUS_PARTEIEN}
def anteile(): WN.leute_setzen(s); a, _ = W.anteile_land(asc=W.setze_listen(li)); return {p: 100 * float(a.get(p, 0)) for p in li}
def dreh(p, d):
    q = W.M.D["positionen"][p]; alt = dict(q)
    for x, v in d.items(): q[x] = max(-100.0, min(100.0, q[x] + v))
    return lambda: q.update(alt)
def kopf(p, bek, bel, weg=False):
    c = PO.chef(s, p); alt = (c["bek"], dict(c.get("bel_m") or {}), c["status"])
    c["bek"] = max(0.0, min(100.0, c["bek"] + bek)); c["bel_m"] = {m: (c.get("bel_m") or {}).get(m, 0.0) + bel for m in W.MIL}
    def zurueck(): c["bek"], c["bel_m"], c["status"] = alt
    return zurueck
B = anteile(); print("Basis", {p: round(v, 1) for p, v in B.items() if v > 1})
V = {"Nation und Sicherheit 20 nach rechts": lambda p: dreh(p, {"N": 20, "S": 20}), "20 nach links": lambda p: dreh(p, {"N": -20, "S": -20}), "Nation und Sicherheit 40 nach rechts": lambda p: dreh(p, {"N": 40, "S": 40}), "40 nach links": lambda p: dreh(p, {"N": -40, "S": -40}),
     "Religion 30 religiöser": lambda p: dreh(p, {"R": 30}), "Religion 30 säkularer": lambda p: dreh(p, {"R": -30}), "Chef Bekanntheit −40": lambda p: kopf(p, -40, 0), "Chef Beliebtheit +15": lambda p: kopf(p, 0, 15), "Chef Beliebtheit −15": lambda p: kopf(p, 0, -15)}
P = [p for p in ("Likud", "Awoda", "Yesh Atid", "Kulanu", "Jüdisches Heim", "Yisrael Beiteinu", "Meretz") if p in li]
print("| Änderung | " + " | ".join(P) + " | Schnitt der Beträge in % des Werts |\n|" + "---|" * (len(P) + 2))
for n, f in V.items():
    z = []
    for p in P: zu = f(p); a = anteile(); zu(); z.append(a[p] - B[p])
    print(f"| {n} | " + " | ".join(f"{x:+.1f}" for x in z) + f" | {100 * st.mean(abs(x) / B[p] for x, p in zip(z, P)):.0f} |")
print("zurück", max(abs(anteile()[p] - B[p]) for p in li))
