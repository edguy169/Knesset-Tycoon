"""Chance des Likud auf das Amt im eigenen Lager und Eignung je Zeitraum aus amt_spur. Aufruf amt_chance.py SPUR..."""
import json, glob, sys, statistics as st, collections
R = collections.defaultdict(list)
for spur in sys.argv[1:]:
    for f in glob.glob(f"/tmp/amtspur/{spur}_*.txt"):
        for z in open(f):
            if not z.startswith("##"): continue
            r = json.loads(z[2:]); d = r["datum"]
            per = "2015" if d < "2016" else "2016-2019" if d < "2020" else "2020-2021" if d < "2022" else "2022"
            kand = dict(r["kand"]); lg = r["lager"]
            LL = next((L for L in lg if "Likud" in L.split("+")), None)
            if not LL: continue
            A = lg[LL]; mit = [L for L in lg if lg[L] == A]
            eig = r["eignung"]; e_l = eig.get(LL, 0)
            best = max(((eig.get(L, 0), L) for L in mit if L != LL), default=(0, "-"))
            R[per].append((kand.get("Likud", 0), e_l, best[0], best[1]))
for per in sorted(R):
    L = R[per]
    print(f"{per} ({len(L)} Wahlen) Chance Likud {st.median(x[0] for x in L):.2f}, Eignung Likud {st.median(x[1] for x in L):.2f}, "
          f"beste andere im Lager {st.median(x[2] for x in L):.2f} {collections.Counter(x[3] for x in L).most_common(3)}, Eignung anderer über Likud in {sum(x[2] > x[1] for x in L)}")
