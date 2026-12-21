"""Nachtrag 1 zu Folgeauftrag zu v64, c. Was ernsthafte Gespräche der Zionistischen Union im Mai 2016 nach Regel 95 bringen würden.
Lauf bis zum 16. Mai 2016, dann (mit Argument ja) milieus.gespraech für ZU mit der Regierung, danach Umfragen je Vierteljahr bis
Ende 2018. Ohne Argument ja derselbe Lauf ohne Gespräch. Aufruf PYTHONHASHSEED=0 python3 gespraech_zu_probe65.py STARTWERT [ja]"""
import sys, os, datetime
sys.path.insert(0, os.getcwd())
from kern import spiel, milieus as MI
s = spiel.neues_spiel(int(sys.argv[1])); ja = len(sys.argv) > 2 and sys.argv[2] == "ja"
while s.datum < datetime.date(2016, 5, 16): spiel.woche(s)
if ja:
    koal = tuple(s.regierung.get("koalition") or ())
    MI.gespraech(s, "ZU", koal); print("Gespräch ZU mit", koal, flush=True)
def stand():
    u = (getattr(s, "umfragen", None) or [])[-3:]
    return {L: round(sum(x[1].get(L, 0) for x in u) / max(1, len(u)), 1) for L in ("Likud", "Zionistische Union", "Yesh Atid", "Meretz", "Kulanu")}
while s.datum < datetime.date(2018, 12, 31):
    spiel.woche(s)
    if s.datum.month in (2, 5, 8, 11) and s.datum.day <= 7: print(s.datum, stand(), flush=True)
