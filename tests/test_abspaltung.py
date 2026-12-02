"""Abspaltung im Verlauf: Groll der nationalreligiösen Gruppen im JH auf 95 setzen, Ende 2018, dann Wahl 2019."""
import sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel

def test(sw=0):
    s = spiel.neues_spiel(sw)
    while s.datum < datetime.date(2018, 11, 26): spiel.woche(s)
    for a in ("prag", "prinz", "kompr"): s.gruppen_groll[("JH", "Nationalreligiöse", a)] = 99.0
    while s.datum < datetime.date(2019, 8, 1): spiel.woche(s)
    for d, x in s.chronik:
        if d >= "2018-11" and not any(w in x for w in ("bringt", "angenommen", "passt")): print(d, x)

if __name__ == "__main__":
    test()
