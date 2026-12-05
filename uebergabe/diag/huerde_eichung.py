"""Eichung an der Hürde aus den Läufen in /tmp/verlauf (oder Verzeichnis als Argument). Allein angetretene Parteien 2016 bis 2026.
Wahre Umfrage, eigene Umfrage mit Messfehler und Hochrechnung der Partei beim Ereignis Listen gegen das Ergebnis.
Aufruf: python3 uebergabe/diag/huerde_eichung.py [Verzeichnis] [Streuung]"""
import json, glob, sys, math, statistics as st
v = sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf"; SD = float(sys.argv[2]) if len(sys.argv) > 2 else 0.8
P = []
for f in glob.glob(v + "/*.json"): P += [x for x in json.load(open(f)).get("umfrage_ergebnis", []) if x[0] >= "2016"]
def pf(a): return 0.5 * (1 + math.erf((3.25 - a) / (SD * math.sqrt(2))))
print(len(P), "Parteien allein, Streuung der Rechnung", SD)
for name, i in (("wahre Umfrage", 2), ("eigene Umfrage", 4), ("Hochrechnung", 5)):
    if not P or len(P[0]) <= i: continue
    print(name)
    for lo, hi in ((2.5, 3.25), (3.25, 4), (4, 5), (5, 6.5), (6.5, 9), (9, 14), (14, 40)):
        D = [x for x in P if lo <= x[i] < hi]
        if len(D) < 3: continue
        d = [x[3] - x[i] for x in D]
        print(f"  {lo:5} bis {hi:5}  n {len(D):4d}  Ergebnis minus Wert  Mittel {st.mean(d):+.2f}  Streuung {st.pstdev(d):.2f}  gescheitert {sum(1 for x in D if x[3] < 3.25):3d} ({100 * sum(1 for x in D if x[3] < 3.25) / len(D):3.0f} %)  gerechnet {100 * st.mean(pf(x[i]) for x in D):3.0f} %")
if P and len(P[0]) > 6:
    print("Chance zu scheitern, wie die Partei selbst sie rechnet (eigene Umfrage, eigene Bewegung)")
    Q = [x for x in P if x[6] is not None]
    for lo, hi in ((0.02, 0.1), (0.1, 0.2), (0.2, 0.35), (0.35, 0.6), (0.6, 0.9)):
        D = [x for x in Q if lo <= x[6] < hi]
        if D: print(f"  gerechnet {100 * lo:3.0f} bis {100 * hi:3.0f} %  n {len(D):4d}  Mittel gerechnet {100 * st.mean(x[6] for x in D):3.0f} %  gescheitert {100 * sum(1 for x in D if x[3] < 3.25) / len(D):3.0f} %")
