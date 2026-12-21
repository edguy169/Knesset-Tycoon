"""Nachtrag 1 zu Folgeauftrag zu v64, a. Erweiterung und Nachverhandlung 2015 bis 2018, alle Summen von Optionen mit der Zionistischen
Union (Fraktion ZU), nur mitgeschrieben, der Lauf bleibt unverändert. Je Versuch der Kopf, die alten Partner und die ZU.
Aufruf (im Stand-Ordner) PYTHONHASHSEED=0 python3 erw_zu_probe65.py STARTWERT [BIS]"""
import sys, os, datetime, collections
sys.path.insert(0, os.getcwd())
from kern import spiel, koalition as KO
from kern.regierung import _V as V
bis = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2018, 12, 31)
s = spiel.neues_spiel(int(sys.argv[1]))
an = [None]; log = collections.OrderedDict()
_su = V.summe
def su(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    r = _su(f, kopf, combo, halter, gesetz, tol, tolq)
    if an[0] and "ZU" in combo:
        log.setdefault((an[0], tuple(combo)), {})[(f, str(gesetz)[:50])] = round(float(r[0]), 1)
    return r
V.summe = su
for name in ("erweiterung", "nachverhandlung"):
    alt = getattr(KO, name)
    def wrap(*a, _alt=alt, _n=name, **k):
        an[0] = f"{s.datum} {_n}"
        try: return _alt(*a, **k)
        finally: an[0] = None
    setattr(KO, name, wrap)
while s.datum < bis: spiel.woche(s)
print("Regierung Ende 2018", s.regierung.get("koalition"), "erw_log", getattr(s, "erw_log", [])[:10])
for (t, c), d in log.items():
    print(t, "+".join(c), {f"{f} {g}": v for (f, g), v in list(d.items())[:12]})
print("Versuche mit ZU", len(log))
