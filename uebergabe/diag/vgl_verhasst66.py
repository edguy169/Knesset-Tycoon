"""Folgeauftrag zu v65, Punkt 1. Vergleich von zwei oder mehr Ordnern auf denselben Startwerten, Union und Yesh Atid je Halbjahr 2015
bis 2018, Herzog, Netanyahu, Regierungen des rechten Blocks. Aufruf vgl_verhasst66.py ORDNER ORDNER …"""
import json, sys, glob, os, statistics as st, collections
sys.path.insert(0, "tests/verlauf"); import zielrahmen as Z
O = sys.argv[1:]; ids = sorted(set.intersection(*[{int(os.path.basename(f)[:-5]) for f in glob.glob(o + "/[0-9]*.json")} for o in O]))
R = {o: [json.load(open(f"{o}/{i}.json")) for i in ids] for o in O}; print(len(ids), "gemeinsame Läufe")
med = lambda x: round(st.median(x), 1) if x else None
for o in O:
    print(o)
    for p in ("Zionistische Union", "Yesh Atid", "Likud"):
        z = {}
        for r in R[o]:
            for h, u in (r.get("umfrage_halbjahr") or {}).items():
                if "2015" <= h[:4] <= "2018" and p in u: z.setdefault(h, []).append(u[p])
        if z: print("  ", p, " ".join(f"{h} {med(v)}" for h, v in sorted(z.items())))
    for n in ("Isaac Herzog", "Benjamin Netanyahu", "Yair Lapid"):
        z = {}
        for r in R[o]:
            for x in r["beliebtheit_chefs"]:
                for q in x[1:]:
                    if q and q[0] == n: z.setdefault(x[0][:4] + (" H1" if x[0][5:7] < "07" else " H2"), []).append(q[1])
        print("  ", n, " ".join(f"{d} {med(v)}" for d, v in sorted(z.items()) if "2015" <= d[:4] <= "2022"))
    z = {}
    for r in R[o]:
        for d, n, m in r["beliebtheit_likud_milieu"]:
            if n == "Benjamin Netanyahu" and d[:4] in ("2015", "2016", "2018", "2020", "2022"):
                for k, v in m.items(): z.setdefault(k, {}).setdefault(d[:4], []).append(v)
    print("   Netanyahu je Milieu 2015, 2016, 2018, 2020, 2022", {k: [med(v) for _, v in sorted(x.items())] for k, x in z.items()})
    u = [next((g for g in r["regierungen"] if "Regierung" in g), "") for r in R[o]]
    print("   erste Regierung mit der Union", sum("ZU" in g or "Zionistische Union" in g for g in u), "| ohne Likud", Z and sum(bool(r.get("ohne_likud")) for r in R[o]))
