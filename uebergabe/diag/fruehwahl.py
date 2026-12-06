"""Zweite Wahl im Jahr 2015 (Folgeauftrag zu v9, Punkt 2). Erste Regierung und der Weg zur Neuwahl bis Ende 2015 je Lauf.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/fruehwahl.py von bis"""
import sys, os, datetime, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel
c = collections.Counter()
for sw in range(int(sys.argv[1]), int(sys.argv[2])):
    s = spiel.neues_spiel(sw)
    while s.datum < datetime.date(2015, 12, 28): spiel.woche(s)
    reg = next((x[1] for x in s.chronik if x[1].startswith("Regierung ")), "keine")
    weg = [x for x in s.chronik if x[0] > "2015-03-20" and any(k in x[1] for k in ("Auflösungsgesetz", "Bestätigung gescheitert", "Neuwahl am", "verlässt die Koalition", "Misstrauen", "Haushalt gescheitert", "keine Regierung"))]
    neu = next((x for x in weg if "Neuwahl am" in x[1]), None)
    alle = [x for x in s.chronik if x[0] > "2015-03-20"]
    vor = [x[1][:70] for x in alle if neu and x[0] <= neu[0] and any(k in x[1] for k in ("verlässt", "Auflösungsgesetz", "Bestätigung", "Erweiterung", "Nachverhandlung", "wirft", "platzen", "ohne Mehrheit", "Misstrauen"))]
    grund = " > ".join(vor[-3:]) if neu else "keine Neuwahl 2015"
    c[(reg.split(" (")[0][:60], grund)] += 1
    print("##", sw, reg[:80], "|", grund, "|", neu[0] if neu else "")
for k, v in c.most_common(): print("###", v, k)
