"""Nachtrag 1 v2 zu v44, Punkt 2. Sitze der Liste mit der Partei Bennett (und anderer neuer Abspaltungen und Gründungen) bei ihrer ersten
Knessetwahl, Mitte über die Läufe. Aufruf bennett_erst.py vNNN [vNNN]"""
import json, glob, sys, re, statistics as st, collections
R = collections.defaultdict(list); N = collections.Counter()
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f)); gesehen = set()
        for w in d.get("wahl_ergebnisse") or []:
            if w[:4] < "2016": continue
            for teil in w.split(" Knessetwahl ", 1)[-1].split(", "):
                m = re.match(r"(.+) (\d+)$", teil)
                if not m: continue
                L, k = m.group(1), int(m.group(2))
                for p in L.split("+"):
                    if p.startswith("Partei ") and p not in gesehen:
                        gesehen.add(p); key = "Partei Bennett" if p == "Partei Bennett" else ("Partei Gantz" if p == "Partei Gantz" else "andere neue Parteien")
                        R[key].append(k if len(L.split("+")) == 1 else None); N[key] += 1
for k, v in R.items():
    allein = [x for x in v if x is not None]
    print(f"{k}: erste Wahl in {N[k]} Fällen, allein angetreten {len(allein)}, Sitze Mitte {st.median(allein) if allein else '-'}, 10 % {sorted(allein)[len(allein)//10] if allein else '-'}, 90 % {sorted(allein)[min(len(allein)-1, len(allein)*9//10)] if allein else '-'}")
