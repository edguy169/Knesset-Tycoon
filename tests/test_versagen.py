"""Prüffall: großer Anschlag der Hamas im Oktober 2017 mit Stärke 100, danach Einsatz und Einheitsregierung."""
import sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel, land
s = spiel.neues_spiel(1)
while s.datum < datetime.date(2017, 10, 2): spiel.woche(s)
spiel.umfrage(s, 100000); vor = s.umfragen[-1][1]
st = 100.0; s.melde("Testfall großer Anschlag")
land._anlass(s, st, "Hamas")
for m in land.MIL:
    if m != "Arabische Bürger": s.reize.append([m, -0.15 * st, "regierung", 0.0, 1.0])
s.versagen_bis = s.datum + datetime.timedelta(days=365)
for w in range(12): spiel.woche(s)
spiel.umfrage(s, 100000); nach = s.umfragen[-1][1]
for d, x in s.chronik:
    if d >= "2017-09" and any(k in x for k in ("Einsatz", "Einheit", "Testfall", "Ministerpräsident")): print(d, x)
print("vorher", {k: v for k, v in vor.items() if v}); print("nachher", {k: v for k, v in nach.items() if v})
print("Koalition", s.regierung["koalition"])
