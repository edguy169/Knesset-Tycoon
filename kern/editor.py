"""Editor (Bau, Teil 2, Stufe E). Startdaten lesen, ändern, prüfen und als eigenes Szenario ablegen.

Das Szenario 2015 in daten/ wird nie beschrieben. Ein eigenes Szenario ist eine kleine Datei, in der nur die Änderungen gegenüber 2015 stehen,
deshalb gelten spätere Verbesserungen des Spiels auch für alte Szenarien. Namen gehen intern über die Grenze, übersetzt wird in kern/anzeige.py.

    E = editor.neu("Mein Szenario")                         leeres Szenario
    editor.aendern(E, "parteien", "Yesh Atid", "typ", "Programm")   prüft den Wert, gibt {"ok", "grund"} zurück und trägt ihn nur ein, wenn er passt
    editor.pruefen(E)                                       Prüfung im Ganzen, [] heißt spielbar
    editor.ablegen(E, ordner); editor.liste(ordner); editor.lesen(pfad)
    editor.daten(E)                                         alle Werte für die Seiten des Editors, 2015 mit den Änderungen
    editor.neue_partie(E, startwert, spieler, optionen)     neues Spiel damit

Neues Spiel. Viele Startdaten werden beim Laden der Module verrechnet. neue_partie lädt den Rechenkern deshalb ein zweites Mal daneben, mit
geänderten Dateien im Arbeitsspeicher, startet dort das Spiel und holt es über speichern.merken herüber. Die Eichung auf das Ergebnis von
2015 kommt aus dem unveränderten Szenario. Sonst zöge sie jede Änderung wieder auf das echte Ergebnis zurück."""
import builtins, contextlib, copy, datetime, io, json, os, re, sys, tempfile

DATEN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten")
KENNUNG = "Knesset-Tycoon Szenario"; VERSION = 1; ENDUNG = ".ktszenario"; BASIS = "2015"
ACHSEN = ("W", "R", "S", "F", "N"); ANTEILE = {"prag": "pragmatisch", "prinz": "prinzipientreu", "kompr": "kompromisslos"}
PARTEITYPEN = ("Personen", "Programm", "Klientel", "Brücke", "Protest"); STUFEN = {3: "Kernachse", 2: "Nebenachse", 1: "Randachse"}
POLITIKERTYPEN = ("Überzeugter", "Loyalist", "Karrierist", "Egoist", "Volkstribun", "Strippenzieher")
HEIMAT = ("Tel Aviv-Jaffa", "Gusch Dan", "Jerusalem", "Bnei Brak", "Rischon LeZion", "Scharon und Schefela", "Petach Tikwa", "Netanja", "Jerusalemer Berge", "Aschdod", "Haifa", "Karmel",
          "Judäa und Samaria", "Negev", "Be'er Scheva", "Nazareth", "Galiläa und Golan")
_KURZ = {"Säkulares Zentrum": "Zentrum", "Säkulare Peripherie": "Peripherie"}
_KI_MODELL = {"Richterwahl und Gerichte": "Richterwahl durch die Mehrheit, Überstimmung von Urteilen", "Baubudget für Gemeinden in Judäa und Samaria": "Baubudget für Gemeinden im Westjordanland",
              "Konversion": "Konversion nur über das Oberrabbinat"}   # Namen in daten_2015.json (kern/spiel.py, MODELL_KI)

GRUENDE = {
    "unbekannt": ("Diesen Eintrag gibt es nicht.", "This entry does not exist."), "keine_zahl": ("Hier muss eine Zahl stehen.", "A number is required here."),
    "zu_klein": ("Der Wert ist zu klein.", "The value is too low."), "zu_gross": ("Der Wert ist zu groß.", "The value is too high."), "auswahl": ("Dieser Wert steht nicht zur Auswahl.", "This value is not available."),
    "leer": ("Das Feld darf nicht leer sein.", "This field must not be empty."), "doppelt": ("Diesen Namen gibt es schon.", "This name is already taken."), "zu_lang": ("Der Name ist zu lang.", "The name is too long."),
    "keine_kernachse": ("Jede Partei braucht mindestens eine Kernachse.", "Every party needs at least one core axis."), "zu_viele_milieus": ("Dieser Parteityp hat weniger Zielmilieus.", "This type of party has fewer target groups."),
    "ziele_verfeindet": ("Die Zielmilieus einer Brückenpartei dürfen nicht verfeindet sein.", "The target groups of a bridge party must not be hostile to each other."),
    "ziele_ohne_bruecke": ("Eine Brückenpartei braucht mindestens zwei Zielmilieus, die neutral zueinander stehen.", "A bridge party needs at least two target groups that are neutral towards each other."),
    "chef_fehlt": ("Der Chef muss zu seiner Partei gehören.", "The leader must belong to the party."), "partei_leer": ("Jede Partei braucht mindestens einen Politiker.", "Every party needs at least one politician."),
    "spanne": ("Von muss unter bis liegen.", "The lower end must be below the upper end."), "summe_100": ("Die Gewichte müssen zusammen 100 ergeben.", "The weights must add up to 100."),
    "summe_anteile": ("Die Wählergruppen müssen zusammen 100 % ergeben.", "The voter groups must add up to 100%."), "zu_viele_kerninteressen": ("Ein Milieu hat höchstens drei Kerninteressen.", "A group has at most three core interests."),
    "richtung_vergeben": ("Bei diesem Gesetz hat ein anderes Milieu das Kerninteresse in die andere Richtung.", "Another group already holds this core interest in the opposite direction."),
    "ohne_milieu": ("Dieses Kerninteresse hätte kein Milieu mehr.", "No group would hold this core interest any more."), "geschuetzt": ("Das Szenario 2015 lässt sich nicht überschreiben.", "The 2015 scenario cannot be overwritten."),
    "kaputt": ("Diese Datei ist kein lesbares Szenario.", "This file is not a readable scenario."), "zu_neu": ("Das Szenario stammt aus einer neueren Fassung des Spiels.", "The scenario comes from a newer version of the game."),
    "fehlt": ("Das Szenario wurde nicht gefunden.", "The scenario was not found."), "nicht_spielbar": ("Das Szenario ist so nicht spielbar.", "The scenario cannot be played like this."),
    "nur_ein_wunschressort": ("Das Spiel kennt je Partei nur ein festes Wunschressort.", "The game knows only one fixed preferred ministry per party."),
    "schreiben": ("Das Szenario konnte nicht gespeichert werden.", "The scenario could not be saved."),
}
def grund_text(grund, sprache="de"): return GRUENDE[grund][1 if sprache == "en" else 0]
class SzenarioFehler(Exception):
    def __init__(self, grund, probleme=()): self.grund, self.probleme = grund, list(probleme); super().__init__(grund_text(grund) + "".join(f"\n{p}" for p in self.probleme[:5]))
    def text(self, sprache="de"): return grund_text(self.grund, sprache)

def _json(n):
    with open(os.path.join(DATEN, n), encoding="utf-8") as f: return json.load(f)

# ---------------------------------------------------------------- Rechenkern daneben laden
def _kern_namen():
    from .speichern import _VT
    return [n for n in sys.modules if n == "kern" or n.startswith("kern.") or n in _VT]
@contextlib.contextmanager
def _zweiter_kern(dateien=None):
    """Für die Dauer des Blocks lädt import kern alles neu, daten/<name> kommt aus dateien, wenn es dort steht."""
    ueber = {os.path.normcase(os.path.abspath(os.path.join(DATEN, n))): json.dumps(d, ensure_ascii=False) for n, d in (dateien or {}).items()}
    alt = {n: sys.modules.pop(n) for n in _kern_namen()}; auf = builtins.open; pfade = list(sys.path); arg = sys.argv
    def offen(pfad, modus="r", *a, **k):
        if ueber and isinstance(pfad, (str, os.PathLike)) and "r" in modus:
            x = ueber.get(os.path.normcase(os.path.abspath(os.fspath(pfad))))
            if x is not None: return io.BytesIO(x.encode("utf-8")) if "b" in modus else io.StringIO(x)
        return auf(pfad, modus, *a, **k)
    wurzel = os.path.dirname(DATEN)
    try:
        if wurzel not in sys.path: sys.path.insert(0, wurzel)
        builtins.open = offen; yield
    finally:
        builtins.open = auf; sys.path[:] = pfade; sys.argv = arg
        for n in _kern_namen(): del sys.modules[n]
        sys.modules.update(alt)

_GRUND = [None]
def grunddaten():
    """Startdaten 2015, wie sie der Rechenkern beim Laden hat, dazu die berechneten Beziehungswerte und die Eichung. Einmal je Prozess, etwa 5 Sekunden."""
    if _GRUND[0] is None:
        with _zweiter_kern():
            import kern.spiel as SPI
            m = sys.modules; A, V, MM, W = m["abgeleitet"], m["vtest"], m["kern.modell"], m["kern.waehler"]
            import kern.finanzen as FI, kern.kommunal as KM, kern.politiker as PO
            g = {"gesetze": copy.deepcopy(A.G), "mitglieder": dict(FI.MITGLIEDER0), "wunschressort": dict(A.WR_AUSNAHME), "verhaeltnis": dict(MM.VERHAELTNIS), "huerde_rat": KM.HUERDE_RAT, "ansehen": dict(MM.ANSEHEN_EIGNUNG),
                 "typ": dict(A.TYP), "waehler": {x: copy.deepcopy(W.M.D[x]) for x in ("spannen", "gewichte", "anteile")}, "sperr_werte": list(A.SPERR_WERTE), "ressorts": list(A.RESSORTS)}
            s = SPI.neues_spiel(0)
            g["rat"] = set(PO.rat(s)); g["bw"] = {(a, b): float(v) for (a, b), v in V.BW.items()}; g["fraktion"] = dict(PO.FRAKTION_DER_PARTEI); g["wunschressorts"] = {}
            for p in A.POS:
                try: g["wunschressorts"][p] = list(A.wunschressorts(p)[0])
                except Exception: g["wunschressorts"][p] = []
            import kern.wahlkampf as WK
            g["eichung"] = {n: copy.deepcopy(getattr(W, n)) for n in ("ASC_START", "START_VERSATZ", "PARTEI_ASC", "AMT_START", "AMT_KNAPP_START", "REG_START", "ZIEL_2015")}
        _GRUND[0] = g
    return _GRUND[0]

# ---------------------------------------------------------------- Szenario
def neu(name): return {"kennung": KENNUNG, "version": VERSION, "name": name, "basis": BASIS, "aenderungen": {}}

def _basis():
    """Werte von 2015 in der Form des Editors."""
    d = _json("daten.json"); g = grunddaten(); m = g["waehler"]; pol = _json("politiker_2015.json"); b = {}
    chef = {}
    for p in pol:
        if ("Chef" in p["posten"] or "Ministerpräsident" in p["posten"]) and p["partei"]: chef[p["partei"]] = p["name"]
    b["parteien"] = {p: {"position": {a: d["POS"][p][a] for a in ACHSEN}, "stufen": {a: d["ST"][p].get(a, 1) for a in ACHSEN}, "typ": g["typ"][p], "chef": chef.get(p), "zielmilieus": list(d["ZIEL"][p]),
                         "mitglieder": g["mitglieder"].get(p, 100), "wunschressort": g["wunschressort"].get(p), "rat": p in g["rat"], "name": None} for p in d["PARTEIEN"]}
    b["politiker"] = {p["name"]: {"partei": p["partei"], "jahrgang": p["jahrgang"], "milieu": p["milieu"], "anteil": p["anteil"], "typ": p["typ"], "heimat": p["heimat"], "bek": p["bek"],
                                  "bel": g["ansehen"].get(p["name"], p["bel"]), "position": {a: p["pos"][a] for a in ACHSEN}, "name": None} for p in pol if "Ruhestand" not in p["name"]}
    b["milieus"] = {x: {"spannen": {a: list(m["spannen"][x][a][:2]) for a in ACHSEN}, "gewichte": {a: m["gewichte"][x][a] for a in ACHSEN}, "anteile": {a: m["anteile"][x][a] for a in ANTEILE},
                        "kerninteressen": [[k, r] for k, (ms, r) in d["KI_MIL"].items() if x in ms]} for x in d["MIL"]}
    b["gesetze"] = {}
    for k, e in g["gesetze"].items():
        ax = next(iter(e["achsen"].values()), None)
        if k == "Sperrklausel": continue
        b["gesetze"][k] = {"stufe": ax["start"] if ax and not ax["betrag"] else 0, "ressort": e["ressort"], "art": "auswahl" if ax and not ax["betrag"] else "ja_nein" if k == "Berufsarmee" else "betrag",
                           "stufen": len(ax["opts"]) if ax and not ax["betrag"] else None}
    b["gesetze"]["Berufsarmee"].update(stufe=1, stufen=2)   # 0 ja, 1 nein wie bei den übrigen
    ml = d["MIL"]; b["beziehungen"] = {"milieus": {f"{x}|{y}": g["verhaeltnis"][(x, y)] for x in ml for y in ml if x != y}, "parteien": {}}
    b["sperrklausel"] = {"knesset": g["gesetze"]["Sperrklausel"]["achsen"]["F"]["start"], "stadtraete": g["huerde_rat"]}
    return b
_BASIS = [None]
def basis():
    if _BASIS[0] is None: _BASIS[0] = _basis()
    return copy.deepcopy(_BASIS[0])

def _mischen(b, ae):
    for k, v in (ae or {}).items():
        if isinstance(v, dict) and isinstance(b.get(k), dict): _mischen(b[k], v)
        else: b[k] = copy.deepcopy(v)
    return b
def daten(sz=None):
    """Alle Werte des Szenarios, dazu unter berechnet, was der Editor nur anzeigt (Beziehungswert ohne Ausnahme, abgeleitete Wunschressorts)."""
    b = _mischen(basis(), (sz or {}).get("aenderungen")); g = grunddaten(); fr = g["fraktion"]
    b["berechnet"] = {"beziehungen": {f"{p}|{q}": round(g["bw"][(fr[p], fr[q])]) for p in b["parteien"] for q in b["parteien"] if p != q and fr.get(p) != fr.get(q) and (fr.get(p), fr.get(q)) in g["bw"]},
                      "wunschressorts": g["wunschressorts"]}
    return b
def auswahl():
    """Mögliche Werte der Auswahlfelder, interne Namen."""
    b = basis(); return {"achsen": list(ACHSEN), "stufen": dict(STUFEN), "parteitypen": list(PARTEITYPEN), "politikertypen": list(POLITIKERTYPEN), "anteile": dict(ANTEILE), "heimat": list(HEIMAT), "milieus": list(b["milieus"]),
                         "parteien": list(b["parteien"]), "ressorts": grunddaten()["ressorts"], "kerninteressen": {k: r for k, (_, r) in _json("daten.json")["KI_MIL"].items()}, "sperrklausel": grunddaten()["sperr_werte"]}

# ---------------------------------------------------------------- prüfen
def _zahl(x, lo, hi, ganz=False):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x or (ganz and int(x) != x): return "keine_zahl"
    return "zu_klein" if x < lo else "zu_gross" if x > hi else None
def _aus(x, werte): return None if x in werte else "auswahl"
def _name(x): return "leer" if not isinstance(x, str) or not x.strip() else "zu_lang" if len(x) > 40 else None
def _feld(b, bereich, k, feld, x):
    """Prüft einen einzelnen Wert. Rückgabe Kürzel oder None."""
    t = feld.split(".")
    if bereich == "parteien":
        if t[0] == "position" and len(t) == 2 and t[1] in ACHSEN: return _zahl(x, -100, 100)
        if t[0] == "stufen" and len(t) == 2 and t[1] in ACHSEN: return _aus(x, STUFEN)
        if feld == "typ": return _aus(x, PARTEITYPEN)
        if feld == "chef": return "unbekannt" if x not in b["politiker"] else None if b["politiker"][x]["partei"] == k else "chef_fehlt"
        if feld == "zielmilieus": return "auswahl" if not isinstance(x, list) or any(m not in b["milieus"] for m in x) or len(set(x)) != len(x) else "leer" if not x else None
        if feld == "mitglieder": return _zahl(x, 100, 1000000, True)   # 100 Gründer braucht jede Partei
        if feld == "wunschressort": return _aus(x, [None] + grunddaten()["ressorts"])
        if feld == "rat": return _aus(x, (True, False))
        if feld == "name": return None if x is None else _name(x)
    if bereich == "politiker":
        if t[0] == "position" and len(t) == 2 and t[1] in ACHSEN: return _zahl(x, -100, 100)
        if feld == "partei": return _aus(x, [None] + list(b["parteien"]))
        if feld == "jahrgang": return _zahl(x, 1915, 1994, True)   # mindestens 21 Jahre alt
        if feld == "milieu": return _aus(x, b["milieus"])
        if feld == "anteil": return _aus(x, ANTEILE.values())
        if feld == "typ": return _aus(x, POLITIKERTYPEN)
        if feld == "heimat": return _aus(x, HEIMAT)
        if feld in ("bek", "bel"): return _zahl(x, 0, 100)
        if feld == "name": return None if x is None else _name(x)
    if bereich == "milieus":
        if t[0] == "spannen" and len(t) == 2 and t[1] in ACHSEN: return "keine_zahl" if not isinstance(x, list) or len(x) != 2 else _zahl(x[0], -100, 100) or _zahl(x[1], -100, 100) or ("spanne" if x[0] >= x[1] else None)
        if t[0] == "gewichte" and len(t) == 2 and t[1] in ACHSEN: return _zahl(x, 0, 100)
        if t[0] == "anteile" and len(t) == 2 and t[1] in ANTEILE: return _zahl(x, 0, 1)
        if feld == "kerninteressen":
            ki = {g: r for g, (_, r) in _json("daten.json")["KI_MIL"].items()}
            if not isinstance(x, list) or any(not isinstance(y, (list, tuple)) or len(y) != 2 or y[0] not in ki for y in x) or len({y[0] for y in x}) != len(x): return "auswahl"
            return "zu_viele_kerninteressen" if len(x) > max(3, len(_BASIS[0]["milieus"][k]["kerninteressen"])) else "richtung_vergeben" if any(ki[g] != r for g, r in x) else None
    if bereich == "gesetze" and feld == "stufe":
        e = b["gesetze"][k]; return _zahl(x, 0, e["stufen"] - 1, True) if e["stufen"] else _zahl(x, -9, 10, True)   # Betrag 10 bis 200 % von 2015
    if bereich == "beziehungen":
        if k == "milieus" and feld in b["beziehungen"]["milieus"]: return _aus(x, (-2, -1, 0, 1, 2))
        if k == "parteien":
            t = feld.split("|"); return "unbekannt" if len(t) != 2 or t[0] == t[1] or any(p not in b["parteien"] for p in t) else None if x is None else _zahl(x, -100, 100)
    if bereich == "sperrklausel":
        if k == "knesset": return _zahl(x, 0, 4, True)
        if k == "stadtraete": return _zahl(x, 0, 1.5)
    return "unbekannt"

def _setzen(ae, bereich, k, feld, x):
    if bereich == "sperrklausel": ae.setdefault(bereich, {})[k] = x; return
    d = ae.setdefault(bereich, {}).setdefault(k, {}); t = [feld] if bereich == "beziehungen" else feld.split(".")
    for y in t[:-1]: d = d.setdefault(y, {})
    d[t[-1]] = x
def aendern(sz, bereich, schluessel, feld, wert):
    """Trägt einen Wert ein, wenn er für sich gültig ist. Felder mit Achse oder Anteil mit Punkt, etwa position.S, anteile.prag. Bei
    beziehungen ist schluessel milieus oder parteien und feld „A|B“, bei sperrklausel ist schluessel knesset oder stadtraete, feld leer.
    Was erst zusammen stimmen muss (Summen, Chef und Partei), meldet pruefen."""
    b = daten(sz)
    if bereich not in ("parteien", "politiker", "milieus", "gesetze", "beziehungen", "sperrklausel") or (bereich != "sperrklausel" and schluessel not in b[bereich]) or (bereich == "sperrklausel" and schluessel not in b[bereich]): return {"ok": False, "grund": "unbekannt"}
    g = _feld(b, bereich, schluessel, feld or "", wert)
    if g and g != "chef_fehlt": return {"ok": False, "grund": g}
    _setzen(sz["aenderungen"], bereich, schluessel, feld, copy.deepcopy(wert))
    return {"ok": True, "grund": None}

def aus_pfaden(name, pfade):
    """Szenario aus dem Dict der Oberfläche (oberflaeche/web/seiten/editor.js), Pfad -> Wert, etwa „gesetz/Sperrklausel“: 2. Rückgabe
    (Szenario, Probleme). Probleme haben die Form von pruefen, dazu den Pfad."""
    sz = neu(name); out = []; b = basis(); um = _umgedreht(); nr = lambda x: int(float(x)) if isinstance(x, str) and re.fullmatch(r"-?\d+(\.0+)?", x.strip()) else x
    from .kommunal import NAME
    sammeln = {}   # was aus mehreren Feldern besteht
    def setze(pfad, *a):
        r = aendern(sz, *a)
        if not r["ok"]: out.append({"bereich": a[0], "schluessel": a[1], "feld": a[2], "grund": r["grund"], "pfad": pfad})
    for pfad, x in (pfade or {}).items():
        t = pfad.split("/"); art = t[0]; k = t[1] if len(t) > 1 else ""; f = t[2] if len(t) > 2 else ""; a = t[3] if len(t) > 3 else ""
        if art == "gesetz":
            if k == "Sperrklausel": setze(pfad, "sperrklausel", "knesset", "", nr(x))
            else: setze(pfad, "gesetze", k, "stufe", {0: 1, 1: 0}.get(nr(x), x) if k == "Berufsarmee" else nr(x))   # die Seite zählt nein 0, ja 1
        elif art == "rat" and k == "huerde": x = nr(x); setze(pfad, "sperrklausel", "stadtraete", "", x / 100 if isinstance(x, (int, float)) else x)
        elif art == "rel": setze(pfad, "beziehungen", "milieus", f"{k}|{f}", nr(x))
        elif art == "beziehung": setze(pfad, "beziehungen", "parteien", f"{k}|{f}", nr(x))
        elif art == "partei" and k in b["parteien"]:
            if f in ("typ", "chef"): setze(pfad, "parteien", k, f, x)
            elif f == "mitglieder": setze(pfad, "parteien", k, f, nr(x))
            elif f == "pos": setze(pfad, "parteien", k, "position." + a, nr(x))
            elif f == "stufe": setze(pfad, "parteien", k, "stufen." + a, nr(x))
            elif f == "wunsch0": setze(pfad, "parteien", k, "wunschressort", x or None)
            elif f == "wunsch1":
                if x: out.append({"bereich": "parteien", "schluessel": k, "feld": "wunschressort", "grund": "nur_ein_wunschressort", "pfad": pfad})
            elif f in ("ziel0", "ziel1"): sammeln.setdefault(("ziel", k), {})[int(f[-1])] = (x, pfad)
            else: out.append({"bereich": "parteien", "schluessel": k, "feld": f, "grund": "unbekannt", "pfad": pfad})
        elif art == "politiker" and k in b["politiker"]:
            if f == "pos": setze(pfad, "politiker", k, "position." + a, nr(x))
            else: setze(pfad, "politiker", k, f, NAME.get(x, x) if f == "heimat" else (x or None) if f == "partei" else nr(x) if f in ("jahrgang", "bek", "bel") else x)
        elif art == "milieu" and k in b["milieus"]:
            if f in ("von", "bis") and a in ACHSEN: sammeln.setdefault(("spanne", k, a), {})[f] = (nr(x), pfad)
            elif f == "gewicht": setze(pfad, "milieus", k, "gewichte." + a, nr(x))
            elif f == "anteil": x = nr(x); x = float(x) if isinstance(x, str) and re.fullmatch(r"\d+\.\d+", x) else x; setze(pfad, "milieus", k, "anteile." + a, x / 100 if isinstance(x, (int, float)) else x)
            elif f == "ki": sammeln.setdefault(("ki", k), {})[a] = (nr(x), pfad)
            else: out.append({"bereich": "milieus", "schluessel": k, "feld": f, "grund": "unbekannt", "pfad": pfad})
        else: out.append({"bereich": art, "schluessel": k, "feld": f, "grund": "unbekannt", "pfad": pfad})
    for s_, d in sammeln.items():
        pfad = next(iter(d.values()))[1]
        if s_[0] == "ziel":
            z = (b["parteien"][s_[1]]["zielmilieus"] + ["", ""])[:max(2, len(b["parteien"][s_[1]]["zielmilieus"]))]
            for i, (x, _) in d.items(): z[i] = x
            setze(pfad, "parteien", s_[1], "zielmilieus", [x for x in z if x])
        elif s_[0] == "spanne":
            v = list(b["milieus"][s_[1]]["spannen"][s_[2]])
            for f, (x, _) in d.items(): v[f == "bis"] = x
            setze(pfad, "milieus", s_[1], "spannen." + s_[2], v)
        else:   # die Seite zeigt die Richtung auf der Stufenleiter, das Szenario merkt sich dafür und dagegen wie das Konzept
            l = [y for y in b["milieus"][s_[1]]["kerninteressen"] if y[0] not in d] + [[g, -x if g in um else x] for g, (x, _) in d.items() if x]
            setze(pfad, "milieus", s_[1], "kerninteressen", l)
    return sz, out
def _umgedreht():
    from . import regierung   # lädt kern/vt
    return sys.modules["abgeleitet"].KI_UMGEDREHT
def sichern_pfade(pfade, ordner, name="Eigenes Szenario"):
    """Für den Knopf Speichern im Editor, {"ok", "grund", "pfad", "probleme"}. Legt nur ein spielbares Szenario ab."""
    sz, pr = aus_pfaden(name, pfade)
    pr = pr or pruefen(sz)
    if pr: return {"ok": False, "grund": pr[0]["grund"], "pfad": None, "probleme": pr}
    try: return {"ok": True, "grund": None, "pfad": ablegen(sz, ordner), "probleme": []}
    except SzenarioFehler as e: return {"ok": False, "grund": e.grund, "pfad": None, "probleme": []}

def pruefen(sz):
    """Alle Probleme, [{bereich, schluessel, feld, grund}]. Leer heißt, das Szenario ist spielbar."""
    out = []; ae = sz.get("aenderungen")
    def mel(b_, k, f, g): out.append({"bereich": b_, "schluessel": k, "feld": f, "grund": g})
    if not isinstance(ae, dict): return [{"bereich": "", "schluessel": "", "feld": "", "grund": "kaputt"}]
    b0 = basis()
    for ber, d in ae.items():
        if ber not in b0 or not isinstance(d, dict): mel(ber, "", "", "unbekannt"); continue
        for k, f in d.items():
            if k not in b0[ber]: mel(ber, k, "", "unbekannt")
            elif ber != "sperrklausel" and not isinstance(f, dict): mel(ber, k, "", "kaputt")
    if out: return out
    try: b = _mischen(basis(), ae)
    except Exception: return [{"bereich": "", "schluessel": "", "feld": "", "grund": "kaputt"}]
    for ber, d in ae.items():
        for k, f in d.items():
            if ber == "sperrklausel": g = _feld(b, ber, k, "", f); g and mel(ber, k, "", g); continue
            for x, w in f.items():
                if isinstance(w, dict) and ber != "beziehungen":
                    for y, v in w.items(): g = _feld(b, ber, k, f"{x}.{y}", v); g and mel(ber, k, f"{x}.{y}", g)
                else: g = _feld(b, ber, k, x, w); g and mel(ber, k, x, g)
    if out: return out
    for p, e in b["parteien"].items():
        if e["stufen"] != b0["parteien"][p]["stufen"] and 3 not in e["stufen"].values(): mel("parteien", p, "stufen", "keine_kernachse")
        if (e["typ"], e["zielmilieus"]) != (b0["parteien"][p]["typ"], b0["parteien"][p]["zielmilieus"]):
            if len(e["zielmilieus"]) > (2 if e["typ"] in ("Programm", "Klientel") else 4): mel("parteien", p, "zielmilieus", "zu_viele_milieus")
            if e["typ"] == "Brücke":
                from .parteien import bruecke
                w_ = bruecke(e["zielmilieus"], lambda x, y: b["beziehungen"]["milieus"][f"{x}|{y}"])
                if w_: mel("parteien", p, "zielmilieus", w_)
        if not any(q["partei"] == p for q in b["politiker"].values()): mel("parteien", p, "", "partei_leer")
        elif e["chef"] and b["politiker"][e["chef"]]["partei"] != p: mel("parteien", p, "chef", "chef_fehlt")
    from . import anzeige as AZ
    for ber, echt in (("politiker", AZ.PERSONEN), ("parteien", {k: v["name"] for k, v in AZ.PARTEIEN.items()})):
        namen = {}
        for k, e in b[ber].items(): namen.setdefault(e.get("name") or echt.get(k, k), []).append(k)
        for l in namen.values():
            if len(l) > 1:
                for k in l:
                    if b[ber][k].get("name"): mel(ber, k, "name", "doppelt")
    for m, e in b["milieus"].items():
        if m not in ae.get("milieus", {}): continue
        if abs(sum(e["gewichte"].values()) - sum(b0["milieus"][m]["gewichte"].values())) > 0.01: mel("milieus", m, "gewichte", "summe_100")
        if abs(sum(e["anteile"].values()) - sum(b0["milieus"][m]["anteile"].values())) > 0.001: mel("milieus", m, "anteile", "summe_anteile")
    for g in auswahl()["kerninteressen"]:
        if not any(g == x[0] for e in b["milieus"].values() for x in e["kerninteressen"]): mel("milieus", "", g, "ohne_milieu")
    return out

# ---------------------------------------------------------------- Dateien
def _pfad(ordner, name): return os.path.join(ordner, (re.sub(r"[^\w\- ]+", "", name, flags=re.U).strip() or "Szenario") + ENDUNG)
def ablegen(sz, ordner):
    """Schreibt das Szenario in den Ordner der Spielerdateien und gibt den Pfad zurück. Auch ein noch nicht spielbares lässt sich ablegen."""
    n = _name(sz.get("name"))
    if n: raise SzenarioFehler(n)
    if sz["name"].strip().lower() in (BASIS, "szenario " + BASIS) or os.path.abspath(ordner) == os.path.abspath(DATEN): raise SzenarioFehler("geschuetzt")
    x = {k: sz[k] for k in ("kennung", "version", "name", "basis", "aenderungen")}; x["geaendert_am"] = datetime.datetime.now().replace(microsecond=0).isoformat(); p = _pfad(ordner, sz["name"]); tmp = None
    try:
        os.makedirs(ordner, exist_ok=True); h, tmp = tempfile.mkstemp(prefix=".kt_", dir=ordner)
        with os.fdopen(h, "w", encoding="utf-8") as f: json.dump(x, f, ensure_ascii=False, indent=1)
        os.replace(tmp, p); tmp = None
    except OSError as e: raise SzenarioFehler("schreiben") from e
    finally:
        if tmp and os.path.exists(tmp): os.unlink(tmp)
    return p
def lesen(pfad):
    if not os.path.isfile(pfad): raise SzenarioFehler("fehlt")
    try:
        if os.path.getsize(pfad) > 1 << 22: raise ValueError
        with open(pfad, encoding="utf-8") as f: x = json.load(f)
        if x.get("kennung") != KENNUNG or not isinstance(x.get("aenderungen"), dict) or not isinstance(x.get("name"), str) or not isinstance(x.get("version"), int): raise ValueError
    except (ValueError, OSError, AttributeError) as e: raise SzenarioFehler("kaputt") from e
    if x["version"] > VERSION: raise SzenarioFehler("zu_neu")
    return {k: x.get(k) for k in ("kennung", "version", "name", "basis", "aenderungen")}
def liste(ordner):
    """[{pfad, name, geaendert_am, fehler}], das Szenario 2015 steht immer zuerst und hat keinen Pfad."""
    r = [{"pfad": None, "name": BASIS, "geaendert_am": None, "fehler": None}]
    for n in sorted(os.listdir(ordner)) if os.path.isdir(ordner) else []:
        if not n.endswith(ENDUNG): continue
        p = os.path.join(ordner, n)
        try:
            x = lesen(p)
            with open(p, encoding="utf-8") as f: r.append({"pfad": p, "name": x["name"], "geaendert_am": json.load(f).get("geaendert_am"), "fehler": None})
        except SzenarioFehler as e: r.append({"pfad": p, "name": n[:-len(ENDUNG)], "geaendert_am": None, "fehler": e.grund})
    return r
def loeschen(pfad):
    if not str(pfad).endswith(ENDUNG): raise SzenarioFehler("kaputt")
    if not os.path.isfile(pfad): raise SzenarioFehler("fehlt")
    os.unlink(pfad)

# ---------------------------------------------------------------- anwenden
def _dateien(sz):
    """Die Startdateien mit den Änderungen."""
    ae = sz["aenderungen"]; b0 = basis(); b = _mischen(basis(), ae)
    d = _json("daten.json"); sp = _json("spannen.json"); pol = _json("politiker_2015.json"); per = _json("personen2015.json")
    # Das Wählermodell nimmt daten_2015.json und darüber die Einstellungen der Eichung (einstellungen_ar2.json, A). Was der Editor ändert,
    # kommt deshalb dorthin, sonst überschriebe die Eichung es wieder
    ein = _json("einstellungen_ar2.json"); m = ein["A"]
    for p, e in (ae.get("parteien") or {}).items():
        for a, x in (e.get("position") or {}).items(): d["POS"][p][a] = float(x); m[f"positionen/{p}/{a}"] = float(x)
        for a, x in (e.get("stufen") or {}).items(): d["ST"][p][a] = x
        if "typ" in e: d["TYP"][p] = e["typ"]
        if "zielmilieus" in e: d["ZIEL"][p] = list(e["zielmilieus"])
    # Politiker, in beiden Tabellen
    zeile = {x[1]: x for x in per}; leute = {p["name"]: p for p in pol}
    for n, e in (ae.get("politiker") or {}).items():
        p = leute[n]; z = zeile.get(n); w = b["politiker"][n]
        for f in ("partei", "jahrgang", "milieu", "anteil", "typ", "heimat", "bek", "bel"):
            if f in e: p[f] = e[f]
        for a, x in (e.get("position") or {}).items(): p["pos"][a] = float(x)
        if z:
            z[0] = w["partei"]; z[4] = w["heimat"]; z[5] = w["jahrgang"]; z[6] = f"{w['typ']}, {w['anteil']}, {p['nachtragend']}"; z[7] = w["bek"]
            if "bel" in e: z[8] = e["bel"]
            if "milieu" in e: z[3] = _KURZ.get(e["milieu"], e["milieu"])
    for p, e in b["parteien"].items():
        alt = b0["parteien"][p]["chef"]; neu_ = e["chef"]
        if neu_ and neu_ != alt:
            x, y = leute.get(alt), leute[neu_]
            if x is not None and x["posten"].split(",")[0] in ("Ministerpräsident", "Oppositionsführer"): x["posten"], y["posten"] = y["posten"], x["posten"]
            else:
                if x is not None: x["posten"] = re.sub(r",? ?Chef(in)?$", "", x["posten"]) or "kein"
                y["posten"] = "Chef" if y["posten"] == "kein" else y["posten"] + ", Chef"
            for q in (x, y):
                if q is not None and q["name"] in zeile: zeile[q["name"]][2] = q["posten"]
        if neu_ and p in d["CHEFS"]: q = leute[neu_]; d["CHEFS"][p] = {**d["CHEFS"][p], "typ": q["typ"], "anteil": q["anteil"], "nachtragend": q["nachtragend"], "name": q["name"]}
    for x, e in (ae.get("milieus") or {}).items():
        for a, v in (e.get("spannen") or {}).items(): m[f"spannen/{x}/{a}"] = [float(v[0]), float(v[1])]; sp[x][a][:2] = [float(v[0]), float(v[1])]
        if "gewichte" in e: m[f"gewichte/{x}"] = {a: float(v) for a, v in b["milieus"][x]["gewichte"].items()}
        for a, v in (e.get("gewichte") or {}).items(): sp[x][a][2] = 1.0 if v >= 30 else 0.5 if v >= 20 else 0.0
        if "anteile" in e: m[f"anteile/{x}"] = {**grunddaten()["waehler"]["anteile"][x], **{a: float(v) for a, v in b["milieus"][x]["anteile"].items()}}
        if "kerninteressen" in e:
            alt = {k for k, _ in b0["milieus"][x]["kerninteressen"]}; neu_ = {k for k, _ in e["kerninteressen"]}
            for g in alt ^ neu_:
                orte = [d["KI_MIL"][g][0]] + [k["milieus"] for k in m["kerninteressen"] if k["gesetz"] == _KI_MODELL.get(g, g)]
                for l in orte:
                    if g in neu_ and x not in l: l.append(x)
                    if g not in neu_ and x in l: l.remove(x)
    for k, v in ((ae.get("beziehungen") or {}).get("milieus") or {}).items(): x, y = k.split("|"); d["REL"][x][y] = float(v)
    return {"daten.json": d, "einstellungen_ar2.json": ein, "spannen.json": sp, "politiker_2015.json": pol, "personen2015.json": per}

def _vorher(sz):
    """Werte, die im Code stehen, im zweiten Kern vor dem Start setzen. Dazu die Eichung von 2015."""
    ae = sz["aenderungen"]; m = sys.modules; A, MM, W = m["abgeleitet"], m["kern.modell"], m["kern.waehler"]
    import kern.finanzen as FI, kern.kommunal as KM, kern.wahlkampf as WK
    for p, e in (ae.get("parteien") or {}).items():
        if "zielmilieus" in e: MM.ZIELMILIEUS[p] = list(e["zielmilieus"])
        if "typ" in e: A.TYP[p] = e["typ"]; (MM.KLIENTEL.add if e["typ"] == "Klientel" else MM.KLIENTEL.discard)(p)
        if "mitglieder" in e: FI.MITGLIEDER0[p] = e["mitglieder"]
        if "wunschressort" in e: A.WR_AUSNAHME.pop(p, None); e["wunschressort"] and A.WR_AUSNAHME.__setitem__(p, e["wunschressort"])
    A.wr_leeren()
    for n, e in (ae.get("politiker") or {}).items():
        if "bel" in e and n in MM.ANSEHEN_EIGNUNG: MM.ANSEHEN_EIGNUNG[n] = e["bel"]
    for k, v in ((ae.get("beziehungen") or {}).get("milieus") or {}).items(): MM.VERHAELTNIS[tuple(k.split("|"))] = v
    if "stadtraete" in (ae.get("sperrklausel") or {}): KM.HUERDE_RAT = float(ae["sperrklausel"]["stadtraete"])
    for n, v in grunddaten()["eichung"].items():
        x = getattr(W, n); v = copy.deepcopy(v)
        if isinstance(x, dict) and isinstance(v, dict): x.clear(); x.update(v)
        elif isinstance(x, list) and isinstance(v, list): x[:] = v
        else: setattr(W, n, v)
    WK.KALIBRIERT[0] = True

def _nachher(sz, s):
    """Änderungen am fertigen Start. Gesetze und Sperrklausel weichen vom Stand 2015 ab, auf den das Land geeicht ist, ihre Wirkung aufs Land
    entfaltet sich deshalb erst im Spiel."""
    ae = sz["aenderungen"]; m = sys.modules; A, V = m["abgeleitet"], m["vtest"]
    import kern.gesetze as GZ, kern.politiker as PO, kern.gedaechtnis as GD, kern.sitze as SZ
    for g, e in (ae.get("gesetze") or {}).items():
        x = e.get("stufe")
        if x is None: continue
        if g == "Berufsarmee": s.erledigt[g] = 1 if x == 0 else -1; continue
        ax = A.G[g]["achsen"]
        if not ax: s.erledigt[g] = x; continue
        for a, y in ax.items():
            if y["betrag"]: y.setdefault("start0", y["start"]); y["n"] = 0; y["start"] = GZ.betrag_nach(g, a, y, x); y["n"] = x
            else: y["start"] = int(x)
    k = (ae.get("sperrklausel") or {}).get("knesset")
    if k is not None:
        A.G["Sperrklausel"]["achsen"]["F"]["start"] = int(k); SZ.HUERDE = A.SPERR_WERTE[int(k)]
        if "block3" in m: m["block3"].HUERDE = SZ.HUERDE * 100
    rat = set(PO.rat(s)); neu_ = set(rat)
    for p, e in (ae.get("parteien") or {}).items():
        if "rat" in e: (neu_.add if e["rat"] else neu_.discard)(p)
    if neu_ != rat: s.rat = neu_; PO.rat(s)
    # Ausnahme vom berechneten Beziehungswert. Der Abstand zum berechneten Wert steht im Gedächtnis der Parteien (Vorschlag, dort stehen auch
    # die Ereignisse vor 2015) und klingt wie dieses mit einer Halbwertszeit von 2 Jahren ab
    for k, v in sorted(((ae.get("beziehungen") or {}).get("parteien") or {}).items()):
        if v is None: continue
        p, q = k.split("|"); f, g = PO.FRAKTION_DER_PARTEI.get(p), PO.FRAKTION_DER_PARTEI.get(q)
        if f and g and f != g: GD.aendern(s, f, g, float(v) - float(V.BW.get((f, g), 0.0)))
    namen = {"personen": {n: e["name"].strip() for n, e in (ae.get("politiker") or {}).items() if e.get("name")}, "parteien": {n: e["name"].strip() for n, e in (ae.get("parteien") or {}).items() if e.get("name")}}
    s.szenario = sz["name"]; s.namen_szenario = namen

def starten(sz, bauen):
    """Baut im zweiten Kern ein Spiel und holt es in den laufenden. bauen() läuft dort, gibt die Partie zurück und muss alles aus kern selbst
    importieren. Das laufende Spiel wird erst ersetzt, wenn alles geklappt hat."""
    from . import speichern as SP
    pr = pruefen(sz)
    if pr: raise SzenarioFehler("nicht_spielbar", pr)
    grunddaten(); d = _dateien(sz)
    with _zweiter_kern(d):
        import kern.spiel, kern.speichern as SP2
        SP2._ERLAUBTE_KLASSEN.update(SP._ERLAUBTE_KLASSEN); SP2.module(); _vorher(sz)
        # Partie.neu stellt vor dem Start alles auf den Stand des Ladens zurück und ruft danach VORBEREITEN (Teil 1), dort noch einmal
        try: from kern.api import VORBEREITEN
        except ImportError: pass
        else: VORBEREITEN.append(lambda: _vorher(sz))
        partie = bauen(); _nachher(sz, partie.s); b = SP2.merken(partie)
    return SP.zurueck(b)

def neue_partie(sz, startwert, spieler, optionen=None):
    """Neues Spiel mit kern/api.py (Teil 1). Ohne sz oder mit dem unveränderten Szenario einfach Partie.neu."""
    if not sz or not sz.get("aenderungen"):
        from . import speichern as SP; SP.frisch()
        from .api import Partie
        return Partie.neu(startwert, spieler, optionen)
    def bauen():
        from kern.api import Partie
        return Partie.neu(startwert, spieler, optionen)
    return starten(sz, bauen)
