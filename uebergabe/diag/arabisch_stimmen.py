"""Messskript aus dem Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/arabisch_stimmen.py LAUF [weitere Angaben wie im Kopf der Schleife]"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W
s = spiel.neues_spiel(int(sys.argv[1])); vw = 0; AR = ("Hadash", "Ra'am", "Balad", "Ta'al"); ende = int(sys.argv[2]) if len(sys.argv) > 2 else 2020
while s.datum < datetime.date(ende, 1, 1):
    spiel.woche(s)
    n = sum(1 for d, x in s.chronik if x.startswith("Knessetwahl"))
    if n > vw:
        vw = n; wm = s.wahl_milieu; tot = sum(sum(d.values()) for d in wm.values())
        ar = {L: d for L, d in wm.items() if any(a in (s.listen.get(L) or [L]) for a in AR)}
        mil = {}
        for L, d in wm.items():
            for m, x in d.items(): mil[m] = mil.get(m, 0) + x
        A = "Arabische Bürger"
        print(s.datum, "Verdruss", round(s.verdruss[A]), "Beteiligung", round(float(W.M.D["beteiligung"][A]["gesamt"]), 3),
              "| arabische Bürger Anteil an allen Stimmen %.1f" % (100 * mil[A] / tot),
              "| arabische Listen im Land %.1f" % (100 * sum(sum(d.values()) for d in ar.values()) / tot),
              "| davon von arabischen Bürgern %.1f" % (100 * sum(d.get(A, 0) for d in ar.values()) / tot),
              "| arabische Bürger wählen arabische Listen zu %.0f %%" % (100 * sum(d.get(A, 0) for d in ar.values()) / mil[A]),
              "| übrige:", sorted(((L[:12], round(100 * d.get(A, 0) / mil[A], 1)) for L, d in wm.items() if L not in ar), key=lambda z: -z[1])[:4],
              "| Listen", {L: round(100 * sum(d.values()) / tot, 1) for L, d in ar.items()})
