"""Eichrunde 1.2, Ziel 12. Wie viele Prozent holt eine neue Partei des Spielers aus dem Stand, nach Milieu und Bekanntheit des Chefs, Position in der Mitte
ihres Milieus. python eigene_partei.py [Startwert] [Datum]"""
import os, sys, datetime, warnings
warnings.filterwarnings("ignore")
WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, WURZEL); os.chdir(WURZEL)
from kern import spiel, waehler as W, politiker as PO
s = spiel.neues_spiel(int(sys.argv[1]) if len(sys.argv) > 1 else 1); ende = datetime.date.fromisoformat(sys.argv[2] if len(sys.argv) > 2 else "2018-10-01")
while s.datum < ende: spiel.woche(s)
li = getattr(s, "listen", None) or W._START_LISTEN
print(s.datum, "| Milieu | " + " | ".join(f"bekannt {b}" for b in (25, 45, 65, 85)) + " |\n|" + "---|" * 5)
for m in W.MIL:
    if m == "Drusen": continue
    pos = {x: sum(W.M.D["spannen"][m][x][:2]) / 2 for x in "SNRWF"}
    print(f"| {m} | " + " | ".join(f"{W.probeumfrage(pos, [m], ('Test', b, 55, m), None, (), li) / 1.2:.1f}" for b in (25, 45, 65, 85)) + " |")
