# Folgeauftrag zu v64, Punkt 2. Erste Regierung ab 2019 nach rechtem Block und Zusammensetzung. Aufruf erste_reg65.py ORDNER
import json, glob, sys, re, collections, os, statistics as st
def liste(w): return {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
RE = {"Likud", "Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Zehut", "Partei Bennett", "Shas", "UTJ", "Kulanu"}
C = collections.Counter(); T = collections.defaultdict(list); W2 = collections.Counter()
for f in glob.glob(os.path.join(sys.argv[1], "*.json")):
    d = json.load(open(f)); W = [w for w in d["wahl_ergebnisse"] if w[:4] >= "2019"]
    if not W: continue
    w = W[0]; dt = w[:10]; S = liste(w)
    rb = sum(k for L, k in S.items() if set(L.split("+")) <= RE and "Likud" not in L.split("+") or "Likud" in L.split("+"))
    for L, k in S.items():
        for p in L.split("+"):
            if p in RE or L in ("Likud",): T[p].append(k)
    rg = [x for x in d["regierungen"] if x[:10] == dt]; r0 = rg[0] if rg else "?"
    if "keine" in r0[:30] or r0 == "?": typ = "keine Regierung"
    else:
        k = r0.split("Regierung ", 1)[1].split(" (")[0].split("+")
        typ = "+".join(x for x, c in (("Likud", "Likud" in k), ("Haredim", any(x in ("Shas", "UTJ") for x in k)), ("YB", "YB" in k), ("Gantz/YA", any(x in ("Partei Gantz", "YA") or "Gantz" in x for x in k)), ("Mitte-links", any(x in ("ZU", "Awoda", "Meretz") for x in k)), ("rechts", any(x in ("JH", "Jüdisches Heim", "Tkuma", "Otzma", "Partei Bennett") or "Tkuma" in x or "Otzma" in x for x in k))) if c)
    C[("ab 61" if rb >= 61 else "60" if rb == 60 else "unter 60", typ)] += 1
for k, v in sorted(C.items(), key=lambda x: (x[0][0], -x[1])): print(k, v)
print("Sitze an der ersten Wahl ab 2019, Mitte über alle Läufe (0 wo nicht angetreten)")
n = len([1 for f in glob.glob(os.path.join(sys.argv[1], "*.json"))])
for p, v in sorted(T.items(), key=lambda x: -sum(x[1])): print("  ", p, round(sum(v) / n, 1), "im Schnitt, Mitte wo mit Sitz", st.median(v))
