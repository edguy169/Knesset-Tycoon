"""Diagnose (Folgeauftrag zu v15, Punkt 1). Warum Gantz bis zur Wahl 2019 nicht gründet. Je 4 Wochen im Jahr vor der Wahl sein Stand
nach den Bedingungen der Gründung durch Parteilose. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/gantz.py LAUF"""
import sys, datetime, json, collections; sys.path.insert(0, '.')
from kern import spiel, politiker as PO, waehler as W
s = spiel.neues_spiel(int(sys.argv[1])); g = next(q for q in s.politiker if q["name"] == "Benny Gantz")
grund = collections.Counter(); werte = []; n = 0
print("## Start", {k: g.get(k) for k in ("typ", "anteil", "milieu", "bek", "bel", "abkuehlung", "partei")}, "Pos", g["pos"])
while s.datum < datetime.date(2019, 4, 9):
    spiel.woche(s)
    t = s.termine.get("knesset")
    if not t or (t - s.datum).days > 365 or s.datum.year < 2017: continue
    n += 1
    if g["partei"] is not None: grund["hat schon eine Partei: " + str(g["partei"])] += 1; continue
    if g["status"] != "aktiv": grund["nicht aktiv"] += 1; continue
    if g.get("amt"): grund["hat ein Amt"] += 1; continue
    if g.get("abkuehlung") and str(s.datum) < g["abkuehlung"]: grund["Abkühlung bis " + g["abkuehlung"]] += 1; continue
    drin = [m for m in W.M.D["spannen"] if all(W.M.D["spannen"][m][ax][0] - PO.SPANNE_TOL <= g["pos"][ax] <= W.M.D["spannen"][m][ax][1] + PO.SPANNE_TOL for ax in "SNRWF")]
    if not drin: grund["liegt in keiner Spanne"] += 1; continue
    if getattr(s, "gruendungen", 0) >= 2 and getattr(s, "gruendung_termin", None) == t: grund["schon 2 Gründungen in dieser Wahlperiode"] += 1; continue
    if PO.zu_viele_parteien(): grund["zu viele Parteien"] += 1; continue
    w = PO.gruend_wert(g); hc = PO.huerden_chance(g); werte.append((str(s.datum), round(w, 1), round(hc, 2)))
    if w <= 20: grund["Wert der eigenen Partei bis 20"] += 1
    else: grund["könnte gründen (Chance 50 % im Jahr)"] += 1
print("## Wochen im Fenster", n, dict(grund))
print("## Wert und Chance auf die Hürde", werte[::6][:10])
print("## Chronik", [(str(d), x[:110]) for d, x in s.chronik if "Gantz" in x][:10], "| Wahlen", [str(d) for d, x in s.chronik if x.startswith("Knessetwahl")])
