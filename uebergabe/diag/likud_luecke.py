"""Folgeauftrag zu v44, Punkt 2 a. Sitze je Lager je Wahl im Spiel (Mitte über die Läufe) gegen echt. Eine gemeinsame Liste zählt
ganz zum Lager ihrer ersten Partei nach der Rangfolge unten (Likud vor allen). Aufruf likud_luecke.py vNNN [vNNN ...]"""
import json, glob, sys, statistics as st, collections
KAT = [("Likud", {"Likud"}), ("Likud-Abspaltungen", {"Partei Netanyahu", "Partei Regev", "Partei Barkat", "Partei Sa'ar", "Partei Katz", "Partei Galant"}),
       ("Kulanu", {"Kulanu"}), ("YB", {"Yisrael Beiteinu"}), ("Lager JH", {"Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Partei Bennett", "Zehut"}),
       ("Haredim", {"Shas", "UTJ"}), ("Links", {"Awoda", "Meretz", "Zionistische Union"}), ("Mitte", {"Yesh Atid", "Partei Gantz", "Hatnua"}),
       ("Arabisch", {"Hadash", "Ra'am", "Balad", "Ta'al", "Vereinte Liste"})]
ECHT = {"2015": {"Likud": 30, "Kulanu": 10, "YB": 6, "Lager JH": 8, "Haredim": 13, "Mitte": 11, "Links": 29, "Arabisch": 13},
        "2019a": {"Likud": 35, "Kulanu": 4, "YB": 5, "Lager JH": 5, "Haredim": 16, "Mitte": 35, "Links": 10, "Arabisch": 10},
        "2019b": {"Likud": 32, "Kulanu": 0, "YB": 8, "Lager JH": 7, "Haredim": 16, "Mitte": 33, "Links": 11, "Arabisch": 13},
        "2020": {"Likud": 36, "Kulanu": 0, "YB": 7, "Lager JH": 6, "Haredim": 16, "Mitte": 33, "Links": 7, "Arabisch": 15},
        "2021": {"Likud": 30, "Likud-Abspaltungen": 6, "Kulanu": 0, "YB": 7, "Lager JH": 13, "Haredim": 16, "Mitte": 25, "Links": 13, "Arabisch": 10},
        "2022": {"Likud": 32, "Kulanu": 0, "YB": 6, "Lager JH": 14, "Haredim": 18, "Mitte": 30, "Links": 4, "Arabisch": 10},
        "2026": {"Likud": 27}}
def kat(L):
    ps = L.split("+")
    for k, mg in KAT:
        if any(p in mg for p in ps): return k
    return "andere"
for v in sys.argv[1:]:
    print(v)
for jahr in ("2015", "2019a", "2019b", "2020", "2021", "2022", "2026"):
    S = collections.defaultdict(list); n = 0
    for v in sys.argv[1:]:
        for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
            d = json.load(open(f)); x = d.get(jahr)
            if not isinstance(x, dict) or "listen" not in x: continue
            n += 1; z = collections.Counter()
            for L, k in x["listen"].items(): z[kat(L)] += k
            for k, _ in KAT + [("andere", 0)]: S[k].append(z.get(k, 0))
    e = ECHT.get(jahr, {})
    print(f"{jahr} ({n} Läufe): " + ", ".join(f"{k} {st.median(S[k]):.1f}" + (f" (echt {e[k]}, {st.median(S[k]) - e[k]:+.1f})" if k in e else "") for k, _ in KAT if S[k]))
