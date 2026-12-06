"""Warum gibt es so viele Proteste wegen der Sicherheitslage. Ein Lauf, je Halbjahr die Sicherheitslage je Region, der Druck je Milieu
und die Bedrohung je Einheit. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/sicherheit_protest.py Startwert Endjahr"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, land as LD
D = datetime.date
s = spiel.neues_spiel(int(sys.argv[1])); ende = D(int(sys.argv[2]), 12, 28)
spiel.woche(s)
print("Start, Lage je Region:", {r: round(v) for r, v in s.lage.items()})
print("Start, Druck Sicherheit je Milieu:", {m[:12]: round(LD.druck_milieu(s, m)["sicherheit"], 2) for m in LD.MIL})
print("Start, Bedrohung:", {e: round(LD.bedrohung(s, e)) for e in s.bedrohung})
n = 0
while s.datum < ende:
    spiel.woche(s); n += 1
    if n % 26 == 0:
        print(s.datum, "Lage", " ".join(f"{r[:8]} {v:3.0f}" for r, v in s.lage.items()))
        print("     Druck", " ".join(f"{m[:9]} {LD.druck_milieu(s, m)['sicherheit']:.2f}" for m in LD.MIL), "| Bedrohung", " ".join(f"{e[:6]} {LD.bedrohung(s, e):.0f}" for e in s.bedrohung), "| Einsatz", (s.einsatz or {}).get("umfang"))
import collections
c = collections.Counter(x.split(" wegen ")[1].split(" (")[0] + " " + x.split(" wegen ")[0][8:] for d, x in s.chronik if x.startswith("Protest ") and " wegen " in x and "(Druck" in x)
print("Proteste wegen Kennzahlen:", c.most_common(12))
print("Zwischenfälle und Einsätze:", collections.Counter(x.split(",")[0][:40] for d, x in s.chronik if any(k in x for k in ("Raketen", "Anschlag", "Zwischenfall", "Einsatz", "Krieg"))).most_common(12))
