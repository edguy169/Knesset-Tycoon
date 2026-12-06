"""Sitze einzelner Parteien an den echten Wahltagen, Mitte der Läufe (Liste, auf der die Partei steht).
Aufruf: python3 uebergabe/diag/parteien_stichtag.py Ordner [Ordner ...]"""
import sys, json, glob, statistics as st
PS = ["Likud", "Awoda", "Yesh Atid", "Kulanu", "Meretz", "Shas", "UTJ", "Yisrael Beiteinu", "Jüdisches Heim", "Partei Gantz"]
ECHT = {"2019a": dict(Likud=35, Awoda=6, **{"Yesh Atid": 35, "Kulanu": 4, "Meretz": 4, "Shas": 8, "UTJ": 8, "Yisrael Beiteinu": 5, "Jüdisches Heim": 5}),
        "2022": dict(Likud=32, Awoda=4, **{"Yesh Atid": 24, "Kulanu": 0, "Meretz": 0, "Shas": 11, "UTJ": 7, "Yisrael Beiteinu": 6, "Jüdisches Heim": 0, "Partei Gantz": 12})}
for o in sys.argv[1:]:
    R = [json.load(open(f)) for f in sorted(glob.glob(o + "/*.json"))]; print(o.split("/")[-1])
    for t in ("2019a", "2022"):
        z = []
        for p in PS:
            v = [sum(n for L, n in r[t].get("wahl", r[t])["listen"].items() if p in L.split("+")) for r in R if t in r]
            z.append(f"{p[:10]} {st.median(v):g} ({ECHT[t].get(p, '')})")
        print("  ", t, " | ".join(z))
