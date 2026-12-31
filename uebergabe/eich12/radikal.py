"""Eichrunde 1.2, was verschiebt die Anteile (pragmatisch bis kompromisslos). Je Jahr und Milieu Freude, Ärger, Ergebnis, Reize nur für die
Anteile, Hoffnung, Faktor aus 278, dazu die Anteile. python radikal.py <Startwert> <Zieldatei> [Ende]"""
import json, os, sys, datetime, warnings, collections
warnings.filterwarnings("ignore")
WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, WURZEL); os.chdir(WURZEL)
from kern import spiel, waehler as W, milieus as MI, land as LD
saat, ziel = int(sys.argv[1]), sys.argv[2]; ende = datetime.date.fromisoformat(sys.argv[3] if len(sys.argv) > 3 else "2027-12-31")
s = spiel.neues_spiel(saat); aus = []; C = {m: collections.Counter() for m in W.MIL}; n = 0; jahr = s.datum.year
while s.datum < ende:
    spiel.woche(s); n += 1; L = MI.laune(s)
    for m in W.MIL:
        an = W.M.D["anteile"][m]; c = C[m]; fr = ae = 0.0
        for r in s.reize:
            if r[0] != m or r[2] != "regierung": continue
            x = r[1] * 0.5 ** ((r[3] if len(r) > 3 else 0.0) / (r[4] if len(r) > 4 and r[4] else MI.HALBWERT["prinz"]))
            if x > 0: fr += x
            else: ae += x
        c["freude"] += fr; c["aerger"] += ae; c["laune"] += sum(an[a] * L[(m, a)] for a in MI.ANT); c["ergebnis"] += LD.ergebnis(s, m) + LD.obergrenze_abzug(s)
        c["drohung"] += sum(r[1] * 0.5 ** ((r[3] if len(r) > 3 else 0.0) / (r[4] if len(r) > 4 and r[4] else 1.0)) for r in s.reize if r[0] == m and r[2] == "anteile")
        c["hoffnung"] += MI.hoffnung(s, m); c["haerte"] += MI.haerte(s, m); c["gewalt"] += LD.druck_milieu(s, m).get("gewalt", 0.0)
        c["eigene"] += MI.eigene_regiert(s, m)
    if s.datum.year != jahr:
        aus.append({"jahr": jahr, "kopf": (s.regierung.get("koalition") or [None])[0], "milieu": {m: {**{k: round(v / n, 2) for k, v in C[m].items()}, **{"an_" + k: round(100 * float(v), 1) for k, v in W.M.D["anteile"][m].items()}} for m in W.MIL}})
        C = {m: collections.Counter() for m in W.MIL}; n = 0; jahr = s.datum.year; json.dump(aus, open(ziel, "w"), ensure_ascii=False)
