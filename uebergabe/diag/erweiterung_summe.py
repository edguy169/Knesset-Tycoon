"""Diagnose (Folgeauftrag zu v10, C). Summe einer Partei außerhalb der Regierung beim Erweiterungsversuch, mit allen Zeilen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/erweiterung_summe.py LAUF"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel, koalition as K
from kern.regierung import _V
l = int(sys.argv[1]); s = spiel.neues_spiel(l); alt = _V.summe; an = [False]; gesehen = set()
def su(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    r = alt(f, kopf, combo, halter, gesetz, tol, tolq)
    if an[0] and f not in s.regierung["koalition"] and f not in gesehen:
        gesehen.add(f); print(f"## {s.datum} {f} unter {kopf} in {'+'.join(combo)} Summe {r[0]:.1f} | {str(r[1])[:600]}")
    return r
_V.summe = su
alt_e = K.erweiterung
def erw(s_):
    an[0] = True
    try: return alt_e(s_)
    finally: an[0] = False
K.erweiterung = erw
while s.datum < datetime.date(2018, 6, 1) and len(gesehen) < 4: spiel.woche(s)
print("## Ende", s.datum, s.regierung.get("koalition"), getattr(s, "erw_log", [])[:4], [x[:90] for d, x in s.chronik if x.startswith(("Regierung", "Keine", "Erweiterung"))][:6])
