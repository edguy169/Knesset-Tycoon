"""v337 (Lücke 6) Wichtigkeit der Achsen (Doc, Strömungen und Ereignisse). Ereignisse heben die Wichtigkeit einer Achse, sie
gewichtet die Sachfragen im Wählermodell. Zum Start ist Sicherheit doppelt so wichtig wie sonst (Gazakrieg 2014), das klingt ab.
Ü und S: jeder Anlass hebt um einen Betrag, der sich in einem Jahr halbiert, die Wichtigkeit liegt zwischen 1 und 2,5,
neu gerechnet einmal im Monat."""
from . import waehler as W

HALB = 0.5 ** (1 / 52)

def neu(s):
    s.wichtig_reize = [["S", 1.0]]   # Start 2015, doppelt (Rechentest)

def anlass(s, achse, wert):
    s.wichtig_reize.append([achse, wert])

def woche(s):
    for r in s.wichtig_reize: r[1] *= HALB
    s.wichtig_reize = [r for r in s.wichtig_reize if r[1] > 0.01]
    if s.datum.toordinal() % 28 >= 7: return
    neu_w = {a: 1.0 for a in "WRSFN"}
    for a, v in s.wichtig_reize: neu_w[a] += v
    neu_w = {a: max(1.0, min(2.5, v)) for a, v in neu_w.items()}
    alt = {a: W.P.get("imp_" + a, 1.0) for a in "WRSFN"}
    if any(abs(neu_w[a] - alt[a]) > 0.05 for a in neu_w):
        for a, v in neu_w.items(): W.P["imp_" + a] = v
        W.setze_listen(getattr(s, "listen", None) or W._START_LISTEN)   # v338 auch Abspaltungen vor dem ersten Ereignis Listen
