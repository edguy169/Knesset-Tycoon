"""Zerlegung des Likud-Verlusts von der Startwahl 2015 bis zur letzten Wahl vor Ende 2026, in Punkten der Stimmen im Land, je Milieu
und je Ziel (Partei, die im Milieu gewinnt). Aufruf likud_zerleg.py vNNN [vNNN ...]"""
import json, glob, sys, collections
ZIELE = ("Kulanu", "Partei Gantz", "Partei Netanyahu", "Partei Sa'ar", "Yisrael Beiteinu", "Partei Bennett", "Jüdisches Heim", "Shas", "Yesh Atid", "Awoda", "Otzma")
for v in sys.argv[1:]:
    M = collections.defaultdict(float); Z = collections.defaultdict(float); n = 0; neu = collections.defaultdict(float); lk0 = lk1 = 0.0
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f)); w = d.get("milieu_wahl") or []; st = dict((x[0], x[1]) for x in d.get("milieu_stimmen") or [])
        w = [x for x in w if x[0] <= "2026-12-31" and x[0] in st]
        if len(w) < 2: continue
        n += 1; a, b = w[0], w[-1]
        ta = sum(st[a[0]].values()); tb = sum(st[b[0]].values())
        def pkt(x, t, m, p):
            return 100 * sum(s for L, s in x[1].get(m, {}).items() if p in L.split("+")) / (len(1 and [1])) * st[x[0]][m] / t
        def lk(x, t, m): return 100 * sum(s for L, s in x[1].get(m, {}).items() if "Likud" in L.split("+")) * st[x[0]][m] / t
        def anteil(x, t, m, p): return 100 * sum(s / len(L.split("+")) for L, s in x[1].get(m, {}).items() if p in L.split("+") and "Likud" not in L.split("+")) * st[x[0]][m] / t
        for m in st[b[0]]:
            M[m] += lk(b, tb, m) - lk(a, ta, m)
            for p in ZIELE: Z[p] += anteil(b, tb, m, p) - anteil(a, ta, m, p)
        lk0 += sum(lk(a, ta, m) for m in st[a[0]]); lk1 += sum(lk(b, tb, m) for m in st[b[0]])
    print(f"{v}, Läufe {n}, Likud (Liste) {lk0/n:.1f} -> {lk1/n:.1f} Punkte")
    print("  je Milieu:", ", ".join(f"{m} {M[m]/n:+.1f}" for m in sorted(M, key=lambda m: M[m])))
    print("  Gewinner (Punkte, ohne Listen mit Likud):", ", ".join(f"{p} {Z[p]/n:+.1f}" for p in sorted(Z, key=lambda p: -Z[p]) if abs(Z[p]/n) >= 0.1))
