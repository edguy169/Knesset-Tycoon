"""Folgeauftrag zu v25, Schritt 5. Optionen der Sondierung bei der ersten Regierungsbildung ab einem Datum, mit den Summen aller Partner,
und welche Option ohne Rotation allen ein Ja bringt. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/bildung_optionen.py LAUF AB(JJJJ-MM-TT)"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel, regierung
from kern.regierung import _V
l = int(sys.argv[1]); ab = datetime.date.fromisoformat(sys.argv[2]); s = spiel.neues_spiel(l)
alt = regierung.bilden; fertig = [False]
def b(seed, s_=None):
    if not fertig[0] and s.datum >= ab:
        fertig[0] = True
        _V._MARKS = None; m = _V.sondierung(); _V._MARKS = None
        sz = {f: _V.SITZE.get(f) for f in _V.F if _V.SITZE.get(f)}
        print("##", s.datum, "Sitze", sz, "Kandidaten", dict(_V.KANDIDAT))
        ok = [(c, mk) for c, mk in m.items() if all(x[0] for x in mk.values())]
        print("## Optionen mit allen ja:", len(ok), "von", len(m))
        for c, mk in sorted(ok, key=lambda z: -z[1][z[0][0]][1])[:12]:
            print("##   ", "+".join(c), sum(sz.get(x, 0) for x in c), {f: v for f, (o, v) in mk.items()})
        r = alt(seed, s_); print("## gebildet", r.get("combo"), "Rotation", r.get("rot")); return r
    return alt(seed, s_)
regierung.bilden = b
while s.datum < datetime.date(2023, 1, 1) and not fertig[0]: spiel.woche(s)
print("##", [x[:150] for d, x in s.chronik if str(d) >= str(ab) and (x.startswith("Regierung") or "Rotation" in x)][:6])
