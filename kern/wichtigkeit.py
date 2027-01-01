"""v337 (Lücke 6) Wichtigkeit der Achsen (Doc, Strömungen und Ereignisse). Ereignisse heben die Wichtigkeit einer Achse, sie
gewichtet die Sachfragen im Wählermodell. Sicherheit ist im Ruhezustand doppelt so wichtig wie die anderen Achsen.
321 (Pascal, 1. Januar 2027) Es zählt, ob gerade mehr oder weniger geschieht als gewohnt. Jeder Anlass halbiert sich in einem Jahr, das
Gewohnte folgt ihm mit einer Halbwertszeit von zwei Jahren (S). Vorher stand Sicherheit von 2016 bis 2026 am Anschlag von 2,5 und
Wirtschaft bei 2, ein Anschlag oder eine Krise änderte nichts mehr. Ist eine Achse dran, zählen dort die Positionen der Parteien
stärker, und ein Gesetz auf ihr bringt mehr Freude und mehr Ärger. Neu gerechnet einmal im Monat."""
from . import waehler as W

HALB = 0.5 ** (1 / 52); HALB_NORM = 0.5 ** (1 / 104)
BASIS = {"S": 2.0, "W": 1.0, "R": 1.0, "F": 1.0, "N": 1.0}
START = {"S": 3.0, "W": 0.8, "R": 0.1, "F": 0.1, "N": 0.05}   # (S) das übliche Maß der Jahre 2016 bis 2023 im Spiel
GRENZE = (0.6, 1.7)

def neu(s):
    s.wichtig_reize = [[a, v] for a, v in START.items()]; s.wichtig_norm = dict(START)

def anlass(s, achse, wert):
    s.wichtig_reize.append([achse, wert])

def _stand(s):
    x = {a: 0.0 for a in BASIS}
    for a, v in s.wichtig_reize: x[a] = x.get(a, 0.0) + v
    return x

def dran(s, a):
    """Wie sehr eine Achse gerade dran ist, 1 wie gewohnt, darüber mehr, darunter weniger."""
    n = getattr(s, "wichtig_norm", None) or START
    return max(GRENZE[0], min(GRENZE[1], (1.0 + _stand(s).get(a, 0.0)) / (1.0 + n.get(a, 0.0))))

def woche(s):
    for r in s.wichtig_reize: r[1] *= HALB
    s.wichtig_reize = [r for r in s.wichtig_reize if r[1] > 0.01]
    n = s.__dict__.setdefault("wichtig_norm", dict(START)); x = _stand(s)
    for a in BASIS: n[a] = x[a] + (n.get(a, 0.0) - x[a]) * HALB_NORM
    if s.datum.toordinal() % 28 >= 7: return
    neu_w = {a: BASIS[a] * dran(s, a) for a in BASIS}
    alt = {a: W.P.get("imp_" + a, 1.0) for a in "WRSFN"}
    if any(abs(neu_w[a] - alt[a]) > 0.05 for a in neu_w):
        for a, v in neu_w.items(): W.P["imp_" + a] = v
        W.setze_listen(getattr(s, "listen", None) or W._START_LISTEN)   # v338 auch Abspaltungen vor dem ersten Ereignis Listen
