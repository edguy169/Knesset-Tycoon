"""Nachtrag 1 zu v43. Je Messung: Netanyahu verlässt den Likud, erfolgreiche Herausforderungen gegen Netanyahu, Herausforderungen im
Likud, Chefwechsel Awoda (Mittel je Lauf), Chefwechsel je Partei (Mittel), Mehrheiten im Streit um die Richtung. Aufruf nachtrag.py vNNN ..."""
import json, glob, sys, collections
for v in sys.argv[1:]:
    R = [json.load(open(f)) for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json")]
    if not R: continue
    n = len(R)
    weg = sum(1 for r in R if any(e[1] == "Benjamin Netanyahu" for e in r.get("likud_weg") or []))
    sturz = sum(1 for r in R if any("stürzt Benjamin Netanyahu" in c for c in r.get("chefwechsel") or []))
    hl = [h for r in R for h in (r.get("herausf_log") or []) if h[1] == "Likud"]
    cw = collections.Counter()
    for r in R:
        for c in r.get("chefwechsel") or []:
            if " Chef von " in c: cw[c.split(" Chef von ")[1].split(" (")[0]] += 1
    aw = cw.get("Awoda", 0) / n
    rm = collections.Counter(x[1] for r in R for x in r.get("richtung_mehrheit_log") or [])
    print(f"{v}: Netanyahu geht {weg}, gestürzt {sturz}, Herausforderungen im Likud {len(hl)} (gewonnen {sum(1 for h in hl if h[8])}), "
          f"Chefwechsel Awoda je Lauf {aw:.1f} (echt 4), je Lauf alle {sum(cw.values())/n:.1f}, Likud {cw.get('Likud',0)/n:.1f}, Prüfungen mit Mehrheit des Chefs {dict(rm.most_common(3))}")
