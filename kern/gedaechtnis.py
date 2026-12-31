"""Gedächtnis zwischen Parteien (Doc v337, Gedächtnis und Startwerte der Beziehungen). Es wirkt auf den Beziehungswert der
Verhandlungen und halbiert sich in 2 Jahren. Schlüssel (wer, gegen wen) als Fraktionen. Werte (S) wie im Doc."""
from .regierung import _V

HALB = 0.5 ** (1 / 104)   # je Woche, Halbierung in 2 Jahren

def _A():
    import sys
    return sys.modules["abgeleitet"]
# Höchste Beziehung nach dem, was zwei Parteien zusammen machen, und wie schnell sich die Grenze bewegt (Punkte im Jahr)
STUFEN = {"fraktion": 100.0, "liste": 90.0, "regierung": 75.0}; HOCH = 10.0; RUNTER = 5.0
# Start 2015: Jüdisches Heim und Tkuma treten seit Jahren zusammen an, Likud und Yisrael Beiteinu 2013, die Regierung hielt bis Dezember 2014
START = {("Jüdisches Heim", "Tkuma"): 100.0, ("Awoda", "Hatnua"): 80.0, ("Otzma", "Yachad"): 80.0, ("Likud", "Yisrael Beiteinu"): 85.0, ("Shas", "UTJ"): 75.0,
         ("Balad", "Hadash"): 80.0, ("Balad", "Ra'am"): 80.0, ("Balad", "Ta'al"): 80.0, ("Hadash", "Ra'am"): 80.0, ("Hadash", "Ta'al"): 80.0, ("Ra'am", "Ta'al"): 95.0,
         ("Jüdisches Heim", "Likud"): 75.0, ("Likud", "Yesh Atid"): 70.0, ("Hatnua", "Likud"): 70.0, ("Jüdisches Heim", "Yisrael Beiteinu"): 70.0}
def grenze(a, b): return _A().deckel(_V.HAUPT.get(a, a), _V.HAUPT.get(b, b))
def _wert(s, a, b):
    """Beziehungswert von a zu b neu, inhaltliche Nähe plus Gedächtnis, begrenzt durch die Zusammenarbeit."""
    A = _A(); p, q = _V.HAUPT[a], _V.HAUPT[b]; k = (p, q) if p < q else (q, p); alt = A.DECKEL.get(k); A.DECKEL[k] = 100.0
    try: g = _V.bw(a, b)
    finally:
        if alt is None: A.DECKEL.pop(k)
        else: A.DECKEL[k] = alt
    return max(-100.0, min(grenze(a, b), g + s.gedaechtnis.get((a, b), 0.0)))
def zusammenarbeit(s):
    """Jede Woche ein Stück. Wer zusammenarbeitet, dessen Grenze steigt auf die Stufe davon, sonst sinkt sie zurück."""
    import itertools
    from .politiker import FRAKTION_DER_PARTEI as FP
    A = _A(); koal = set(s.regierung.get("koalition") or ()) if not s.regierung.get("uebergang") else set()
    liste = {p: L for L, ps in (getattr(s, "listen", None) or {}).items() if len(ps) > 1 for p in ps}
    akt = [p for p in A.POS if FP.get(p)]; neu_ = set()
    for p, q in itertools.combinations(sorted(akt), 2):
        fp, fq = FP[p], FP[q]
        ziel = STUFEN["fraktion"] if fp == fq else STUFEN["liste"] if liste.get(p) and liste.get(p) == liste.get(q) else STUFEN["regierung"] if fp in koal and fq in koal else 0.0
        alt = A.DECKEL.get((p, q), A.DECKEL_FREMD)
        if ziel <= alt == A.DECKEL_FREMD: continue
        x = min(ziel, alt + HOCH / 52) if ziel > alt else max(ziel, A.DECKEL_FREMD, alt - RUNTER / 52)
        if x <= A.DECKEL_FREMD: A.DECKEL.pop((p, q), None)
        else: A.DECKEL[(p, q)] = x
        if x != alt and fp != fq and _V.HAUPT.get(fp) == p and _V.HAUPT.get(fq) == q: neu_ |= {(fp, fq), (fq, fp)}
    for a, b in neu_:
        if (a, b) in _V.BW: _V.BW[(a, b)] = _wert(s, a, b)

def neu(s):
    A = _A()
    if A.DECKEL_FREMD < 100: A.DECKEL.clear(); A.DECKEL.update({k: v for k, v in START.items() if k[0] in A.POS and k[1] in A.POS})
    s.gedaechtnis = {}; s.bez_deckel = 2
    for a, b in list(_V.BW):
        if a != b and a in _V.HAUPT and b in _V.HAUPT and _V.HAUPT[a] in A.POS and _V.HAUPT[b] in A.POS: _V.BW[(a, b)] = _wert(s, a, b)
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
    _V.BW[(wer, gegen)] = max(-100.0, min(grenze(wer, gegen), _V.BW.get((wer, gegen), 0.0) + d)) if d < 0 else _wert(s, wer, gegen) if _V.HAUPT.get(wer) in _A().POS and _V.HAUPT.get(gegen) in _A().POS else _V.BW.get((wer, gegen), 0.0) + d

def bruch(s, brecher, betroffene):
    """Zusage gebrochen, −20 bei jeder betroffenen Partei gegen die, die gebrochen hat."""
    for f in betroffene: aendern(s, f, brecher, -20)

def woche(s):
    for k, v in list(s.gedaechtnis.items()):
        neu_v = v * HALB; d = neu_v - v
        s.gedaechtnis[k] = neu_v
        _V.BW[k] = max(-100.0, min(grenze(*k), _V.BW.get(k, 0.0) + d))
        if abs(neu_v) < 0.5: del s.gedaechtnis[k]
    # ein volles Jahr gemeinsam in der Regierung, +5 bei allen untereinander
    beginn = getattr(s, "regierung_seit", None)
    if beginn and (s.datum - beginn).days >= 365:
        k = s.regierung.get("koalition") or ()
        for a in k:
            for b in k:
                if a != b: aendern(s, a, b, 5)
        s.regierung_seit = s.datum
    if _A().DECKEL_FREMD < 100: zusammenarbeit(s)


def grundwert_neu(s):
    """v338 (Lücke 61, Doc Gedächtnis und Startwerte) Der Grundwert des Beziehungswerts wird neu gerechnet, wenn sich Positionen oder
    Wähler verschieben (jährlich, Ü). Beziehungswert = Grundwert plus Gedächtnis."""
    for a in _V.F:
        for b in _V.F:
            if a == b: continue
            try: g = _V.bw(a, b)
            except Exception: continue
            _V.BW[(a, b)] = _wert(s, a, b)
