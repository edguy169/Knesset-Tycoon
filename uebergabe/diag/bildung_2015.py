"""Diagnose (Folgeauftrag zu v10, B). Warum die echte Koalition 2015 nicht entsteht. Summen der Partner in der Sondierung mit Begründung.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/bildung_2015.py LAUF"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel, regierung
from kern.regierung import _V
l = int(sys.argv[1]); s = spiel.neues_spiel(l)
alt = regierung.bilden; erst = [True]
def b(seed, s=None):
    if erst[0]:
        erst[0] = False
        _V._MARKS = None; m = _V.sondierung(); _V._MARKS = None
        sz = {f: _V.SITZE.get(f) for f in _V.F if _V.SITZE.get(f)}
        print("## Sitze", sz)
        R = ('Likud', 'Kulanu', 'JH', 'Shas', 'UTJ')
        for c, mk in m.items():
            if c[0] == 'Likud' and set(c) in (set(R), set(R) | {'YB'}):
                print("## Option", "+".join(c), sum(sz[x] for x in c), {f: (ok, v) for f, (ok, v) in mk.items()})
                ang = _V.standardangebot('Likud', c, mit_gesetz=False)
                for f in c[1:]:
                    if not mk[f][0]: print("##   ", f, "Grenze", _V.grenze(f), "warum", str(_V.summe(f, 'Likud', c, ang["halter"], None)[1])[:330])
    return alt(seed, s)
regierung.bilden = b
while s.datum < datetime.date(2015, 3, 23): spiel.woche(s)
print("##", [x[:160] for d, x in s.chronik if x.startswith(("Regierung", "Keine Regierung"))])
