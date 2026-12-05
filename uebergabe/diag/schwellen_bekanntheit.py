"""Wie viele Politiker erreichen Ende 2018 die Schwellen bei der Bekanntheit (Gründung durch Parteilose ab 60, Herausforderung
Überzeugter ab 50, Strippenzieher ab 40, Austritt um zu gründen über den Politikerwert). Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/schwellen_bekanntheit.py Startwert"""
import sys, os, datetime, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, politiker as PO
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2018, 12, 3): spiel.woche(s)
A = PO.aktive(s); C = collections.Counter()
los = [p for p in A if p["partei"] is None and p["amt"] is None and p["typ"] != "Loyalist"]
C["Parteilose ohne Amt, kein Loyalist"] = len(los)
for g in (60, 50, 40, 30): C[f"  davon Bekanntheit ab {g}"] = sum(p["bek"] >= g for p in los)
C["  davon ab 60 und Wert über 20 (gründet)"] = sum(p["bek"] >= 60 and PO.gruend_wert(p) > 20 for p in los)
C["  davon ab 40 und Wert über 20"] = sum(p["bek"] >= 40 and PO.gruend_wert(p) > 20 for p in los)
mit = [p for p in A if p["partei"] and not p["chef"]]
C["in einer Partei, nicht Chef"] = len(mit)
C["  kann gründen (Politikerwert)"] = sum(PO.kann_gruenden(p) for p in mit)
C["  ohne Amt an der Obergrenze (bis 2 Punkte)"] = sum(1 for p in mit if not p["amt"] and p["bek"] >= PO.obergrenze(p) - 2)
C["  Überzeugter ab 50"] = sum(p["typ"] == "Überzeugter" and p["bek"] >= 50 for p in mit); C["  Überzeugter gesamt"] = sum(p["typ"] == "Überzeugter" for p in mit)
C["  Strippenzieher ab 40"] = sum(p["typ"] == "Strippenzieher" and p["bek"] >= 40 for p in mit); C["  Strippenzieher gesamt"] = sum(p["typ"] == "Strippenzieher" for p in mit)
C["  Egoist oder Volkstribun ab 60"] = sum(p["typ"] in ("Egoist", "Volkstribun") and p["bek"] >= 60 for p in mit)
for k, v in C.items(): print(f"{k:48s} {v}")
print("Parteilose ab 30:", sorted([(p["name"], p["bek"], p["bel"], p["typ"], round(PO.gruend_wert(p))) for p in los if p["bek"] >= 30], key=lambda z: -z[1])[:10])
print("einfache Abgeordnete kleiner Parteien (Grenze, Bekanntheit):", [(p["name"].split()[-1], p["partei"], PO.obergrenze(p), p["bek"]) for p in mit if not p["amt"] and p["name"].split()[-1] in ("Levy-Abekasis", "Shaked", "Bennett", "Ya'alon", "Feiglin", "Sa'ar", "Gantz", "Kahlon")])
G = []
for p in mit:
    if p["amt"] and p["amt"] != "Bürgermeister": continue
    ch = PO.chef(s, p["partei"]); g = p["groll_partei"].get(p["partei"], 0) + (p["groll_person"].get(ch["name"], 0) if ch else 0)
    G.append((round(g), PO.AUSTRITT[p["typ"]][0], p["name"], p["typ"], p["bek"], bool(PO.kann_gruenden(p))))
G.sort(reverse=True)
print("ohne Amt, nicht Chef:", len(G), "| Groll ab Schwelle für den Austritt:", sum(1 for g in G if g[0] >= g[1]), "| Groll ab 20:", sum(1 for g in G if g[0] >= 20), "| mit Amt (treten nie aus):", len(mit) - len(G))
print("höchster Groll:", G[:6])
print("Austritte und Entlassungen bis Ende 2018:", [x[0].isoformat() + " " + x[1][:60] if hasattr(x[0], "isoformat") else str(x[0]) + " " + x[1][:60] for x in s.chronik if "verlässt" in x[1] or "tritt aus" in x[1] or "entlässt" in x[1] or "entlassen" in x[1]][:8])
