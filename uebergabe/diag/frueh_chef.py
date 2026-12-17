"""354. Herausforderungen und Wahlen des Vorsitzes mit einem früheren Chef als Bewerber (Spur KT_SPUR_VORSITZ).
Aufruf frueh_chef.py ORDNER [ORDNER]"""
import json, glob, sys
for o in sys.argv[1:]:
    for f in sorted(glob.glob(f"{o}/[0-9]*.json"), key=lambda x: int(x.split("/")[-1][:-5])):
        d = json.load(open(f)); i = f.split("/")[-1][:-5]
        her = {(x[0], x[1]): x for x in d.get("herausforderungen", [])}
        chefs = set()
        for dat, partei, amt, sp in sorted(d.get("vorsitz_spur", []), key=lambda e: e[0]):
            for n, t in sp.items():
                if n == amt: continue
                tp = t.get("treue_person", 0.0)
                if n in chefs or abs(tp) > 0:
                    x = her.get((dat, partei))
                    s_n = sum(t.values()); s_a = sum(sp[amt].values()) if amt in sp else float("nan")
                    erg = f"Sieger {x[9]}, {x[11]} / {x[12]}" if x else "kein Eintrag"
                    print(f"{o[-4:]} | {i} | {dat} | {partei} | {amt} | {n} | {tp:+.1f} | {s_n:.1f} / {s_a:.1f} | {erg}")
            if amt: chefs.add(amt)
