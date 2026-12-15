"""Nachtrag 1 v2 zu v44, Punkt 1e. Knappheit Erster gegen Zweiter je Lager (stärkste Liste je Lager nach Sitzen) je Wahl gegen echt.
Lager aus amt_spur (Stand am letzten Umfragetag vor der Wahl), Sitze aus den Läufen. Aufruf knapp_lager.py SPURNAME vNNN"""
import json, glob, sys, statistics as st, collections
spur, v = sys.argv[1], sys.argv[2]
TAG = {"2015": "2015-03-17", "2019a": "2019-04-09", "2019b": "2019-09-17", "2020": "2020-03-02", "2021": "2021-03-23", "2022": "2022-11-01"}
ECHT = {"2015": (30, 24), "2019a": (35, 35), "2019b": (32, 33), "2020": (36, 33), "2021": (30, 17), "2022": (32, 24)}
R = collections.defaultdict(list); treffer = 0; fehl = 0; ohne = collections.Counter()
for f in glob.glob(f"/tmp/amtspur/{spur}_*.txt"):
    i = f.rsplit("_", 1)[1][:-4]
    try: d = json.load(open(f"/tmp/erg_{v}/{i}.json"))
    except Exception: continue
    rec = {}
    for z in open(f):
        if z.startswith("##"): r = json.loads(z[2:]); rec[r["datum"]] = r
    for jahr in ECHT:
        x = d.get(jahr)
        if not isinstance(x, dict) or "listen" not in x: continue
        tag = x.get("wahltag") or TAG[jahr]
        vor = [k for k in rec if k <= tag]
        if not vor: fehl += 1; continue
        r = rec[max(vor)]
        treffer += 1
        lg = {}
        for k_ in sorted(rec, key=lambda k_: abs((k_ > tag) - 0.5) * 0 + (0 if k_ <= tag else 1e9) - (k_ if False else 0)):
            pass
        # Lager je Liste über die Bestandteile, aus der letzten Spur vor dem Stichtag, sonst aus der nächsten danach
        reih = sorted((k_ for k_ in rec if k_ <= tag), reverse=True) + sorted(k_ for k_ in rec if k_ > tag)
        def teile(K): return {"Awoda", "Hatnua"} if K == "Zionistische Union" else set(K.split("+"))
        for L in x["listen"]:
            for k_ in reih:
                hit = [a for K, a in rec[k_]["lager"].items() if teile(K) & teile(L)]
                if hit: lg[L] = hit[0]; break
        A = max((k for L, k in x["listen"].items() if lg.get(L) == "A"), default=0)
        B = max((k for L, k in x["listen"].items() if lg.get(L) == "B"), default=0)
        for L, k in x["listen"].items():
            if k and L not in lg: ohne[L] += 1
        likud_lager = next((lg[L] for L in lg if "Likud" in L.split("+")), "?")
        st_ = sorted([A, B], reverse=True)
        def kn(a, b): return 4 * (a * a / (a * a + b * b)) * (b * b / (a * a + b * b)) if a + b else 0
        g = sorted(x["listen"].values(), reverse=True) + [0, 0]
        R[jahr].append((A, B, st_[1] / st_[0] if st_[0] else 0, likud_lager, r["knapp"], kn(A, B), kn(g[0], g[1])))
print(f"{spur} gegen {v}, Wahlen zugeordnet {treffer}, ohne Spur {fehl}")
def kn(a, b): return 4 * (a * a / (a * a + b * b)) * (b * b / (a * a + b * b))
for jahr, e in ECHT.items():
    L = R[jahr]
    if not L: continue
    print(f"{jahr} ({len(L)}) stärkste Liste A {st.median(z[0] for z in L):.1f}, B {st.median(z[1] for z in L):.1f}, "
          f"Verhältnis Zweiter zu Erster {st.median(z[2] for z in L):.2f} (echt {min(e)/max(e):.2f}), Knappheit (Umfrage) {st.median(z[4] for z in L):.2f}, nach Sitzen Lagerspitzen {st.median(z[5] for z in L):.2f}, zwei größte Listen {st.median(z[6] for z in L):.2f}, echt {kn(*e):.2f}, Likud in Lager {collections.Counter(l for z in L for l in [z[3]])}")
print("Listen mit Sitzen ohne Lager", ohne.most_common(12))
