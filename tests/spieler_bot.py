"""Spielt eine Partie nur über kern/api.py. Beantwortet jede Frage und probiert mit eigenem Zufall Aktionen aus, wie es ein Mensch täte.
Kein Test für sich, benutzt von test_spieler_verlauf.py."""
import sys, os, random, collections, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FARBEN = {None, "gruen", "gelb", "orange", "rot", "schwarz"}

def antwort(r, f):
    """Eine passende Antwort auf die Frage f als (Antwort, Parameter)."""
    art, d, a = f["art"], f["daten"], r.choice(f["antworten"])
    if art == "sondierung": return "festlegen", {"marken": {o["id"]: r.random() < 0.7 for o in d["optionen"]}}
    if art == "verhandeln":
        gut = [o for o in d["optionen"] if o["farbe"] in ("gruen", "gelb", "orange")] or d["optionen"]
        if not gut or r.random() < 0.1: return "verzichten", {}
        if d.get("waehlbar") and r.random() < 0.4: return "zusammenstellen", {"partner": r.sample(d["waehlbar"], min(len(d["waehlbar"]), r.randint(2, 7)))}
        o = r.choice(gut); par = {"koalition": o["id"]}
        if r.random() < 0.5: par["angebot"] = o["vorschlag"]
        return "versuchen", par
    if art == "tolerieren" and a == "gegenangebot": return a, {"gesetz": r.choice(GESETZE)}
    if art == "nachbessern": return r.choice(["nachgeben", "nachgeben", "ablehnen", "abbrechen"]), {}
    if a == "gegenangebot" and art in ("angebot", "eintritt"): return a, r.choice([{"gewicht": True}, {"ressort": "Finanzen"}, {"ressort": "Justiz", "gewicht": True}])
    if art == "ministeramt": return "festlegen", {"minister": d["vorschlag"]} if r.random() < 0.5 else {}
    if art == "runde":
        return ("einbringen", {"gesetz": r.choice(GESETZE), "richtung": r.choice([-1, 1])}) if r.random() < 0.7 else ("passen", {})
    if art == "listen":
        if d["angebote"] and r.random() < 0.6:
            x = r.choice(d["angebote"]); b = r.choice(["annehmen", "ablehnen", "gegenangebot"])
            return b, {"angebot": x["id"], **({"forderung": {"platz": 1}} if b == "gegenangebot" else {})}
        if d["moeglich"] and r.random() < 0.6: return "anbieten", {"ziel": "+".join(r.choice(d["moeglich"])["liste"]), "platz": r.choice([0, 1, 2]), "form": r.choice(["mit_fraktion", "ohne_fraktion"])}
        return "weiter", {}
    if art == "startliste":
        g = [("+".join(x["liste"]), fo) for x in d["moeglich"] for fo, w in x["will"].items() if w]
        if not g or r.random() < 0.5: return "allein", {}
        z = r.choice(g); return "antreten", {"ziel": z[0], "form": z[1]}
    if art == "alte_liste" and a == "gegenangebot": return a, {"plaetze": 2}
    if art == "stimmteilung":
        g = [x["liste"] for x in d["partner"] if x["farbe"] in ("gruen", "gelb")]
        return ("abschliessen", {"liste": r.choice(g)}) if g else ("keins", {})
    if art == "kommunal_listen":
        w = {}
        for o in d["orte"]:
            x = [{"tun": r.choice(["annehmen", "ablehnen"]), "angebot": y["id"]} if r.random() < 0.7 else {"tun": "gegenangebot", "angebot": y["id"], "forderung": {"platz": 1}} for y in o["angebote"]]
            if o["moeglich"] and r.random() < 0.6: x.append({"tun": "anbieten", "ziel": "+".join(r.choice(o["moeglich"])["liste"]), "platz": r.choice([0, 1]), "form": r.choice(["mit_fraktion", "ohne_fraktion"])})
            if x: w[o["stadt"]] = x
        return r.choice(["schicken", "weiter"]), {"orte": w}
    if art == "kommunal_antreten":
        w = {}
        for o in d["orte"]:
            w[o["stadt"]] = {"antreten": r.random() < 0.9, "kandidat": r.choice(o["leute"] or [None])}
            if o["andere"] and r.random() < 0.5: w[o["stadt"]].update(stuetzt=r.choice(o["andere"])["partei"], vize=r.random() < 0.5)
        return "festlegen", {"orte": w}
    if art == "liste_nachbessern": return r.choice([("nachbessern", {"platz": 1}), ("lassen", {})])
    if art == "kommunal_stimmteilung": return "festlegen", {"orte": {o["stadt"]: r.choice(o["partner"]) for o in d["orte"]}}
    if art == "rat_verhandeln":
        return ("versuchen", {"koalition": r.choice(d["optionen"])["id"]}) if d["optionen"] else ("verzichten", {})
    if art == "buendnis_spieler" and a == "gegenangebot": return a, {"plaetze": 1}
    return a, {}

def werte(r, spez):
    w = spez.get("werte"); art = spez.get("art")
    if art == "geld": return round(r.uniform(spez["min"], max(spez["min"], spez["max"] or 0)) * r.choice([0.1, 0.5]), 2)
    if art == "zahl": return r.randint(int(spez["min"]), max(int(spez["min"]), int(spez["max"]))) if spez.get("max") is not None else 1
    if art == "ja_nein": return r.choice(w)
    if art == "gruppen": return {k: r.random() for k in w}
    if art == "mehrfach": return r.sample(w, min(len(w), r.randint(spez.get("min", 1), spez.get("max", 1))))
    if art == "text": return "Neuer Staat"
    if isinstance(w, dict):
        k = r.choice(list(w)); return r.choice(w[k]) if w[k] else None
    return r.choice(w) if w else None

def parameter(r, a):
    p = {k: werte(r, x) for k, x in a["parameter"].items()}
    n = a["name"]
    if n == "haltung_aendern": g = r.choice(list(a["parameter"]["gesetz"]["werte"])); p = {"gesetz": g, "haltung": r.choice(a["parameter"]["gesetz"]["werte"][g] + ["auto"])}
    if n == "werbung_buchen":
        w = a["parameter"]["ziel"]["werte"]; p["wahl"] = "kommunal" if w["stadt"] and r.random() < 0.5 else "knesset"
        p["ziel"] = r.choice(w["stadt"] if p["wahl"] == "kommunal" else (w["milieu"] if p["art"] == "internet" else w["region"])); p["anzahl"] = r.choice([1, 2])
    if n == "agentur_buchen": p["wahl"] = "kommunal" if p.get("stadt") and r.random() < 0.5 else "knesset"
    if n in ("gebaeude_bauen", "gebaeude_abstufen"): p["stufe"] = a["parameter"]["stufe"]["werte"][p["art"]] + (1 if n == "gebaeude_bauen" else -1)
    if n == "umfrage_bestellen" and p["stufe"] == "gesetz": p["region"] = None
    if n == "koalition_erweitern":
        p.pop("gesetz"); p["ressorts"] = {r.choice(a["parameter"]["ressorts"]["werte"]): f for f in p["parteien"][:1]}
    if n == "misstrauensvotum": p["angebot"] = None
    if n == "buendnis_anbieten": p["chef"] = None; p["gesetz"] = None
    return p
SELTEN = {"rat_ablegen": 0.002, "koalition_verlassen": 0.01, "chef_wechseln": 0.03, "politiker_entlassen": 0.02, "partner_entlassen": 0.1, "aufloesungsgesetz": 0.05, "knesset_aufloesen": 0.05,
          "buendnis_anbieten": 0.1, "fraktion_verlassen": 0.05, "fraktion_aufloesen": 0.02, "gebaeude_abstufen": 0.05, "haltung_aendern": 0.1, "einsatz_beginnen": 0.05, "umfrage_bestellen": 0.1}
GESETZE = []

def laufen(spieler, wochen=260, sw=1, opt=None, saat=1, aktionen=3, melden=None, ohne=()):
    from kern import api
    import sys as _s
    p = api.Partie.neu(sw, spieler, opt); GESETZE[:] = sorted(_s.modules["abgeleitet"].G)
    r = random.Random(saat); z = collections.Counter(); w = 0
    while w < wochen:
        # Fragen am Zug beantworten
        for _ in range(400):
            fr = p.fragen()
            if not fr: break
            f = fr[0]; json.dumps(f)   # muss sich nach außen geben lassen
            assert f["antworten"] and f["bildschirm"], f
            for versuch in range(30):
                a, par = antwort(r, f); e = p.antworten(f["id"], a, **par)
                if e["ok"] or e["grund"] == "hinfaellig": break
                z["abgelehnt " + f["art"] + " " + str(e["grund"])] += 1
            else: raise AssertionError((f, e))
            z["frage " + f["art"]] += 1
            if e.get("zug") and e["zug"]["woche_gerechnet"]:
                w += 1
                if melden: melden(p, w)
        else: raise AssertionError("Fragen nehmen kein Ende " + str(fr[0]))
        if w >= wochen or p.am_zug is None: break
        if aktionen:
            alle = p.aktionen(); json.dumps(alle)
            erl = [a for a in alle if a["erlaubt"] and a["name"] not in ohne and r.random() < SELTEN.get(a["name"], 1.0)]
            for a in r.sample(erl, min(len(erl), aktionen)):
                if p.fragen() and p._frage: break
                par = parameter(r, a); e = p.pruefen(a["name"], **par); json.dumps(e); assert e["farbe"] in FARBEN, e
                if not e["ok"]: z[f"nein {a['name']} {e['grund']}"] += 1; continue
                e = p.ausfuehren(a["name"], **par); json.dumps(e); z[f"ja {a['name']}" + ("" if e["ok"] else " " + str(e["grund"]))] += 1
            if p.fragen(): continue
        b = p.zug_beenden(); json.dumps(b)
        if b["woche_gerechnet"]:
            w += 1
            if melden: melden(p, w)
        else: assert b["fragen"] or b["am_zug"] is not None, b
    return p, z
