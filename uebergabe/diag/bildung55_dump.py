"""Folgeauftrag zu v55, Punkt 2 a. Schreibt bei der ersten Bildung 2015 alle einfachen Tabellen des Verhandlungstests (vtest) und den
Wählermix je Liste (abgeleitet.WZ) als JSON nach ARGV[2], zum Vergleich zweier Stände. Nur lesen.
Aufruf (Stand-Ordner): PYTHONHASHSEED=0 KT_AUS=wahltag python3 uebergabe/diag/bildung55_dump.py LAUF DATEI"""
import sys, json; sys.path.insert(0, ".")
import kern.regierung as RG
V = RG._V; bOrig = RG.bilden; fertig = [False]
def ser(x, tiefe=0):
    if isinstance(x, (int, float, str, bool)) or x is None: return x
    if isinstance(x, dict) and tiefe < 3: return {str(k): ser(v, tiefe + 1) for k, v in list(x.items())[:4000]}
    if isinstance(x, (list, tuple)) and tiefe < 3 and len(x) < 200: return [ser(v, tiefe + 1) for v in x]
    try: return float(x)
    except Exception: return None
def bilden2(seed, s=None):
    if s is not None and not fertig[0]:
        alt = sys.argv; sys.argv = ["vtest.py", "1"] + RG.REGELN; RG._bewertung(s)
        out = {}
        for k, v in vars(V).items():
            if k.startswith("_") or callable(v) or isinstance(v, type(sys)): continue
            j = ser(v)
            if j is not None: out[k] = j
        A = sys.modules["abgeleitet"]; out["__WZ"] = ser(A.WZ); out["__POS"] = ser(getattr(A, "POS", {}))
        json.dump(out, open(sys.argv_ziel, "w"), ensure_ascii=False, default=str); fertig[0] = True; sys.argv = alt
    return bOrig(seed, s)
sys.argv_ziel = sys.argv[2]
RG.bilden = bilden2
from kern import spiel
if hasattr(spiel, "regierung"): spiel.regierung.bilden = bilden2
s = spiel.neues_spiel(int(sys.argv[1]))
while not fertig[0] and s.datum.year == 2015: spiel.woche(s)
