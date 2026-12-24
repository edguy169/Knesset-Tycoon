"""Folgeauftrag zu v65, Punkt 1 a. Austritte aus dem Likud je Lauf und der Anteil mit Groll aus einer Koalition mit einer verhassten
Partei. Aufruf austritte66.py ORDNER ORDNER …"""
import json, sys, glob, os, collections
O = sys.argv[1:]; ids = sorted(set.intersection(*[{int(os.path.basename(f)[:-5]) for f in glob.glob(o + "/[0-9]*.json")} for o in O]))
print(len(ids), "gemeinsame Läufe")
for o in O:
    n = 0; k = 0; f15 = collections.Counter(); wer = collections.Counter(); laeufe = set(); jahr = collections.Counter()
    for i in ids:
        for x in json.load(open(f"{o}/{i}.json"))["likud_weg"]:
            n += 1; jahr[x[0][:4]] += 1
            q = x[10] if len(x) > 10 and isinstance(x[10], dict) else {}
            if any("koalition_groll" in str(z) for z in q): k += 1; wer[x[1]] += 1; laeufe.add(i)
            if x[0] < "2015-07": f15[x[1]] += 1
    print(o, "Austritte", n, "mit Groll aus der Koalition", k, "in Läufen", len(laeufe), "| bis Juni 2015", dict(f15), "|", wer.most_common(8), "| Jahre", sorted(jahr.items()))
