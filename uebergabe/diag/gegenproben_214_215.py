"""Messskript zum Bericht v24 (Gegenproben zu 214 und 215). Aufruf: python3 uebergabe/diag/gegenproben_214_215.py ORDNER [ORDNER ...]
214: Anteil des Likud und der Liste Gantz (Blau-Weiß) bei den Russischsprachigen an der ersten Wahl 2019 (echt 26,7 und 15,1 %, Hanin),
Sitze von Yisrael Beiteinu an der zweiten Wahl 2019 (echt 8). 215: Shas und Kulanu in den Umfragen 2018 (echt etwa 4 bis 6 und 6
Sitze), Likud (echt etwa 29 bis 31), dazu die Traditionellen an der ersten Wahl 2019 (Likud, Shas)."""
import json, glob, sys, statistics as st
def summe_mit(d, p): return sum(v for L, v in d.items() if p in L.split("+"))
for o in sys.argv[1:]:
    ru_l, ru_g, yb, tr_l, tr_s, um = [], [], [], [], [], {"Likud": [], "Kulanu": [], "Shas": [], "Yesh Atid": []}
    for f in glob.glob(o + "/*.json"):
        d = json.load(open(f))
        mw = [x for x in d.get("milieu_wahl", []) if x[0] >= "2019-01-01"]
        if mw:
            ru = mw[0][1].get("Russischsprachige", {}); tr = mw[0][1].get("Traditionelle", {})
            ru_l.append(summe_mit(ru, "Likud")); ru_g.append(summe_mit(ru, "Partei Gantz")); tr_l.append(summe_mit(tr, "Likud")); tr_s.append(summe_mit(tr, "Shas"))
        if d.get("2019b"): yb.append(summe_mit(d["2019b"].get("listen", {}), "Yisrael Beiteinu"))
        for k, u in (d.get("umfrage_halbjahr") or {}).items():
            if k.startswith("2018"):
                for p in um: um[p].append(summe_mit(u, p))
    m = lambda x: round(st.median(x), 1) if x else "-"
    print(f"{o}: erste Wahl 2019 ({len(ru_l)} Läufe) Russischsprachige Likud {m(ru_l)} % (echt 26,7), Liste Gantz {m(ru_g)} % (echt 15,1) | Traditionelle Likud {m(tr_l)} %, Shas {m(tr_s)} %")
    print(f"   Yisrael Beiteinu an der zweiten Wahl 2019, Sitze Mitte {m(yb)} (echt 8) | Umfragen 2018, Sitze Mitte " + ", ".join(f"{p} {m(v)}" for p, v in um.items()) + " (echt Likud 29 bis 31, Kulanu 6, Shas 4 bis 6)")
