"""Nachtrag 1 v2 zu v44, Gegenprobe. Sitze kleiner Parteien je Stichtag, Liste mit der Partei (gemeinsame Liste ganz), Mitte. Aufruf kleine_rechts.py vA vB"""
import json, glob, sys, statistics as st
ECHT = {"Shas": {"2019a": 8, "2019b": 9, "2020": 9, "2021": 9, "2022": 11}, "UTJ": {"2019a": 8, "2019b": 7, "2020": 7, "2021": 7, "2022": 7},
        "Yisrael Beiteinu": {"2019a": 5, "2019b": 8, "2020": 7, "2021": 7, "2022": 6}, "Awoda": {"2019a": 6, "2019b": 6, "2020": 7, "2021": 7, "2022": 4},
        "Meretz": {"2019a": 4, "2019b": 5, "2020": 6, "2021": 6, "2022": 0}}
JH = {"Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Partei Bennett", "Zehut"}
ECHT["Lager JH (Summe)"] = {"2019a": 5, "2019b": 7, "2020": 6, "2021": 13, "2022": 14}
for v in sys.argv[1:]:
    R = [json.load(open(f)) for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json")]
    for p, e in ECHT.items():
        z = []
        for j in e:
            w = []
            for r in R:
                x = r.get(j)
                if not isinstance(x, dict) or "listen" not in x: continue
                if p.startswith("Lager JH"): w.append(sum(k for L, k in x["listen"].items() if set(L.split("+")) & JH and "Likud" not in L.split("+")))
                else: w.append(sum(k for L, k in x["listen"].items() if p in L.split("+")))
            z.append(f"{j} {st.median(w):.1f} ({e[j]})")
        print(v, p, " | ".join(z))
