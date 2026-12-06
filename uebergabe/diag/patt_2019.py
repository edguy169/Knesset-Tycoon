"""Warum gibt es 2019 bis 2022 kein Patt. Sitze des rechten Lagers mit Kulanu und Yisrael Beiteinu an den echten Wahltagen (Wahlabsicht mit
Bonus für das Amt), aus den Läufen des Verlaufstests. Echt April 2019 rechts 56 (Likud 35, Shas 8, UTJ 8, Union der Rechten 5), Kulanu 4,
Yisrael Beiteinu 5. September 2019 rechts 55, Yisrael Beiteinu 8. 2020 rechts 58, Yisrael Beiteinu 7.
Aufruf: python3 uebergabe/diag/patt_2019.py /tmp/verlauf_v111"""
import sys, json, glob, statistics as st
R = [json.load(open(f)) for f in sorted(glob.glob(sys.argv[1] + "/*.json"))]
def sitze(x, name): return sum(n for L, n in x["listen"].items() if name in L.split("+"))
ECHT = {"2019a": (56, 4, 5), "2019b": (55, 0, 8), "2020": (58, 0, 7), "2021": (52, 0, 7), "2022": (64, 0, 6)}
print("Stichtag | rechts Mitte (echt) | Kulanu (echt) | Yisrael Beiteinu (echt) | rechts mit Kulanu ab 61 in | rechts mit beiden ab 61 in | rechts allein ab 61 in")
for t, (er, ek, ey) in ECHT.items():
    X = [r[t].get("wahl", r[t]) for r in R if t in r]
    re = [x["rechts"] for x in X]; ku = [sitze(x, "Kulanu") for x in X]; yb = [sitze(x, "Yisrael Beiteinu") for x in X]
    # Kulanu auf einer Liste mit dem Likud zählt schon bei rechts
    kuf = [0 if any("Kulanu" in L.split("+") and "Likud" in L.split("+") for L in x["listen"]) else k for x, k in zip(X, ku)]
    print(f"{t} | {st.median(re)} ({er}) | {st.median(ku)} ({ek}) | {st.median(yb)} ({ey}) | {sum(1 for a, b in zip(re, kuf) if a + b >= 61)} von {len(X)} | {sum(1 for a, b, c in zip(re, kuf, yb) if a + b + c >= 61)} | {sum(1 for a in re if a >= 61)}")
reg = [x for r in R for x in r["regierungen"] if "2019" <= x[:4] <= "2022" and "keine" not in x[11:27]]
def teile(x): return x[11:].split(" (")[0].replace("Regierung ", "").split("+")
lik = [teile(x) for x in reg if teile(x)[0] == "Likud"]
print("Regierungen des Likud 2019 bis 2022:", len(lik), "| mit Kulanu", sum(1 for t in lik if "Kulanu" in t), "| mit Yisrael Beiteinu", sum(1 for t in lik if "YB" in t or "Yisrael Beiteinu" in t), "| mit Mitte-links", sum(1 for t in lik if set(t) & {"ZU", "Awoda", "YA", "Yesh Atid", "Hatnua", "Meretz"}), "| nur rechts und Haredim", sum(1 for t in lik if not set(t) & {"ZU", "Awoda", "YA", "Yesh Atid", "Hatnua", "Meretz", "Kulanu", "YB", "Yisrael Beiteinu"}))
