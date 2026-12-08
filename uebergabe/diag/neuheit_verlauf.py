"""Messskript zum Neuheitsbonus (8. Dezember 2026). Ein Lauf bis zur ersten Knessetwahl nach 2015. Zeigt jede Gründung, die Sitze der neuen
Parteien und der Mitte in den Umfragen danach, die Listen und das Wahlergebnis. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/neuheit_verlauf.py LAUF"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed); neu = {}; reihe = []
while s.datum < datetime.date(2019, 12, 31):
    spiel.woche(s)
    for p in W.PARTEIEN:
        if p.startswith("Partei ") and p not in neu: neu[p] = s.datum; print("##", seed, s.datum, "gegründet", p, "Ausgangswert", round(W.PARTEI_ASC.get(p, 0), 2))
    if neu and s.umfragen and s.datum.day <= 7:
        u = s.umfragen[-1][1]
        reihe.append((str(s.datum)[:7], {L: n for L, n in u.items() if any(k in L for k in ("Partei ", "Yesh Atid", "Zionistische", "Awoda", "Likud", "Jüdisches"))}))
    if any(x.startswith("Knessetwahl") for d, x in s.chronik[-60:]) and s.datum.year >= 2016 and str(s.chronik[-1][0])[:4] >= "2016" and any(x.startswith("Knessetwahl") and str(d)[:4] >= "2016" for d, x in s.chronik[-60:]): break
for m, u in reihe[-9:]: print("   ", seed, m, u)
print("##", seed, "Listen", [L for L in (getattr(s, "listen", None) or {}) if "Partei " in L or "Yesh" in L or "Awoda" in L])
print("##", seed, "Wahl", s.datum, {L: n for L, n in sorted((s.sitze or {}).items(), key=lambda x: -x[1])})
print("##", seed, "Ausgangswert am Wahltag", {p: round(W.PARTEI_ASC.get(p, 0), 2) for p in neu})
