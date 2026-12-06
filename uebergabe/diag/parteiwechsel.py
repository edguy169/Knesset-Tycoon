"""Diagnose (Rückfrage zu v13). Über welchen Weg benannte Politiker die Partei wechseln. Jeder Wechsel wird der Meldung derselben Woche
zugeordnet (Abwerben, eigener Wechsel aus Groll, Beitritt eines Parteilosen, Anschluss oder Fusion, Gründung, Spaltung).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/parteiwechsel.py LAUF"""
import sys, datetime, json, collections; sys.path.insert(0, '.')
from kern import spiel
s = spiel.neues_spiel(int(sys.argv[1]))
gen = ('Quereinsteiger', 'Bedarf', 'Bürgermeister')
letzt = {p["name"]: p["partei"] for p in s.politiker if p["partei"]}; pos = 0; art = collections.Counter(); bsp = collections.defaultdict(list); groll = []
while s.datum < datetime.date(2026, 12, 28):
    spiel.woche(s)
    neu = [x for d, x in s.chronik[pos:]]; pos = len(s.chronik)
    for p in s.politiker:
        if not p["partei"] or p["status"] != "aktiv" or p["name"].startswith(gen): continue
        v = letzt.get(p["name"]); letzt[p["name"]] = p["partei"]
        if not v or v == p["partei"]: continue
        m = [x for x in neu if p["name"] in x]
        t = " | ".join(m)
        if "wirbt " + p["name"] in t: a = "abgeworben"
        elif "wechselt von" in t: a = "wechselt selbst aus Groll"; groll.append(t)
        elif "tritt " + p["partei"] + " bei" in t or " bei" in t: a = "tritt als Parteiloser bei (war vorher ausgetreten)"
        elif "gründet" in t: a = "gründet selbst"
        elif any(("schließt sich" in x or "Fusion" in x or "fusion" in x or "geht in" in x or "Anschluss" in x) and (v in x or p["partei"] in x) for x in neu): a = "Anschluss oder Fusion der Partei"
        elif any(("gründet" in x or "spaltet" in x) and p["partei"] in x for x in neu): a = "folgt einer Gründung oder Spaltung"
        else: a = "ohne Meldung mit seinem Namen"
        art[a] += 1
        if len(bsp[a]) < 3: bsp[a].append(f"{s.datum} {p['name']} {v} zu {p['partei']} | {t[:150]} | {[x[:90] for x in neu if (v in x or p['partei'] in x) and p['name'] not in x][:2]}")
print("##" + json.dumps({"art": art, "bsp": bsp, "groll": groll[:6]}, ensure_ascii=False))
