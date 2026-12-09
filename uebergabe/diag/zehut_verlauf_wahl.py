"""Zehut im Verlaufstest an der ersten Wahl nach 2015 (und allen Wahlen), Land und je Milieu, aus milieu_wahl und anteile_wahl
(Folgeauftrag 2 zu v24, Punkt E, 9. Dezember 2026). Zehut zählt mit jeder Liste, auf der Zehut steht (Anteil der Liste, wenn Zehut
die einzige Partei ist, sonst nur „auf gemeinsamer Liste“). Aufruf: python3 uebergabe/diag/zehut_verlauf_wahl.py ORDNER ..."""
import json, glob, sys, statistics as st, collections
for o in sys.argv[1:]:
    land = collections.defaultdict(list); mil = collections.defaultdict(lambda: collections.defaultdict(list)); gem = collections.Counter(); likud_ru = []
    for f in glob.glob(o + "/*.json"):
        if "dauer" in f: continue
        d = json.load(open(f))
        for i, (t, a) in enumerate((d.get("anteile_wahl") or [])[1:], 1):
            if "Zehut" in a: land[i].append(a["Zehut"])
            elif any("Zehut" in L.split("+") for L in a): gem[i] += 1
            else: land[i].append(0.0)
        for i, (t, mw) in enumerate((d.get("milieu_wahl") or [])[1:], 1):
            for m, x in mw.items():
                mil[i][m].append(x.get("Zehut", 0.0))
            if i == 1: likud_ru.append((mw.get("Russischsprachige") or {}).get("Likud", 0.0))
    md = lambda x: round(st.median(x), 2) if x else "-"
    print(o)
    for i in sorted(land):
        print(f"  Wahl {i}: Zehut allein im Land Mitte {md(land[i])} % (Läufe {len(land[i])}, über 3,25 %: {sum(1 for x in land[i] if x >= 3.25)}), auf gemeinsamer Liste {gem[i]}")
        if i <= 2: print("     je Milieu Mitte", {m: md(v) for m, v in sorted(mil[i].items())})
    print("  Likud bei den Russischsprachigen an der ersten Wahl, Mitte", md(likud_ru), "(echt April 2019 26,7)")
