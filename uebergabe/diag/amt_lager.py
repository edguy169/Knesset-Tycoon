"""Messskript zum Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/amt_lager.py LAUF AB_DATUM BIS_DATUM
Zeigt alle 4 Wochen, wie die Regel zur Wahl des Regierungschefs die Listen in Lager teilt, die Chance je Spitzenkandidat, die
Knappheit und die letzte öffentliche Umfrage. Nur lesen."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W
seed = int(sys.argv[1]); ab = datetime.date.fromisoformat(sys.argv[2]); bis = datetime.date.fromisoformat(sys.argv[3])
s = spiel.neues_spiel(seed); n = 0
while s.datum < bis:
    spiel.woche(s); n += 1
    if s.datum >= ab and n % 4 == 0:
        um = (getattr(s, "umfragen", None) or [None])[-1]
        print(seed, s.datum, "| Lager", {L: x for L, x in W.AMT_LAGER.items()}, "| Chance", [(k, round(c, 2)) for k, c in W.AMT_KAND[:6]], "| Knappheit %.2f" % W.AMT_KNAPP[0],
              "| Umfrage", {L: z for L, z in (um[1].items() if um else []) if z >= 4}, flush=True)
    for d, x in s.chronik[-3:]:
        if x.startswith("Knessetwahl") and str(d) >= str(ab) and str(d)[:10] == s.datum.isoformat(): print(seed, d, x[:260])
