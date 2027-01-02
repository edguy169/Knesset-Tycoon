"""Namen für die Anzeige. Nimmt kern/anzeige.py (Teil 2), solange das fehlt eine einfache eigene Ersetzung.
Nichts hier schreibt in den Spielstand oder zieht Zufall aus s.zufall."""
import hashlib, json, os, random, re
try: from kern import anzeige as _AZ
except ImportError: _AZ = None

PARTEI = {"Zionistische Union": "Zionut Meuchedet", "Vereinte Liste": "Reshima Meuchedet", "Jüdisches Heim": "Bayit Leumi", "Yisrael Beiteinu": "Yisrael Artzeinu",
          "Yesh Atid": "Yesh Machar", "Likud": "Lechidut", "Awoda": "Achdut", "Hatnua": "Hatenufa", "Hadash": "Hazit", "Ra'am": "Ra'ad", "Balad": "Bilad",
          "Ta'al": "Taghyir", "Kulanu": "Kulam", "Tkuma": "Techiyat", "Shas": "Shomrim", "UTJ": "UMJ", "Meretz": "Merchav",
          "Otzma": "Oz Yehudi", "Yachad": "Yachdav", "Zehut": "Zchut"}
FRAKTION = {"ZU": "Zionistische Union", "VL": "Vereinte Liste", "YA": "Yesh Atid", "JH": "Jüdisches Heim", "YB": "Yisrael Beiteinu"}
# Feste Farben je Partei (Entscheidung vom 26. Dezember 2026). Eine gemeinsame Liste hat die Farbe ihrer stärksten Partei, Reshima Meuchedet ihr eigenes Grün
FARBE = {"Likud": "#1F4FA3", "Kulanu": "#8CC4F5", "Zehut": "#D9488B", "Jüdisches Heim": "#3B82F6", "Tkuma": "#12306B", "Partei Bennett": "#6366F1", "Otzma": "#F2C200",
         "Yisrael Beiteinu": "#64809E", "Awoda": "#C62828", "Yesh Atid": "#14A3C7", "Partei Gantz": "#0B6F7A", "Meretz": "#B5C334", "Hatnua": "#8E5BB5", "Shas": "#1E1E1E",
         "UTJ": "#7A7A7A", "Yachad": "#8A6D3B", "Vereinte Liste": "#3BA55C", "Ra'am": "#1E7B6B", "Hadash": "#E05A47", "Balad": "#F08A24", "Ta'al": "#6B3F1D",
         "Zionistische Union": "#C62828"}
# Neue Parteien nach ihrem ersten Zielmilieu, unter den Nationalreligiösen kompromisslose Chefs gelb bis orange
FARBFAMILIE = {"Nationalreligiöse": ["#2563EB", "#1D4ED8", "#60A5FA", "#4F46E5", "#1E40AF"], "gelb": ["#EAB308", "#F59E0B", "#EA580C", "#D97706"],
               "Russischsprachige": ["#94A3B8", "#475569", "#7C93B5", "#334155"], "Säkulare Peripherie": ["#0EA5E9", "#0369A1", "#38BDF8", "#075985"],
               "Säkulares Zentrum": ["#0D9488", "#2DD4BF", "#0E7490", "#5EEAD4"], "Traditionelle": ["#7C3AED", "#A855F7", "#6D28D9", "#C084FC"],
               "Ultraorthodoxe": ["#3F3F46", "#A1A1AA", "#27272A", "#71717A"], "Arabische Bürger": ["#16A34A", "#15803D", "#4ADE80", "#166534"],
               "Drusen": ["#92400E", "#78350F", "#B45309"]}
LOGO = {"Likud": "burg", "Awoda": "sonne", "Hatnua": "weg", "Yesh Atid": "morgen", "Kulanu": "mensch", "Jüdisches Heim": "haus", "Tkuma": "keim", "Shas": "krone",
        "UTJ": "rolle", "Yisrael Beiteinu": "berge", "Meretz": "blitz", "Hadash": "zweig", "Ra'am": "rede", "Balad": "baum", "Ta'al": "ruf", "Otzma": "schild",
        "Yachad": "zelt", "Zehut": "fahne", "Zionistische Union": "ringe", "Vereinte Liste": "vier"}
NEU_FARBE = ["#0E7490", "#B45309", "#6D28D9", "#BE185D", "#15803D", "#475569", "#A16207", "#4338CA", "#B91C1C", "#0F766E"]
NEU_LOGO = ["welle", "bogen", "pfeil", "raute", "keim", "sonne", "morgen", "berge"]
REGION = {"Restregion Jerusalem": ("Jerusalemer Berge", "Jerusalem Hills"), "Restregion Tel Aviv": ("Gusch Dan", "Gush Dan"), "Restregion Zentrum": ("Scharon und Schefela", "Sharon and Shephelah"),
          "Restregion Haifa": ("Karmel", "Carmel"), "Restregion Nord": ("Galiläa und Golan", "Galilee and Golan"), "Restregion Süd": ("Negev", "Negev"),
          "Westjordanland": ("Judäa und Samaria", "Judea and Samaria"), "Netanja": ("Netanja", "Netanya"), "Aschdod": ("Aschdod", "Ashdod"),
          "Be'er Scheva": ("Be'er Scheva", "Be'er Sheva"), "Petach Tikwa": ("Petach Tikwa", "Petah Tikva"), "Rischon LeZion": ("Rischon LeZion", "Rishon LeZion")}
MILIEU = {"Säkulares Zentrum": "Secular Centre", "Säkulare Peripherie": "Secular Periphery", "Traditionelle": "Traditional", "Nationalreligiöse": "National Religious",
          "Ultraorthodoxe": "Ultra-Orthodox", "Russischsprachige": "Russian Speakers", "Arabische Bürger": "Arab Citizens", "Drusen": "Druze"}
RESSORT = {"Religionsangelegenheiten": "Religious Affairs", "Bildung": "Education", "Verteidigung": "Defence", "Gesundheit": "Health", "Inneres": "Interior", "Finanzen": "Finance",
           "Außen": "Foreign Affairs", "Bau, Verkehr und Infrastruktur": "Housing, Transport and Infrastructure", "Justiz": "Justice", "Wirtschaft und Soziales": "Economy and Welfare",
           "Amt des Ministerpräsidenten": "Prime Minister's Office"}

def _r(name): return random.Random(int(hashlib.md5(name.encode()).hexdigest(), 16))
def _fest(fn, *a):
    """anzeige kann für unbekannte Eingaben Fehler werfen, die Seite soll trotzdem stehen"""
    try: return fn(*a)
    except Exception: return None

def partei(name, partie=None, sprache=None):
    if name is None: return ""
    ui = _ui(partie, name)
    if ui.get("name"): return ui["name"]
    name = FRAKTION.get(name, name)
    sprache = sprache or (getattr(partie, "optionen", None) or {}).get("sprache") or "de"
    if _AZ:
        for fn in ("partei", "liste"):
            x = _fest(getattr(_AZ, fn), name, None, sprache) if hasattr(_AZ, fn) else None
            if x and x != name: return x
        return _fest(_AZ.partei, name) or PARTEI.get(name, name)
    if name.startswith("Partei "): return "Neue Partei"
    if "+" in name: return " + ".join(partei(x) for x in name.split("+"))
    return PARTEI.get(name, name)

def _ui(partie, name):
    return ((getattr(partie, "optionen", None) or {}).get("parteien_ui") or {}).get(name) or {}
FARBPOOL = ["#0E7490", "#B45309", "#6D28D9", "#BE185D", "#15803D", "#475569", "#A16207", "#4338CA", "#B91C1C", "#0F766E", "#84CC16", "#EA580C", "#0EA5E9", "#A855F7", "#F472B6", "#78350F", "#14532D", "#EAB308",
            "#64748B", "#22C55E", "#7C2D12", "#C084FC", "#2DD4BF", "#1E3A8A", "#FB7185", "#4D7C0F", "#9333EA", "#D97706", "#06B6D4", "#831843"]
def _abstand(a, b):
    x, y = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b)); r = (x[0] + y[0]) / 2
    return (2 + r / 256) * (x[0] - y[0]) ** 2 + 4 * (x[1] - y[1]) ** 2 + (2 + (255 - r) / 256) * (x[2] - y[2]) ** 2
def _schl(name): return "+".join(sorted(name.split("+")))
def farben_verteilen(partie, namen):
    """476 Neue Listen und Parteien bekommen je eine eigene Farbe, möglichst weit weg von denen, die gerade zu sehen sind. Sie bleibt dann."""
    o = getattr(partie, "optionen", None)
    if o is None: return
    fest = o.setdefault("farben", {}); ohne = []; da = []
    for n in dict.fromkeys(namen):
        h = _ui(partie, n).get("farbe") or FARBE.get(FRAKTION.get(n, n)) or fest.get(_schl(n))
        if h and re.fullmatch(r"#[0-9A-Fa-f]{6}", h): da.append(h)
        elif _schl(n) not in ohne: ohne.append(_schl(n))
    for k in ohne:
        x = max(_familie(partie, k) or FARBPOOL, key=lambda c: min([_abstand(c, y) for y in da] or [0])); fest[k] = x; da.append(x)
def _familie(partie, name):
    """Die Farben, aus denen eine neue Partei ihre bekommt, nach dem ersten Zielmilieu. Eine Liste zählt nach ihrer ersten Partei."""
    import sys
    A = sys.modules.get("abgeleitet"); s = getattr(partie, "s", None); p = name.split("+")[0]; z = list((getattr(A, "ZIEL", None) or {}).get(p) or [])
    if not z or s is None: return None
    if z[0] == "Nationalreligiöse":
        from kern import politiker as PO
        ch = PO.chef(s, p)
        if ch and ch.get("anteil") == "kompromisslos": return FARBFAMILIE["gelb"]
    return FARBFAMILIE.get(z[0])
def farbe(name, partie=None):
    ui = _ui(partie, name)
    return ui.get("farbe") or FARBE.get(FRAKTION.get(name, name)) or (getattr(partie, "optionen", None) or {}).get("farben", {}).get(_schl(name)) or FARBE.get(FRAKTION.get(name, name)) or NEU_FARBE[_r(name).randrange(len(NEU_FARBE))]
def logo(name, partie=None):
    ui = _ui(partie, name)
    return ui.get("logo") or LOGO.get(FRAKTION.get(name, name)) or NEU_LOGO[_r("l" + name).randrange(len(NEU_LOGO))]

_POL = None
def politiker(name):
    if not name: return ""
    if _AZ: return _fest(_AZ.politiker, name) or "?"
    global _POL
    if _POL is None:
        from .ersatz_namen import POL; _POL = POL
    name = name.replace(" (Ruhestand)", "")
    return _POL.get(name) or (name if not re.match(r"(Neu|Quereinsteiger|Bedarf|Bürgermeister|Kandidat)\b", name) else _erfunden(name))
def _erfunden(name):
    r = _r(name); arab = "Arab" in name or "Drus" in name
    vor = ["Sami", "Khalil", "Nabil", "Rami", "Faris", "Ziad"] if arab else ["Uri", "Gal", "Noam", "Eyal", "Tomer", "Shlomo", "Amir", "Doron", "Nir", "Alon"]
    nach = ["Haddad", "Mansour", "Khoury", "Zreik", "Nasser", "Sharif"] if arab else ["Mizrahi", "Peled", "Harel", "Biton", "Azoulai", "Shamir", "Regev", "Golan", "Dayan", "Oren", "Malka", "Segal"]
    return r.choice(vor) + " " + r.choice(nach)

def person_wuerfeln(milieu, frau, belegt=(), rnd=None):
    """Freier Name aus den Listen der Milieus, nie der einer echten Person oder einer Figur vom Start. Die Ultraorthodoxen haben keine Frauennamen, dort gelten die der Traditionellen"""
    r = rnd or random.SystemRandom(); L = _AZ.N["personennamen"]; pool = L.get(milieu) or L["Säkulares Zentrum"]; vor = pool["f" if frau else "m"] or L["Traditionelle"]["f"]
    weg = {str(x).lower() for x in belegt} | _start_namen()
    while True:
        n = r.choice(vor) + " " + r.choice(pool["nach"])
        if n.lower() not in weg: return n
_START_NAMEN = None
def _start_namen():
    global _START_NAMEN
    if _START_NAMEN is None:
        x = set(_AZ.PERSONEN) | set(_AZ.PERSONEN.values()) | set(_AZ._ECHT_PERSONEN)
        def geh(y):
            if isinstance(y, dict):
                if isinstance(y.get("name"), str): x.add(y["name"])
                for z in y.values(): geh(z)
            elif isinstance(y, list):
                for z in y: geh(z)
        o = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten")
        for d in ("politiker_2015.json", "personen2015.json", "amtsinhaber_start.json"):
            with open(os.path.join(o, d), encoding="utf-8") as f: geh(json.load(f))
        _START_NAMEN = {n.lower() for n in x}
    return _START_NAMEN

def region(name, sprache="de"):
    if _AZ:
        x = _fest(_AZ.region, name, sprache)
        if x: return x
    d, e = REGION.get(name, (name, name)); return e if sprache == "en" else d
def ressort(name, sprache="de"):
    if _AZ:
        x = _fest(_AZ.ressort, name, sprache)
        if x: return x
    return RESSORT.get(name, name) if sprache == "en" else name
def milieu(name, sprache="de"):
    if _AZ and hasattr(_AZ, "milieu"):
        x = _fest(_AZ.milieu, name, sprache)
        if x: return x
    return MILIEU.get(name, name) if sprache == "en" else name
def gesetz(name, sprache="de"): return (_fest(_AZ.gesetz, name, sprache) if _AZ else None) or name
def option(g, stufe, sprache="de"): return (_fest(_AZ.option, g, stufe, sprache) if _AZ else None) or str(stufe)
def meldung(eintrag, sprache="de"):
    if _AZ: return _fest(_AZ.meldung, eintrag, sprache) or ""
    x = eintrag[1]
    from .ersatz_namen import POL
    for echt in sorted(POL, key=len, reverse=True):
        if echt in x: x = x.replace(echt, POL[echt])
    x = re.sub(r"(Neu|Quereinsteiger|Bedarf|Bürgermeister) [A-ZÄÖÜ][^,()]*? \d{4}(-\d\d-\d\d)?( \d+)?", lambda m: _erfunden(m[0]), x)
    for echt, neu in sorted(PARTEI.items(), key=lambda kv: -len(kv[0])): x = re.sub(r"(?<![\w'])" + re.escape(echt) + r"(?!\w)", neu, x)
    for k, v in FRAKTION.items(): x = re.sub(r"(?<!\w)" + k + r"(?!\w)", PARTEI.get(v, v), x)
    for k, (d, _) in REGION.items(): x = x.replace(k, d)
    x = re.sub(r"\s*\((Druck|Ärger|Groll|Anlass|Versuch|Beteiligung)[^)]*\)", "", x)
    return x.replace(": ", ", ").replace("+", ", ").replace("wegen wohnen", "wegen der Wohnpreise").replace("wegen sicherheit", "wegen der Sicherheitslage")

GRAU, WEISS = "#8B8F99", "#D5D7DC"
def _misch(a, b, x):
    v = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; w = [int(b[i:i + 2], 16) for i in (1, 3, 5)]; return "#" + "".join(f"{round(p + (q - p) * x):02X}" for p, q in zip(v, w))
def _grau(farbe, x): return farbe if x <= 0 else _misch(farbe, GRAU, min(1, x / .7)) if x < .7 else _misch(GRAU, WEISS, min(1, (x - .7) / .3))
def altern(a, name, jahrgang, jahr, grau=None):
    """65 Haare werden grau, das Gesicht bekommt Falten. Wann es losgeht, ist je Person verschieden, wer schon grau startet, macht von dort weiter"""
    ab = 46 + sum(map(ord, name)) % 14 + (12 if a.get("frau") else 0); heute, start = jahr - jahrgang, 2015 - jahrgang
    if grau is None: x = (heute - ab) / 22
    else: x = grau + max(0, heute - max(ab - 6, start)) / 22
    a["haar"] = _grau(a.get("haar") or "#4A3222", max(0.0, min(1.0, x))); a["falten"] = 3 if heute >= 76 else 2 if heute >= 64 else 1 if heute >= 52 else 0
    return a
def aussehen_aus(name, p=None, partie=None, jahr=2015):
    """Porträt eines Politikers, immer gleich aus dem Namen gewürfelt (eigener Würfel), Milieu, Alter und Partei zählen mit. Übertragen aus portraet.py"""
    eig = ((getattr(partie, "optionen", None) or {}).get("aussehen") or {}).get(name)
    if eig: return altern(dict(eig), name, p["jahrgang"], jahr, 0.0) if p and p.get("jahrgang") else dict(eig)
    p = p or {}; r = _r(politiker(name)); jg = p.get("jahrgang") or r.randint(1955, 1980); alt = 2015 - jg
    frau = p["frau"] if "frau" in p else politiker(name).split()[0] in FRAU
    m = p.get("milieu"); haredi = m == "Ultraorthodoxe" and not frau
    HAUT = ["#F2CDB0", "#E8B995", "#D9A47C", "#C68B62"]; HAAR = ["#2B211B", "#4A3222", "#6B4A2F"]
    a = dict(frau=bool(frau), haut=r.choice(HAUT), haar=r.choice(HAAR),
             frisur=r.randint(0, 2), brille=r.random() < .35, krawatte=r.random() < .6, kopf="", mund=r.choice([60, 62, 63]), breite=r.choice([19, 20, 21]))
    a["bart"] = "lang" if haredi else "kurz" if not frau and r.random() < .4 else ""
    if haredi: a.update(kopf="hut", krawatte=False)
    elif m == "Nationalreligiöse" and not frau: a["kopf"] = "kippa"
    elif m == "Nationalreligiöse": a["kopf"] = {"kompromisslos": "gebunden", "prinzipientreu": "band"}.get(p.get("anteil"), "")
    elif m == "Arabische Bürger" and frau and p.get("partei") == "Ra'am": a["kopf"] = "tuch"
    if a["kopf"] in ("gebunden", "band"): a["tuch"] = r.choice(["#7A2E3A", "#3C5A8A", "#6A4C93", "#2F6F6A", "#B5651D"])
    # Kleidung wie im Alltag statt in der Parteifarbe, die Partei zeigt das Logo daneben
    if frau:
        a["kleid"] = r.choice(["#1F2A40", "#23262F", "#5B6270", "#7A2E3A", "#2F5D62", "#4B3F63", "#8C6A54", "#D9D2C5"]); a["hemd"] = r.choice(["#FFFFFF", "#F1E9DC", "#D7E3F1", "#23262F"]); a["schnitt"] = r.choice(["blazer", "blazer", "bluse"])
        if a["kopf"] == "tuch": a["tuch"] = r.choice(["#3E5C76", "#6B4E71", "#7D8597", "#8A5A44", "#2F5D62", "#E4DCCF"])
    else:
        a["kleid"] = "#15171E" if haredi else r.choice(["#1F2A40", "#1F2A40", "#23262F", "#3A4150", "#5B6270", "#4A4038"]); a["hemd"] = "#FFFFFF" if haredi else r.choice(["#FFFFFF", "#FFFFFF", "#D7E3F1"])
        a["schlips"] = r.choice(["#7A2E3A", "#1F3A68", "#3D4A5C", "#5A3E66", "#2F5D4A"])
        if a["kopf"] == "kippa": a["tuch"] = r.choice(["#2B3A67", "#6B4A2F", "#3D4A5C", "#2F5D4A", "#F1EDE4"])
    from .vorbilder import VORBILD
    v = dict(VORBILD.get(name) or {}); g = v.pop("grau", None)
    if v and not v.get("kopf") and a["kopf"] in ("hut", "kippa", "gebunden", "band"): v["kopf"] = ""
    if v and m in ("Säkulares Zentrum", "Russischsprachige", "Nationalreligiöse"): v.setdefault("haut", HAUT[min(1, HAUT.index(a["haut"]))])
    a.update(v)
    if a["bart"] == "lang" and not v and r.random() < .3: a["brille"] = True
    return altern(a, name, jg, jahr, g)
FRAU = {"Orit","Yifat","Chana","Moriya","Hodaya","Emuna","Naama","Tzofia","Shlomit","Elisheva","Ayala","Racheli","Hallel","Samah","Rania","Aida","Gila","Yardena","Talia","Avital","Merav","Shira","Malka","Ortal","Zehavit","Tali","Sivan","Maya","Tehila","Hiba","Dana","Ronit","Noa","Hila","Hagit","Shelly","Michal"}
FRAU |= {x.split()[0] for v in _AZ.N["personennamen"].values() for x in v["f"]}   # 347 alle weiblichen Vornamen, aus denen das Spiel neue Politikerinnen benennt
