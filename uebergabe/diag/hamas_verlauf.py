"""Fähigkeit und Bedrohung der Hamas im Verlauf eines Laufs, dazu Einsätze und Überfall. Aufruf: python3 uebergabe/diag/hamas_verlauf.py Startwert Jahr"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, land as LD
sd = int(sys.argv[1]); bis = datetime.date(int(sys.argv[2]), 1, 1); s = spiel.neues_spiel(sd); q = None; n = 0; zeile = []
while s.datum < bis:
    spiel.woche(s)
    if (s.datum.year, (s.datum.month - 1) // 6) != q:
        q = (s.datum.year, (s.datum.month - 1) // 6); b = s.bedrohung["Hamas"]
        zeile.append(f"{s.datum.isoformat()[:7]} Basis {b['basis']:4.1f} Bedr {LD.bedrohung(s, 'Hamas'):4.1f} {'still' if LD.haelt_zurueck(s, 'Hamas') else 'aktiv'}{' Vorb' if b.get('vorb') else ''}")
print(sd, " | ".join(zeile))
for d, x in s.chronik:
    if ("Hamas" in x and ("Einsatz" in x or "Überfall" in x or "zurück" in x)): print(sd, d, x[:110])
