"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 19:56 Uhr, Punkt 7). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/umfrage_wochen.py LAUF AB_DATUM BIS_DATUM "Partei A,Partei B"
Zeigt im Zeitraum jede Umfrage (Sitze) der genannten Parteien, dazu die Meldungen der Chronik zwischen den Terminen. Nur lesen."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel
seed = int(sys.argv[1]); ab = sys.argv[2]; bis = datetime.date.fromisoformat(sys.argv[3]); P = sys.argv[4].split(",")
s = spiel.neues_spiel(seed); nu = 0; nc = 0
while s.datum < bis:
    spiel.woche(s)
    for d, sitze in s.umfragen[nu:]:
        if d >= ab:
            print(seed, d, "Umfrage", {k: v for k, v in sitze.items() if any(p in k.split("+") for p in P)}, flush=True)
    nu = len(s.umfragen)
    for x in s.chronik[nc:]:
        if x[0] >= ab: print("     ", x[0], x[1][:150])
    nc = len(s.chronik)
