"""Diagnose (Folgeauftrag zu v9, Punkt 8). Was geschieht mit den Umfragen 2016 bis 2018, wenn der Ausgangswert nicht je Wahl halbiert
wird, sondern mit der Zeit abklingt (Halbwertszeit in Jahren, S)? Kein Teil des Spiels, nur Messung.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/ausgangswert_zeit.py LAUF HALBWERTSZEIT (0 = wie im Spiel)"""
import sys, datetime, json; sys.path.insert(0, '.')
from kern import spiel, waehler as W
lauf = int(sys.argv[1]); hz = float(sys.argv[2])
s = spiel.neues_spiel(lauf)
if hz > 0: W.ausgangswert_halbieren = lambda: None
f = 0.5 ** (1 / 52 / hz) if hz > 0 else 1.0
out = {}
while s.datum < datetime.date(2019, 1, 1):
    spiel.woche(s)
    if hz > 0 and s.datum > datetime.date(2015, 3, 17):
        for n in ('PARTEI_ASC', 'ASC_START', 'START_VERSATZ'):
            d = getattr(W, n)
            for k in d: d[k] *= f
    if s.umfragen and s.datum >= datetime.date(2016, 1, 1):
        h = f"{s.datum.year} H{1 if s.datum.month < 7 else 2}"; u = s.umfragen[-1][1]
        for nm, such in (('Awoda', ('Zionistische Union', 'Awoda')), ('Yesh Atid', ('Yesh Atid',)), ('Likud', ('Likud',)), ('Meretz', ('Meretz',))):
            v = sum(n for L, n in u.items() if any(x in L for x in such))
            out.setdefault(h, {}).setdefault(nm, []).append(v)
wahlen = [d for d, x in s.chronik if x.startswith('Knessetwahl')]
print("##" + json.dumps({"lauf": lauf, "hz": hz, "wahlen": wahlen, "u": {h: {k: round(sum(v) / len(v), 1) for k, v in d.items()} for h, d in out.items()}}))
