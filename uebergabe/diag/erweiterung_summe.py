"""Diagnose (Folgeauftrag zu v10, C). Summe einer Partei außerhalb der Regierung beim Erweiterungsversuch, mit allen Zeilen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/erweiterung_summe.py LAUF"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel, koalition as K
from kern.regierung import _V
l = int(sys.argv[1]); s = spiel.neues_spiel(l); alt = _V.summe; an = [False]; gesehen = set()
def su(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    r = alt(f, kopf, combo, halter, gesetz, tol, tolq)
    if an[0] and f not in s.regierung["koalition"] and f not in gesehen:
        gesehen.add(f); V = _V
        prog = V.programm(f, halter, kopf) * V.tg(f, 0)
        ae = -5 * V.aerger_sitze(f, [q for q in combo if q != f]) * V.tg(f, 2)
        bwk = (lambda b: b / 5 if (b < 0 or "--bwhalb" not in sys.argv) else b / 10)(V.BW[(f, kopf)] - V.BWMITTE)
        bwp = sum(V.BW[(f, q)] / 5 for q in combo if q not in (f, kopf) and V.BW[(f, q)] < 0)
        gr = -V.groll(f, kopf) / 4
        kand = -20 if (f in V.KANDIDAT and f != kopf) else 0
        meine = [x for x, h in halter.items() if h == f]
        sa = V.SITZE[f] / (sum(V.SITZE[x] for x in combo) or 1); gew = sum(V.GEWICHT[x] for x in meine if x in V.GEWICHT)
        res = V.K('GEWICHT', 5) * (gew - sa * 20) * V.tg(f, 1)
        rest = r[0] - prog - ae - bwk - bwp - gr - kand - res
        print(f"## {s.datum} {f} ({V.CH[f]['typ']}) unter {kopf} Summe {r[0]:.1f} | Programm {prog:.1f} | Ärger der Wähler {ae:.1f} | Verhältnis zum Kopf {bwk:.1f} | zu den Partnern {bwp:.1f} | Groll {gr:.1f} | zweiter Kandidat {kand} | Ressorts {meine} gegen Sitzanteil {res:.1f} | Rest (Regierungswille, Wünsche, Gesetz) {rest:.1f} | Gesetz {gesetz}")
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
