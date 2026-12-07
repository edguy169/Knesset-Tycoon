"""Startwahl 2015, Streuung je Liste über viele Läufe (Arbeitsliste v18, Punkt 2). Ein Prozess je Startwert, damit kein Zustand von Lauf
zu Lauf wandert. Aufruf: PYTHONHASHSEED=0 [KT_AUS=...] python3 uebergabe/diag/startwahl_streuung.py Startwert
Gibt eine Zeile JSON aus (Sitze je Liste, Stimmen in %, Block, Parteien, die vor der Wahl entstanden sind)."""
import sys, os, datetime, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from kern import spiel, waehler as W
sw = int(sys.argv[1]); s = spiel.neues_spiel(sw)
while not any(x[1].startswith("Knessetwahl") for x in s.chronik) and s.datum < datetime.date(2015, 6, 1): spiel.woche(s)
sitze = {L: n for L, n in s.sitze.items() if n}
block = sum(sitze.get(L, 0) for L in ("Likud", "Kulanu", "Jüdisches Heim", "Shas", "UTJ"))
gf = getattr(s, "umfrage_fehler_start", None)
print(json.dumps({"sw": sw, "sitze": sitze, "block": block, "anteile": {L: round(100 * a * (1 - W.ANDERE_ANTEIL), 2) for L, a in s.wahl_anteile.items()},
                  "abk": sorted(map(list, getattr(s, "abkommen", None) or [])), "chronik": [x for d, x in s.chronik if "gründet" in x or "Liste" in x or "schließt" in x][:6]}, ensure_ascii=False))
