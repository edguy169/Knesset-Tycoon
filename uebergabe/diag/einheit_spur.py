"""Spur der Summe des Likud als Juniorpartner unter Gantz an der ersten Bildung ab 2019 (nur lesen). Aufruf aus dem Spielordner:
python3 einheit_spur.py LAUF"""
import sys, datetime
sys.path.insert(0, '.')
from kern import spiel
n = int(sys.argv[1])
s = spiel.neues_spiel(n)
V = sys.modules.get('vtest')
while s.datum < datetime.date(2019, 1, 1): spiel.woche(s)
V = sys.modules['vtest']
alt = V.summe; spur = []
def summe(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    r = alt(f, kopf, combo, halter, gesetz, tol, tolq)
    if f == 'Likud' and kopf != 'Likud' and any('Gantz' in q for q in combo):
        spur.append((s.datum.isoformat(), kopf, '+'.join(combo), round(r[0], 1), r[1] if len(r) > 1 else None,
                     sorted(r_ for r_, h in (halter or {}).items() if h == 'Likud'), V.angeklagt('Likud'), V.notlage(), round(V.grenze('Likud'), 1)))
    return r
V.summe = summe
k0 = s.regierung.get('koalition')
while s.datum < datetime.date(2021, 1, 1):
    spiel.woche(s)
    if spur and s.regierung.get('koalition') != k0: break
seen = set()
for x in spur:
    k = (x[1], x[2], x[3])
    if k in seen: continue
    seen.add(k); print(x)
print('Regierung', s.datum, s.regierung.get('koalition'), s.regierung.get('kopf'))
