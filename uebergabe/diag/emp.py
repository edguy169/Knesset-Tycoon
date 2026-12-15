"""Zerlegung der Empörung je Milieu nach Auslöser (Summe der Punkte je Lauf, Mittel über die Läufe) und Zahl der Halbjahre über 50.
Aufruf emp.py vNNN [MILIEU]"""
import json, glob, sys, collections
v = sys.argv[1]; M = sys.argv[2] if len(sys.argv) > 2 else "Säkulares Zentrum"
Q = collections.defaultdict(float); n = 0; hj = 0; hj50 = 0; mx = []; jahre50 = collections.Counter()
for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
    d = json.load(open(f)); n += 1
    for k, x in (d.get("emp_quelle") or {}).items():
        m, art, g = k.split("|")
        if m == M: Q[(art, g)] += x
    e = [r for r in d.get("laune_halbjahr") or [] if r and r[0] == "emp"]
    hj += len(e); w = [r[2].get(M, 0) for r in e]; hj50 += sum(1 for x in w if x > 50); mx.append(max(w or [0]))
    for r in e:
        if r[2].get(M, 0) > 50: jahre50[r[1][:4]] += 1
print(f"{v} {M}, Läufe {n}, Halbjahre über 50 {hj50} von {hj}, Höchstwert je Lauf Mitte {sorted(mx)[len(mx)//2] if mx else 0:.0f}, max {max(mx or [0]):.0f}, Jahre {dict(sorted(jahre50.items()))}")
for (art, g), x in sorted(Q.items(), key=lambda t: -t[1])[:10]: print(f"  {art} {g}: {x/n:.1f} Punkte je Lauf")
