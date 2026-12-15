"""Auswertung likud_kanal.py. Je Zeitraum Mittel des Anteils der Liste mit dem Likud (Punkte) und je Kanal die Änderung, wenn der Kanal
auf den Stand der Startwahl zurückgesetzt wird (positiv, der Kanal kostet den Likud so viel). Aufruf kanal_auswert.py NAME [NAME]"""
import json, glob, sys, collections
FEN = [("2016-2018", "2016-01-01", "2018-12-31"), ("2019", "2019-01-01", "2019-12-31"), ("2020", "2020-01-01", "2020-12-31"),
       ("2021", "2021-01-01", "2021-12-31"), ("2022", "2022-01-01", "2022-12-31"), ("2023-2026", "2023-01-01", "2026-12-31")]
E = []
for n in sys.argv[1:]:
    for f in glob.glob(f"/tmp/kanal_{n}/*.txt"):
        t = open(f).read().strip()
        if not t.startswith("##"): continue
        d = json.loads(t[2:])
        for w in d["wahlen"]: E.append(w)
KAN = ["Ausgangswert", "Laune", "Bindung", "Wahlkampf", "Kandidaten", "Positionen", "Beteiligung", "Anteile prag/prinz/kompr", "Spannen und Gewichte", "Regionen", "Flügel", "alle"]
for name, a, b in FEN:
    ws = [w for w in E if a <= w["datum"] <= b]
    # erste Wahl je Lauf im Zeitraum reicht nicht, alle Wahlen zählen
    if not ws: continue
    lk = lambda v: sum(x for L, x in v.items() if "Likud" in L.split("+"))
    base = sum(lk(w["basis"]) for w in ws) / len(ws)
    row = {k: sum(lk(w[k]) - lk(w["basis"]) for w in ws if k in w) / len(ws) for k in KAN}
    # wohin, je Kanal die Partei, die am meisten zurückgibt
    print(f"{name} ({len(ws)} Wahlen) Likud-Liste {base:.1f} |", ", ".join(f"{k} {v:+.1f}" for k, v in row.items()))
