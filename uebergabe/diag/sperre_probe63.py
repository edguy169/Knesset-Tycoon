"""Folgeauftrag zu v62 v2, 2c. Probe zu 386. Protokolliert liberal_gegen und ermittelt_mp in einem Zeitfenster eines Laufs.
Aufruf (im Ordner des Spiels) python sperre_probe63.py STARTWERT VON BIS"""
import sys, os, json, collections
sys.path.insert(0, os.getcwd()); sys.path.insert(0, os.path.join(os.getcwd(), "tests", "verlauf"))
sw, von, bis = int(sys.argv[1]), sys.argv[2], sys.argv[3]
import kern.personen as PE
LOG = collections.Counter(); _lg, _em = PE.liberal_gegen, PE.ermittelt_mp
def lg(a, b):
    r = _lg(a, b); s = PE._SPIEL[0]
    if s and von <= str(s.datum) <= bis and b and "Netanyahu" in str(b):
        p = next((x for x in s.politiker if x["name"] == a), None)
        LOG[(str(s.datum), a, b, r, PE.angeklagt_name(b), _em(b), round(p["pos"].get("F", 0.0), 1) if p else None,
             tuple(v[1] for v in getattr(s, "verfahren", []) if v[0] == b))] += 1
    return r
PE.liberal_gegen = lg
os.environ.setdefault("VERLAUF_ORDNER", "/tmp/probe386")
import lauf
lauf.main(sw)
for k, n in sorted(LOG.items()): print(n, k)
