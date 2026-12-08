"""Messskript aus dem Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/arabisch_listen_2019.py LAUF [weitere Angaben wie im Kopf der Schleife]"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W
s = spiel.neues_spiel(int(sys.argv[1])); vw = 0; AR = ("Hadash", "Ra'am", "Balad", "Ta'al"); ende = int(sys.argv[2]) if len(sys.argv) > 2 else 2020; A = "Arabische Bürger"
while s.datum < datetime.date(ende, 1, 1):
    spiel.woche(s)
    n = sum(1 for d, x in s.chronik if x.startswith("Knessetwahl"))
    if n > vw:
        vw = n; e = [x for d, x in s.chronik if x.startswith("Knessetwahl")][-1]
        ar = {L: ps for L, ps in s.listen.items() if any(a in ps for a in AR)}
        sz = getattr(s, "sitze_listen", None) or {}
        print(sys.argv[1], s.datum, "Verdruss", round(s.verdruss[A]), "Bilanz", [b for b in (getattr(s, "listen_bilanz", None) or []) if "Hadash" in b[0] or "Ra'am" in b[0]], "Listen", {L: "+".join(ps) for L, ps in ar.items()}, "Stärke", {p: round((getattr(s, "listen_staerke", None) or {}).get(p, 0), 1) for p in AR}, "|", ", ".join(x for x in e[12:].split(", ") if any(k in x for k in list(ar) + ["Vereinte"])), flush=True)
