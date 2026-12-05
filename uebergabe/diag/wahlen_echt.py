"""Sitze bei den tatsächlichen Knessetwahlen der Läufe in /tmp/verlauf, je Jahr der Wahl. Der Verlaufstest misst dagegen die
Wahlabsicht an den echten Wahltagen, auch wenn im Lauf gerade keine Wahl ist. Aufruf: python3 uebergabe/diag/wahlen_echt.py"""
import json, glob, re, collections, statistics as st
AR = ("Hadash", "Balad", "Ta'al", "Ra'am", "Vereinte Liste"); HA = ("Shas", "UTJ")
J = collections.defaultdict(lambda: collections.defaultdict(list))
for f in glob.glob("/tmp/verlauf/*.json"):
    for z in json.load(open(f))["wahl_ergebnisse"]:
        jahr = z[:4]; a = h = l = k = y = 0
        for t in z.split("Knessetwahl ", 1)[1].split(", "):
            m = re.match(r"(.+) (\d+)$", t)
            if not m: continue
            n = int(m.group(2)); ps = m.group(1).split("+")
            if any(x in m.group(1) for x in AR): a += n
            if any(x in ps for x in HA): h += n
            if ps == ["Likud"]: l += n
            if ps == ["Kulanu"]: k += n
            if "Yesh Atid" in ps: y += n
        for key, v in (("arabisch", a), ("haredim", h), ("Likud allein", l), ("Kulanu allein", k), ("Liste mit Yesh Atid", y)): J[key][jahr].append(v)
for key, d in J.items():
    print(key)
    for jahr in sorted(d):
        x = sorted(d[jahr])
        if len(x) >= 5: print(f"   {jahr}  Wahlen {len(x):3d}  10 % {x[int(0.1 * (len(x) - 1))]:3d}  Mitte {st.median(x):5.1f}  90 % {x[int(round(0.9 * (len(x) - 1)))]:3d}")
