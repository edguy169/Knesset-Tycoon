import json, glob, os, sys
ordner = sys.argv[1]
dg = []; dy = []; da = []; dl = []; dm = []
print("Lauf Wahl | Gantz roh -> Wahl | Yesh Atid | Awoda/Union | Meretz | Likud (nur allein) | arabische Listen")
for f in sorted(glob.glob(ordner + "/*.json"), key=lambda x: int(os.path.basename(x)[:-5])):
    r = json.load(open(f)); w1 = next((w for w in r["wahlen"] if w >= "2016"), None)
    ls = [x for x in r.get("listen_staerke", []) if "2016" <= x[0] <= w1]
    if not ls or "Partei Gantz" not in ls[-1][1]: continue
    V = ls[-1][1]; tot = sum(V.values()) / 0.97
    e = next(x for x in r["wahl_ergebnisse"] if x[:10] == w1)
    erg = {}
    for t in e.split("Knessetwahl ")[1].split(", "):
        n, z = t.rsplit(" ", 1); erg[n] = int(z)
    if "Partei Gantz" not in erg or "Yesh Atid" not in erg: continue
    roh = lambda p: 120 * V.get(p, 0) / tot
    aw = erg.get("Zionistische Union", erg.get("Awoda", 0))
    ar = sum(v for k, v in erg.items() if any(a in k for a in ("Hadash", "Ta'al", "Balad", "Ra'am", "Vereinte Liste")))
    arr = sum(roh(p) for p in ("Hadash", "Ta'al", "Balad", "Ra'am"))
    lk = erg.get("Likud")
    print(os.path.basename(f)[:-5], w1, "| %.0f -> %d | %.0f -> %d | %.0f -> %d | %.0f -> %d | %.0f -> %s | %.0f -> %d" % (roh("Partei Gantz"), erg["Partei Gantz"], roh("Yesh Atid"), erg["Yesh Atid"], roh("Awoda"), aw, roh("Meretz"), erg.get("Meretz", 0), roh("Likud"), lk, arr, ar))
    dg.append(erg["Partei Gantz"] - roh("Partei Gantz")); dy.append(erg["Yesh Atid"] - roh("Yesh Atid")); da.append(aw - roh("Awoda")); dm.append(erg.get("Meretz", 0) - roh("Meretz"))
    if lk: dl.append(lk - roh("Likud"))
m = lambda x: sum(x) / max(1, len(x))
print("Mittel der Änderung vom Ereignis Listen bis zur Wahl: Gantz %.1f, Yesh Atid %.1f, Awoda %.1f, Meretz %.1f, Likud %.1f (%d Läufe, Likud %d)" % (m(dg), m(dy), m(da), m(dm), m(dl), len(dg), len(dl)))
