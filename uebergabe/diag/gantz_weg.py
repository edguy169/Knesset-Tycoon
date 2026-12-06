"""Gantz bis Ende 2019. Wo steht er (parteilos, Partei, Amt), was ergibt die Probeumfrage für eine eigene Partei, wann gründet er,
wie weit liegt seine Partei von Yesh Atid auf den Achsen entfernt, die für das Gespräch zählen (Gewicht beider zusammen ab 5, Fenster 25).
Die Probeumfrage hier rechnet ohne Zufall und kann den Lauf leicht verändern (eigene Messung, nicht die Läufe des Verlaufstests).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/gantz_weg.py Startwert"""
import sys, os, datetime, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, politiker as PO
D = datetime.date
sw = int(sys.argv[1]); s = spiel.neues_spiel(sw); A = sys.modules["abgeleitet"]
g = next(p for p in s.politiker if p["name"] == "Benny Gantz")
out = dict(sw=sw, weg=[], probe=[], chronik=[]); n0 = 0; letzter = None
if sw == 0:
    print("Gantz", g["pos"], "Typ", g["typ"], "Bekanntheit", g["bek"], "Beliebtheit", g["bel"], "Abkühlung bis", g.get("abkuehlung"))
    print("Yesh Atid", {a: round(A.POS["Yesh Atid"][a]) for a in "SNRWF"}, "Gewicht je Achse", {a: A.w("Yesh Atid", a) for a in "SNRWF"})
    mils = PO.ziele_aus_chef(g); st = PO.stufen_neu(g["pos"], mils); print("Partei Gantz, Zielmilieus", mils, "Stufen", st)
while s.datum < D(2020, 1, 6):
    spiel.woche(s)
    for d, x in s.chronik[n0:]:
        if "Gantz" in x: out["chronik"].append(d + " " + x[:110])
    n0 = len(s.chronik)
    stand = (g.get("partei"), g.get("amt"), bool(g.get("chef")))
    if stand != letzter: out["weg"].append([str(s.datum), *stand]); letzter = stand
    if s.datum >= D(2018, 1, 1) and g.get("partei") is None and s.datum.isocalendar()[1] % 8 == 0:
        t = s.termine.get("knesset"); ls_ = getattr(s, "listen", None) or W._START_LISTEN
        R_alt = getattr(W.M, "R", None)
        try: sitze = W.probeumfrage(g["pos"], PO.ziele_aus_chef(g), (g["name"], g["bek"], g["bel"], g["milieu"]), None, (), ls_)
        except AssertionError: sitze = None
        W.M.R = R_alt
        out["probe"].append([str(s.datum), (t - s.datum).days if t else None, round(sitze, 1) if sitze is not None else None, g["bek"], round(g["bel"]), getattr(s, "gruendungen", 0), len(W.PARTEIEN)])
pg = [p for p in A.POS if "Gantz" in p]
if pg:
    p = pg[0]
    out["abstand"] = {a: [round(A.POS[p][a]), round(A.POS["Yesh Atid"][a]), A.w(p, a), A.w("Yesh Atid", a)] for a in "SNRWF"}
    out["redet"] = all(abs(A.POS[p][a] - A.POS["Yesh Atid"][a]) <= 25 for a in "SNRWF" if A.w(p, a) + A.w("Yesh Atid", a) >= 5)
os.makedirs("/tmp/gantz", exist_ok=True); json.dump(out, open(f"/tmp/gantz/{sw}.json", "w"), ensure_ascii=False)
print(json.dumps(out, ensure_ascii=False)[:1500])
