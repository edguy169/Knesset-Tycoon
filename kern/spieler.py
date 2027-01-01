"""Menschen im Spiel. Wer eine Partei führt, welche Fragen offen sind und wie die Wochenrechnung auf eine Antwort wartet.

Ohne Spieler ist MENSCHEN leer, jede Abfrage hier sagt dann nein, und der Kern rechnet wie vorher.

Zwei Arten von Fragen.
frage_spaeter  legt die Frage in s.fragen, der Spieler beantwortet sie in seinem nächsten Zug. Die Woche rechnet weiter, die Folge
               kommt erst mit der Antwort (kern/aktionen, FOLGEN). So laufen Herausforderung, Bewerbung, Nominierung, Zustimmung, Angebote.
frage_jetzt    für Stellen, an denen die Rechnung ohne die Antwort nicht weiterkann (Regierungsbildung, Ereignis Listen, eigene Runde,
               Angriff). Fehlt die Antwort, bricht FrageOffen den Schritt ab, api.Partie stellt den Stand vor dem Schritt wieder her und
               legt dem Spieler die Frage vor. Danach rechnet der Schritt von vorn mit den gemerkten Antworten. Weil der Zufall mit
               zurückgestellt wird, kommt die Rechnung an dieselbe Stelle und geht dort weiter. Von außen steht die Frage damit vor der
               Rechnung, im Spielstand liegen nur die Antworten, keine angefangene Rechnung."""
import datetime

MENSCHEN = {}   # Partei -> Nummer des Spielers. Die Wahrheit steht in s.menschen, setzen() gleicht ab

class FrageOffen(BaseException):
    """Trägt die Frage nach oben. BaseException, weil der Kern an vielen Stellen except Exception benutzt."""
    def __init__(self, frage): super().__init__(frage.get("art")); self.frage = frage

_LAUF = {"an": False, "antworten": [], "i": 0}   # gemerkte Antworten für den laufenden Schritt

def setzen(s):
    MENSCHEN.clear(); MENSCHEN.update(getattr(s, "menschen", None) or {})
    if MENSCHEN:
        from . import finanzen; finanzen._S[0] = s   # Mitglieder des laufenden Spiels, sonst gälte bis zum ersten Wochenwechsel eine Ersatzaufteilung (politiker.mitglieder_milieu)

def ist(partei): return partei in MENSCHEN
def nummer(partei): return MENSCHEN.get(partei)
def alle(): return list(MENSCHEN)

_VT = [None]
def _V():
    if _VT[0] is None: from .regierung import _V as V; _VT[0] = V   # einmal geholt, die Funktion läuft sehr oft
    return _VT[0]
def mitglieder(f):
    V = _V(); return V.MITGLIEDER.get(f) or [V.HAUPT.get(f)]
def in_fraktion(f):
    """Parteien von Menschen in der Fraktion f, die größte zuerst."""
    if not MENSCHEN: return []
    V = _V(); ps = [p for p in mitglieder(f) if p in MENSCHEN]
    return sorted(ps, key=lambda p: (p != V.HAUPT.get(f), -(V.MITGLIED_SITZE.get(p) or 0)))
def fuehrt(f):
    """Partei des Menschen, der die Fraktion f führt (ihr Kopf), sonst None."""
    if not MENSCHEN: return None
    p = _V().HAUPT.get(f); return p if p in MENSCHEN else None
def fraktion(partei):
    from .politiker import FRAKTION_DER_PARTEI; return FRAKTION_DER_PARTEI.get(partei)

def planer(s, ps):
    """Wer den Wahlkampf einer Liste plant (Doc Wahlkampf gemeinsamer Listen). Ist ein Spieler auf der Liste, er, sind es mehrere, der
    mit der größeren Partei, sonst die Partei an der Spitze."""
    m = [p for p in ps if p in MENSCHEN]
    if not m: return ps[0]
    from . import finanzen as FI
    sz = FI.partei_sitze(s); um = getattr(s, "umfrage_partei_sitze", {}) or {}
    return max(m, key=lambda p: (sz.get(p, 0), um.get(p, 0), -MENSCHEN[p]))

# ---- Fragen ----
def _iso(x):
    if isinstance(x, (datetime.date, datetime.datetime)): return x.isoformat()
    if isinstance(x, dict): return {("+".join(map(str, k)) if isinstance(k, tuple) else k): _iso(v) for k, v in x.items()}
    if isinstance(x, (set, frozenset)): return sorted((_iso(v) for v in x), key=str)
    if isinstance(x, (list, tuple)): return [_iso(v) for v in x]
    if type(x).__module__ == "numpy": return x.item() if getattr(x, "ndim", 0) == 0 else x.tolist()
    return x

def frage_jetzt(partei, art, bildschirm, daten, antworten):
    """Antwort des Menschen, der diese Partei führt, als (Antwort, Parameter). Fehlt sie, bricht der Schritt mit FrageOffen ab."""
    L = _LAUF
    from . import einzeln
    if einzeln.AKTIV and einzeln.AKTIV[0]: daten = dict(daten, einzeln=True)   # 144 die Anzeige teilt die Fraktion ebenso
    if L["an"] and L["i"] < len(L["antworten"]):
        a = L["antworten"][L["i"]]
        if a["art"] == art and a["partei"] == partei:
            L["i"] += 1; return a["antwort"], dict(a["parameter"])
        del L["antworten"][L["i"]:]   # die Rechnung ist anders verlaufen, die übrigen Antworten passen nicht mehr
    raise FrageOffen({"id": f"j{len(L['antworten'])}", "art": art, "bildschirm": bildschirm, "partei": partei, "daten": _iso(daten),
                      "antworten": list(antworten), "pflicht": True})

def frage_spaeter(s, partei, art, bildschirm, daten, antworten, pflicht=False, standard=None, wochen=None, schluessel=None, intern=None):
    """Frage in den nächsten Zug legen. standard ist die Antwort, wenn sie bis zum Ablauf (wochen) offen bleibt, intern sind Angaben für
    die Folge, die nicht nach außen gehen. Mit schluessel steht dieselbe Frage nur einmal da."""
    fr = s.__dict__.setdefault("fragen", [])
    if schluessel is not None and any(f.get("schluessel") == schluessel and f["partei"] == partei for f in fr): return None
    s.frage_nr = getattr(s, "frage_nr", 0) + 1
    q = {"id": f"s{s.frage_nr}", "art": art, "bildschirm": bildschirm, "partei": partei, "daten": _iso(daten), "antworten": list(antworten),
         "pflicht": bool(pflicht), "standard": standard, "bis": (s.datum + datetime.timedelta(weeks=wochen)) if wochen else None,
         "schluessel": schluessel, "intern": dict(intern or {}), "vom": s.datum}
    fr.append(q); return q["id"]

def offene(s, partei): return [f for f in getattr(s, "fragen", []) or [] if f["partei"] == partei]
def frage_weg(s, art, partei=None, schluessel=None):
    """Hinfällige Fragen entfernen."""
    if getattr(s, "fragen", None): s.fragen[:] = [f for f in s.fragen if not (f["art"] == art and (partei is None or f["partei"] == partei) and (schluessel is None or f.get("schluessel") == schluessel))]

def lauf_an(antworten): _LAUF.update(an=True, antworten=antworten, i=0)
def lauf_aus(): _LAUF.update(an=False, antworten=[], i=0)

# ---- Farben (Doc Farben der Partner, Bildschirme, Grundsätze). Nach außen geht nie eine Zahl ----
def farbe_summe(x, ja=0.0):
    """Farbe einer öffentlichen Summe ohne verdeckten Wert (er liegt zwischen −10 und +10). Grün, er sagt sicher ja, gelb, eher ja,
    orange, er verlangt mehr, rot, er lehnt ab, schwarz, rote Linie."""
    if x is None or x <= -900: return "schwarz"
    if x >= ja + 10: return "gruen"
    if x >= ja: return "gelb"
    if x >= -15: return "orange"
    return "rot"
def farbe_chance(p):
    return "gruen" if p >= 0.75 else ("gelb" if p >= 0.5 else ("orange" if p >= 0.2 else ("rot" if p > 0 else "schwarz")))
_FARBE = {"grün": "gruen", "orange": "orange", "rot": "rot", "schwarz": "schwarz", "grau": "gelb"}
def farbe(name): return _FARBE.get(name, name)

def partei_wechseln(s, alt, neu, bleibt=None):
    """Nach Fusion oder Anschluss führt der Spieler die neue Partei (Doc Mehrere Spieler). Waren beide Parteien von Spielern geführt, bleibt
    der mit der Nummer bleibt, der andere fällt weg."""
    m = getattr(s, "menschen", None) or {}
    if alt not in m: return
    if neu in m:
        if bleibt == m[alt]: m[neu] = m[alt]
        s.fragen = [f for f in getattr(s, "fragen", []) if f["partei"] != alt]
    else:
        m[neu] = m[alt]
        for f in getattr(s, "fragen", []):
            if f["partei"] == alt: f["partei"] = neu
    m.pop(alt); setzen(s)
