"""Kulanu und Likud im Verlaufstest. Umfragen je Halbjahr 2016 bis 2018, Wahlabsicht an der ersten Wahl ab 2019 im Land und je Milieu,
dazu Shas und Yisrael Beiteinu. Aufruf: python3 uebergabe/diag/kulanu_verlauf.py ORDNER ..."""
import json, glob, sys, statistics as st
for o in sys.argv[1:]:
    k = {}; mw = {}
    for f in glob.glob(o + "/*.json"):
        if "dauer" in f: continue
        d = json.load(open(f))
        for h, x in d["umfrage_halbjahr"].items():
            for p in ("Kulanu", "Likud", "Shas"): k.setdefault((p, h), []).append(sum(s for n, s in x.items() if p in n.split("+")))
        x = d.get("2019a")
        if isinstance(x, dict):
            for p in ("Kulanu", "Likud", "Shas", "Partei Gantz", "Yesh Atid"): k.setdefault((p, "2019a"), []).append(sum(s for n, s in x["wahl"]["listen"].items() if p in n.split("+")))
        for t, x in d.get("milieu_wahl") or []:
            if t >= "2019":
                for m, ls in x.items(): mw.setdefault(m, []).append(sum(v for L, v in ls.items() if "Kulanu" in L.split("+")))
                break
    print(o)
    for p in ("Kulanu", "Likud", "Shas", "Partei Gantz", "Yesh Atid"):
        print("  ", p, " ".join(f"{h} {st.median(v):.1f}" for (pp, h), v in sorted(k.items()) if pp == p))
    print("   Kulanu je Milieu an der ersten Wahl ab 2019", {m[:12]: round(st.median(v), 1) for m, v in mw.items()})
