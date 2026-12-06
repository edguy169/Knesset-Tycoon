"""Auswertung zu likud_weg.py: Stimmen des Likud je Milieu und Anteil in Punkten aller Stimmen, 2015 und Januar 2019, neuer Stand
gegen v111, Mittel über die Startwerte. Aufruf: python3 uebergabe/diag/likud_weg_auswertung.py neu.json v111.json"""
import sys, json
def lade(f):
    d = json.load(open(f)); out = {}
    for jahr in ("2015", "2019"):
        acc = {}; n = 0
        for sw, r in d.items():
            b = r[jahr]; tot = sum(v["gew"] for k, v in b.items() if k != "_land"); n += 1
            for k, v in b.items():
                if k == "_land": continue
                for p in ("Likud", "Shas", "Kulanu"):
                    acc[(k, p)] = acc.get((k, p), 0.0) + 100 * v["gew"] * v["anteil"].get(p, 0.0) / tot
                acc[(k, "gew")] = acc.get((k, "gew"), 0.0) + 100 * v["gew"] / tot
                if "fluegel" in v and len(v["fluegel"]) > 1:
                    for f_, sh in enumerate(v["fluegel"]):
                        for p in ("Likud", "Shas"): acc[(k + f"|F{f_}", p)] = acc.get((k + f"|F{f_}", p), 0.0) + 100 * sh.get(p, 0.0)
        out[jahr] = {k: v / n for k, v in acc.items()}
    return out
neu, alt = lade(sys.argv[1]), lade(sys.argv[2])
print(f"{'Gruppe':34s} {'Gewicht':>7s} | Likud neu 2015 2019 Diff | Likud v111 2015 2019 Diff | Shas neu 2015 2019 | Shas v111 2015 2019")
mil = {}
for (k, p) in sorted(neu["2015"]):
    if p != "Likud" or "|F" in k: continue
    a, b = neu["2015"][(k, p)], neu["2019"][(k, p)]; c, d = alt["2015"].get((k, p), 0), alt["2019"].get((k, p), 0)
    m = k.split("|")[0]; x = mil.setdefault(m, [0, 0, 0, 0, 0, 0, 0, 0, 0]); x[0] += neu["2015"][(k, "gew")]; x[1] += a; x[2] += b; x[3] += c; x[4] += d
    x[5] += neu["2015"][(k, "Shas")]; x[6] += neu["2019"][(k, "Shas")]; x[7] += alt["2015"].get((k, "Shas"), 0); x[8] += alt["2019"].get((k, "Shas"), 0)
    print(f"{k[:34]:34s} {neu['2015'][(k, 'gew')]:7.1f} | {a:9.2f} {b:5.2f} {b - a:+5.2f} | {c:10.2f} {d:5.2f} {d - c:+5.2f} | {neu['2015'][(k, 'Shas')]:8.2f} {neu['2019'][(k, 'Shas')]:5.2f} | {alt['2015'].get((k, 'Shas'), 0):9.2f} {alt['2019'].get((k, 'Shas'), 0):5.2f}")
print("je Milieu")
for m, x in mil.items(): print(f"{m[:34]:34s} {x[0]:7.1f} | {x[1]:9.2f} {x[2]:5.2f} {x[2] - x[1]:+5.2f} | {x[3]:10.2f} {x[4]:5.2f} {x[4] - x[3]:+5.2f} | {x[5]:8.2f} {x[6]:5.2f} | {x[7]:9.2f} {x[8]:5.2f}")
s = [sum(x[i] for x in mil.values()) for i in range(9)]
print(f"{'Summe (Punkte aller Stimmen)':34s} {s[0]:7.1f} | {s[1]:9.2f} {s[2]:5.2f} {s[2] - s[1]:+5.2f} | {s[3]:10.2f} {s[4]:5.2f} {s[4] - s[3]:+5.2f} | {s[5]:8.2f} {s[6]:5.2f} | {s[7]:9.2f} {s[8]:5.2f}")
print("Flügel der Traditionellen, Anteil in % des Flügels (neu), 2015 -> 2019")
for (k, p) in sorted(neu["2015"]):
    if "Traditionelle" in k and "|F" in k: print(f"   {k:34s} {p:6s} {neu['2015'][(k, p)]:5.1f} -> {neu['2019'][(k, p)]:5.1f}")
