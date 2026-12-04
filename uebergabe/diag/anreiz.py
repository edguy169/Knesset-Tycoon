"""Neuwahlanreiz verfolgen. Zeigt je Lauf, wann eine Regierungsfraktion Anreiz über 10 hat, mit Sitzen und Umfrage.
Aufruf: python3 uebergabe/diag/anreiz.py Startwert bis"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, koalition as K
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-")))
s = spiel.neues_spiel(sd); orig = K.neuwahlanreiz; letzte = {}
def nw(s_):
    out = orig(s_)
    koal = s_.regierung.get("koalition") or (); sz = K.sitze_f(s_)
    poll = {}
    for L, n in (s_.umfragen[-1][1] if s_.umfragen else {}).items():
        if L in K.FRAKTION_DER_LISTE: poll[K.FRAKTION_DER_LISTE[L]] = poll.get(K.FRAKTION_DER_LISTE[L], 0) + n
    key = tuple(sorted((f, round(a / 10)) for f, a in out.items() if a > 10))
    if key != letzte.get("k"):
        letzte["k"] = key
        print(s_.datum, "Koalition", "+".join(koal), "| " + " ".join(f"{f}{'*' if f in koal else ''} {sz.get(f,0)}>{poll.get(f,0)} A{out.get(f,0):.0f} Z{s_.zufrieden.get(f, 0):.0f}" for f in sz if sz.get(f)))
    return out
K.neuwahlanreiz = nw
n = 0
while s.datum < bis:
    spiel.woche(s)
    for x in s.chronik[n:]:
        if any(k in x[1] for k in ("Knessetwahl", "Regierung ", "Neuwahl", "löst", "Auflösung", "Bestätigung", "platzen", "verlässt die Koalition", "wirft", "Nachverhandlung", "ohne Mehrheit")): print("   >>", x[0], x[1][:160])
    n = len(s.chronik)
