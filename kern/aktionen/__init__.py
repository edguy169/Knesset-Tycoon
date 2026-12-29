"""Aktionen des Spielers und Folgen seiner Antworten.

Jede Aktion ist ein Eintrag mit drei Teilen. parameter nennt die Eingaben, pruefen sagt, ob sie geht und was sie kostet, ohne etwas zu
ändern, ausfuehren tut es und benutzt dieselben Funktionen des Kerns wie der Computer. Die Module dieses Ordners tragen ihre Aktionen mit
aktion ein und die Folgen der Antworten mit folge_von.

pruefen(s, p, **parameter) gibt None (geht), ein Kürzel (geht nicht) oder ein Dict mit grund, preis, farbe und folgen zurück."""
import contextlib
import datetime, importlib, sys
from . import merken

AKTIONEN = {}   # Name -> Aktion
FOLGEN = {}     # Art der Frage -> Funktion(s, frage, antwort, parameter)
PRUEFER = {}    # Art der Frage -> Funktion(s, frage, antwort, parameter) -> Grund oder None

class Aktion:
    def __init__(self, name, bereich, ausfuehren, pruefen, parameter, grundsatz):
        self.name, self.bereich, self.ausfuehren, self.pruefen, self.parameter, self.grundsatz = name, bereich, ausfuehren, pruefen, parameter, grundsatz

def aktion(name, bereich, pruefen=None, parameter=None, grundsatz=None):
    def w(fn):
        AKTIONEN[name] = Aktion(name, bereich, fn, pruefen, parameter, grundsatz); return fn
    return w
def folge_von(art, pruefen=None):
    def w(fn):
        FOLGEN[art] = fn
        if pruefen: PRUEFER[art] = pruefen
        return fn
    return w

MODULE = ("partei", "wahlkampf", "politiker", "knesset", "regierung", "bildung", "listen", "buendnisse", "stadt")
_GELADEN = [False]
def _laden():
    if _GELADEN[0]: return
    _GELADEN[0] = True
    for m in MODULE:
        try: importlib.import_module(__name__ + "." + m)
        except ModuleNotFoundError as e:
            if e.name != __name__ + "." + m: raise

def liste(bereich=None): _laden(); return [a for a in AKTIONEN.values() if bereich is None or a.bereich == bereich]
def finde(name): _laden(); return AKTIONEN.get(name)

def grundsaetzlich(s, p, a):
    try: return a.grundsatz(s, p) if a.grundsatz else None
    except KeyError: return "nicht_moeglich"
def parameter(s, p, a):
    if a.parameter is None: return {}
    if isinstance(a.parameter, dict): return a.parameter
    from .. import spieler as SP
    return SP._iso(a.parameter(s, p))

class regeln:
    """Die Verhandlungen in kern/vt lesen ihre Schalter aus sys.argv, wie bei der Wochenrechnung (koalition._mit_regeln)."""
    def __enter__(self):
        from .. import regierung, koalition
        self.alt = sys.argv
        if koalition._REGELN_IMMER: sys.argv = ["vtest.py", "1"] + regierung.REGELN
    def __exit__(self, *a): sys.argv = self.alt

def _ergebnis(x):
    d = {"ok": True, "grund": None, "preis": None, "farbe": None, "folgen": {}}
    if isinstance(x, str): d.update(ok=False, grund=x)
    elif isinstance(x, dict):
        d.update(x); d["ok"] = d["grund"] is None
    from .. import spieler as SP
    return SP._iso(d)
def pruefen(s, p, a, par):
    g = grundsaetzlich(s, p, a)
    if g: return _ergebnis(g)
    try:
        with regeln(): return _ergebnis(a.pruefen(s, p, **par) if a.pruefen else None)
    except TypeError as e:
        if "argument" in str(e): return _ergebnis("parameter_ungueltig")
        raise
def ausfuehren(s, p, a, par):
    with regeln(): return a.ausfuehren(s, p, **par)

def antwort_pruefen(s, frage, antwort, par):
    _laden()
    if antwort not in frage["antworten"]: return "antwort_ungueltig"
    f = PRUEFER.get(frage["art"])
    if f is None: return None
    from .. import einzeln
    teilen = einzeln.verhandlung(s) if (frage.get("daten") or {}).get("einzeln") else contextlib.nullcontext()
    with regeln(), teilen: return f(s, frage, antwort, par)
def folge(s, frage, antwort, par):
    """Folge einer Antwort auf eine aufgeschobene Frage. Die Frage ist damit erledigt."""
    _laden()
    if getattr(s, "fragen", None): s.fragen[:] = [x for x in s.fragen if x["id"] != frage["id"]]
    with regeln(): return FOLGEN[frage["art"]](s, frage, antwort, par)

class probe:
    """Block, dessen Änderungen am Spiel samt Zufall danach verschwinden. Eine Frage darin beendet ihn still, offen steht dann in .frage."""
    def __init__(self, s): self.s = s; self.frage = None
    def __enter__(self): self.st = merken.Stand(self.s); return self
    def __exit__(self, art, wert, spur):
        from .. import spieler as SP
        self.st.zurueck(); SP.setzen(self.s)
        if art is not None and issubclass(art, SP.FrageOffen): self.frage = wert.frage; return True
        return False

def zug_beginn(s):
    """Vor dem ersten Zug der Woche. Liegt der Stichtag in dieser Woche, beginnt die Frist jetzt, damit der Spieler wie der Computer schon
    diese Woche bucht."""
    from .. import wahlkampf as WK, waehler as W, wahlkampf_kommunal as WKK, politiker as PO, spiel
    t = s.termine.get("knesset")
    if t and s.datum <= t and t - s.datum <= datetime.timedelta(weeks=14):
        if not getattr(s, "wk", None) or s.wk["wahltag"] != t: WK.start(s, getattr(s, "listen", None) or W._START_LISTEN, t)
        else: WK.listen_abgleichen(s, getattr(s, "listen", None) or W._START_LISTEN)
    WKK.frist(s)
    alt = [b for b in getattr(s, "buchungen", []) if b["bis"] < s.datum]   # abgelaufene bleiben für den Wochenplan im Bildschirm Wahlkampf ein halbes Jahr stehen
    s.buchungen_alt = [b for b in getattr(s, "buchungen_alt", []) if (s.datum - b["bis"]).days < 182] + alt
    s.buchungen = [b for b in getattr(s, "buchungen", []) if b["bis"] >= s.datum]
    from .listen import namen_fragen
    if getattr(s, "listen", None): namen_fragen(s)   # 456
