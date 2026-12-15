"""Treue zum Chef (Nachtrag 1 zu Folgeauftrag zu v43, Punkt 2, Vorschlag Pascal, Schalter KT_AN=chef_treue, Werte S).

Ein Wert je Partei von 0 bis 100. In einer Personenpartei immer 100. Sonst eine laufende Bilanz wie die Bindung der Wähler, nach jeder
Knessetwahl rückt er ein Viertel des Abstands auf ein Ziel zu. Das Ziel ist 50, dazu +25 mit dem Ministerpräsidenten, +10 als Partner
der Regierung, −10 in der Opposition (Stand vor der Wahl), dazu 2 je gewonnenem oder verlorenem Sitz, höchstens ±20. Wer nach der Wahl
aus der Regierung fällt, verliert dazu 5. Ein neuer Chef fängt bei 30 an. Startwerte 2015 aus der Geschichte.
Wirkung, (Treue − 50) durch 2,5 Punkte Zustimmung für den Chef bei allen Gruppen (−20 bis +20), bei der Herausforderung und im Streit
um die Richtung (Punkt 1 des Nachtrags). Auf den Wechsel einzelner Politiker wirkt sie nicht."""
import os

AN = "chef_treue" in (os.environ.get("KT_AN") or "").split(",")
# Startwerte 2015 (S). Netanyahu Chef seit 2005, Ministerpräsident seit 2009. Herzog Chef seit 2013, Wahl 2015 verloren. Deri seit 2013
# wieder Chef, Bennett seit 2012 mit Regierung, Litzman lange, Gal-On seit 2012 in der Opposition, Odeh 2015 neu, Ariel seit 2012
START = {"Likud": 85.0, "Awoda": 35.0, "Shas": 60.0, "Jüdisches Heim": 60.0, "UTJ": 60.0, "Meretz": 45.0, "Hadash": 35.0,
         "Ra'am": 50.0, "Balad": 50.0, "Tkuma": 55.0, "Yachad": 50.0, "Otzma": 50.0}
NEU = 30.0; BASIS = 50.0; MP = 25.0; REG = 10.0; OPP = -10.0; JE_SITZ = 2.0; SITZ_MAX = 20.0; RATE = 0.25; REG_VERLUST = 5.0
FAKTOR = 2.5


def wert(s, partei):
    from .vt import abgeleitet as A
    if A.TYP.get(partei) == "Personen": return 100.0
    from . import politiker as PO
    ch = PO.chef(s, partei); name = ch["name"] if ch else None
    if "treue" not in s.__dict__:   # beim ersten Aufruf die Startwerte für alle Chefs von 2015
        s.treue = {}
        for x in {q["partei"] for q in PO.aktive(s) if q.get("partei")}:
            c_ = PO.chef(s, x)
            if c_: s.treue[x] = [c_["name"], START.get(x, 50.0)]
    d = s.treue
    if partei not in d:
        d[partei] = [name, NEU]
    elif d[partei][0] != name:
        d[partei] = [name, NEU]
    return d[partei][1]


def z(s, partei):
    """Zuschlag zur Zustimmung für den Chef."""
    if not AN or partei is None: return 0.0
    return (wert(s, partei) - 50.0) / FAKTOR


def nach_wahl(s):
    """Am Anfang der Bildung nach einer Knessetwahl. Stand vor der Wahl (Regierung, Ministerpräsident) und Sitzbilanz."""
    if not AN: return
    from . import politiker as PO
    from .vt import abgeleitet as A
    reg = set(getattr(s, "reg_parteien", None) or ())
    mp = next((q.get("partei") for q in PO.aktive(s) if q.get("amt") == "Ministerpräsident"), None)
    log = {}
    for partei in {q["partei"] for q in PO.aktive(s) if q.get("partei")}:
        if A.TYP.get(partei) == "Personen" or not PO.chef(s, partei): continue
        v = wert(s, partei)
        ziel = BASIS + (MP if partei == mp else (REG if partei in reg else OPP))
        ziel += max(-SITZ_MAX, min(SITZ_MAX, JE_SITZ * PO._sitz_bilanz(s, partei)))
        s.treue[partei][1] = max(0.0, min(100.0, v + RATE * (ziel - v))); log[partei] = round(s.treue[partei][1], 1)
    s.__dict__.setdefault("treue_log", []).append((s.datum.isoformat(), log))
    s.treue_reg_vorher = reg


def nach_bildung(s, neu_parteien):
    if not AN: return
    for partei in (getattr(s, "treue_reg_vorher", None) or set()) - set(neu_parteien or ()):
        if partei in getattr(s, "treue", {}): s.treue[partei][1] = max(0.0, s.treue[partei][1] - REG_VERLUST)
    s.treue_reg_vorher = set()
