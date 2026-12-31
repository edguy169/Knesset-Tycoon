"""243 (Regel von Pascal, 31. Dezember 2026) Wer an einer Neuwahl schuld ist, zahlt dafür, bei den anderen Parteien und bei den Wählern.

Schuld ist, wer die Knesset auflöst oder dafür stimmt, wer geht, um Neuwahlen zu erzwingen, und wer allein eine Regierung verhindert, zu der
alle anderen ja sagen. Parteien, die keine Neuwahl wollten, tragen es ihm nach (jede Neuwahl). Ab der zweiten Neuwahl in zwei Jahren ärgern
sich auch die Wähler. Beides entfällt mit gutem Grund, einer roten Linie zu einem Partner oder einer Regierung, die keine Mehrheit mehr hat.
Der Groll macht jede spätere Verhandlung teurer, sperrt aber keine Koalition, sonst erzeugt er selbst die nächste Neuwahl.
Computerparteien rechnen mit denselben Kosten. Zahlen von mir (S), in der Eichrunde als Varianten."""
import datetime, os
from . import regierung, spieler as SP
_V = regierung._V
AN = "neuwahlschuld" not in (os.environ.get("KT_AUS") or "").split(",")
GROLL = float(os.environ.get("KT_NW_GROLL", "10"))     # (S) Beziehungswert, halb so viel wie eine gebrochene Zusage
BODEN = -50.0                                          # (S) tiefer drückt dieser Groll keine Beziehung, ab −60 wäre die Koalition gesperrt
WAEHLER = float(os.environ.get("KT_NW_WAEHLER", "5"))  # (S) Ärger je Zielmilieu ab der zweiten Neuwahl, jede weitere so viel mehr, höchstens das Dreifache
PREIS = float(os.environ.get("KT_WAHLMUEDE", "15"))    # (S) was Computerparteien dafür ansetzen, wenn sie an eine Neuwahl denken
PREIS_NEIN = float(os.environ.get("KT_NW_NEIN", "10")) # (S) dasselbe für ein Nein in der Regierungsbildung

def bisher(s):
    """Neuwahlen der letzten zwei Jahre."""
    return sum(1 for d in getattr(s, "neuwahlen_log", None) or [] if (s.datum - d).days <= 730)
def stufe(s): return min(3, bisher(s)) if AN else 0   # 0 bei der ersten Neuwahl, 1 bei der zweiten

def guter_grund(f, andere, groll=True):
    """Rote Linie zu einem Partner, eine Beziehung, mit der es nicht geht, oder persönlicher Groll, der nur bis zur ersten Neuwahl (257)."""
    f = str(f).lstrip("~")
    for q in andere:
        q = str(q).lstrip("~")
        if q == f: continue
        try:
            if groll and _V.streit(f, q) >= 60 or groll and _V.streit(q, f) >= 60: return True
        except KeyError: pass
        if min(_V.BW.get((f, q), 0.0), _V.BW.get((q, f), 0.0)) < -60: return True
    return False

def zahlen(s, wer, wollten_nicht):
    """wer sind die Schuldigen, wollten_nicht die Parteien, die es ihnen nachtragen."""
    if not AN: return
    from . import gedaechtnis, land as LD, ansehen as AN_
    st = stufe(s)
    for f in wer:
        if f not in _V.F: continue
        for q in wollten_nicht:
            if q == f or q in wer or q not in _V.F: continue
            d = max(-GROLL, min(0.0, BODEN - _V.BW.get((q, f), 0.0)))
            if d: gedaechtnis.aendern(s, q, f, d)
        if st:
            import sys
            for m in sys.modules["abgeleitet"].ZIEL.get(_V.HAUPT.get(f), []): LD.aerger(s, m, WAEHLER * st, f)
            AN_.wirkung(AN_.chef_f(s, f), -2 * st)
            s.melde(f"Die Wähler geben {f} die Schuld an der nächsten Neuwahl")
        s.__dict__.setdefault("neuwahlschuld_log", []).append((s.datum.isoformat(), f, st))

def aufgeloest(s, von, dafuer, sz):
    """Auflösung durch Gesetz oder Amt. Ohne Mehrheit der Regierung ist sie ein guter Grund."""
    koal = tuple((s.regierung or {}).get("koalition") or ())
    if sum(sz.get(x, 0) for x in koal) < 61: return
    wer = [f for f in dict.fromkeys([von, *dafuer]) if sz.get(f)]
    zahlen(s, wer, [q for q, n in sz.items() if n and q not in wer])

def gescheitert(s):
    """Nach der gescheiterten Regierungsbildung. Wer als Einziger nein sagte oder lieber wählen wollte, hat sie verhindert."""
    fall = {}
    for kopf, c, antw, *_ in list(_V.VERSUCHE):
        if not isinstance(antw, dict): continue
        nein = [x.lstrip("~") for x, a in antw.items() if a != "ja"]
        if len(nein) == 1: fall.setdefault(nein[0], []).append({x.lstrip("~") for x in c})
    for voll, wer in getattr(s, "bildung_log", None) or []:
        for f in wer: fall.setdefault(f, []).append({x.lstrip("~") for x in voll.split("+")})
    for f, cs in sorted(fall.items()):
        ohne = [c for c in cs if not guter_grund(f, c, stufe(s) == 0)]
        if ohne: zahlen(s, [f], sorted({x for c in ohne for x in c if x != f}))
