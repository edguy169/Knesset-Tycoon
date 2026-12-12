"""Gegenproben Nachtrag 1 (115, 283). Erster Wechsel je Person (parteiwechsel) und Wechsel bekannter Likud-Leute in Parteien mit Sitzen 2015 bis 2019.
Aufruf: python3 wechsel_gegen.py vNNN [vMMM ...]"""
import json, glob, sys, collections
PERS = {"Moshe Ya'alon": "Likud", "Orly Levy": "Yisrael Beiteinu", "Gideon Sa'ar": "Likud", "Amichai Chikli": None, "Avi Gabbay": "Kulanu"}
for v in sys.argv[1:]:
    fs = glob.glob(f"/tmp/erg_{v}/*.json"); n = len(fs); res = {p: collections.Counter() for p in PERS}; lik = collections.Counter(); likn = 0
    for f in fs:
        d = json.load(open(f)); bek = {x[1]: x[4] for x in d.get("likud_weg") or []}
        erst = {}
        for dt, name, von, nach in d.get("parteiwechsel") or []:
            if name in PERS and name not in erst: erst[name] = (dt[:4], nach)
            if von == "Likud" and dt < "2019-04-16" and not nach.startswith("Partei ") and bek.get(name, 0) >= 40: lik[name] += 1; likn += 1
        for p in PERS:
            if p in erst: y, nach = erst[p]; res[p][(y, "gründet" if nach.startswith("Partei ") else nach)] += 1
            else: res[p][("bleibt", "")] += 1
    print(v, n, "Läufe. Bekannte Likud-Leute in Partei mit Sitzen bis April 2019:", likn, dict(lik.most_common(5)))
    for p, c in res.items(): print("  ", p, sorted(c.items(), key=lambda x: -x[1])[:5])
