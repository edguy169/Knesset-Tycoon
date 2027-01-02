"""Statistik und Chroniken (Bau, Teil 2, Schnittstelle v1).

Die Chroniken beginnen 1948 mit daten/chronik_vor_2015.json (Doc-Änderung 420) und laufen im Spiel weiter. Was der Kern nicht selbst als
Verlauf merkt, schreibt woche(s) einmal je Woche nach s.statistik, aufgerufen am Ende von spiel.woche. Die Rechnung liest das Feld nie,
und hier wird kein Zufall gezogen. Alle übrigen Funktionen lesen nur.

Rückgaben. Namen sind Anzeigenamen (kern/anzeige.py), dazu steht unter partei_intern oder intern der Name aus dem Code, sofern der Eintrag aus dem
Spiel stammt. Neueste Einträge zuerst. sprache ist de oder en."""
import json, os, re, sys
from . import anzeige as AZ

_D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten")
def _lade(n):
    with open(os.path.join(_D, n), encoding="utf-8") as f: return json.load(f)
_VOR = [None, None]
def _vor():
    if _VOR[0] is None: _VOR[0] = _lade("chronik_vor_2015.json"); _VOR[1] = _lade("chronik_en.json")
    return _VOR[0]
def _t(text, sprache):
    """Text aus der Vorgeschichte in der gewünschten Sprache."""
    _vor(); return _VOR[1].get(text, text) if sprache == "en" else text
def _alt_datum(x, sprache):
    if sprache == "en":
        for de, en in AZ.MONATE: x = re.sub(rf"\b{de}\b", en, x)
        x = re.sub(r"^(\d+)\. ", r"\1 ", x)
    return x
def _en(sprache): return sprache == "en"

WIRTSCHAFT = ("wachstum", "arbeitslos", "inflation", "defizit", "schuld", "leitzins", "bip", "ausgaben", "einnahmen")
MONAT = 4   # Wochen, Takt der großen Verläufe

# ---------------------------------------------------------------- mitschreiben, einmal je Woche
def woche(s):
    """Letzter Schritt der Woche. Schreibt nur s.statistik und s.namen_anzeige."""
    R = sys.modules["kern.regierung"]; V = R._V; heute = s.datum.isoformat()
    st = s.__dict__.get("statistik")
    if st is None:
        st = s.statistik = {"wochen": [], "wirtschaft": {k: [] for k in WIRTSCHAFT}, "rating": [], "fraktionen": [], "regierungen": [], "mp": [], "praesidenten": [],
                            "buergermeister": {}, "wahlen": [], "monate": [], "parteien": {}, "milieus": {}, "personen": {}, "wohnpreis": {}, "chronik_bis": 0}
    if st["wochen"] and st["wochen"][-1] == heute: return
    AZ.namen_merken(s)
    st["wochen"].append(heute); L = getattr(s, "land", None) or {}
    for k in WIRTSCHAFT: st["wirtschaft"][k].append(round(float(L.get(k, 0.0)), 3))
    if not st["rating"] or st["rating"][-1][1] != L.get("rating"): st["rating"].append([heute, L.get("rating")])
    f = sorted(x for x in V.F if V.SITZE.get(x, 0) > 0)
    if not st["fraktionen"] or st["fraktionen"][-1][1] != f: st["fraktionen"].append([heute, f])
    neu = [t for _, t in s.chronik[st["chronik_bis"]:]]; st["chronik_bis"] = len(s.chronik)
    _regierung(s, st, heute, neu); _aemter(s, st, heute); _wahl(s, st, heute)
    if len(st["wochen"]) % MONAT == 1: _monat(s, st, heute)

def _person(s, amt): return next((p for p in s.politiker if p.get("amt") == amt and p.get("status") == "aktiv"), None)

def _regierung(s, st, heute, neu):
    r = s.regierung; koal = [x for x in (r.get("koalition") or ())]; mp = _person(s, "Ministerpräsident"); l = st["regierungen"]
    wechsel = any(t.startswith(("Regierung ", "Konstruktives Misstrauensvotum")) and "keine, Neuwahl" not in t for t in neu)
    rot = any(t.startswith("Rotation, ") and "übernimmt das Amt" in t for t in neu)
    if not l: l.append({"nr": 33, "von": None, "bis": None, "ende": None, "mp": None, "kopf": r.get("kopf"), "koalition": [], "minister": {}, "start": True})
    if wechsel or rot:
        von = heute
        if any(t.startswith("Regierung ") for t in neu) and r.get("ab"): von = r["ab"].isoformat()
        l[-1]["bis"] = von; l[-1]["ende"] = ["Rotation", None] if rot and not wechsel else _ende(s, l[-1]["von"] or "2015-01-01", heute, neu)
        l.append({"nr": l[-1]["nr"] + 1, "von": von, "bis": None, "ende": None, "mp": None, "kopf": r.get("kopf"), "koalition": [], "minister": {}})
    g = l[-1]
    if not r.get("uebergang") or not g.get("start"):
        if not g["koalition"] or g["koalition"][-1][1] != koal: g["koalition"].append([heute, koal, list(r.get("tolerierer") or ())])
        if mp and g["mp"] != mp["name"]: g["mp"] = mp["name"]; g["mp_partei"] = mp.get("partei")
        A = sys.modules["abgeleitet"]
        for p in s.politiker:
            if p.get("status") == "aktiv" and p.get("amt") in A.RESSORTS:
                m = g["minister"].setdefault(p["amt"], [])
                if not m or m[-1][1] != p["name"]: m.append([heute, p["name"], p.get("partei")])
    if mp:
        if not st["mp"]: st["mp"].append([None, mp["name"], mp.get("partei")])
        elif st["mp"][-1][1] != mp["name"]: st["mp"].append([g["von"] if g["von"] and g["mp"] == mp["name"] and g["von"] > heute else heute, mp["name"], mp.get("partei")])

_ENDE = ((r"Konstruktives Misstrauensvotum", "misstrauen"), (r"(.+) lässt die Regierung platzen", "platzen"), (r"(.+) verlässt die Koalition, um Neuwahlen", "erzwingen"),
         (r"(.+) löst die Knesset auf", "aufloesung"), (r".+ bringt das Auflösungsgesetz ein", "gesetz"), (r"Bestätigung gescheitert", "bestaetigung"), (r"Koalition ohne Mehrheit", "mehrheit"))
def _ende(s, von, heute, neu):
    """Art des Endes einer Regierung aus den Meldungen, [Kürzel, Partei]. Ohne vorgezogene Wahl „wahl“."""
    if any(t.startswith("Konstruktives") for t in neu): return ["misstrauen", None]
    texte = [t for d, t in s.chronik if d >= von]; i = next((i for i in range(len(texte) - 1, -1, -1) if texte[i].startswith("Neuwahl am")), None)
    if i is None: return ["wahl", None]
    for t in reversed(texte[max(0, i - 40):i + 1]):
        for m, k in _ENDE:
            x = re.match(m, t)
            if x: return [k, x[1] if x.groups() else None]
        if t.startswith("Knessetwahl"): break
    return ["neuwahl", None]
_ENDE_TEXT = {"misstrauen": ("Misstrauensvotum", "vote of no confidence"), "platzen": ("{f} lässt die Regierung platzen, Neuwahl", "{f} brings down the government, new election"),
              "erzwingen": ("{f} verlässt die Koalition, Neuwahl", "{f} leaves the coalition, new election"), "aufloesung": ("Ministerpräsident löst die Knesset auf, Neuwahl", "prime minister dissolves the Knesset, new election"),
              "gesetz": ("Knesset löst sich auf, Neuwahl", "Knesset dissolves itself, new election"), "bestaetigung": ("Knesset verweigert die Bestätigung, Neuwahl", "Knesset refuses confirmation, new election"),
              "mehrheit": ("Mehrheit verloren, Neuwahl", "majority lost, new election"), "wahl": ("Wahl", "election"), "neuwahl": ("Neuwahl", "new election"), "Rotation": ("vereinbarter Wechsel im Amt", "agreed rotation in office")}

def _aemter(s, st, heute):
    p = getattr(s, "praesident", None)
    if p and (not st["praesidenten"] or st["praesidenten"][-1][1] != p): st["praesidenten"].append([heute if st["praesidenten"] else None, p])
    for r, b in (getattr(s, "buergermeister", None) or {}).items():
        l = st["buergermeister"].setdefault(r, [])
        if b and (not l or l[-1][1] != b.get("name")): l.append([heute if l else None, b.get("name"), b.get("partei")])

def _wahl(s, st, heute):
    n = getattr(s, "wahlen_gezaehlt", 0)
    if n <= len(st["wahlen"]): return
    W = sys.modules["kern.waehler"]; D = W.M.D; bet = {}; ges = ges_b = 0.0
    for m in W.MIL:
        g = sum(R["wb"] * R["anteile"].get(m, 0.0) for R in D["regionen"].values()); b = sum(D["anteile"][m].get(a, 0.0) * D["beteiligung"][m].get(a, 1.0) for a in D["anteile"][m] if a != "boykott")
        bet[m] = round(float(b), 4); ges += g; ges_b += g * b
    li = getattr(s, "listen_wahl", None) or (getattr(s, "listen", None) if getattr(s, "listen_neu", False) else None)   # so wie sie antraten, am Wahlabend können sich Listen schon auflösen
    li = {L: list(ps) for L, ps in (li or W._START_LISTEN).items()}; an = getattr(s, "wahl_anteile", None) or {}
    st["wahlen"].append({"nr": 19 + n, "datum": heute, "sitze": {L: int(x) for L, x in (getattr(s, "sitze_wahl", None) or s.sitze).items() if x}, "anteile": {L: round(float(x), 5) for L, x in an.items() if L in li}, "listen": li,
                         "abkommen": [list(x) for x in (getattr(s, "abkommen", None) or W.ABKOMMEN if n == 1 else getattr(s, "abkommen", None) or []) if x[0] in li and x[1] in li],
                         "beteiligung": round(ges_b / ges, 4) if ges else None, "beteiligung_milieu": bet, "sitze_parteien": {p: int(x) for p, x in (getattr(s, "sitze_parteien", None) or {}).items() if x >= 0.5}})

def _monat(s, st, heute):
    """Alle 4 Wochen. Mitglieder und Konto je Partei, Anteile und Stimmung je Milieu, Beliebtheit je Politiker, Wohnpreis je Region. Was
    davon der Spieler sehen darf, entscheidet die Oberfläche nach dem Konzept (Konto nur eigene Partei, Stimmung nur aus Umfragen)."""
    i = len(st["monate"]); st["monate"].append(heute); W = sys.modules["kern.waehler"]
    def dazu(d, k, w): l = d.setdefault(k, [i, []]); l[1].extend([None] * (i - l[0] - len(l[1]))); l[1].append(w)
    for p, f in (getattr(s, "fin", None) or {}).items():
        dazu(st["parteien"], p, [round(float(sum((f.get("mitglieder") or {}).values()))), round(float(f.get("konto", 0.0)))])
    for m in W.MIL:
        dazu(st["milieus"], m, {"anteile": {a: round(float(x), 4) for a, x in W.M.D["anteile"][m].items()}, "empoerung": round(float((getattr(s, "empoerung", None) or {}).get(m, 0.0)), 1),
                                "verdruss": round(float((getattr(s, "verdruss", None) or {}).get(m, 0.0)), 1), "fluegel": [round(float(x["anteil"]), 4) for x in W.M.D["fluegel"][m]]})
    for p in s.politiker:
        if p.get("status") == "aktiv": dazu(st["personen"], p["name"], [round(float(p["bek"])), round(float(p["bel"]))])
    for r, x in (getattr(s, "wohnpreis", None) or {}).items(): dazu(st["wohnpreis"], r, round(float(x)))

# ---------------------------------------------------------------- Chroniken
def _st(s): return s.__dict__.get("statistik") or {}
def _namen(l, d, sprache): return ", ".join(AZ.liste(x, d, sprache) for x in l)

def chronik_regierungen(s, sprache="de"):
    """[{nr, ministerpraesident, partei, koalition (Text), von, bis, ende, minister {Ressort: Name}, laufend}]"""
    out = []; spiel_ = _st(s).get("regierungen") or []; erste_neue = next((g for g in spiel_ if not g.get("start")), None)
    for g in _vor()["regierungen"]:
        out.append({"nr": _t(g["nr"], sprache), "ministerpraesident": _t(g["ministerpraesident"], sprache), "partei": _t(g["partei"], sprache), "koalition": _t(g["koalition"], sprache),
                    "von": _alt_datum(g["von"], sprache), "bis": _alt_datum(g["bis"], sprache), "ende": _t(g["ende"], sprache), "minister": {}, "laufend": False})
    if erste_neue is None: out[-1].update(bis="", ende="", laufend=True)
    else: out[-1].update(bis=AZ.datum(erste_neue["von"], sprache))
    for g in spiel_:
        if g.get("start"): continue
        k = g["koalition"]; d0 = k[0][0] if k else g["von"]; t = _namen(k[0][1], d0, sprache) if k else ""; vorher = set(k[0][1]) if k else set()
        for d, c, _ in k[1:]:
            neu = [x for x in c if x not in vorher]; weg = [x for x in vorher if x not in c]; vorher = set(c)
            if neu: t += (", later " if _en(sprache) else ", später ") + _namen(neu, d, sprache)
            if weg: t += (", without " if _en(sprache) else ", dann ohne ") + _namen(sorted(weg), d, sprache)
        e = ""
        if g["ende"]: e = _ENDE_TEXT[g["ende"][0]][_en(sprache)].replace("{f}", AZ.partei(g["ende"][1], g["bis"]) if g["ende"][1] else "")
        out.append({"nr": f"{g['nr']}.", "ministerpraesident": AZ.politiker(g["mp"]), "partei": AZ.partei(g.get("mp_partei"), d0), "koalition": t, "von": AZ.datum(g["von"], sprache),
                    "bis": AZ.datum(g["bis"], sprache) if g["bis"] else "", "ende": e, "laufend": g["bis"] is None, "ministerpraesident_intern": g["mp"], "partei_intern": g.get("mp_partei"),
                    "koalition_intern": list(k[-1][1]) if k else [], "minister": {AZ.ressort(r, sprache): AZ.politiker(m[-1][1]) for r, m in g["minister"].items()},
                    "minister_alle": {r: [[d, n, p] for d, n, p in m] for r, m in g["minister"].items()}})
    return out[::-1]

def chronik_wahlen(s, sprache="de"):
    """[{knesset, datum, beteiligung, sitze [[Liste, Sitze]]}], Wahlen im Spiel dazu mit stimmen, veraenderung, listen, abkommen, je Milieu Beteiligung."""
    out = []; en = _en(sprache); alt = {}
    for w in _vor()["wahlen"]:
        out.append({"knesset": w["knesset"], "datum": _alt_datum(w["datum"], sprache), "beteiligung": w["beteiligung"].replace(",", ".").replace(" %", "%") if en else w["beteiligung"],
                    "sitze": [[_t(a, sprache), n] for a, n in w["sitze"]], "vor_spiel": True})
    # Sitze der 19. Knesset je Partei zum Stichtag, für die Veränderung bei der ersten Wahl im Spiel
    try:
        from .finanzen import STICHTAG_2015; alt = dict(STICHTAG_2015)
    except ImportError: pass
    pz = lambda x: None if x is None else (f"{100 * x:.1f}%" if en else f"{100 * x:.1f} %".replace(".", ","))
    for w in _st(s).get("wahlen") or []:
        d = w["datum"]; z = []
        for L, ps in w["listen"].items():
            n = w["sitze"].get(L, 0); a = w["anteile"].get(L)
            if not n and (a or 0) < 0.005: continue
            z.append({"liste": AZ.liste(L, d, sprache), "intern": L, "sitze": n, "stimmen": pz(a), "veraenderung": n - round(sum(alt.get(p, 0) for p in ps)), "parteien": [AZ.partei(p, d) for p in ps], "parteien_intern": list(ps)})
        z.sort(key=lambda x: (-x["sitze"], -(w["anteile"].get(x["intern"]) or 0)))
        out.append({"knesset": w["nr"], "datum": AZ.datum(d, sprache), "datum_iso": d, "beteiligung": pz(w["beteiligung"]), "sitze": [[x["liste"], x["sitze"]] for x in z if x["sitze"]], "listen": z,
                    "gemeinsam": [[x["liste"], x["parteien"]] for x in z if len(x["parteien"]) > 1], "abkommen": [[AZ.liste(a, d, sprache), AZ.liste(b, d, sprache)] for a, b in w["abkommen"]],
                    "beteiligung_milieu": {AZ.milieu(m, sprache): pz(b) for m, b in w["beteiligung_milieu"].items()}, "vor_spiel": False})
        alt = dict(w["sitze_parteien"])
    return out[::-1]

def _monat_jahr(iso, sprache):
    j, m = iso[:4], int(iso[5:7]); return f"{AZ.MONATE[m - 1][_en(sprache)]} {j}"
def chronik_aemter(s, sprache="de"):
    """{ministerpraesidenten, praesidenten, buergermeister}, je eine Liste mit name, von, bis."""
    st = _st(s); v = _vor(); mp = []; pr = []
    for n, p, a, b in v["ministerpraesidenten"]: mp.append({"name": _t(n, sprache), "partei": _t(p, sprache), "von": _alt_datum(a, sprache), "bis": _alt_datum(b, sprache), "laufend": not b})
    for d, n, p in (st.get("mp") or [])[1:]:
        mp[-1].update(bis=_monat_jahr(d, sprache), laufend=False); mp.append({"name": AZ.politiker(n), "partei": AZ.partei(p, d), "von": _monat_jahr(d, sprache), "bis": "", "laufend": True, "intern": n, "partei_intern": p})
    for n, a, b, e in v["praesidenten"]: pr.append({"name": n, "von": _alt_datum(a, sprache), "bis": _alt_datum(b, sprache), "ende": _t(e, sprache), "laufend": not b})
    for d, n in (st.get("praesidenten") or [])[1:]:
        pr[-1].update(bis=_monat_jahr(d, sprache), laufend=False, ende=_t("Ende der Amtszeit", sprache)); pr.append({"name": AZ.politiker(n), "von": _monat_jahr(d, sprache), "bis": "", "ende": "", "laufend": True, "intern": n})
    bm = {}
    for r, l in (st.get("buergermeister") or {}).items():
        # Amtsantritte vor 2015 stehen nicht in den Startdaten, von ist dann leer
        bm[AZ.region(r, sprache)] = [{"name": AZ.politiker(n), "partei": AZ.partei(p, d or "2015-01-05"), "von": _monat_jahr(d, sprache) if d else "", "bis": _monat_jahr(l[i + 1][0], sprache) if i + 1 < len(l) else "",
                                      "laufend": i + 1 == len(l), "intern": n} for i, (d, n, p) in enumerate(l)][::-1]
    return {"ministerpraesidenten": mp[::-1], "praesidenten": pr[::-1], "buergermeister": bm}

_PARTEI_ARTEN = re.compile(r" gründet | spaltet sich ab | wird Chef von | als Chef von | an die Spitze von | die Spitze von | fusioniert mit | schließt sich .+ an$|Die fusionierte| löst sich auf$|partei(?: \(|$)| legt den Rat ab$| verzichtet auf die Wahl")
def chronik_partei(s, partei, sprache="de"):
    """[{datum, text}] einer Partei (interner Name), vor 2015 aus der Vorgeschichte, danach Gründung, Vorsitz, Wahlen, Regierungen, Fusionen, Spaltungen und Auflösung."""
    en = _en(sprache); out = [("", j if not _en(sprache) else _alt_datum(j, sprache), _t(x, sprache)) for j, x in _vor()["parteien"].get(AZ.PARTEIEN.get(partei, {}).get("name"), [])]
    neu = []; k = re.compile(r"(?<![\w+'-])" + re.escape(partei) + r"(?![\w+'-]| \d)")
    for e in s.chronik:
        if _PARTEI_ARTEN.search(e[1]) and k.search(e[1]) and "als Zielmilieu" not in e[1]: neu.append((e[0], AZ.meldung(e, sprache)))
    for w in _st(s).get("wahlen") or []:
        L = next((L for L, ps in w["listen"].items() if partei in ps), None)
        if L is None: continue
        n = w["sitze_parteien"].get(partei, 0); t = (f"{n} seat{'s' * (n != 1)}" if en else f"{n} Sitz{'e' * (n != 1)}") if n else ("fails to enter the Knesset" if en else "kommt nicht in die Knesset")
        if len(w["listen"][L]) > 1: t += (" on the list " if en else " auf der Liste ") + AZ.liste(L, w["datum"], sprache)
        neu.append((w["datum"], t))
    V = sys.modules["kern.regierung"]._V; drin = False
    for g in _st(s).get("regierungen") or []:
        for d, c, _ in g["koalition"]:
            ist = any(partei == x or partei in x.split("+") or partei in (AZ.LISTEN.get(AZ.FRAKTIONEN.get(x, x), {}).get("parteien") or [AZ.FRAKTIONEN.get(x, x)]) for x in c)
            if ist and not drin: neu.append((max(d, g["von"] or d), "joins the government" if en else "Eintritt in die Regierung"))
            if drin and not ist: neu.append((d, "no longer in the government" if en else "nicht mehr in der Regierung"))
            drin = ist
    out += [(d, _monat_jahr(d, sprache), t) for d, t in sorted(neu, key=lambda x: x[0])]
    return [{"datum": a, "text": b} for _, a, b in out[::-1]]

def lebenslauf(s, name, sprache="de"):
    """Rohe Einträge aus dem Kern plus Ämter aus der Statistik, [{datum, art, ...}] für das Politikerprofil. Texte baut die Oberfläche."""
    out = []; p = next((q for q in s.politiker if q["name"] == name), None)
    for g in _st(s).get("regierungen") or []:
        for r, m in g["minister"].items():
            for d, n, pa in m:
                if n == name: out.append({"datum": d, "art": "ressort", "text": AZ.ressort(r, sprache), "partei": AZ.partei(pa, d)})
    for d, n, pa in _st(s).get("mp") or []:
        if n == name and d: out.append({"datum": d, "art": "ministerpraesident", "text": "prime minister" if _en(sprache) else "Ministerpräsident", "partei": AZ.partei(pa, d)})
    for r, l in (_st(s).get("buergermeister") or {}).items():
        for d, n, pa in l:
            if n == name: out.append({"datum": d or "", "art": "buergermeister", "text": AZ.region(r, sprache), "partei": AZ.partei(pa, d)})
    k = re.compile(r"(?<![\w'-])" + re.escape(name) + r"(?![\w'-]| \d)")
    if p: out += [{"datum": e[0], "art": AZ.meldung_art(e), "text": AZ.meldung(e, sprache), "partei": ""} for e in s.chronik if k.search(e[1]) and AZ.meldung_art(e) in ("partei", "politiker", "skandal")]
    return sorted(out, key=lambda x: x["datum"], reverse=True)

# ---------------------------------------------------------------- Verläufe
def verlauf(s, was):
    """{"daten": [ISO], "reihen": {Name: [Werte]}}, Namen intern. was:
    umfragen, sitze, rating, eine Kennzahl aus WIRTSCHAFT oder wirtschaft (alle), mitglieder, konto, wohnpreis,
    milieu:<Milieu> (Anteile), fluegel:<Milieu>, stimmung:<Milieu>, person:<Name> (Bekanntheit und Beliebtheit)."""
    st = _st(s); wo = st.get("wochen") or []; mo = st.get("monate") or []
    def voll(l, n): return [None] * l[0] + list(l[1]) + [None] * (n - l[0] - len(l[1]))
    if was in ("umfragen", "sitze"):
        e = [(d, x) for d, x in s.umfragen] if was == "umfragen" else [(w["datum"], w["sitze"]) for w in st.get("wahlen") or []]
        namen = list(dict.fromkeys(L for _, x in e for L in x)); return {"daten": [d for d, _ in e], "reihen": {L: [x.get(L) for _, x in e] for L in namen}}
    if was == "wirtschaft": return {"daten": list(wo), "reihen": {k: list(v) for k, v in (st.get("wirtschaft") or {}).items()}}
    if was in WIRTSCHAFT: return {"daten": list(wo), "reihen": {was: list((st.get("wirtschaft") or {}).get(was, []))}}
    if was == "rating": return {"daten": [d for d, _ in st.get("rating") or []], "reihen": {"rating": [x for _, x in st.get("rating") or []]}}
    if was in ("mitglieder", "konto"):
        i = was == "konto"; return {"daten": list(mo), "reihen": {p: [None if x is None else x[i] for x in voll(l, len(mo))] for p, l in (st.get("parteien") or {}).items()}}
    if was == "wohnpreis": return {"daten": list(mo), "reihen": {r: voll(l, len(mo)) for r, l in (st.get("wohnpreis") or {}).items()}}
    art, _, name = was.partition(":")
    if art in ("milieu", "fluegel", "stimmung") and name in (st.get("milieus") or {}):
        l = voll(st["milieus"][name], len(mo)); da = next((x for x in l if x), None)
        if art == "milieu": r = {a: [x and x["anteile"].get(a) for x in l] for a in (da or {}).get("anteile", {})}
        elif art == "fluegel": r = {str(i): [x and x["fluegel"][i] for x in l] for i in range(len((da or {}).get("fluegel", [])))}
        else: r = {a: [x and x[a] for x in l] for a in ("empoerung", "verdruss")}
        return {"daten": list(mo), "reihen": r}
    if art == "person" and name in (st.get("personen") or {}):
        l = voll(st["personen"][name], len(mo)); return {"daten": list(mo), "reihen": {"bekanntheit": [x and x[0] for x in l], "beliebtheit": [x and x[1] for x in l]}}
    if art in ("milieu", "fluegel", "stimmung", "person"): return {"daten": list(mo), "reihen": {}}
    raise ValueError(f"unbekannter Verlauf {was}")
