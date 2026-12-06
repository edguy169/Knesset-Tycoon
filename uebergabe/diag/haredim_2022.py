"""Haredim und rechtes Lager 2022, Zerlegung aus den gesicherten Läufen. Je Lauf die Wahl, die dem 1. November 2022 am nächsten liegt
(2021 bis 2023), gezähltes Ergebnis. Echt 2022, Shas 8,25 und UTJ 5,88 %, 18 Sitze, unter der Hürde 8,8 %.
Aufruf: python3 uebergabe/diag/haredim_2022.py /tmp/verlauf_v107"""
import sys, json, glob, statistics as st, datetime
D = datetime.date.fromisoformat
ziel = D("2022-11-01")
rows = []
for f in sorted(glob.glob(sys.argv[1] + "/*.json")):
    d = json.load(open(f))
    tage = sorted({x[0] for x in d["wahltag"] if "2021-01-01" <= x[0] <= "2023-12-31"}, key=lambda t: abs((D(t) - ziel).days))
    if not tage: continue
    t = tage[0]
    erg = {x[1]: x[3] for x in d["wahltag"] if x[0] == t}
    uh = dict(d["unter_huerde"]).get(t)
    har = sum(v for L, v in erg.items() if ("Shas" in L or "UTJ" in L) and v >= 3.25)
    har_alle = sum(v for L, v in erg.items() if "Shas" in L or "UTJ" in L)
    otz = [v for L, v in erg.items() if "Otzma" in L]
    rows.append((t, har, har_alle, uh, 120 * har / (100 - uh), 120 * har / (100 - 8.8), erg))
n = len(rows); md = lambda xs: round(st.median(xs), 2)
print("Läufe mit Wahl 2021 bis 2023:", n)
print("Haredim, Anteil der Listen mit Shas oder UTJ über der Hürde, Mitte", md([r[1] for r in rows]), "% (echt 14,13), alle", md([r[2] for r in rows]))
print("unter der Hürde, Mitte", md([r[3] for r in rows]), "% (echt 8,8)")
print("Sitze aus Anteil, Mitte", md([r[4] for r in rows]), ", mit echten 8,8 % unter der Hürde", md([r[5] for r in rows]), ", Gewinn", md([r[5] - r[4] for r in rows]))
print("mit echtem Anteil 14,13 % und Spielwert unter der Hürde", md([120 * 14.13 / (100 - r[3]) for r in rows]), ", echt 18,6")
print("Listen mit Shas oder UTJ in dieser Wahl:", {k: sum(1 for r in rows if k in r[6]) for k in sorted({L for r in rows for L in r[6] if "Shas" in L or "UTJ" in L})})
