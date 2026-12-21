"""Folgeauftrag zu v63, Punkt 1 b. Probe zum gemeinsamen Staat. Protokolliert für das Gesetz das Einbringen (Fraktion, Richtung d,
Option, Druck, Haltung aller Parteien, Stand in erledigt) und die Abstimmung (Farben der Partner, Stimmen von außen, Ergebnis).
Aufruf (im Ordner des Spiels) python staat_probe64.py STARTWERT BIS"""
import sys, os
sys.path.insert(0, os.getcwd()); sys.path.insert(0, os.path.join(os.getcwd(), "tests", "verlauf"))
sw, bis = int(sys.argv[1]), sys.argv[2]
G = "gemeinsamer Staat mit gleicher Staatsbürgerschaft"
import kern.koalition as KO
from kern import gesetze as GZ
from kern.vt import vtest as _V
_ab = KO.abstimmen
def ab(s):
    if s.laufend and s.laufend[1] == G:
        f, g, d = s.laufend[:3]
        e = GZ.A.G[g]["achsen"]["N"]; i = max(0, min(len(e["opts"]) - 1, e["start"] + d))
        print(f"{s.datum} ABSTIMMUNG eingebracht von {f}, d {d}, Option {e['opts'][i][0]}, Start {e['start']}, erledigt vorher {s.erledigt.get(g)}, Druck {(g, d) in getattr(s, '_druck_kand', set())}", flush=True)
        print("   Haltung", {p: GZ.A.haltung(p, g) for p in GZ.A.POS if p in _V.HAUPT.values()}, flush=True)
        koal = s.regierung["koalition"]; sz = KO.sitze_f(s)
        st = lambda q: KO.stufe(s.zufrieden.get(q, 60), _V.CH[q]["typ"])
        print("   Partner", {q: GZ.farbe(q, g, d, s.erledigt, st(q)) for q in koal if q != f}, flush=True)
        print("   außen", {q: KO.stimme_aussen(s, q, g, d) for q, n in sz.items() if q not in koal and n and q != f}, flush=True)
        r = _ab(s)
        print(f"   erledigt nachher {s.erledigt.get(g)}", flush=True)
        return r
    return _ab(s)
KO.abstimmen = ab
import kern.spiel as SP
_mel = None
os.environ.setdefault("VERLAUF_ORDNER", "/tmp/probe_staat"); os.makedirs(os.environ["VERLAUF_ORDNER"], exist_ok=True)
os.environ["VERLAUF_BIS"] = bis
import lauf
lauf.main(sw)
