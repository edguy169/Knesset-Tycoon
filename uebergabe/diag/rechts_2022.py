"""Rechtes Lager 2022 (echt 64 Sitze), Zerlegung aus den Läufen des Verlaufstests (Stand am 1. November 2022, Wahlabsicht mit Bonus für das Amt).
Echt 2022 in % der Stimmen: Likud 23,41, Religiöser Zionismus 10,84, Shas 8,25, UTJ 5,88, zusammen 48,38 über der Hürde, Jüdisches Heim 1,19 darunter.
Unter der Hürde zusammen 8,8 % (Meretz 3,16, Balad 2,91, Jüdisches Heim 1,19, übrige).
Aufruf: python3 uebergabe/diag/rechts_2022.py /tmp/verlauf_v109"""
import sys, json, glob, statistics as st
R = [json.load(open(f)) for f in sorted(glob.glob(sys.argv[1] + "/*.json"))]
X = [r["2022"].get("wahl", r["2022"]) for r in R if "2022" in r and "anteil" in r["2022"].get("wahl", r["2022"])]
md = lambda v: round(st.median(v), 1); mw = lambda v: round(st.mean(v), 1)
n = len(X); print("Läufe", n)
re = [x["anteil"]["rechts"] for x in X]; ru = [x["unter"]["rechts"] for x in X]; ha = [x["anteil"]["haredim"] for x in X]
un = [sum(x["unter"].values()) for x in X]; sr = [x["rechts"] for x in X]; sh = [x["haredim"] for x in X]
print("Sitze rechts Mitte", md(sr), "Mittel", mw(sr), "(echt 64) | Haredim Mitte", md(sh), "Mittel", mw(sh), "(echt 18)")
print("Stimmen rechts Mitte", md(re), "Mittel", mw(re), "% (echt 49,57 mit Jüdischem Heim) | davon unter der Hürde Mittel", mw(ru), "(echt 1,19), in", sum(1 for v in ru if v > 0), "Läufen")
print("Stimmen Haredim Mitte", md(ha), "Mittel", mw(ha), "% (echt 14,13) | rechts ohne Haredim Mittel", mw([a - b for a, b in zip(re, ha)]), "(echt 35,44)")
print("unter der Hürde alle Lager Mittel", mw(un), "% (echt 8,8), Mitte-links", mw([x["unter"]["mitte"] for x in X]), "arabisch", mw([x["unter"]["arabisch"] for x in X]), "übrige", X[0]["unter"]["andere"])
# Gegenrechnung, Sitze aus Stimmen: Anteil über der Hürde durch alle Stimmen über der Hürde mal 120
ist = [120 * (a - u) / (100 - g) for a, u, g in zip(re, ru, un)]
a = [120 * (a - u) / (100 - 8.8) for a, u in zip(re, ru)]                 # echte Stimmen unter der Hürde insgesamt
b = [120 * (a_ - u + (14.13 - h)) / (100 - g) for a_, u, h, g in zip(re, ru, ha, un)]   # Haredim mit echtem Anteil, zusätzlich
c = [120 * a_ / (100 - g) for a_, g in zip(re, un)]                       # rechte Listen alle über der Hürde (Otzma und andere)
print(f"Sitze rechts aus den Stimmen gerechnet, Mittel {mw(ist)}")
print(f"   mit 8,8 % unter der Hürde wie in echt                         {mw(a)}  ({mw(a) - mw(ist):+.1f})")
print(f"   mit dem echten Stimmenanteil der Haredim (14,13 %) zusätzlich   {mw(b)}  ({mw(b) - mw(ist):+.1f}), das wären aber Stimmen von außerhalb des Lagers")
print(f"   wenn keine rechte Liste unter der Hürde bliebe                 {mw(c)}  ({mw(c) - mw(ist):+.1f})")
oz = [r for r in R if "2022" in r and not any("Otzma" in k.split("+") for k in r["2022"].get("wahl", r["2022"])["listen"])]
mit = [r["2022"].get("wahl", r["2022"])["rechts"] for r in R if "2022" in r and r not in oz]
print("Otzma ohne Sitz in", len(oz), "Läufen, rechts dort Mittel", mw([r["2022"].get("wahl", r["2022"])["rechts"] for r in oz]) if oz else None, ", sonst", mw(mit), "| rechts unter der Hürde dort Mittel", mw([r["2022"].get("wahl", r["2022"])["unter"]["rechts"] for r in oz]) if oz else None)
