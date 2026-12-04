"""Gedächtnis zwischen Parteien (Doc v337, Gedächtnis und Startwerte der Beziehungen). Es wirkt auf den Beziehungswert der
Verhandlungen und halbiert sich in 2 Jahren. Schlüssel (wer, gegen wen) als Fraktionen. Werte (S) wie im Doc."""
from .regierung import _V

HALB = 0.5 ** (1 / 104)   # je Woche, Halbierung in 2 Jahren

def neu(s):
    s.gedaechtnis = {}
    # Start 2015, abgeklungen bis zum Start (Rauswurf Dezember 2014 je −20 gegen Likud, Regierung 2013 bis 2014 +5, ZU +10)
    for f in ("YA", "ZU"): aendern(s, f, "Likud", -20 * 0.5 ** (1 / 24))
    # v338 (Befund 120, Entscheidung 4.12.) der Bruch vom Dezember 2014 gilt in beide Richtungen
    for f in ("YA", "ZU"): aendern(s, "Likud", f, -20 * 0.5 ** (1 / 24))
    reg = ["Likud", "YB", "YA", "JH", "ZU"]
    for a in reg:
        for b in reg:
            if a != b: aendern(s, a, b, 5 * 0.5 ** (6 / 24))

def aendern(s, wer, gegen, d):
    if wer not in _V.F or gegen not in _V.F or wer == gegen or not d: return
    s.gedaechtnis[(wer, gegen)] = s.gedaechtnis.get((wer, gegen), 0.0) + d
    _V.BW[(wer, gegen)] = max(-100.0, min(100.0, _V.BW.get((wer, gegen), 0.0) + d))

def bruch(s, brecher, betroffene):
    """Zusage gebrochen, −20 bei jeder betroffenen Partei gegen die, die gebrochen hat."""
    for f in betroffene: aendern(s, f, brecher, -20)

def woche(s):
    for k, v in list(s.gedaechtnis.items()):
        neu_v = v * HALB; d = neu_v - v
        s.gedaechtnis[k] = neu_v
        _V.BW[k] = max(-100.0, min(100.0, _V.BW.get(k, 0.0) + d))
        if abs(neu_v) < 0.5: del s.gedaechtnis[k]
    # ein volles Jahr gemeinsam in der Regierung, +5 bei allen untereinander
    beginn = getattr(s, "regierung_seit", None)
    if beginn and (s.datum - beginn).days >= 365:
        k = s.regierung.get("koalition") or ()
        for a in k:
            for b in k:
                if a != b: aendern(s, a, b, 5)
        s.regierung_seit = s.datum


def grundwert_neu(s):
    """v338 (Lücke 61, Doc Gedächtnis und Startwerte) Der Grundwert des Beziehungswerts wird neu gerechnet, wenn sich Positionen oder
    Wähler verschieben (jährlich, Ü). Beziehungswert = Grundwert plus Gedächtnis."""
    for a in _V.F:
        for b in _V.F:
            if a == b: continue
            try: g = _V.bw(a, b)
            except Exception: continue
            _V.BW[(a, b)] = max(-100.0, min(100.0, g + s.gedaechtnis.get((a, b), 0.0)))
