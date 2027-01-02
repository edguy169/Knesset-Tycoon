"""Anzeige (Bau, Teil 2, Schnittstelle v1). Übersetzt interne Namen und Meldungen in das, was der Spieler liest.

In der Rechnung bleiben die echten Namen, angezeigt werden nur die erfundenen aus daten/namen.json (Konzept, Fiktive Namen, Namen und
Frauenanteil, Parteinamen und Listennamen, Doc-Änderungen 416 und 419). Politiker und Parteien, die erst im Spiel entstehen, heißen im
Code „Neu Traditionelle 2016-05-16“ oder „Partei Gantz“. Sie bekommen hier ihren Namen aus den Pools des Konzepts. Welcher das ist,
folgt aus dem Startwert und der Reihenfolge der Entstehung und steht in s.namen_anzeige, damit er nach dem Laden gleich bleibt. Die
Rechnung liest das Feld nie, der Zufall des Spiels bleibt unberührt.

Meldungen. REGELN ordnet jedem Text aus s.melde eine Art und einen Satz auf Deutsch und Englisch zu. Zahlen, die das Konzept verdeckt
hält (Groll, Druck, Ärger, Spannung, Bedrohung, Stärke), werden zu Worten oder fallen weg. Ein neuer Aufruf von melde ohne Regel fällt in
tests/test_anzeige_meldungen.py auf, der Spieler sieht dann nur einen neutralen Satz und nie den rohen Text."""
import collections, datetime, json, os, random, re, sys, zlib

with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten", "namen.json"), encoding="utf-8") as _f: N = json.load(_f)
PARTEIEN, PERSONEN, LISTEN, FRAKTIONEN = N["parteien"], N["personen"], N["listen"], N["fraktionen"]
_ECHT_PERSONEN = set(PERSONEN) | set(N["pruefliste"])
_NEU_PERSON = re.compile(r"^(Neu|Quereinsteiger|Bedarf|Nachwuchs|Bürgermeister) .*\d{4}")
_NEU_PARTEI = re.compile(r"^Partei \S")

def _spiel():
    m = sys.modules.get("kern.spiel"); return m._S_AKT[0] if m else None

# ---------------------------------------------------------------- Namen, die im Spiel entstehen
def _wuerfel(s, *art): return random.Random(zlib.crc32(repr((getattr(s, "startwert", 0),) + art).encode()))

def namen_merken(s):
    """Vergibt Namen für alles, was neu im Spiel ist. Läuft einmal je Woche (kern/statistik.py) und vor jeder Anzeige, ändert nur
    s.namen_anzeige. personen Name -> [Anzeige, Frau], parteien Name -> [[ab, Anzeige, Gründer]], listen Mitglieder -> Anzeige."""
    st = s.__dict__.get("namen_anzeige")
    if st is None: st = s.namen_anzeige = {"personen": {}, "vergeben": [], "parteien": {}, "listen": {}, "groesste": {}, "gezaehlt": 0}
    pol = getattr(s, "politiker", None) or []
    if len(pol) != st["gezaehlt"]:
        da = set(PERSONEN.values()) | set((getattr(s, "namen_szenario", None) or {}).get("personen", {}).values()) | {x[0] for x in st["personen"].values()} | {p["name"] for p in pol}
        for p in pol:
            n = p["name"]
            if n in st["personen"] or n in PERSONEN or not _NEU_PERSON.match(n): continue
            pool = N["personennamen"].get(p.get("milieu")) or N["personennamen"]["Säkulares Zentrum"]; z = _wuerfel(s, "Person", n)
            frau_ = bool(pool["f"]) and z.random() < pool["frauen"]
            for _ in range(500):
                a = z.choice(pool["f" if frau_ else "m"]) + " " + z.choice(pool["nach"])
                if a not in da and a not in _ECHT_PERSONEN: break
            else: a = f"{a} {n[-2:].strip()}"
            da.add(a); st["personen"][n] = [a, frau_]
        st["gezaehlt"] = len(pol)
    W = sys.modules.get("kern.waehler"); neu = getattr(s, "anzeigename", None) or {}
    if W is None: return st
    for p in getattr(s, "menschen", None) or ():   # Parteien, denen ein Spieler selbst den Namen gab, behalten ihn
        if p in W.PARTEIEN and p not in PARTEIEN and p not in st["parteien"]: st["parteien"][p] = [[s.datum.isoformat(), p, "Spieler"]]; st["vergeben"].append(p)
    for p in list(W.PARTEIEN):
        if p in PARTEIEN or p in st["parteien"] or not _NEU_PARTEI.match(p): continue
        st["parteien"][p] = [[s.datum.isoformat(), *_parteiname(s, st, p)]]
    for p, n in neu.items():   # Fusion mit neuem Namen, sie bekommt einen wie jede Neugründung
        l = st["parteien"].setdefault(p, [["", PARTEIEN[p]["name"] if p in PARTEIEN else p, None]])
        if l[-1][-1] != "Fusion " + n: l.append([s.datum.isoformat(), _parteiname(s, st, p, n)[0], "Fusion " + n])
    if "yachad_allein" not in st and "Otzma" not in ((getattr(s, "listen", None) or {}).get("Yachad") or ["Otzma"]): st["yachad_allein"] = s.datum.isoformat()
    for L, ps in (getattr(s, "listen", None) or {}).items():
        if "+" in L: _listenname(s, st, L, tuple(ps))
    return st

def _parteiname(s, st, p, fusion=""):
    """Name aus dem Pool des ersten Zielmilieus und des Typs. Gründet jemand später wieder, nimmt er seinen alten Namen, wenn die Partei
    nicht mehr besteht (Konzept, Parteinamen und Listennamen)."""
    MM = sys.modules["kern.modell"]; A = sys.modules["abgeleitet"]; W = sys.modules["kern.waehler"]
    ch = next((q["name"] for q in s.politiker if q.get("partei") == p and q.get("chef")), None)
    if ch and not fusion:
        for q, l in st["parteien"].items():
            if q != p and l[0][2] == ch and (q in W.AUS_PARTEIEN or q not in W.PARTEIEN): return l[0][1], ch
        fest = (N["gruender"].get(ch) or [None])[0]   # 350 bekannte Gründer haben feste Namen nach echtem Vorbild
        if fest and fest not in st["vergeben"]: st["vergeben"].append(fest); return fest, ch
    m = next(iter(MM.ZIELMILIEUS.get(p) or A.ZIEL.get(p) or []), None); typ = A.TYP.get(p, "Programm"); z = _wuerfel(s, "Partei", p, fusion)
    pools = N["parteinamen"]; da = set(N["vergeben"]) | set(st["vergeben"])
    faecher = [pools.get(m, {}).get(typ, [])] + [v for k, v in pools.get(m, {}).items() if k != typ] + [pools["gemischt"]] + [v for x in pools.values() if isinstance(x, dict) for v in x.values()]
    for fach in faecher:
        kand = [x[0] for x in fach if x[0] not in da]
        if kand: a = z.choice(kand); st["vergeben"].append(a); return a, ch
    return f"Liste {len(st['vergeben']) + 1}", ch

def _haupt_milieu(s, ps):
    mix = collections.Counter(); wp = getattr(s, "wahl_milieu_partei", None) or {}
    for p in ps:
        for m, x in (wp.get(p) or {}).items(): mix[m] += x
    if not mix:
        A = sys.modules["abgeleitet"]
        for p in ps:
            for m in (A.ZIEL.get(p) or [])[:1]: mix[m] += 1
    return max(sorted(mix), key=lambda m: mix[m]) if mix else "Säkulares Zentrum"

def _listenname(s, st, L, ps):
    """Name einer gemeinsamen Liste nach dem Konzept, Gemeinsame Listen. Großer Partner, gebundener Name, sonst Pool."""
    k = "+".join(sorted(ps))
    if k in st["listen"]: return st["listen"][k]
    sz = getattr(s, "umfrage_partei_sitze", None) or {}; t = sum(sz.get(p, 0) for p in ps); gr = max(sorted(ps), key=lambda p: sz.get(p, 0))
    aktuell = {x for l, q in (getattr(s, "listen", None) or {}).items() if tuple(q) != ps for x in ([LISTEN[l]["name"]] if l in LISTEN else [st["listen"].get("+".join(sorted(q)))]) if x}
    alt = [(v["name"], v["parteien"], v["parteien"][0]) for v in LISTEN.values()] + [(n, k_.split("+"), st["groesste"].get(k_)) for k_, n in st["listen"].items() if n]
    passt = [(sz.get(g, 0), n) for n, q, g in alt if g in ps and 2 * len(set(q) & set(ps)) >= len(q) and n not in aktuell]
    if t > 0 and sz.get(gr, 0) >= 0.75 * t: a = None   # trägt den Namen des großen Partners
    elif passt: a = max(passt)[1]
    else:
        arab = {_haupt_milieu(s, [p]) == "Arabische Bürger" for p in ps}; m = "gemischt" if len(arab) > 1 else _haupt_milieu(s, ps)
        da = set(N["vergeben"]) | set(st["vergeben"]); z = _wuerfel(s, "Liste", k)
        kand = [x[0] for x in N["listennamen"].get(m, []) if x[0] not in da] or [x[0] for x in N["listennamen"]["gemischt"] if x[0] not in da]
        a = z.choice(kand) if kand else ""
        if a: st["vergeben"].append(a)
    st["listen"][k] = a; st["groesste"][k] = gr
    return a

def listenname_setzen(s, ps, name):
    """456 Der Spieler nennt seine gemeinsame Liste selbst. Der Name gehört danach ihren Parteien wie jeder andere (gebundener Name)."""
    st = namen_merken(s); k = "+".join(sorted(ps)); _listenname(s, st, "+".join(ps), tuple(ps)); st["listen"][k] = name
    if name not in st["vergeben"]: st["vergeben"].append(name)
def listennamen_mit(s, p, mit=True):
    """Namen gemeinsamer Listen, auf denen p schon stand, oder ohne p"""
    st = namen_merken(s); return {n for k, n in st["listen"].items() if n and (p in k.split("+")) == mit} | {v["name"] for v in LISTEN.values() if (p in v["parteien"]) == mit}
def namen_vergeben(s): return set(N["vergeben"]) | set(namen_merken(s)["vergeben"]) | {v["name"] for v in LISTEN.values()}

def _stand():
    s = _spiel()
    if s is None or not hasattr(s, "politiker"): return None
    return namen_merken(s)

# ---------------------------------------------------------------- einzelne Namen
def partei(name, datum=None, sprache="de"):
    """Anzeigename einer Partei, Liste oder Fraktion. datum (ISO) für den Namen zu diesem Zeitpunkt, wenn sie später anders heißt."""
    if not name: return ""
    e = (getattr(_spiel(), "fraktion_erbe", None) or {}).get(name)   # 231 die Fraktion gehört nach einem Zusammenschluss der neuen Partei
    if e and (datum is None or datum >= e[1]): name = e[0]
    if name in FRAKTIONEN: name = FRAKTIONEN[name]
    if name in LISTEN: return LISTEN[name]["name"]
    if name in _szenario("parteien"): return _szenario("parteien")[name]
    st = _stand()
    if st and name in st["parteien"]:
        l = st["parteien"][name]
        return next((x[1] for x in reversed(l) if datum is None or x[0] <= datum), l[0][1])
    if name in PARTEIEN: return PARTEIEN[name]["name"]
    if "+" in name: return liste(name, datum, sprache)
    if _NEU_PARTEI.match(name) and name not in (getattr(_spiel(), "menschen", None) or ()): return "Neue Partei"   # vor der ersten Vergabe
    return name

def partei_bedeutung(name, sprache="de"):
    """Was der Name bedeutet, etwa für den Hinweis beim Überfahren."""
    i = 1 if sprache == "en" else 0
    if name in FRAKTIONEN: name = FRAKTIONEN[name]
    if name in LISTEN: return LISTEN[name]["en" if i else "de"]
    if name in PARTEIEN and partei(name) == PARTEIEN[name]["name"]: return PARTEIEN[name]["en" if i else "de"]
    g = next((x for x in N["gruender"].values() if x[0] == partei(name)), None)
    if g: return g[2 if i else 1]
    if i: return ""   # die Pools des Konzepts haben nur deutsche Bedeutungen
    a = partei(name); alle = [x for v in N["parteinamen"].values() for f in (v.values() if isinstance(v, dict) else [v]) for x in f] + [x for v in N["listennamen"].values() for x in v]
    return next((b for n, b in alle if n == a), "")

def _mit(p, en): return p[0] + (" with " if en else " mit ") + _und(p[1:], en)
def liste(name, datum=None, sprache="de"):
    """Anzeigename einer Liste. Gemeinsame Listen heißen nach dem Konzept, lokale Bündnisse nach ihren Partnern."""
    if name in LISTEN: return LISTEN[name]["name"]
    if name == "Yachad":   # 2015 Yachad mit Otzma, die Liste trägt den Namen von Otzma (Doc-Änderung 416)
        st = _stand(); ab = (st or {}).get("yachad_allein")
        if st is None or ab is None or (datum and datum < ab): return PARTEIEN["Otzma"]["name"]
    if "+" not in name: return partei(name, datum)
    ps = name.split("+"); st = _stand(); a = st["listen"].get("+".join(sorted(ps))) if st else None
    if a: return a
    if st and "+".join(sorted(ps)) in st["listen"]: return partei(st["groesste"]["+".join(sorted(ps))], datum)   # großer Partner
    fest = next((x["name"] for x in LISTEN.values() if set(x["parteien"]) == set(ps)), None)   # 348 dieselben Parteien, derselbe Name, auch als Fraktion
    if fest: return fest
    return _mit([partei(x, datum) for x in ps], _i(sprache))

def _szenario(art): return (getattr(_spiel(), "namen_szenario", None) or {}).get(art) or {}   # Namen aus einem Szenario des Editors
def politiker(name):
    if not name: return ""
    n = re.sub(r" \(Ruhestand\)$", "", name)
    if n in _szenario("personen"): return _szenario("personen")[n]
    if n in PERSONEN: return PERSONEN[n]
    if _NEU_PERSON.match(n):
        st = _stand(); return st["personen"][n][0] if st and n in st["personen"] else "Neues Gesicht"
    return n   # Startamtsinhaber aus den Pools und Figuren der Spieler

def frau(name):
    """Ist die Person eine Frau (für Anrede und Porträt)?"""
    n = re.sub(r" \(Ruhestand\)$", "", name or "")
    if n in PERSONEN: return n in N["frauen"]
    st = _stand()
    if st and n in st["personen"]: return st["personen"][n][1]
    s = _spiel(); p = next((q for q in (getattr(s, "politiker", None) or []) if q["name"] == n), None)
    if p is not None and "frau" in p: return bool(p["frau"])
    return any(n.split(" ")[0] in x["f"] for x in N["personennamen"].values()) if n else False

def rabbiner(name):
    if name in N["rabbiner"]: return N["rabbiner"][name]
    m = re.match(r"Rabbiner von (.*)", name or "")
    if m:   # eigener Rabbiner eines Abspalters, Name aus dem Pool der Ultraorthodoxen (Vorschlag)
        pool = N["personennamen"]["Ultraorthodoxe"]; z = _wuerfel(_spiel(), "Rabbiner", m[1]); return z.choice(pool["m"]) + " " + z.choice(pool["nach"])
    return name

def _i(sprache): return 1 if sprache == "en" else 0
def gesetz(name, sprache="de"): return (N["gesetze"].get(name) or {}).get("en" if _i(sprache) else "de", name)
def ressort(name, sprache="de"): return N["ressorts"][name][_i(sprache)] if name in N["ressorts"] else name
def region(name, sprache="de"): return N["regionen"][name][_i(sprache)] if name in N["regionen"] else name
def milieu(name, sprache="de"): return N["milieus"][name][_i(sprache)] if name in N["milieus"] else name

def option(gesetz_, stufe, sprache="de"):
    """Text der Stufe eines Gesetzes. stufe ist die Nummer der Möglichkeit oder ihr interner Text. Gesetze mit Betrag kennen keine
    Möglichkeiten, dort ist stufe die Zahl der Schritte seit dem Start (land.stufen), ein Schritt ist ein Zehntel des Betrags von 2015."""
    o = (N["gesetze"].get(gesetz_) or {}).get("optionen"); en = _i(sprache)
    if o is None:
        if isinstance(stufe, str): return stufe
        if gesetz_ == "Wehrdienstdauer": m = round(32 + 2 * stufe); return f"{m} months" if en else f"{m} Monate"
        p = round(100 + 10 * float(stufe))
        if p == 100: return "same as 2015" if en else "wie 2015"
        return f"{p}% of 2015" if en else f"{p} % von 2015"
    if isinstance(stufe, str):
        i = _stufen_texte(gesetz_).get(stufe)
        if i is None: return stufe
        stufe = i
    return o[max(0, min(len(o) - 1, int(stufe)))][en]

_ST = {}
def _stufen_texte(g):
    if g not in _ST:
        A = sys.modules.get("abgeleitet"); d = {"ja": 0, "nein": 1}
        if A and g in A.G:
            for e in A.G[g]["achsen"].values():
                if not e["betrag"]: d.update({x[0]: i for i, x in enumerate(e["opts"])})
        _ST[g] = d
    return _ST[g]

MONATE = (("Januar", "January"), ("Februar", "February"), ("März", "March"), ("April", "April"), ("Mai", "May"), ("Juni", "June"), ("Juli", "July"),
          ("August", "August"), ("September", "September"), ("Oktober", "October"), ("November", "November"), ("Dezember", "December"))
def datum(d, sprache="de"):
    if isinstance(d, str): d = datetime.date.fromisoformat(d[:10])
    return f"{d.day} {MONATE[d.month - 1][1]} {d.year}" if _i(sprache) else f"{d.day}. {MONATE[d.month - 1][0]} {d.year}"

# ---------------------------------------------------------------- Wörter in Meldungen
_GEN = {"Säkulares Zentrum": "des Säkularen Zentrums", "Säkulare Peripherie": "der Säkularen Peripherie", "Arabische Bürger": "der arabischen Bürger"}
_DAT = {"Säkulares Zentrum": "dem Säkularen Zentrum", "Säkulare Peripherie": "der Säkularen Peripherie", "Arabische Bürger": "den arabischen Bürgern",
        "Traditionelle": "den Traditionellen", "Nationalreligiöse": "den Nationalreligiösen", "Ultraorthodoxe": "den Ultraorthodoxen", "Russischsprachige": "den Russischsprachigen", "Drusen": "den Drusen"}
def _mil(m, fall, en):
    if m not in N["milieus"]: raise KeyError(m)
    if en: return N["milieus"][m][3]
    if fall == "gen": return _GEN.get(m) or "der " + N["milieus"][m][2][4:]
    return _DAT[m] if fall == "dat" else N["milieus"][m][2]
WORTE = {
    "anlass": {"wohnen": ("die Wohnpreise", "housing prices"), "inflation": ("die Inflation", "inflation"), "arbeitslos": ("die Arbeitslosigkeit", "unemployment"),
               "armut": ("die Armut", "poverty"), "gewalt": ("die Gewalt", "violence"), "sicherheit": ("die Sicherheitslage", "the security situation"),
               "versorgung": ("die Lage im Gesundheitswesen", "the state of health care"), "uni": ("die Lage an den Universitäten", "the state of the universities"),
               "wachstum": ("das schwache Wachstum", "weak growth"), "defizit": ("das Defizit im Haushalt", "the budget deficit"), "infra": ("den Zustand der Infrastruktur", "the state of infrastructure"),
               "ausstoss": ("den Ausstoß von Treibhausgasen", "greenhouse gas emissions"), "armee": ("den Zustand der Armee", "the state of the army"), "rating": ("die Bonität des Staates", "the state's credit rating"),
               "spannung": ("die Spannungen im Land", "tensions in the country")},
    "quelle": {"PR": ("nach einem Auftritt", "after a public appearance"), "eingebracht": ("das Gesetz liegt in der Knesset", "the bill is before the Knesset"), "Protest": ("wegen der Proteste", "because of the protests"),
               "Urteil": ("nach einem Urteil des Höchstgerichts", "after a Supreme Court ruling"), "Anschlag": ("nach einem Anschlag", "after an attack"), "Ereignis": ("nach den jüngsten Ereignissen", "after recent events"),
               "Partei": ("im Wahlkampf", "in the election campaign"), "zufall": ("in den Medien", "in the media")},
    "feind": {"Hamas": ("die Hamas", "Hamas"), "Hisbollah": ("die Hisbollah", "Hezbollah"), "Iran": ("den Iran", "Iran"), "Judäa und Samaria": ("Terrorgruppen in Judäa und Samaria", "terror groups in Judea and Samaria")},
    "feind_gen": {"Hamas": ("der Hamas", "Hamas"), "Hisbollah": ("der Hisbollah", "Hezbollah"), "Iran": ("des Iran", "Iran"), "Judäa und Samaria": ("aus Judäa und Samaria", "terror groups in Judea and Samaria")},
    "ort": {"Hamas": ("Gaza", "Gaza"), "Hisbollah": ("den Süden des Libanon", "southern Lebanon"), "Iran": ("den Iran", "Iran"), "Judäa und Samaria": ("Judäa und Samaria", "Judea and Samaria")},
    "umfang": {"begrenzt": ("begrenzten", "limited"), "groß": ("großen", "large-scale"), "Kontrolle": ("dauerhaften", "long-term"), "Zurückhaltung": ("", "")},
    "umfang_wer": {"begrenzt": ("einen begrenzten Einsatz", "a limited operation"), "groß": ("einen großen Einsatz", "a large-scale operation"), "Kontrolle": ("eine dauerhafte Kontrolle", "long-term control"), "Zurückhaltung": ("Zurückhaltung", "restraint")},
    "statt": {"begrenzt": ("einen begrenzten Einsatz", "a limited operation"), "groß": ("einen großen Einsatz", "a large-scale operation"), "Kontrolle": ("eine dauerhafte Kontrolle", "long-term control"), "Zurückhaltung": ("Zurückhaltung", "restraint")},
    "grund_f": {"Groll": ("aus Groll gegen die Parteiführung", "out of resentment against the leadership"), "Basis": ("weil die Basis unzufrieden ist", "because the base is dissatisfied"), "Sitze": ("weil die Partei an Sitzen verloren hat", "because the party lost seats"), "Umfragen": ("weil die Partei in den Umfragen schwach ist", "because the party is weak in the polls"), "Beliebtheit": ("wegen der eigenen Beliebtheit", "on the strength of personal popularity")},
    "lager": {"Republikaner": ("die Republikaner", "the Republicans"), "Demokraten": ("die Demokraten", "the Democrats")},
    "herkunft": {"Armee": ("der Armee", "the army"), "Medien": ("den Medien", "the media"), "Wirtschaft": ("der Wirtschaft", "business"), "Generalstab": ("dem Generalstab", "the General Staff"), "Bedarf": ("der Kommunalpolitik", "local politics")},
    "typ": {"Klientel": ("Klientelpartei", "a client party"), "Brücke": ("Brückenpartei", "a bridge party"), "Programm": ("Programmpartei", "a programme party"), "Personen": ("Personenpartei", "a personality party"), "Protest": ("Protestpartei", "a protest party")},
    "typ_grund": {"Chefwechsel": ("nach dem Wechsel an der Spitze", "after the change of leader"), "Abspaltung": ("nach der Abspaltung", "after the split"), "Fusion": ("nach der Fusion", "after the merger"), "erste Regierungsbeteiligung": ("nach dem ersten Eintritt in eine Regierung", "after joining a government for the first time"), "Anschluss": ("nach dem Anschluss", "after the takeover")},
    "strafe": {"Verurteilung": ("nach einer Verurteilung", "after a conviction"), "Vergleich": ("nach einem Vergleich mit der Staatsanwaltschaft", "after a plea bargain")},
    "kgrund": {"abgelehnt": ("die Knesset hat es abgelehnt", "the Knesset rejected it"), "Frist verpasst": ("die Frist ist abgelaufen", "the deadline has passed")},
    "ausschluss": {"Hetze zum Rassismus": ("Hetze zum Rassismus", "incitement to racism"), "Ablehnung Israels als jüdischer und demokratischer Staat": ("Ablehnung Israels als jüdischer und demokratischer Staat", "rejecting Israel as a Jewish and democratic state")},
    "haltung": {"dafür": ("jetzt dafür", "now in favour"), "dagegen": ("jetzt dagegen", "now against"), "neutral": ("jetzt neutral", "now neutral")},
    "wo": {"Kabinett": ("im Kabinett", "in the cabinet"), "Abstimmung": ("in der Abstimmung", "in the vote")},
    "linie": {"Einsatz gegen den Iran": ("Der Einsatz gegen den Iran", "The operation against Iran"), "Annexion": ("Die Annexion", "The annexation"), "Siedlungsausbau": ("Der Ausbau der Gemeinden in Judäa und Samaria", "The expansion of communities in Judea and Samaria"),
              "Tempelberg": ("Das jüdische Gebet auf dem Tempelberg", "Jewish prayer on the Temple Mount"), "Gelder einbehalten": ("Das Einbehalten der Gelder der Autonomiebehörde", "Withholding the Palestinian Authority's funds"),
              "Gesetze gegen arabische Bürger": ("Ein Gesetz, das arabische Bürger trifft,", "A law affecting Arab citizens"), "Medienaufsicht": ("Die Aufsicht über die Medien", "State supervision of the media"),
              "Konversion und Enkelklausel": ("Die strengere Regel für Übertritt und Rückkehr", "The stricter rule on conversion and return"), "Friedensverhandlungen": ("Die Aufnahme von Friedensverhandlungen", "The start of peace talks"),
              "Atomabkommen bekämpfen": ("Der Kampf gegen das Atomabkommen", "Opposition to the nuclear deal"), "Ausgleich verhandeln": ("Das Gespräch über einen Ausgleich zum Atomabkommen", "Talks on compensation for the nuclear deal"),
              "Atomwaffensperrvertrag": ("Der Beitritt zum Atomwaffensperrvertrag", "Joining the Non-Proliferation Treaty"), "freiwillige Ausreise": ("Die Förderung der freiwilligen Ausreise", "Support for voluntary emigration"),
              "erzwungene Umsiedlung": ("Die erzwungene Umsiedlung", "Forced relocation"), "Rückkehr nach Gaza": ("Die Rückkehr nach Gaza", "The return to Gaza"), "gemeinsamer Staat": ("Der gemeinsame Staat", "The one-state law"),
              "Abriegelung vollständig": ("Die vollständige Abriegelung von Gaza", "The complete blockade of Gaza"), "Todesstrafe": ("Die Todesstrafe für Terroristen", "The death penalty for terrorists"),
              "Einsatz in Gaza": ("Der Einsatz in Gaza", "The operation in Gaza"), "Einsatz im Libanon": ("Der Einsatz im Libanon", "The operation in Lebanon")},
    "bezirk": {"Großstädte": ("in den Großstädten", "in the big cities"), "Haifa": ("im Bezirk Haifa", "in Haifa District"), "Nord": ("im Nordbezirk", "in the Northern District"), "Jerusalem": ("im Bezirk Jerusalem", "in Jerusalem District"),
               "Süd": ("im Südbezirk", "in the Southern District"), "Zentrum": ("im Zentralbezirk", "in the Central District"), "Tel Aviv": ("im Bezirk Tel Aviv", "in Tel Aviv District"), "Judäa und Samaria": ("in Judäa und Samaria", "in Judea and Samaria")},
    "werbung": {"Flyer": ("Flyer", "flyers"), "Plakate": ("Plakate", "posters"), "Internet": ("Werbung im Internet", "online advertising"), "Großveranstaltung": ("eine Großveranstaltung", "a rally")},
    "amt": {"Ministerpräsident": ("Ministerpräsident", "prime minister"), "Wechsel-Ministerpräsident": ("Wechsel-Ministerpräsident", "alternate prime minister"), "Minister": ("Minister ohne Geschäftsbereich", "minister without portfolio"), "Bürgermeister": ("Bürgermeister", "mayor"), "Vize-Bürgermeister": ("Vize-Bürgermeister", "deputy mayor")},
}

def _und(l, en): l = list(l); return l[0] if len(l) == 1 else ", ".join(l[:-1]) + (" and " if en else " und ") + l[-1] if l else ""

def _fraktionen_am(d):
    s = _spiel(); v = (getattr(s, "statistik", None) or {}).get("fraktionen") or [] if s is not None else []
    r = set(); vor = [x for x in v if x[0] <= d][-1:]; nach = [x for x in v if x[0] > d][:1]
    for x in vor + nach: r |= set(x[1])
    return r
def zerlegen(text, d=""):
    """„Likud+Shas+UTJ“ in Fraktionen zerlegen. Eine gemeinsame Fraktion trägt selbst ein + im Namen, deshalb zählt der längste Name, den es
    zu der Zeit in der Knesset gab."""
    gibt = _fraktionen_am(d); t = text.split("+"); r = []; i = 0
    while i < len(t):
        for j in range(len(t), i, -1):
            if j == i + 1 or "+".join(t[i:j]) in gibt: r.append("+".join(t[i:j])); i = j; break
    return r

class _Zusatz(dict):
    def __missing__(self, k): raise KeyError(k)
def _staerke(x, en):
    x = float(x); return (("a light", "a moderate", "a severe") if en else ("leichter", "mittlerer", "schwerer"))[0 if x <= 25 else 1 if x <= 45 else 2]
def _umsetzen(feld, wert, en, d):
    """Ein Feld der Regel in Anzeigetext. Der Buchstabe vor dem Unterstrich sagt, was es ist."""
    art = feld.split("_")[0]
    if wert is None: return ""
    if art == "p": return politiker(wert)
    sp = "en" if en else "de"
    if wert == "None": raise KeyError(wert)   # parteilos, dafür gibt es eigene Regeln
    if art == "f": return partei(wert, d, sp)
    if art == "k":
        wert, _, tol = wert.partition(" toleriert von ")   # 61 Tolerierer stehen nicht wie Partner da
        t = _und([partei(x, d, sp) for x in zerlegen(wert, d)], en)
        if tol: t += (" (tolerated by " if en else " (toleriert von ") + _und([partei(x, d, sp) for x in zerlegen(tol, d)], en) + ")"
        return t
    if art == "ps": return _und([partei(x, d, sp) for x in wert.split(", ")], en)
    if art == "parteien": return _und([partei(x, d, sp) for x in wert.split("+")], en)
    if art == "namen": return _und([politiker(x) for x in wert.split(", ")], en)
    if art == "praes": return _und([politiker(n) + " (" + ("nominated by " if en else "nominiert von ") + _und([partei(f, d, sp) for f in fs.split(", ")], en) + ")" if fs else politiker(n) for n, fs in ((re.match(r"(.+?)(?: \((.+)\))?$", y) or [y, y, ""]).groups() for y in re.split(r"; ", wert))], en)
    if art == "g":
        if wert not in N["gesetze"]: raise KeyError(wert)
        return ("“" + gesetz(wert, "en") + "”") if en else "„" + gesetz(wert) + "“"
    if art == "m": return _mil(wert, "", en)
    if art == "mg": return _mil(wert, "gen", en)
    if art == "md": return _mil(wert, "dat", en)
    if art == "ms": return _und([_mil(x, "", en) for x in wert.split(", ")], en)
    if art == "msd": return _und([_mil(x, "dat", en) for x in wert.split(", ")], en)
    if art == "r":
        if wert not in N["regionen"]: raise KeyError(wert)
        return region(wert, "en" if en else "de")
    if art == "d": return datum(wert, "en" if en else "de")
    if art == "s":   # Ressorts mit Komma im Namen
        x = wert; r = []
        for k in sorted(N["ressorts"], key=len, reverse=True):
            if k in x: r.append((wert.index(k), ressort(k, "en" if en else "de"))); x = x.replace(k, "")
        if not r: raise KeyError(wert)
        return _und([y for _, y in sorted(r)], en)
    if art == "erg":   # „Likud 30, Zionistische Union 24“
        t = re.findall(r"(.+?) (\d+)(?:, |$)", wert)
        if not t: raise KeyError(wert)
        return ", ".join(f"{liste(a, d, sp)} {b}" for a, b in sorted(t, key=lambda x: -int(x[1])))
    if art == "n":
        wert = re.sub(r"\.0$", "", wert); return wert if en else wert.replace(".", ",")
    if art == "st": return _staerke(wert, en)
    if art == "rab": return rabbiner(wert)
    if art == "x": return ""
    return WORTE[feld.split("_", 1)[1]][wert][1 if en else 0]   # w_name

# (Art, Muster, Deutsch, Englisch). Felder heißen Buchstabe_Name (siehe _umsetzen), in Mustern (?P<f_a>.+?). Ein eckig geklammerter Teil
# [...] steht nur da, wenn sein Feld gefüllt ist. Art klein heißt Monatsbilanz statt eigener Nachricht, intern wird nicht gezeigt
Z = r"-?\d+(?:\.\d+)?"
_M = "|".join(N["milieus"])
def _r(muster):
    muster = re.sub(r"(?<!P)<(f|p|k|ps|parteien|namen|praes|g|s|r|erg|rab|w|ms|msd)_(\w+)>", r"(?P<\1_\2>.+?)", muster)
    muster = re.sub(r"(?<!P)<(m|mg|md)_(\w+)>", lambda x: f"(?P<{x[1]}_{x[2]}>{_M})", muster)
    muster = re.sub(r"(?<!P)<d_(\w+)>", r"(?P<d_\1>\\d{4}-\\d\\d-\\d\\d)", muster)
    muster = re.sub(r"(?<!P)<(n|st|x)_(\w+)>", lambda x: f"(?P<{x[1]}_{x[2]}>{Z})", muster)
    return re.compile("^" + muster + "$", re.S)
REGELN = [(a, _r(b), c, d_) for a, b, c, d_ in [
    # Wahlen und Regierung
    ("wahl", r"Knessetwahl <erg_e>", "Die Knesset ist gewählt. {erg_e}.", "The Knesset has been elected. {erg_e}."),
    ("regierung", r"Regierung keine, Neuwahl", "Niemand findet eine Mehrheit. Es gibt Neuwahlen.", "No one can form a majority. New elections will be held."),
    ("regierung", r"Regierung <k_c> \(Versuch <x_v>, im Amt ab <d_a>\)", "Die neue Regierung steht. Ihr gehören {k_c} an, im Amt ab {d_a}.", "A new government has been formed by {k_c}. It takes office on {d_a}."),
    ("wahl", r"Wahlkampf zur Knesset beginnt, Wahltag <d_a>", "Der Wahlkampf zur Knesset beginnt. Gewählt wird am {d_a}.", "The Knesset campaign begins. Election day is {d_a}."),
    ("wahl", r"Wahlkampf zu den Kommunalwahlen beginnt, Wahltag <d_a>", "Der Wahlkampf in den Städten beginnt. Gewählt wird am {d_a}.", "The campaign in the cities begins. Election day is {d_a}."),
    ("regierung", r"Auftrag zur Regierungsbildung an <f_a>, <n_e> Empfehlungen", "Der Präsident beauftragt {f_a} mit der Regierungsbildung. {n_e} Abgeordnete haben das empfohlen. In zwei Wochen beginnt der erste Versuch.", "The president asks {f_a} to form a government. {n_e} members of the Knesset recommended it. The first attempt is in two weeks."),
    ("regierung", r"<f_a> gibt den Auftrag zur Regierungsbildung zurück, er geht an <f_b>", "{f_a} findet keine Mehrheit und gibt den Auftrag zur Regierungsbildung zurück. Jetzt versucht es {f_b}.", "{f_a} finds no majority and returns the mandate to form a government. Now it is up to {f_b}."),
    ("regierung", r"Versuch <n_v> von <f_a> gescheitert, <k_c>, Nein von <ps_w>", "Versuch {n_v}, {f_a} verhandelt über eine Regierung aus {k_c} und scheitert. Das Nein kam von {ps_w}.", "Attempt {n_v}, {f_a} negotiates a government of {k_c} and fails. The no came from {ps_w}."),
    ("regierung", r"Versuch <n_v> von <f_a> gescheitert, <k_c>, keine Einigung mit <ps_w>", "Versuch {n_v}, {f_a} verhandelt über eine Regierung aus {k_c} und scheitert. Keine Einigung gab es mit {ps_w}.", "Attempt {n_v}, {f_a} negotiates a government of {k_c} and fails. There was no agreement with {ps_w}."),
    ("regierung", r"Versuch <n_v> von <f_a> gescheitert, <k_c>, Enthaltung von <ps_w>", "Versuch {n_v}, {f_a} verhandelt über eine Regierung aus {k_c} und scheitert. Von {ps_w} kam nur eine Enthaltung.", "Attempt {n_v}, {f_a} negotiates a government of {k_c} and fails. {ps_w} offered no more than an abstention."),
    ("regierung", r"Empfehlungen für <f_a> von <ps_w>", "Für {f_a} haben sich beim Präsidenten ausgesprochen, {ps_w}.", "Recommended {f_a} to the president, {ps_w}."),
    ("regierung", r"Letzte Gespräche in Versuch <n_v>, <n_a> weitere Koalitionen geprüft", "Vor Ablauf der Frist wurden in Versuch {n_v} noch andere Koalitionen geprüft (insgesamt {n_a}). Auch dafür gab es keine Einigung.", "Before the deadline, other coalitions were examined in attempt {n_v} ({n_a} in total). None of them led to an agreement either."),
    ("stadt", r"<f_a> verlässt die Ratskoalition in <r_r>, ohne Mehrheit", "{f_a} verlässt die Koalition im Rat von {r_r}. Dort gibt es jetzt keine Mehrheit mehr.", "{f_a} leaves the coalition in the council of {r_r}. There is no longer a majority there."),
    ("stadt", r"<f_a> verlässt die Ratskoalition in <r_r>", "{f_a} verlässt die Koalition im Rat von {r_r}.", "{f_a} leaves the coalition in the council of {r_r}."),
    ("regierung", r"Nächster Versuch am <d_a>", "Der nächste Versuch ist am {d_a}.", "The next attempt is on {d_a}."),
    ("regierung", r"Nächster Versuch von <f_a> am <d_a>", "Den nächsten Versuch hat {f_a} am {d_a}.", "The next attempt is up to {f_a} on {d_a}."),
    ("regierung", r"<f_a> bleibt in der Regierung und verlässt die gemeinsame Fraktion <f_b>", "{f_a} bleibt in der Regierung und verlässt dafür die gemeinsame Fraktion {f_b}.", "{f_a} stays in the government and leaves the joint faction {f_b} for it."),
    ("regierung", r"Versuch <n_v> von <f_a> abgebrochen, <k_c>", "Versuch {n_v}, {f_a} bricht die Verhandlungen über eine Regierung aus {k_c} ab.", "Attempt {n_v}, {f_a} breaks off the talks on a government of {k_c}."),
    ("regierung", r"<f_a> verhandelt über <k_c> ohne <f_b>, Nein zur Variante mit <f_c> von <ps_w>", "{f_a} verhandelt ohne {f_b} über eine Regierung aus {k_c}. Zu der Variante mit {f_b} kam ein Nein von {ps_w}.", "{f_a} is negotiating a government of {k_c} without {f_b}. {ps_w} said no to the version including {f_b}."),
    ("regierung", r"<f_a> verhandelt über <k_c> ohne <f_b>, <f_c> zieht diese Koalition vor", "{f_a} verhandelt ohne {f_b} über eine Regierung aus {k_c}, weil diese Koalition für {f_a} besser ist.", "{f_a} is negotiating a government of {k_c} without {f_b} because it prefers this coalition."),
    ("regierung", r"Koalitionsgesetz für <f_a> vereinbart, <g_g> kommt als erste Vorlage", "Im Koalitionsvertrag bekommt {f_a} das Gesetz {g_g}. Es kommt als erste Vorlage in die Knesset.", "The coalition agreement gives {f_a} the law {g_g}. It is the first bill to reach the Knesset."),
    ("regierung", r"<f_a> bekommt als Ausgleich das Ressort <s_r>", "{f_a} bekommt zum Ausgleich das Ressort {s_r} dazu.", "{f_a} receives the {s_r} portfolio as compensation."),
    ("regierung", r"Versuch <n_v> von <f_a> entfällt", "Versuch {n_v}, {f_a} verzichtet dieses Mal auf Verhandlungen.", "Attempt {n_v}, {f_a} decides not to negotiate this time."),
    ("regierung", r"<f_a> lässt sich den Eintritt in die Regierung bezahlen, Gesetz <g_g> und Ressort <s_r>", "{f_a} lässt sich den Eintritt in die Regierung bezahlen, mit dem Gesetz {g_g} und dem Ressort {s_r}.", "{f_a} names a price for joining the government, the bill {g_g} and the {s_r} portfolio."),
    ("regierung", r"<f_a> lässt sich den Eintritt in die Regierung bezahlen, Ressort <s_r> und Gesetz <g_g>", "{f_a} lässt sich den Eintritt in die Regierung bezahlen, mit dem Gesetz {g_g} und dem Ressort {s_r}.", "{f_a} names a price for joining the government, the bill {g_g} and the {s_r} portfolio."),
    ("regierung", r"<f_a> lässt sich den Eintritt in die Regierung bezahlen, Ressort <s_r> und Ressort <s_t>", "{f_a} lässt sich den Eintritt in die Regierung bezahlen, mit den Ressorts {s_r} und {s_t}.", "{f_a} names a price for joining the government, the {s_r} and {s_t} portfolios."),
    ("regierung", r"<f_a> lässt sich den Eintritt in die Regierung bezahlen, Gesetz <g_g>", "{f_a} lässt sich den Eintritt in die Regierung bezahlen, mit dem Gesetz {g_g}.", "{f_a} names a price for joining the government, the bill {g_g}."),
    ("regierung", r"<f_a> lässt sich den Eintritt in die Regierung bezahlen, Ressort <s_r>", "{f_a} lässt sich den Eintritt in die Regierung bezahlen, mit dem Ressort {s_r}.", "{f_a} names a price for joining the government, the {s_r} portfolio."),
    ("regierung", r"<f_a> kündigt die gemeinsame Fraktion <f_b> und geht in die Opposition", "{f_a} kündigt die gemeinsame Fraktion {f_b} und geht in die Opposition.", "{f_a} leaves the joint faction {f_b} and goes into opposition."),
    ("regierung", r"Neuwahl am <d_a>", "Die nächste Knessetwahl ist am {d_a}.", "The next Knesset election is on {d_a}."),
    ("regierung", r"Die Wähler geben <f_a> die Schuld an der nächsten Neuwahl", "Schon wieder Neuwahlen, und die Wähler geben {f_a} die Schuld daran.", "New elections yet again, and voters blame {f_a}."),
    ("regierung", r"Keine Regierung <k_c>, <ps_w> (?:will|wollen) lieber Neuwahlen", "Eine Regierung aus {k_c} scheitert. Lieber Neuwahlen als dieses Bündnis, sagt {ps_w}.", "A government of {k_c} fails. {ps_w} would rather have new elections than this coalition."),
    ("wahl", r"<p_a> und <p_b> vereinbaren den Wechsel im Amt, <p_c> zuerst, <p_d> nach zwei Jahren", "{p_a} und {p_b} kämpfen gemeinsam um Platz 1. Gewinnen sie, regiert zuerst {p_c}, nach zwei Jahren übernimmt {p_d}.", "{p_a} and {p_b} are running together for first place. If they win, {p_c} governs first and {p_d} takes over after two years."),
    ("regierung", r"Rotation vereinbart, <f_a> zuerst, <f_b> ab <d_a>", "{f_a} und {f_b} vereinbaren einen Wechsel im Amt des Ministerpräsidenten. {f_a} beginnt, {f_b} übernimmt am {d_a}.", "{f_a} and {f_b} agree to rotate the office of prime minister. {f_a} goes first, {f_b} takes over on {d_a}."),
    ("regierung", r"Rotation vereinbart, <f_a> zuerst, Wechsel am <d_a>", "Das Amt des Ministerpräsidenten wechselt zur Halbzeit. {f_a} beginnt, der Wechsel ist am {d_a}.", "The office of prime minister will rotate at half-time. {f_a} goes first, the change is on {d_a}."),
    ("regierung", r"Rotation aus der gemeinsamen Liste, <f_a> übernimmt am <d_a>", "Wie auf der gemeinsamen Liste vereinbart, übernimmt {f_a} am {d_a} das Amt des Ministerpräsidenten.", "As agreed on the joint list, {f_a} takes over as prime minister on {d_a}."),
    ("partei", r"Rotation an der Spitze, <f_a> führt jetzt die Fraktion <f_f> statt <f_b>", "Wechsel an der Spitze der Fraktion {f_f}. {f_a} löst {f_b} ab.", "Change at the head of the {f_f} faction. {f_a} replaces {f_b}."),
    ("regierung", r"Rotation, <f_a> übernimmt das Amt des Ministerpräsidenten", "Wechsel wie vereinbart. {f_a} übernimmt das Amt des Ministerpräsidenten.", "The rotation takes place. {f_a} takes over as prime minister."),
    ("regierung", r"Die Rotation endet, <f_a> ist nicht mehr in der Regierung", "Der vereinbarte Wechsel im Amt des Ministerpräsidenten entfällt, weil {f_a} nicht mehr in der Regierung ist.", "The agreed rotation is off because {f_a} is no longer in the government."),
    ("regierung", r"<p_a> übernimmt den Anspruch auf die Rotation", "{p_a} übernimmt den Anspruch auf das Amt des Ministerpräsidenten nach dem Wechsel.", "{p_a} inherits the right to become prime minister after the rotation."),
    ("regierung", r"<f_a> lehnt den neuen Chef von <f_b> ab, die Rotation ist gebrochen", "{f_a} lehnt den neuen Chef von {f_b} ab und hält den vereinbarten Wechsel nicht ein.", "{f_a} rejects the new leader of {f_b} and breaks the agreed rotation."),
    ("regierung", r"<f_a> wird bis zur Wahl Ministerpräsident", "{f_a} stellt bis zur Wahl den Ministerpräsidenten.", "{f_a} provides the prime minister until the election."),
    ("regierung", r"Die Regierung braucht <ps_w> nicht mehr zur Tolerierung", "Die Koalition hat jetzt selbst eine Mehrheit. Sie braucht {ps_w} nicht mehr zur Tolerierung.", "The coalition now has a majority of its own and no longer needs {ps_w} to tolerate it."),
    ("wahl", r"Die gemeinsame Liste (?P<parteien_l>.+?) löst sich nach der Wahl auf", "Die gemeinsame Liste ist nach der Wahl vorbei, weil keine gemeinsame Fraktion vereinbart war. Betroffen sind {parteien_l}.", "The joint list ends after the election because no joint faction had been agreed. This affects {parteien_l}."),
    ("regierung", r"<f_a> bekommt das Koalitionsgesetz <g_g>, alle Partner sind informiert", "{f_a} bekommt ein Koalitionsgesetz. Alle Partner sind informiert. Es geht um {g_g}.", "{f_a} gets a coalition law, and all partners have been informed. It concerns {g_g}."),
    ("wahl", r"Stimmteilungsabkommen: (?P<liste_a>[^,]+?) und (?P<liste_b>[^,]+)", "{liste_a} und {liste_b} teilen sich ihre Reststimmen.", "{liste_a} and {liste_b} share their surplus votes."),
    ("regierung", r"Konstruktives Misstrauensvotum, Regierung <k_c>", "Die Knesset stürzt die Regierung mit einem Misstrauensvotum. Neu im Amt sind {k_c}.", "The Knesset topples the government in a vote of no confidence. The new government is formed by {k_c}."),
    ("regierung", r"Erweiterung, Regierung <k_c>", "Die Regierung bekommt Verstärkung. Ihr gehören jetzt {k_c} an.", "The government is enlarged. It now consists of {k_c}."),
    ("regierung", r"Nachverhandlung, Regierung <k_c>", "Die Koalition ist neu verhandelt. Zur Regierung gehören jetzt {k_c}.", "The coalition has been renegotiated. The government now consists of {k_c}."),
    ("regierung", r"Erweiterung der Regierung um <k_c> scheitert(?: nach ernsthaften Gesprächen)?", "Die Gespräche über einen Eintritt von {k_c} in die Regierung scheitern.", "Talks about {k_c} joining the government fail."),
    ("regierung", r"Nachverhandlung mit <k_c> scheitert(?: nach ernsthaften Gesprächen)?", "Die Gespräche der Koalition mit {k_c} scheitern.", "The coalition's talks with {k_c} fail."),
    ("regierung", r"Neuer Chef beim Ministerpräsidenten, Nachverhandlung", "Die Partei des Ministerpräsidenten hat einen neuen Chef. Die Partner verhandeln neu.", "The prime minister's party has a new leader. The partners renegotiate."),
    ("regierung", r"<f_a> verliert in der Nachverhandlung eine Bedingung", "{f_a} muss in den neuen Verhandlungen auf eine Bedingung verzichten.", "{f_a} has to give up one of its conditions in the new talks."),
    ("regierung", r"<f_a> übernimmt die freien Ressorts <s_r>", "{f_a} übernimmt die freien Ressorts {s_r}.", "{f_a} takes over the vacant ministries of {s_r}."),
    ("klein", r"Freie Ressorts bleiben bis zur Nachverhandlung leer: <s_r>", "Diese Ressorts führt der Ministerpräsident bis zu neuen Verhandlungen kommissarisch, {s_r}.", "The prime minister runs these ministries in an acting capacity until new talks are held, {s_r}."),
    ("regierung", r"<f_a> lässt die Regierung platzen", "{f_a} lässt die Regierung platzen.", "{f_a} brings down the government."),
    ("regierung", r"<f_a> verlässt die Koalition, um Neuwahlen zu erzwingen", "{f_a} verlässt die Koalition und will Neuwahlen erzwingen.", "{f_a} leaves the coalition to force new elections."),
    ("regierung", r"<f_a> verlässt die Koalition", "{f_a} verlässt die Koalition.", "{f_a} leaves the coalition."),
    ("regierung", r"Koalition ohne Mehrheit", "Die Regierung hat keine Mehrheit mehr in der Knesset.", "The government has lost its majority in the Knesset."),
    ("regierung", r"<f_a> wirft <f_b> aus der Regierung", "{f_a} wirft {f_b} aus der Regierung.", "{f_a} throws {f_b} out of the government."),
    ("regierung", r"<f_a> bringt das Auflösungsgesetz ein", "{f_a} will die Knesset auflösen und bringt das Gesetz dafür ein.", "{f_a} tables a bill to dissolve the Knesset."),
    ("regierung", r"<f_a> löst die Knesset auf", "Der Ministerpräsident von {f_a} löst die Knesset auf.", "The prime minister from {f_a} dissolves the Knesset."),
    ("regierung", r"jährliche Bestätigung <n_j> dafür(?:, dagegen <ps_n>)?", "Die Knesset stimmt über die Regierung ab, {n_j} Abgeordnete sind dafür.[ Aus der Koalition dagegen, {ps_n}.]", "The Knesset votes on the government, {n_j} members are in favour.[ Against it from within the coalition, {ps_n}.]"),
    ("regierung", r"Bestätigung gescheitert", "Die Knesset verweigert der Regierung die Bestätigung.", "The Knesset refuses to confirm the government."),
    ("regierung", r"<f_a> tritt der Regierung als Einheitsregierung bei \(Kriegskabinett\)", "{f_a} tritt wegen des Krieges in eine Einheitsregierung ein.", "{f_a} joins a unity government because of the war."),
    ("regierung", r"<f_a> verlässt die Einheitsregierung", "{f_a} verlässt die Einheitsregierung.", "{f_a} leaves the unity government."),
    ("regierung", r"<f_a> bleibt nach der Einheitsregierung in der Koalition", "Die Einheitsregierung endet, {f_a} bleibt in der Koalition.", "The unity government ends, {f_a} stays in the coalition."),
    ("regierung", r"Koalition verliert Sitze durch die Abspaltung", "Durch die Abspaltung verliert die Koalition Sitze.", "The split costs the coalition seats."),
    ("regierung", r"<f_a> will in die Regierung, Nachverhandlung", "{f_a} will in die Regierung und bietet Gespräche an.", "{f_a} wants to join the government and offers talks."),
    ("regierung", r"Misstrauensvotum von <f_a> scheitert", "Das Misstrauensvotum von {f_a} scheitert.", "The no-confidence motion by {f_a} fails."),
    ("regierung", r"Ein Partner lehnt die Zugeständnisse ab", "Ein Partner lehnt die Zugeständnisse ab.", "A partner rejects the concessions."),
    # Gesetze
    ("land", r"Der gemeinsame Staat heißt (?P<frei_n>.+)", "Der gemeinsame Staat heißt jetzt {frei_n}.", "The one state is now called {frei_n}."),
    ("gesetz", r"Die Knessetwahl wird auf <d_a> verschoben", "Die Knesset verschiebt die Wahl auf den {d_a}.", "The Knesset postpones the election to {d_a}."),
    ("gesetz", r"Die Kommunalwahl \(<w_bezirk>\) wird auf <d_a> verschoben", "Die Kommunalwahl {w_bezirk} wird auf den {d_a} verschoben.", "The local election {w_bezirk} is postponed to {d_a}."),
    ("gesetz", r"Wegen des Krieges wird die Kommunalwahl \(<w_bezirk>\) auf <d_a> verschoben", "Wegen des Krieges wird die Kommunalwahl {w_bezirk} auf den {d_a} verschoben.", "Because of the war, the local election {w_bezirk} is postponed to {d_a}."),
    ("gesetz", r"Koalitionsgesetz <g_g> für <f_a> gebrochen \(<w_kgrund>\)", "Die Koalition hält ihr Versprechen an {f_a} nicht. Es ging um {g_g}, {w_kgrund}.", "The coalition breaks its promise to {f_a}. It concerned {g_g}, {w_kgrund}."),
    ("gesetz", r"<f_a> bringt das Koalitionsgesetz <g_g> ein", "{f_a} bringt das im Koalitionsvertrag vereinbarte Gesetz {g_g} ein.", "{f_a} tables the bill {g_g} agreed in the coalition deal."),
    ("gesetz", r"Notfall, <f_a> bringt <g_g> ein \(<w_anlass>\)", "{f_a} bringt im Eilverfahren {g_g} ein. Es geht um {w_anlass}.", "{f_a} rushes through a bill on {g_g}. It is about {w_anlass}."),
    ("gesetz", r"Notfall, <f_a> bringt <g_g> ein", "{f_a} bringt im Eilverfahren {g_g} ein.", "{f_a} rushes through a bill on {g_g}."),
    ("gesetz", r"<f_a> bringt <g_g> ein", "{wer_a} bringt eine Änderung bei {g_g} ein.", "{wer_a} tables a change to {g_g}."),
    ("gesetz", r"<g_g> angenommen \(<n_j> dafür, <n_n> dagegen(?:, Enthaltungen <n_e>)?\)", "Die Knesset beschließt die Änderung bei {g_g}, {n_j} dafür, {n_n} dagegen[, Enthaltungen {n_e}].", "The Knesset passes the change to {g_g}, {n_j} in favour, {n_n} against[, abstentions {n_e}]."),
    ("gesetz", r"<g_g> abgelehnt \(<n_j> dafür, <n_n> dagegen(?:, Enthaltungen <n_e>)?\)", "Die Knesset lehnt die Änderung bei {g_g} ab, {n_j} dafür, {n_n} dagegen[, Enthaltungen {n_e}].", "The Knesset rejects the change to {g_g}, {n_j} in favour, {n_n} against[, abstentions {n_e}]."),
    ("gesetz", r"Volksabstimmung über (?P<o_o>.+?), angenommen \(<n_p> %\)", "Volksabstimmung. {n_p} % stimmen zu, {o_o}.", "Referendum. {n_p}% vote in favour, {o_o}."),
    ("gesetz", r"Volksabstimmung über (?P<o_o>.+?), abgelehnt \(<n_p> %\)", "Die Volksabstimmung scheitert, nur {n_p} % stimmen zu, {o_o}.", "The referendum fails, only {n_p}% vote in favour, {o_o}."),
    ("gesetz", r"<f_a> bricht beim Kerninteresse <g_g> ein Versprechen", "{f_a} bricht den eigenen Wählern ein Versprechen, es geht um {g_g}.", "{f_a} breaks a promise to its own voters over {g_g}."),
    ("klein", r"<f_a> passt", "{f_a} bringt diesmal kein Gesetz ein.", "{f_a} does not table a bill this time."),
    ("gesetz", r"<f_a> verhindert eine Regierung gegen <k_g> \(Schutz für <ms_m>\)", "{f_a} verhindert eine Regierung mit {k_g}. Das freut vor allem {ms_m}.", "{f_a} prevents a government with {k_g}. This pleases {ms_m} most."),
    ("gesetz", r"<f_a> verhindert die Politik der Regierung(?: gegen <k_g>)? \(Schutz für <ms_m>\)", "{f_a} bremst die Politik der Regierung[ von {k_g}]. Das freut vor allem {ms_m}.", "{f_a} holds back the policy of the government[ of {k_g}]. This pleases {ms_m} most."),
    ("gesetz", r"<f_a> verhindert <g_g> \(<w_wo>\)(?: gegen <k_g>)? \(Schutz für <ms_m>\)", "{f_a} verhindert {w_wo} eine Änderung bei {g_g}[ gegen den Willen von {k_g}]. Das freut vor allem {ms_m}.", "{f_a} blocks a change to {g_g} {w_wo}[ against the wishes of {k_g}]. This pleases {ms_m} most."),
    ("gesetz", r"Sperrklausel jetzt <n_p> %", "Die Sperrklausel liegt jetzt bei {n_p} %.", "The electoral threshold is now {n_p}%."),
    ("gesetz", r"Diskriminierung durch <g_g> \((?P<o_o>.+?)\), getroffen <ms_m>", "Empörung über das neue Gesetz zu {g_g}. Betroffen sind {ms_m}.", "Outrage over the new law on {g_g}. Those affected are {ms_m}."),
    ("thema", r"Aktuelles Thema: <g_g> \(<w_quelle>\)", "Das Land spricht über {g_g}, {w_quelle}.", "The country is talking about {g_g}, {w_quelle}."),
    ("thema", r"<f_a> macht <g_g> zum Thema des Wahlkampfs", "{f_a} macht {g_g} zum Thema des Wahlkampfs.", "{f_a} makes {g_g} an issue in the campaign."),
    # Parteien
    ("partei", r"<f_a> schließt sich <f_b> an", "{f_a} schließt sich {f_b} an.", "{f_a} joins {f_b}."),
    ("partei", r"<f_a> fusioniert mit <f_b>", "{f_a} und {f_b} schließen sich zusammen.", "{f_a} and {f_b} merge."),
    ("partei", r"Die fusionierte Partei heißt nun (?P<x_n>.+)", "Die neue Partei aus der Fusion gibt sich einen neuen Namen[, {neuname}].", "The merged party takes a new name[, {neuname}]."),
    ("partei", r"<f_a> verzichtet auf die Wahl gegen eine Zusage von <f_b>", "{f_a} tritt nicht zur Wahl an. {f_b} hat dafür etwas zugesagt.", "{f_a} will not run in the election. {f_b} made a promise in return."),
    ("partei", r"<f_a> löst sich auf", "{f_a} löst sich auf.", "{f_a} dissolves."),
    ("partei", r"Zusage erfüllt, <p_a> wird Minister", "{p_a} bekommt das zugesagte Ministeramt.", "{p_a} is given the promised ministry."),
    ("partei", r"<f_a> tritt klar unter der Hürde allein an", "{f_a} tritt allein an, obwohl die Umfragen unter der Hürde liegen.", "{f_a} runs alone although it polls below the threshold."),
    ("partei", r"<f_a> tritt allein an", "{f_a} tritt allein an.", "{f_a} runs alone."),
    ("wahl", r"Ereignis Listen: (?P<listen_l>.*) \(gemeinsame Listen\)", "Die Listen für die Knessetwahl stehen fest.[ Gemeinsam treten an, {listen_l}.]", "The lists for the Knesset election are final.[ Running jointly, {listen_l}.]"),
    ("wahl", r"Stimmteilungsabkommen: (?P<abk_l>.*)", "Diese Listen teilen sich ihre Reststimmen, {abk_l}.", "These lists share their surplus votes, {abk_l}."),
    ("wahl", r"(?P<liste_a>.+?) lehnt ein Stimmteilungsabkommen mit (?P<liste_b>.+?) ab", "{liste_a} will die Reststimmen nicht mit {liste_b} teilen.", "{liste_a} refuses to share surplus votes with {liste_b}."),
    ("partei", r"<f_a> lehnt das Angebot von <f_b> ab", "{f_a} lehnt das Angebot von {f_b} ab.", "{f_a} rejects the offer from {f_b}."),
    ("wahl", r"Wahlausschuss schließt (?P<liste_a>.+?) aus, das Höchstgericht lässt die Liste wieder zu", "Der Wahlausschuss schließt {liste_a} aus, das Höchstgericht lässt die Liste wieder zu.", "The election committee bans {liste_a}, the Supreme Court reinstates the list."),
    ("wahl", r"Höchstgericht schließt <p_a> \(<f_a>\) von der Wahl aus \(<w_ausschluss>\)", "Das Höchstgericht schließt {p_a}, {f_a}, von der Wahl aus. Der Grund ist {w_ausschluss}.", "The Supreme Court bars {p_a}, {f_a}, from the election for {w_ausschluss}."),
    ("politiker", r"<p_a> \(<f_a>\) mäßigt vor der Wahl seinen Auftritt", "{p_a}, {f_a}, mäßigt sich vor der Wahl, damit das Höchstgericht die Kandidatur nicht verbietet.", "{p_a}, {f_a}, tones it down before the election so that the Supreme Court does not ban the candidacy."),
    ("politiker", r"<p_a> \(<f_a>\) bleibt vor der Wahl bei seinem scharfen Ton", "{p_a}, {f_a}, mäßigt sich vor der Wahl nicht. Das Höchstgericht könnte die Kandidatur verbieten.", "{p_a}, {f_a}, refuses to tone it down before the election. The Supreme Court could ban the candidacy."),
    ("partei", r"<f_a> verlässt die Fraktion <f_f> \(Groll <x_g>\)", "{f_a} verlässt im Streit die gemeinsame Fraktion {f_f}.", "{f_a} leaves the joint {f_f} faction in anger."),
    ("partei", r"<f_a> nimmt <m_m> als Zielmilieu auf(?: und gibt <m_w> auf)?(?P<x_e> \(Entscheidung des Chefs\))?", "{f_a} wirbt jetzt um {m_m}[ und nicht mehr um {m_w}].", "{f_a} now courts {m_m}[ and no longer {m_w}]."),
    ("partei", r"<f_a> gibt <m_m> als Zielmilieu auf", "{f_a} wirbt nicht mehr um {m_m}.", "{f_a} no longer courts {m_m}."),
    ("partei", r"<f_a> wird (?P<w_typ>Klientel|Brücke|Brücken|Programm|Personen|Protest)partei(?: \(<w_typ_grund>\))?", "{f_a} wird [{w_typ_grund} ]zur {w_typ}.", "{f_a} becomes {w_typ}[ {w_typ_grund}]."),
    ("politiker", r"<p_a> verlässt <f_a> im Streit um die Richtung \(<m_m>\)", "{p_a} verlässt {f_a} im Streit um die Richtung der Partei.", "{p_a} leaves {f_a} in a dispute over the party's direction."),
    ("partei", r"<f_a> und <f_b> treten getrennt an, Ärger bei ihren Mitgliedern aus dem Milieu <m_a>", "{f_a} und {f_b} treten getrennt an, obwohl sie dieselben Wähler ansprechen. Mitglieder beider Parteien sind verärgert.", "{f_a} and {f_b} run separately although they court the same voters. Members of both parties are angry."),
    ("partei", r"<f_a> und <f_b> hätten es zusammen geschafft, Ärger bei ihren Mitgliedern aus dem Milieu <m_a>", "Zusammen hätten es {f_a} und {f_b} geschafft. Mitglieder beider Parteien machen ihre Führung dafür verantwortlich.", "Together {f_a} and {f_b} would have made it. Members of both parties blame their leaders."),
    ("partei", r"<p_a> setzt in <f_a> bei <g_g> seine eigene Linie durch", "Streit in {f_a}, {p_a} setzt bei {g_g} die eigene Linie durch.", "Dispute in {f_a}, {p_a} pushes through a personal line on {g_g}."),
    ("partei", r"<f_a> ändert die Haltung zu <g_g> auf (?P<w_haltung>dafür|dagegen|neutral)", "{f_a} ändert die Haltung zu {g_g} und ist {w_haltung}.", "{f_a} changes its position on {g_g} and is {w_haltung}."),
    ("partei", r"<p_a> wird jetzt vom Computer geführt", "{p_a} wird jetzt vom Computer geführt.", "{p_a} is now run by the computer."),
    ("partei", r"<f_a> spaltet sich ab von <f_b>, 0 Sitze", "Spaltung bei {f_b}. {f_a} geht eigene Wege.", "{f_b} splits. {f_a} goes its own way."),
    ("partei", r"<f_a> spaltet sich ab von <f_b>, 1 Sitze", "Spaltung bei {f_b}. {f_a} geht mit einem Sitz eigene Wege.", "{f_b} splits. {f_a} goes its own way with one seat."),
    ("partei", r"<f_a> spaltet sich ab von <f_b>, <n_s> Sitze", "Spaltung bei {f_b}. {f_a} geht mit {n_s} Sitzen eigene Wege.", "{f_b} splits. {f_a} goes its own way with {n_s} seats."),
    ("partei", r"<p_a> gründet <f_a> für eine Lücke von <x_s> Sitzen \(<m_m>\)", "{p_a} gründet {f_a} und wirbt um {m_m}.", "{p_a} founds {f_a} and courts {m_m}."),
    ("partei", r"Die Liste <f_a> tritt so nicht wieder an(?:, <ps_w> geht eigene Wege)?", "Die gemeinsame Liste {f_a} tritt so nicht wieder an.[ Eigene Wege gehen {ps_w}.]", "The joint list {f_a} will not run again in this form.[ {ps_w} will go separately.]"),
    ("partei", r"<f_a> tritt mit <f_b> auf einer gemeinsamen Liste an", "{f_a} tritt bei der Wahl auf einer gemeinsamen Liste mit {f_b} an.", "{f_a} is running on a joint list with {f_b}."),
    ("partei", r"<p_a> gründet <f_a>", "{p_a} gründet {f_a}.", "{p_a} founds {f_a}."),
    ("partei", r"<p_a> bietet <p_b> die Spitze von <f_a> an, <p_c> wird Chef", "{p_a} bietet {p_b} den Vorsitz von {f_a} an. {p_b} nimmt an.", "{p_a} offers {p_b} the leadership of {f_a}. {p_b} accepts."),
    ("partei", r"<p_a> führt einen Flügel in <f_a> an", "{p_a} führt jetzt einen Flügel in {f_a} an.", "{p_a} now leads a wing within {f_a}."),
    ("klein", r"Nachwuchs bei <f_a> \(<m_m>, (?P<x_a>\w+), (?P<x_t>\w+)\)", "{f_a} hat ein neues Nachwuchstalent.", "{f_a} has a new young talent."),
    ("partei", r"Der Rat setzt <p_a> an die Spitze von <f_a>", "Der religiöse Rat setzt {p_a} an die Spitze von {f_a}.", "The religious council puts {p_a} at the head of {f_a}."),
    ("partei", r"<f_a> legt den Rat ab", "{f_a} trennt sich von ihrem religiösen Rat.", "{f_a} parts with its religious council."),
    ("partei", r"Rabbiner <rab_a> fällt mit <p_a> weg", "Mit {p_a} verliert die Partei auch die Unterstützung von Rabbiner {rab_a}.", "Along with {p_a}, the party also loses the support of Rabbi {rab_a}."),
    ("partei", r"Rabbiner <rab_a> geht mit <p_a> zu <f_a>", "Rabbiner {rab_a} geht mit {p_a} zu {f_a}.", "Rabbi {rab_a} follows {p_a} to {f_a}."),
    ("partei", r"<p_a> verlangt eine Wahl des Vorsitzes von <f_a>, <p_b> lehnt ab, <p_c> tritt aus, Grund <w_grund_f>", "{p_a} fordert eine Wahl um den Vorsitz von {f_a}, {w_grund_f}. {p_b} lehnt ab, darauf tritt {p_a} aus.", "{p_a} demands a leadership election in {f_a}, {w_grund_f}. {p_b} refuses and {p_a} quits."),
    ("partei", r"<p_a> verlangt eine Wahl des Vorsitzes von <f_a>, <p_b> lehnt ab, <p_c> tritt aus", "{p_a} fordert eine Wahl um den Vorsitz von {f_a}. {p_b} lehnt ab, darauf tritt {p_a} aus.", "{p_a} demands a leadership election in {f_a}. {p_b} refuses and {p_a} quits."),
    ("partei", r"<p_a> verlangt eine Wahl des Vorsitzes von <f_a>, <p_b> lehnt ab, Grund <w_grund_f>", "{p_a} fordert eine Wahl um den Vorsitz von {f_a}, {w_grund_f}. {p_b} lehnt ab.", "{p_a} demands a leadership election in {f_a}, {w_grund_f}. {p_b} refuses."),
    ("partei", r"<p_a> verlangt eine Wahl des Vorsitzes von <f_a>, <p_b> lehnt ab", "{p_a} fordert eine Wahl um den Vorsitz von {f_a}. {p_b} lehnt ab.", "{p_a} demands a leadership election in {f_a}. {p_b} refuses."),
    ("partei", r"<p_a> stürzt <p_b> als Chef von <f_a> \(herausgefordert von <p_c>\), Grund <w_grund_f>", "{p_c} fordert {p_b} heraus, {w_grund_f}. Am Ende übernimmt {p_a} den Vorsitz von {f_a}.", "{p_c} challenges {p_b}, {w_grund_f}. In the end {p_a} takes over the leadership of {f_a}."),
    ("partei", r"<p_a> stürzt <p_b> als Chef von <f_a> \(herausgefordert von <p_c>\)", "{p_c} fordert {p_b} heraus, am Ende übernimmt {p_a} den Vorsitz von {f_a}.", "{p_c} challenges {p_b}, but in the end {p_a} takes over the leadership of {f_a}."),
    ("partei", r"<p_a> stürzt <p_b> als Chef von <f_a>, Grund <w_grund_f>", "{p_a} fordert {p_b} heraus, {w_grund_f}, und übernimmt den Vorsitz von {f_a}.", "{p_a} challenges {p_b}, {w_grund_f}, and takes over the leadership of {f_a}."),
    ("partei", r"<p_a> stürzt <p_b> als Chef von <f_a>", "{p_a} stürzt {p_b} und übernimmt den Vorsitz von {f_a}.", "{p_a} ousts {p_b} and takes over the leadership of {f_a}."),
    ("partei", r"<p_a> fordert <p_b> an der Spitze von <f_a> heraus und verliert, Grund <w_grund_f>", "{p_a} fordert {p_b} heraus, {w_grund_f}, und verliert die Wahl um den Vorsitz von {f_a}.", "{p_a} challenges {p_b}, {w_grund_f}, and loses the leadership election of {f_a}."),
    ("partei", r"<p_a> fordert <p_b> an der Spitze von <f_a> heraus und verliert", "{p_a} fordert {p_b} heraus und verliert die Wahl um den Vorsitz von {f_a}.", "{p_a} challenges {p_b} and loses the leadership election of {f_a}."),
    ("partei", r"<p_a> fordert <p_b> heraus und verliert, Grund <w_grund_f>", "{p_a} fordert {p_b} heraus, {w_grund_f}, und verliert die Wahl um den Vorsitz.", "{p_a} challenges {p_b}, {w_grund_f}, and loses the leadership election."),
    ("partei", r"<p_a> verlässt <f_a>, um selbst eine Partei zu führen", "{p_a} will selbst eine Partei führen und verlässt {f_a}.", "{p_a} wants to lead a party and leaves {f_a}."),
    ("partei", r"<p_a> fordert <p_b> heraus und verliert", "{p_a} fordert {p_b} heraus und verliert die Wahl um den Vorsitz.", "{p_a} challenges {p_b} and loses the leadership election."),
    ("partei", r"<p_a> tritt nach der Niederlage als Chef von <f_a> zurück", "Nach der Niederlage bei der Wahl gibt {p_a} den Vorsitz von {f_a} ab.", "After the election defeat, {p_a} resigns as leader of {f_a}."),
    ("partei", r"<p_a> kehrt nach der Begnadigung als Chef von <f_a> zurück", "{p_a} kehrt nach der Begnadigung an die Spitze von {f_a} zurück.", "{p_a} returns as leader of {f_a} after the pardon."),
    ("partei", r"<p_a> wird Chef von <f_a>", "{p_a} übernimmt den Vorsitz von {f_a}.", "{p_a} takes over the leadership of {f_a}."),
    # Politiker
    ("politiker", r"<p_a> tritt aus <f_a> aus, um zu gründen \(Groll <x_g>\)", "{p_a} verlässt {f_a} und will eine eigene Partei gründen.", "{p_a} leaves {f_a} to found a new party."),
    ("politiker", r"<p_a> tritt aus <f_a> aus \(Groll <x_g>\)", "{p_a} verlässt {f_a} im Streit.", "{p_a} leaves {f_a} in anger."),
    ("politiker", r"<p_a> tritt aus <f_a> aus", "{p_a} verlässt {f_a}.", "{p_a} leaves {f_a}."),
    ("politiker", r"<p_a> wechselt von <f_a> zu <f_b> \(Groll <x_g>\)", "{p_a} wechselt im Streit von {f_a} zu {f_b}.", "{p_a} switches from {f_a} to {f_b} in anger."),
    ("politiker", r"<p_a> tritt <f_a> bei", "{p_a} schließt sich {f_a} an.", "{p_a} joins {f_a}."),
    ("politiker", r"<f_a> wirbt <p_a> von <f_b> mit der Zusage eines Amts", "{f_a} wirbt {p_a} von {f_b} ab und verspricht ein Amt, falls die Partei nach der nächsten Wahl regiert.", "{f_a} lures {p_a} away from {f_b} with the promise of an office if the party governs after the next election."),
    ("politiker", r"<f_a> wirbt <p_a> mit der Zusage eines Amts", "{f_a} gewinnt {p_a} und verspricht ein Amt, falls die Partei nach der nächsten Wahl regiert.", "{f_a} recruits {p_a} with the promise of an office if the party governs after the next election."),
    ("politiker", r"<f_a> wirbt <p_a> von <f_b> mit der Zusage einer Kandidatur", "{f_a} wirbt {p_a} von {f_b} ab und sagt eine Kandidatur zu.", "{f_a} lures {p_a} away from {f_b} with the promise of a candidacy."),
    ("politiker", r"<f_a> wirbt <p_a> mit der Zusage einer Kandidatur", "{f_a} gewinnt {p_a} und sagt eine Kandidatur zu.", "{f_a} recruits {p_a} with the promise of a candidacy."),
    ("politiker", r"<f_a> wirbt <p_a> von <f_b>", "{f_a} wirbt {p_a} von {f_b} ab.", "{f_a} lures {p_a} away from {f_b}."),
    ("politiker", r"<f_a> wirbt <p_a>", "{f_a} gewinnt {p_a}.", "{f_a} recruits {p_a}."),
    ("politiker", r"<f_a> bricht die Zusage an <p_a>, in <r_r> zu kandidieren", "{f_a} hält das Versprechen an {p_a} nicht, in {r_r} zu kandidieren.", "{f_a} breaks its promise to let {p_a} run in {r_r}."),
    ("politiker", r"<f_a> entlässt <p_a>", "{f_a} entlässt {p_a}.", "{f_a} dismisses {p_a}."),
    ("wahl", r"<f_a> nominiert <p_a> für das Amt des Staatspräsidenten", "{f_a} schlägt {p_a} als Präsidenten vor.", "{f_a} nominates {p_a} for president."),
    ("partei", r"<f_a> kann <w_werbung> diese Woche nicht bezahlen, die Aktion fällt aus", "{f_a} hat kein Geld für {w_werbung}. Die Aktion fällt diese Woche aus.", "{f_a} cannot afford {w_werbung}. The campaign is cancelled this week."),
    ("politiker", r"<p_a> \(<f_a>\) stirbt mit <n_a>", "{p_a}, {f_a}, ist im Alter von {n_a} Jahren gestorben.", "{p_a}, {f_a}, has died at the age of {n_a}."),
    ("politiker", r"<p_a> stirbt mit <n_a>", "{p_a} ist im Alter von {n_a} Jahren gestorben.", "{p_a} has died at the age of {n_a}."),
    ("politiker", r"<p_a> geht in den Ruhestand", "{p_a} zieht sich aus der Politik zurück.", "{p_a} retires from politics."),
    ("politiker", r"<p_a> scheidet nach der Satzung von <f_a> aus der Knesset aus", "{p_a} scheidet aus der Knesset aus, so verlangt es die Satzung von {f_a}.", "{p_a} leaves the Knesset as required by the rules of {f_a}."),
    ("politiker", r"<p_a> darf nach der Satzung von <f_a> nicht mehr antreten und gibt den Vorsitz ab", "{p_a} darf nach der Satzung von {f_a} nicht mehr antreten und gibt den Vorsitz ab.", "Under the rules of {f_a}, {p_a} may not run again and gives up the leadership."),
    ("politiker", r"<p_a> gibt das Bürgermeisteramt ab und geht in die nationale Politik", "{p_a} gibt das Bürgermeisteramt ab und geht in die Knesset.", "{p_a} steps down as mayor and enters national politics."),
    ("politiker", r"Neuer Quereinsteiger aus <w_herkunft> \(<m_m>\)", "Aus {w_herkunft} drängt ein neues Gesicht in die Politik.", "A newcomer from {w_herkunft} enters politics."),
    ("politiker", r"PR-Aktion von <p_a>, Bekanntheit <n_a> auf <n_b>, mehr geht auf seinem Posten nicht", "{p_a} sucht mit einer Aktion die Aufmerksamkeit der Medien. Bekanntheit {n_a} auf {n_b}, mehr geht auf seinem Posten nicht. Die eigenen Wähler freut es, verfeindete Gruppen ärgern sich.", "{p_a} seeks media attention with a publicity event. Name recognition from {n_a} to {n_b}, the most his post allows. Your own voters like it, hostile groups are angry."),
    ("politiker", r"PR-Aktion von <p_a>, Bekanntheit <n_a> auf <n_b>", "{p_a} sucht mit einer Aktion die Aufmerksamkeit der Medien. Bekanntheit {n_a} auf {n_b}. Die eigenen Wähler freut es, verfeindete Gruppen ärgern sich.", "{p_a} seeks media attention with a publicity event. Name recognition from {n_a} to {n_b}. Your own voters like it, hostile groups are angry."),
    ("politiker", r"PR-Aktion von <p_a>", "{p_a} sucht mit einer Aktion die Aufmerksamkeit der Medien.", "{p_a} seeks media attention with a publicity event."),
    ("skandal", r"Ermittlung gegen <p_a> \(<f_a>\)", "Die Polizei ermittelt gegen {p_a}, {f_a}.", "The police are investigating {p_a}, {f_a}."),
    ("skandal", r"Ermittlung gegen <p_a> \(None\)", "Die Polizei ermittelt gegen {p_a}.", "The police are investigating {p_a}."),
    ("skandal", r"Ermittlung gegen <p_a> eingestellt", "Die Ermittlungen gegen {p_a} sind eingestellt.", "The investigation of {p_a} has been closed."),
    ("skandal", r"Ankündigung der Anklage gegen <p_a> \(Anhörung\)", "Der Generalstaatsanwalt will {p_a} anklagen. Vorher gibt es eine Anhörung.", "The attorney general intends to indict {p_a}. A hearing will be held first."),
    ("skandal", r"Anklage gegen <p_a>", "Der Generalstaatsanwalt klagt {p_a} an.", "The attorney general indicts {p_a}."),
    ("skandal", r"Freispruch für <p_a>", "Das Gericht spricht {p_a} frei.", "The court acquits {p_a}."),
    ("skandal", r"<p_a> ist <n_j> Jahre gesperrt \(<w_strafe>\)", "{p_a} darf {w_strafe} {n_j} Jahre lang kein Amt übernehmen.", "{p_a} may not hold office for {n_j} years {w_strafe}."),
    ("skandal", r"<p_a> muss als <s_r> gehen \(Deri-Regel\)", "{p_a} muss nach der Anklage das Ressort {s_r} abgeben.", "After the indictment, {p_a} has to give up the ministry of {s_r}."),
    ("skandal", r"<p_a> muss als <w_amt> gehen \(Deri-Regel\)", "{p_a} muss nach der Anklage das Amt als {w_amt} abgeben.", "After the indictment, {p_a} has to step down as {w_amt}."),
    ("skandal", r"Präsident <p_b> begnadigt <p_a>", "Präsident {p_b} begnadigt {p_a}.", "President {p_b} pardons {p_a}."),
    ("skandal", r"Staatskontrolleur findet eine Großspende bei <f_a>", "Der Staatskontrolleur findet bei {f_a} eine unerlaubte Großspende.", "The state comptroller finds an illegal large donation to {f_a}."),
    ("kommunal", r"<f_a> lässt Bürgermeister <p_a> in <r_r> nicht wieder antreten, neu ist <p_b>", "{f_a} stellt in {r_r} nicht mehr Bürgermeister {p_a} auf, sondern {p_b}.", "In {r_r}, {f_a} drops mayor {p_a} and nominates {p_b} instead."),
    ("kommunal", r"<f_a> lässt Bürgermeister <p_a> in <r_r> nicht wieder antreten", "{f_a} stellt Bürgermeister {p_a} in {r_r} nicht wieder auf.", "{f_a} drops mayor {p_a} in {r_r}."),
    ("kommunal", r"Neuwahl des Bürgermeisters in <r_r> am <d_t>, das Amt von <p_a> ist frei", "{r_r} wählt am {d_t} einen neuen Bürgermeister, {p_a} führt das Amt nicht mehr.", "{r_r} elects a new mayor on {d_t}, {p_a} no longer holds the office."),
    ("kommunal", r"Neuwahl <r_r>: Stichwahl <f_a> gegen <f_b> am <d_t>", "Neuwahl in {r_r}, am {d_t} kommt es zur Stichwahl zwischen {f_a} und {f_b}.", "By-election in {r_r}, a runoff between {f_a} and {f_b} follows on {d_t}."),
    ("kommunal", r"Neuwahl <r_r>: Bürgermeister <p_a> \(<f_a>, <n_x> %\)", "{p_a} ({f_a}) gewinnt die Neuwahl in {r_r} mit {n_x} %.", "{p_a} ({f_a}) wins the by-election in {r_r} with {n_x} %."),
    ("kommunal", r"<p_a> \(<f_a>\) übernimmt den Vorsitz im Regionalrat <r_r> nach <p_b>", "{p_a} ({f_a}) übernimmt den Vorsitz im Regionalrat {r_r} nach {p_b}.", "{p_a} ({f_a}) becomes chair of the regional council {r_r}, succeeding {p_b}."),
    ("regierung", r"<p_a> \(<f_a>\) übernimmt das Ressort <s_r>", "{p_a} ({f_a}) übernimmt das Ressort {s_r}.", "{p_a} ({f_a}) takes over the ministry {s_r}."),
    ("wahl", r"Präsidentenwahl, Kandidaten <praes_k>", "Die Knesset wählt bald einen neuen Präsidenten. Zur Wahl stehen {praes_k}.", "The Knesset will soon elect a new president. The candidates are {praes_k}."),
    ("wahl", r"<p_a> wird Staatspräsident \(<n_s> Stimmen\)", "Die Knesset wählt {p_a} mit {n_s} Stimmen in das Amt des Präsidenten.", "The Knesset elects {p_a} president with {n_s} votes."),
    # Kommunal
    ("kommunal", r"Kommunalwahl <r_r>: <erg_e>\. Stichwahl <f_a> gegen <f_b> am <d_a> \(Beteiligung 0,88\)", "Kommunalwahl in {r_r}. Sitze im Stadtrat, {erg_e}. Bei der Stichwahl am {d_a} treten {f_a} und {f_b} an.", "Local election in {r_r}. Seats on the council, {erg_e}. {f_a} and {f_b} meet in the run-off on {d_a}."),
    ("kommunal", r"Kommunalwahl <r_r>: <erg_e>\. Bürgermeister <p_a> \(<f_a>, <n_p> %\)", "Kommunalwahl in {r_r}. {p_a}, {f_a}, gewinnt das Bürgermeisteramt mit {n_p} %. Sitze im Stadtrat, {erg_e}.", "Local election in {r_r}. {p_a}, {f_a}, wins the mayoralty with {n_p}%. Seats on the council, {erg_e}."),
    ("kommunal", r"Kommunalwahl <r_r>: <erg_e>", "Kommunalwahl in {r_r}. Sitze, {erg_e}.", "Local election in {r_r}. Seats, {erg_e}."),
    ("kommunal", r"Ergebnis <r_r>: <parteien_l> <n_a> % der Stimmen, <n_s> von <n_g> Sitzen, davon <f_a> <n_e>, vorher <n_v>", "{parteien_l} in {r_r}, {n_a} % der Stimmen und {n_s} von {n_g} Sitzen. {f_a} hat jetzt {n_e}, vorher {n_v}.", "{parteien_l} in {r_r}, {n_a}% of the vote and {n_s} of {n_g} seats. {f_a} now has {n_e}, previously {n_v}."),
    ("kommunal", r"Listen <r_r>: <parteien_l> treten gemeinsam an, mit gemeinsamer Fraktion(?:, nicht dabei <ps_n>)?", "In {r_r} treten {parteien_l} gemeinsam an und bilden danach eine Fraktion.[ Nicht dabei, {ps_n}.]", "In {r_r}, {parteien_l} run together and will form one faction.[ Not on board, {ps_n}.]"),
    ("kommunal", r"Listen <r_r>: <parteien_l> treten gemeinsam an, ohne gemeinsame Fraktion(?:, nicht dabei <ps_n>)?", "In {r_r} treten {parteien_l} gemeinsam an, im Rat sitzt danach jede Partei für sich.[ Nicht dabei, {ps_n}.]", "In {r_r}, {parteien_l} run together, on the council each party sits on its own.[ Not on board, {ps_n}.]"),
    ("kommunal", r"Listen <r_r>: <f_a> bleibt für sich(?:, nicht dabei <ps_n>)?", "In {r_r} tritt {f_a} allein an.[ Keine Einigung mit {ps_n}.]", "In {r_r}, {f_a} runs alone.[ No agreement with {ps_n}.]"),
    ("kommunal", r"Listen <r_r>: <f_a> tritt nicht an(?:, nicht dabei <ps_n>)?", "In {r_r} tritt {f_a} nicht an.[ Keine Einigung mit {ps_n}.]", "In {r_r}, {f_a} does not run.[ No agreement with {ps_n}.]"),
    ("kommunal", r"<f_a> sagt <f_b> den Vizeposten in <r_r> zu", "{f_a} sagt {f_b} den Posten des Vize-Bürgermeisters in {r_r} zu.", "{f_a} promises {f_b} the post of deputy mayor in {r_r}."),
    ("kommunal", r"<f_a> bricht die Zusage an <f_b>, den Vizeposten in <r_r> abzugeben", "{f_a} hält das Versprechen nicht. In {r_r} geht {f_b} beim Posten des Vize-Bürgermeisters leer aus.", "{f_a} breaks its promise. In {r_r}, {f_b} does not get the deputy mayor."),
    ("kommunal", r"<f_a> überbietet <f_b> bei <f_c> in <r_r>, Liste <parteien_l>", "In {r_r} hat {f_a} für {f_c} mehr geboten als {f_b}. Auf der Liste stehen jetzt {parteien_l}.", "In {r_r}, {f_a} outbid {f_b} for {f_c}. The list now has {parteien_l}."),
    ("kommunal", r"<f_a> geht in <r_r> mit <f_b> doch auf keine Liste", "In {r_r} geht {f_a} mit {f_b} doch auf keine Liste.", "In {r_r}, {f_a} does not join a list with {f_b} after all."),
    ("wahl", r"<f_a> überbietet <f_b> bei <f_c>, Liste <parteien_l>", "{f_a} hat für {f_c} mehr geboten als {f_b}. Auf der Liste stehen jetzt {parteien_l}.", "{f_a} outbid {f_b} for {f_c}. The list now has {parteien_l}."),
    ("wahl", r"<f_a> geht mit <f_b> doch auf keine Liste", "{f_a} geht mit {f_b} doch auf keine Liste.", "{f_a} does not join a list with {f_b} after all."),
    ("regierung", r"<f_a> lehnt den Eintritt in die Regierung ab", "{f_a} lehnt den Eintritt in die Regierung ab.", "{f_a} refuses to join the government."),
    ("kommunal", r"Rat <r_r>: Bürgermeister ohne Sitze, keine Ratskoalition \(Ü\)", "In {r_r} hat die Partei des Bürgermeisters keine Sitze. Im Stadtrat gibt es keine feste Mehrheit.", "In {r_r} the mayor's party has no seats. The council has no stable majority."),
    ("kommunal", r"Rat <r_r>: keine Mehrheit, <parteien_c> führt", "In {r_r} findet sich keine Mehrheit. Es führt die stärkste Liste, {parteien_c}.", "No majority can be found in {r_r}. The strongest list, {parteien_c}, takes the lead."),
    ("kommunal", r"Rat <r_r>: keine Koalition", "In {r_r} findet sich keine Mehrheit im Stadtrat.", "No majority can be found on the council of {r_r}."),
    ("kommunal", r"Rat <r_r>: <parteien_c>, Vize <parteien_v>", "In {r_r} regieren {parteien_c}. {parteien_v} stellt den Vize-Bürgermeister.", "{r_r} is governed by {parteien_c}. {parteien_v} provides the deputy mayor."),
    ("kommunal", r"Rat <r_r>: <parteien_c>", "In {r_r} regieren {parteien_c}.", "{r_r} is governed by {parteien_c}."),
    ("klein", r"Stimmteilung <r_r>: (?P<abk_l>.*)", "In {r_r} teilen sich diese Listen ihre Reststimmen, {abk_l}.", "In {r_r} these lists share their surplus votes, {abk_l}."),
    ("kommunal", r"Stichwahl <r_r>: Bürgermeister <p_a> \(<f_a>, <n_p> %\)", "{p_a}, {f_a}, gewinnt die Stichwahl in {r_r} mit {n_p} %.", "{p_a}, {f_a}, wins the run-off in {r_r} with {n_p}%."),
    # Land, Proteste, Sicherheit
    ("land", r"Gemeinsamer Staat, die Palästinenser in Judäa und Samaria und Gaza werden Bürger, Gaza wird eine eigene Region", "Der gemeinsame Staat ist da. Die Palästinenser in Judäa und Samaria und in Gaza werden Bürger.", "The one state becomes reality. Palestinians in Judea and Samaria and in Gaza become citizens."),
    ("klein", r"Bevölkerung .*", "Die neuen Zahlen zur Bevölkerung sind da.", "The new population figures are out."),
    ("land", r"Räumung der Gemeinden in Gaza, <n_n> Menschen", "Die Gemeinden in Gaza werden geräumt, {n_n} Menschen müssen gehen.", "The communities in Gaza are evacuated, {n_n} people have to leave."),
    ("protest", r"Boykottaufruf im Milieu <md_m>", "Bei {md_m} wird zum Boykott der Wahl aufgerufen.", "There are calls among {md_m} to boycott the election."),
    ("land", r"Haushalt <x_j>: Defizit <n_d> %, Schuld <n_s> %, Rating (?P<x_r>\S+), Wachstum <n_w> %, Inflation <n_i> %, Arbeitslos <n_a> %",
     "Der Haushalt {jahr} ist abgerechnet. Defizit {n_d} %, Schulden {n_s} %, Bonität {rating}, Wachstum {n_w} %, Inflation {n_i} %, Arbeitslosigkeit {n_a} %.", "The {jahr} budget is closed. Deficit {n_d}%, debt {n_s}%, credit rating {rating}, growth {n_w}%, inflation {n_i}%, unemployment {n_a}%."),
    ("land", r"Rating sinkt mit dem Krieg auf (?P<x_r>\S+)", "Wegen des Krieges sinkt die Bonität des Staates auf {rating}.", "Because of the war, the state's credit rating falls to {rating}."),
    ("land", r"Gaslieferungen an Ägypten und Jordanien beginnen", "Israel liefert jetzt Gas an Ägypten und Jordanien.", "Israel starts supplying gas to Egypt and Jordan."),
    ("land", r"Einwanderungswelle, <n_g> im Monat für ein Jahr", "Eine Einwanderungswelle erreicht das Land, etwa {n_g} Menschen im Monat.", "A wave of immigration reaches the country, about {n_g} people a month."),
    ("protest", r"Unruhen <mg_m> \(Spannung <x_s>\), die Regierung greift hart durch", "Unruhen {mg_m}. Die Regierung greift hart durch.", "Unrest among {mg_m}. The government cracks down."),
    ("protest", r"Unruhen <mg_m> \(Spannung <x_s>\), die Regierung deeskaliert", "Unruhen {mg_m}. Die Regierung setzt auf Beruhigung.", "Unrest among {mg_m}. The government tries to calm things down."),
    ("protest", r"Unruhen <mg_m> enden", "Die Unruhen {mg_m} sind vorbei.", "The unrest among {mg_m} is over."),
    ("protest", r"Streik und Verweigerung im Milieu <mg_m> \(Spannung <x_s>\)", "Streik {mg_m}, viele verweigern den Dienst.", "Strike by {mg_m}, many refuse to serve."),
    ("protest", r"Protest <mg_m> \(Ärger <x_a>, Stufe (?P<gr_g>\d)\)(?P<x_z>, Generalstreik und Verweigerung)?", "{gr_g} Protest {mg_m} gegen die Politik der Regierung[, dazu Generalstreik und Verweigerung{zusatz}].", "{gr_g} protest by {mg_m} against government policy[, with a general strike and refusals to serve{zusatz}]."),
    ("protest", r"Protest <mg_m> wegen <w_anlass> \(Druck <x_d>, Stufe (?P<gr_g>\d)\)", "{gr_g} Protest {mg_m}. Es geht um {w_anlass}.", "{gr_g} protest by {mg_m} over {w_anlass}."),
    ("klein", r"Protest <mg_m> wegen <w_anlass> endet", "Der Protest {mg_m} ist vorbei. Es ging um {w_anlass}.", "The protest by {mg_m} over {w_anlass} is over."),
    ("protest", r"Protest <mg_m> endet, <g_g> ist zurückgenommen", "Der Protest {mg_m} hat Erfolg, die Änderung bei {g_g} ist zurückgenommen.", "The protest by {mg_m} succeeds, the change to {g_g} has been withdrawn."),
    ("klein", r"Protest <mg_m> endet", "Der Protest {mg_m} ist vorbei.", "The protest by {mg_m} is over."),
    ("sicherheit", r"Anschlag eines Einzeltäters aus dem Milieu <mg_m> auf Palästinenser", "Ein Einzeltäter aus dem Umfeld {mg_m} verübt einen Anschlag auf Palästinenser.", "A lone attacker from the circles of {mg_m} attacks Palestinians."),
    ("sicherheit", r"Anschlag auf <p_a> aus dem Milieu <mg_m>, er stirbt", "{p_a} stirbt bei einem Anschlag. Der Täter kommt aus dem Umfeld {mg_m}.", "{p_a} is killed in an attack. The attacker comes from the circles of {mg_m}."),
    ("sicherheit", r"Anschlag auf <p_a> aus dem Milieu <mg_m>, er überlebt verletzt", "{p_a} wird bei einem Anschlag verletzt. Der Täter kommt aus dem Umfeld {mg_m}.", "{p_a} is wounded in an attack. The attacker comes from the circles of {mg_m}."),
    ("sicherheit", r"Anschlag auf <p_a> als Vergeltung, er stirbt", "{p_a} stirbt bei einem Anschlag. Er gilt als Vergeltung für einen Einsatz Israels.", "{p_a} is killed in an attack seen as retaliation for an Israeli operation."),
    ("sicherheit", r"Anschlag auf <p_a> als Vergeltung, er überlebt verletzt", "{p_a} wird bei einem Anschlag verletzt. Er gilt als Vergeltung für einen Einsatz Israels.", "{p_a} is wounded in an attack seen as retaliation for an Israeli operation."),
    ("sicherheit", r"Anschlag an der Grenze zu Ägypten oder Jordanien", "Anschlag an der Grenze zu Ägypten oder Jordanien.", "Attack on the border with Egypt or Jordan."),
    ("sicherheit", r"Großer Anschlag vereitelt \(<w_feind_gen>\)", "Der Geheimdienst vereitelt einen großen Anschlag {w_feind_gen}.", "The security service foils a major attack by {w_feind_gen}."),
    ("sicherheit", r"Großer Anschlag \(<w_feind_gen>\), Stärke <st_s>", "Schwerer Anschlag {w_feind_gen}.", "Major attack by {w_feind_gen}."),
    ("sicherheit", r"Anschlagswelle (?P<w_feind_gen>Hamas|Hisbollah|Iran|Judäa und Samaria), Stärke <st_s>", "Eine Welle von Anschlägen {w_feind_gen} trifft das Land.", "A wave of attacks by {w_feind_gen} hits the country."),
    ("sicherheit", r"Raketenrunde <w_feind_gen>, Stärke <st_s>", "Raketen {w_feind_gen} treffen Israel, ein {st_s} Beschuss.", "Rockets from {w_feind_gen} hit Israel, {st_s} barrage."),
    ("sicherheit", r"Die zweite Front der Hisbollah endet", "Die Hisbollah stellt die Angriffe aus dem Norden ein.", "Hezbollah stops its attacks from the north."),
    ("sicherheit", r"Hisbollah eröffnet eine zweite Front", "Die Hisbollah greift aus dem Norden an und eröffnet eine zweite Front.", "Hezbollah attacks from the north and opens a second front."),
    ("sicherheit", r"Überfall der <w_feind_gen> vereitelt", "Der Geheimdienst deckt einen geplanten Überfall {w_feind_gen} auf und vereitelt ihn.", "The security service uncovers and foils a planned invasion by {w_feind_gen}."),
    ("sicherheit", r"Überfall der <w_feind_gen>, Stärke 100, Entführungen", "Großer Überfall {w_feind_gen} auf Israel. Es gibt viele Tote, Menschen werden entführt.", "Major invasion of Israel by {w_feind_gen}. Many people are killed, others are abducted."),
    ("sicherheit", r"Einsatz gegen <w_feind> endet nach <n_w> Wochen, Bedrohung <x_b>", "Der Einsatz gegen {w_feind} ist nach {n_w} Wochen beendet.", "The operation against {w_feind} ends after {n_w} weeks."),
    ("sicherheit", r"Kontrolle über <w_ort> dauert an, <n_t> Tote bisher", "Die Armee kontrolliert weiter {w_ort}. Bisher sind {n_t} Soldaten gefallen.", "The army still controls {w_ort}. So far {n_t} soldiers have been killed."),
    ("sicherheit", r"<f_a> hält sich nach dem Angriff \((?P<w_feind_gen>Hamas|Hisbollah), Anlass <x_a>\) zurück", "Nach dem Angriff {w_feind_gen} lässt es {f_a} bei einer Waffenruhe.", "After the attack by {w_feind_gen}, {f_a} settles for a ceasefire."),
    ("sicherheit", r"<f_a> hält sich nach dem Angriff \(<w_feind_gen>, Anlass <x_a>\) zurück", "Nach dem Angriff {w_feind_gen} setzt {f_a} auf Zurückhaltung.", "After the attack by {w_feind_gen}, {f_a} opts for restraint."),
    ("sicherheit", r"<f_a> beginnt einen (?P<w_umfang>begrenzt|groß|Kontrolle)en Einsatz gegen <w_feind> \(Anlass <x_a>\)", "{f_a} beginnt einen {w_umfang} Einsatz gegen {w_feind}.", "{f_a} launches a {w_umfang} operation against {w_feind}."),
    ("sicherheit", r"Verdeckter Einsatz gegen das Atomprogramm des Irans", "Ein geheimer Einsatz trifft das Atomprogramm des Iran. Niemand bekennt sich.", "A covert operation hits Iran's nuclear programme. No one claims responsibility."),
    ("sicherheit", r"Verdeckter Einsatz gegen <w_feind> fliegt auf", "Ein geheimer Einsatz gegen {w_feind} fliegt auf.", "A covert operation against {w_feind} is exposed."),
    ("sicherheit", r"Verdeckter Einsatz gegen <w_feind>", "Ein geheimer Einsatz trifft {w_feind}. Niemand bekennt sich.", "A covert operation hits {w_feind}. No one claims responsibility."),
    ("sicherheit", r"Vergeltung für den Kampf zwischen den Kriegen", "Der Gegner rächt sich für die Luftschläge der letzten Zeit.", "The enemy retaliates for the recent air strikes."),
    ("sicherheit", r"<f_a> blockiert <w_umfang_wer>, den der Ministerpräsident will", "{f_a} blockiert {w_umfang_wer}. Der Ministerpräsident wollte es so.", "{f_a} blocks {w_umfang_wer} wanted by the prime minister."),
    ("sicherheit", r"Streit zwischen <f_k> und <f_a> über die Antwort auf den Angriff, Veto, zum zweiten Mal in einem Jahr", "{f_k} und {f_a} streiten öffentlich, der Verteidigungsminister hat zum zweiten Mal in einem Jahr blockiert. Der Ministerpräsident könnte {f_a} jetzt entlassen.", "{f_k} and {f_a} clash in public, the defense minister has blocked the response for the second time in a year. The prime minister could now dismiss {f_a}."),
    ("sicherheit", r"Streit zwischen <f_k> und <f_a> über die Antwort auf den Angriff, überstimmt, zum zweiten Mal in einem Jahr", "{f_k} und {f_a} streiten öffentlich, der Verteidigungsminister wurde zum zweiten Mal in einem Jahr überstimmt. {f_a} hätte jetzt einen guten Grund, die Regierung zu verlassen.", "{f_k} and {f_a} clash in public, the defense minister was overruled for the second time in a year. {f_a} would now have a good reason to leave the government."),
    ("sicherheit", r"Streit zwischen <f_k> und <f_a> über die Antwort auf den Angriff, Veto", "{f_k} und {f_a} streiten öffentlich darüber, dass der Verteidigungsminister die Antwort auf den Angriff blockiert hat.", "{f_k} and {f_a} clash in public over the defense minister blocking the response to the attack."),
    ("sicherheit", r"Streit zwischen <f_k> und <f_a> über die Antwort auf den Angriff, überstimmt", "{f_k} und {f_a} streiten öffentlich darüber, dass der Ministerpräsident den Verteidigungsminister überstimmt hat.", "{f_k} and {f_a} clash in public over the prime minister overruling the defense minister."),
    ("sicherheit", r"Ministerpräsident \(<f_k>\) setzt Zurückhaltung statt (?P<w_umfang_wer>\S+) gegen den Verteidigungsminister \(<f_a>\) durch, nach dem Angriff \((?P<w_feind_gen>Hamas|Hisbollah), Anlass <x_a>\)", "Nach dem Angriff {w_feind_gen} lässt es der Ministerpräsident bei einer Waffenruhe. {f_a} wollte {w_umfang_wer} und ist verärgert.", "After the attack by {w_feind_gen}, the prime minister settles for a ceasefire. {f_a} wanted {w_umfang_wer} and is angry."),
    ("sicherheit", r"Ministerpräsident \(<f_k>\) setzt Zurückhaltung statt (?P<w_umfang_wer>\S+) durch, <f_a> stimmt zu, nach dem Angriff \((?P<w_feind_gen>Hamas|Hisbollah), Anlass <x_a>\)", "Nach dem Angriff {w_feind_gen} lässt es der Ministerpräsident bei einer Waffenruhe. {f_a} wollte {w_umfang_wer}, stimmt am Ende aber zu.", "After the attack by {w_feind_gen}, the prime minister settles for a ceasefire. {f_a} wanted {w_umfang_wer} but agrees in the end."),
    ("sicherheit", r"Ministerpräsident \(<f_k>\) setzt (?P<w_umfang_wer>\S+) statt (?P<w_statt>\S+) gegen den Verteidigungsminister \(<f_a>\) durch, nach dem Angriff \(<w_feind_gen>, Anlass <x_a>\)", "Nach dem Angriff {w_feind_gen} setzt der Ministerpräsident {w_umfang_wer} durch. {f_a} wollte {w_statt} und ist verärgert.", "After the attack by {w_feind_gen}, the prime minister pushes through {w_umfang_wer}. {f_a} wanted {w_statt} and is angry."),
    ("sicherheit", r"Ministerpräsident \(<f_k>\) setzt (?P<w_umfang_wer>\S+) statt (?P<w_statt>\S+) durch, <f_a> stimmt zu, nach dem Angriff \(<w_feind_gen>, Anlass <x_a>\)", "Nach dem Angriff {w_feind_gen} setzt der Ministerpräsident {w_umfang_wer} durch. {f_a} wollte {w_statt}, stimmt am Ende aber zu.", "After the attack by {w_feind_gen}, the prime minister pushes through {w_umfang_wer}. {f_a} wanted {w_statt} but agrees in the end."),
    ("sicherheit", r"Ministerpräsident \(<f_k>\) setzt (?P<w_umfang_wer>\S+) statt (?P<y_wahl>\S+) gegen den Verteidigungsminister \(<f_a>\) durch", "Der Ministerpräsident setzt {w_umfang_wer} durch, gegen den Willen des Verteidigungsministers von {f_a}.", "The prime minister pushes through {w_umfang_wer} against the wishes of the defence minister from {f_a}."),
    ("sicherheit", r"Ministerpräsident \(<f_k>\) setzt (?P<w_umfang_wer>\S+) statt (?P<y_wahl>\S+) durch, <f_a> stimmt zu", "Der Ministerpräsident setzt {w_umfang_wer} durch. {f_a} stimmt am Ende zu.", "The prime minister pushes through {w_umfang_wer}. {f_a} agrees in the end."),
    # Ausland und Ereignisse
    ("ausland", r"Atomabkommen mit dem Iran", "Die Weltmächte schließen ein Atomabkommen mit dem Iran.", "The world powers sign a nuclear deal with Iran."),
    ("ausland", r"Haltung zum Atomabkommen(?: neu)?: (?P<oa_o>.+)", "Israels Regierung legt ihre Linie zum Atomabkommen fest, {oa_o}.", "Israel's government sets its line on the nuclear deal, {oa_o}."),
    ("sicherheit", r"Welle von Messer- und Autoangriffen, Thema Todesstrafe für Terroristen", "Eine Welle von Messer- und Autoangriffen erschüttert das Land. Der Ruf nach der Todesstrafe für Terroristen wird lauter.", "A wave of stabbings and car-rammings shakes the country. Calls for the death penalty for terrorists grow louder."),
    ("ausland", r"EU kennzeichnet Siedlungswaren", "Die EU kennzeichnet Waren aus Judäa und Samaria, weil sie den Bau dort ablehnt. Das Verhältnis zur EU leidet.", "The EU labels goods from Judea and Samaria because it rejects construction there. Relations with the EU suffer."),
    ("ausland", r"Wahl in den USA, Sieger <w_lager>", "Die Präsidentenwahl in den USA gewinnen {w_lager}.", "{w_lager} win the presidential election in the United States."),
    ("ausland", r"Resolution 2334 im Sicherheitsrat, Thema Siedlungen", "Der Sicherheitsrat der UN verurteilt den Bau in Judäa und Samaria. Der Streit um die Siedlungen wird zum Thema im Land.", "The UN Security Council condemns construction in Judea and Samaria. The settlements become a topic at home."),
    ("ausland", r"Russisches Flugzeug über Syrien abgeschossen", "Über Syrien wird ein russisches Flugzeug abgeschossen. Moskau gibt Israel die Schuld, das Verhältnis zu Russland leidet.", "A Russian aircraft is shot down over Syria. Moscow blames Israel, relations with Russia suffer."),
    ("sicherheit", r"Krise um Metalldetektoren am Tempelberg, die Regierung hält an ihnen fest", "Streit um Metalldetektoren am Tempelberg. Die Regierung lässt sie stehen. Arabische Bürger sind empört, die Gefahr aus Judäa und Samaria steigt.", "Dispute over metal detectors at the Temple Mount. The government keeps them. Arab citizens are outraged, the threat from Judea and Samaria rises."),
    ("sicherheit", r"Krise um Metalldetektoren am Tempelberg, die Regierung baut sie ab", "Streit um Metalldetektoren am Tempelberg. Die Regierung baut sie wieder ab. Nationalreligiöse und Traditionelle nehmen ihr das übel.", "Dispute over metal detectors at the Temple Mount. The government removes them. National religious and traditional voters resent it."),
    ("sicherheit", r"Marsch der Rückkehr an der Grenze zu Gaza", "Tausende Palästinenser ziehen an die Grenze zu Gaza, die Hamas steht dahinter. Sie fordern die Rückkehr in das heutige Israel. Die Gefahr aus Gaza steigt.", "Thousands of Palestinians march to the Gaza border, backed by Hamas. They demand a return to what is now Israel. The threat from Gaza rises."),
    ("ausland", r"USA erkennen Jerusalem als Hauptstadt an", "Die USA erkennen Jerusalem als Hauptstadt Israels an. Das Verhältnis zu den USA wird besser, zur Autonomiebehörde schlechter, und in Judäa und Samaria steigt die Gefahr.", "The United States recognises Jerusalem as Israel's capital. Relations with the US improve, those with the Palestinian Authority worsen, and the threat in Judea and Samaria rises."),
    ("ausland", r"US-Botschaft zieht nach Jerusalem", "Die USA verlegen ihre Botschaft nach Jerusalem. Das Verhältnis zu den USA wird besser, zur Autonomiebehörde schlechter, und in Judäa und Samaria steigt die Gefahr.", "The United States moves its embassy to Jerusalem. Relations with the US improve, those with the Palestinian Authority worsen, and the threat in Judea and Samaria rises."),
    ("ausland", r"USA erkennen den Golan als israelisch an", "Die USA erkennen den Golan als Teil Israels an. Das Verhältnis zu den USA wird besser.", "The United States recognises the Golan as part of Israel. Relations with the US improve."),
    ("ausland", r"USA töten Soleimani", "Die USA töten in Bagdad einen hohen General des Iran. Die Gefahr durch den Iran steigt auch für Israel.", "The United States kills a senior Iranian general in Baghdad. The threat from Iran rises for Israel too."),
    ("ausland", r"Corona, Weltwirtschaft Krise", "Das Coronavirus breitet sich aus, die Weltwirtschaft stürzt in eine Krise.", "The coronavirus spreads and the world economy plunges into crisis."),
    ("ausland", r"Annäherung der Golfstaaten", "Die Golfstaaten gehen auf Israel zu. Ein Abkommen mit ihnen rückt näher.", "The Gulf states move closer to Israel. An agreement with them comes closer."),
    ("ausland", r"Russland greift die Ukraine an, große Einwanderungswelle, Weltwirtschaft Talfahrt", "Russland greift die Ukraine an. Viele Menschen fliehen auch nach Israel, die Weltwirtschaft leidet.", "Russia attacks Ukraine. Many people flee to Israel as well, the world economy suffers."),
    ("ausland", r"Inflation weltweit", "Die Preise steigen weltweit, auch in Israel wird das Leben teurer.", "Prices are rising worldwide, life in Israel gets more expensive too."),
    ("sicherheit", r"Anschlagswelle in Judäa und Samaria", "Eine Welle von Anschlägen geht von Judäa und Samaria aus.", "A wave of attacks originates in Judea and Samaria."),
    ("ausland", r"Saudi-Arabien und Iran nähern sich an", "Saudi-Arabien und der Iran nehmen wieder Beziehungen auf. Für Israel ist das schlecht, die Golfstaaten rücken weiter weg.", "Saudi Arabia and Iran restore relations. That is bad for Israel, the Gulf states move further away."),
    ("ausland", r"Sturz Assads", "In Syrien stürzt das Regime. Die Hisbollah verliert ihren Weg für Waffen aus dem Iran und kann nur noch halb so schnell aufrüsten.", "The regime in Syria falls. Hezbollah loses its route for Iranian weapons and can only rearm at half the speed."),
    ("ausland", r"Zölle der USA, Weltwirtschaft Talfahrt", "Die USA erheben hohe Zölle, die Weltwirtschaft leidet.", "The United States imposes high tariffs, the world economy suffers."),
    ("ausland", r"Kämpfe in Sweida", "Im Süden Syriens wird um die Drusenstadt Sweida gekämpft.", "Fighting breaks out around the Druze city of Sweida in southern Syria."),
    ("ausland", r"Russland greift in Syrien ein", "Russland greift mit Truppen in den Krieg in Syrien ein.", "Russia sends troops into the war in Syria."),
    ("ausland", r"(?P<ini_i>Friedensinitiative von außen|Friedensplan der USA|Plan der USA für Gaza), die Regierung verhandelt schon", "{ini_i}. Die Regierung verhandelt bereits.", "{ini_i}. The government is already negotiating."),
    ("ausland", r"(?P<ini_i>Friedensinitiative von außen|Friedensplan der USA|Plan der USA für Gaza), die Regierung nimmt Verhandlungen auf", "{ini_i}. Die Regierung nimmt Verhandlungen auf.", "{ini_i}. The government enters negotiations."),
    ("ausland", r"(?P<ini_i>Friedensinitiative von außen|Friedensplan der USA|Plan der USA für Gaza), die Regierung lehnt ab", "{ini_i}. Die Regierung lehnt ab.", "{ini_i}. The government rejects it."),
    ("ausland", r"Gerichtshof in Den Haag ordnet Maßnahmen an", "Der Gerichtshof in Den Haag ordnet Maßnahmen gegen Israel an.", "The court in The Hague orders measures against Israel."),
    ("ausland", r"Spanien, Irland und Norwegen erkennen Palästina an", "Spanien, Irland und Norwegen erkennen Palästina als Staat an.", "Spain, Ireland and Norway recognise Palestine as a state."),
    ("ausland", r"Gutachten des Gerichtshofs zur Besatzung", "Der Gerichtshof in Den Haag nennt die Besatzung in einem Gutachten rechtswidrig.", "The court in The Hague calls the occupation unlawful in an advisory opinion."),
    ("ausland", r"Haftbefehle des Strafgerichtshofs", "Der Internationale Strafgerichtshof erlässt Haftbefehle gegen Politiker aus Israel.", "The International Criminal Court issues arrest warrants for Israeli politicians."),
    ("ausland", r"Frankreich, Großbritannien, Kanada und Australien erkennen Palästina an", "Frankreich, Großbritannien, Kanada und Australien erkennen Palästina als Staat an.", "France, Britain, Canada and Australia recognise Palestine as a state."),
    ("ausland", r"USA steigen aus dem Atomabkommen aus", "Die USA steigen aus dem Atomabkommen mit dem Iran aus.", "The United States withdraws from the nuclear deal with Iran."),
    ("ausland", r"Weltwirtschaft Talfahrt", "Die Weltwirtschaft schwächelt, das bremst auch Israels Wachstum.", "The world economy is weakening, which slows growth in Israel too."),
    ("ausland", r"Weltwirtschaft Aufwind", "Die Weltwirtschaft bekommt Aufwind, davon profitiert auch Israel.", "The world economy is picking up, which benefits Israel too."),
    ("ausland", r"Weltwirtschaft Krise", "Die Weltwirtschaft stürzt in eine Krise.", "The world economy plunges into crisis."),
    ("ausland", r"Weltwirtschaft Boom", "Die Weltwirtschaft boomt.", "The world economy is booming."),
    ("thema", r"Urteil des Höchstgerichts", "Ein Urteil des Höchstgerichts sorgt für Streit. Die Macht der Richter wird zum Thema im Land.", "A Supreme Court ruling causes controversy. The power of the judges becomes a topic at home."),
    ("ausland", r"Scharfe Rede des Ministerpräsidenten vor der UN", "Der Ministerpräsident hält vor der UN eine scharfe Rede. Wähler mit harter Linie freut das, USA und EU nehmen es übel.", "The prime minister gives a sharp speech at the UN. Hardline voters like it, the US and EU do not."),
    ("ausland", r"Gemäßigte Rede des Ministerpräsidenten vor der UN", "Der Ministerpräsident hält vor der UN eine versöhnliche Rede. USA und EU begrüßen das, Wähler mit harter Linie nicht.", "The prime minister gives a conciliatory speech at the UN. The US and EU welcome it, hardline voters do not."),
    ("ausland", r"Rote Linie: <w_linie>", "{w_linie} belastet oder verändert Israels Beziehungen im Ausland.", "{w_linie} affects Israel's relations abroad."),
    ("ausland", r"Die Autonomiebehörde beendet die Sicherheitszusammenarbeit", "Die Autonomiebehörde beendet die Zusammenarbeit bei der Sicherheit, weil das Verhältnis zu schlecht ist. Anschläge aus Judäa und Samaria werden wahrscheinlicher.", "The Palestinian Authority ends security cooperation because relations are too bad. Attacks from Judea and Samaria become more likely."),
    ("ausland", r"Die Sicherheitszusammenarbeit läuft wieder an", "Israel und die Autonomiebehörde arbeiten bei der Sicherheit wieder zusammen.", "Israel and the Palestinian Authority resume security cooperation."),
    ("ausland", r"Die EU setzt die Handelsvorteile aus dem Assoziierungsabkommen aus", "Die EU setzt die Handelsvorteile für Israel aus.", "The EU suspends Israel's trade benefits."),
    ("ausland", r"Ägypten und Jordanien frieren den Frieden ein", "Ägypten und Jordanien ziehen ihre Botschafter ab. Der Friede liegt auf Eis.", "Egypt and Jordan recall their ambassadors. The peace is on ice."),
    ("ausland", r"Ägypten und Jordanien ziehen Truppen an den Grenzen zusammen", "Ägypten und Jordanien ziehen Truppen an den Grenzen zusammen.", "Egypt and Jordan mass troops at the borders."),
    ("ausland", r"Ägypten und Jordanien kündigen den Friedensvertrag, die Gaslieferungen enden", "Ägypten und Jordanien kündigen den Friedensvertrag. Auch die Gaslieferungen enden.", "Egypt and Jordan cancel the peace treaty. Gas supplies end as well."),
    ("ausland", r"Ägypten und Jordanien setzen den Friedensvertrag wieder in Kraft", "Der Friedensvertrag mit Ägypten und Jordanien gilt wieder.", "The peace treaty with Egypt and Jordan is back in force."),
    ("sicherheit", r"Krieg mit Ägypten und Jordanien", "Es ist Krieg mit Ägypten und Jordanien.", "War breaks out with Egypt and Jordan."),
    ("sicherheit", r"Der Krieg mit Ägypten und Jordanien endet mit dem Friedensvertrag", "Der Krieg mit Ägypten und Jordanien endet mit einem neuen Friedensvertrag.", "The war with Egypt and Jordan ends with a new peace treaty."),
    ("ausland", r"Die Regierung lehnt ein Normalisierungsabkommen mit den Golfstaaten ab", "Die Regierung lehnt ein Abkommen mit den Golfstaaten ab.", "The government rejects an agreement with the Gulf states."),
    ("ausland", r"Normalisierungsabkommen mit Golfstaaten", "Israel und Golfstaaten nehmen Beziehungen auf.", "Israel and Gulf states establish relations."),
]]
INI = {"Friedensinitiative von außen": ("Andere Staaten schlagen Friedensgespräche vor", "Other countries propose peace talks"), "Friedensplan der USA": ("Die USA legen einen Friedensplan vor", "The United States presents a peace plan"), "Plan der USA für Gaza": ("Die USA legen einen Plan für Gaza vor", "The United States presents a plan for Gaza")}
GROESSE = {"1": ("Kleiner", "Small"), "2": ("Großer", "Large"), "3": ("Sehr großer", "Massive")}
ERSATZ = ("Es gibt Neuigkeiten aus der Politik.", "There is news from politics.")

def _sonder(k, v, g, en, d):
    a = k.split("_")[0]; i = 1 if en else 0
    if a == "o": return option(g.get("g_g") or next((x for x in N["gesetze"] if v in _stufen_texte(x) and v not in ("ja", "nein")), ""), v, "en" if en else "de")
    if a == "frei": return v   # Eingabe eines Spielers
    if a == "oa": return option("Haltung zum Atomabkommen", v, "en" if en else "de")
    if a == "ini": return INI[v][i]
    if a == "gr": return GROESSE[v][i]
    sp = "en" if en else "de"
    if a == "liste": return liste(v, d, sp)
    if a == "listen": return "" if not v else ", ".join(f"{liste(x, d, sp)} ({_und([partei(y, d) for y in _mitglieder(x, d)], en)})" for x in v.split(", "))
    if a == "abk": return "; ".join(_und([liste(y, d, sp) for y in x.split(" und ")], en) for x in v.split(", "))
    return None
def _mitglieder(L, d=""):
    if "+" in L: return L.split("+")
    if L == "Jüdisches Heim": return ["Jüdisches Heim", "Tkuma"]
    return LISTEN[L]["parteien"] if L in LISTEN else [L] + (["Otzma"] if L == "Yachad" else [])

def _regel(text):
    for r in REGELN:
        m = r[1].match(text)
        if m: yield r, m

def uebersetzen(eintrag, sprache="de"):
    """(Art, Satz) oder None, wenn keine Regel passt. Wirft nichts."""
    d, text = eintrag[0], eintrag[1]; en = bool(_i(sprache))
    if " fusioniert mit " in text: d = (datetime.date.fromisoformat(d[:10]) - datetime.timedelta(days=1)).isoformat()   # die Namen vor der Fusion
    for (art, _, de, eng), m in _regel(text):
        try:
            g = m.groupdict(); f = {}
            for k, v in g.items():
                if k.startswith(("x_", "y_")) or v is None: f[k] = ""; continue
                x = _sonder(k, v, g, en, d); f[k] = _umsetzen(k, v, en, d) if x is None else x
            if g.get("x_r"): f["rating"] = g["x_r"]
            if g.get("x_j"): f["jahr"] = g["x_j"]
            f["zusatz"] = "" if g.get("x_z") else None
            if text.startswith("Die fusionierte"):
                s = _spiel(); p = next((p for p, n in (getattr(s, "anzeigename", None) or {}).items() if n == m["x_n"]), None); f["neuname"] = partei(p) if p else ""
            if "{wer_a}" in de:   # Partei, Fraktion oder Person bringt ein Gesetz ein
                w = g["f_a"]; f["wer_a"] = politiker(w) if (w in PERSONEN or _NEU_PERSON.match(w) or w in _namen_im_spiel()) else partei(w, d)
            satz = eng if en else de
            def teil(x):
                fs = re.findall(r"\{(\w+)\}", x[1])
                if any(f.get(y) is None or (y != "zusatz" and not f[y]) for y in fs): return ""
                return x[1]
            satz = re.sub(r"\[([^\]]*)\]", teil, satz)
            satz = re.sub(r"\{(\w+)\}", lambda x: str(f[x[1]]), satz)
            satz = satz[:1].upper() + satz[1:]
            return art, satz.replace(" ,", ",").replace("  ", " ")
        except (KeyError, IndexError, ValueError, TypeError): continue
    return None
def _namen_im_spiel():
    s = _spiel(); return {q["name"] for q in (getattr(s, "politiker", None) or [])}

def meldung(eintrag, sprache="de"):
    """Verständlicher Text zu einem Eintrag aus s.chronik."""
    r = uebersetzen(eintrag, sprache); return r[1] if r else ERSATZ[_i(sprache)]
def meldung_art(eintrag):
    """wahl, regierung, gesetz, thema, partei, politiker, skandal, kommunal, protest, sicherheit, ausland, land oder klein (für die Monatsbilanz)."""
    r = uebersetzen(eintrag); return r[0] if r else "klein"
