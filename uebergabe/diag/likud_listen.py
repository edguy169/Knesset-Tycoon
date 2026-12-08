"""Messskript zum Bericht v24 (9. Dezember 2026, Auftrag Punkt 2). Gemeinsame Listen mit dem Likud an den Wahlen ab 2016, je Stand
die Partner, der Auslöser je Partner (listen_grund) und das Jahr. Aufruf: python3 uebergabe/diag/likud_listen.py ORDNER [ORDNER ...]"""
import json, glob, sys, collections
for o in sys.argv[1:]:
    n = 0; partner = collections.Counter(); grund = collections.Counter(); jahr = collections.Counter(); groesse = collections.Counter(); bsp = []
    for f in sorted(glob.glob(o + "/*.json"), key=lambda x: int(x.split("/")[-1].split(".")[0])):
        d = json.load(open(f)); lauf = f.split("/")[-1].split(".")[0]
        gr = dict((t, g) for t, g in d.get("listen_grund", []))
        for tag, L in d.get("listen_bilanz", []):
            if tag < "2016": continue
            for name, *_ in L:
                ps = name.split("+")
                if "Likud" not in ps or len(ps) < 2: continue
                n += 1; jahr[tag[:4]] += 1; groesse[len(ps)] += 1
                for p in ps:
                    if p != "Likud": partner[p if not p.startswith("Partei ") else "Partei (neu)"] += 1
                g = (gr.get(tag) or {}).get(name) or next((v for k, v in (gr.get(tag) or {}).items() if set(k.split("+")) == set(ps)), {})
                for p, w in (g or {}).items(): grund[(p if not p.startswith("Partei ") else "Partei (neu)", w)] += 1
                if len(bsp) < 12: bsp.append(f"Lauf {lauf} {tag} {name} {g}")
    print(f"{o}: Likud auf einer gemeinsamen Liste {n} mal")
    print("  Partner", dict(partner.most_common()))
    print("  Auslöser je Partei", dict(grund.most_common(15)))
    print("  Jahr", dict(sorted(jahr.items())), "Zahl der Parteien", dict(sorted(groesse.items())))
    for b in bsp: print("   ", b[:220])
