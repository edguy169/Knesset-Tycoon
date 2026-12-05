"""Erste Regierungsbildung eines Laufs im Einzelnen. Sitze, Ergebnis mit Partnern und Tolerierern, Summen der Tolerierer und die
Mehrheitsoptionen der Kandidaten mit den Parteien, an denen sie scheitern. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/minderheit.py Startwert"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, regierung as R
V = R._V; orig = R.bilden; fertig = []
def b(seed, s=None):
    r = orig(seed, s)
    if not fertig:
        fertig.append(1)
        print("Sitze", {f: V.SITZE[f] for f in V.F if V.SITZE.get(f)})
        print("Ergebnis Kopf", r.get("kopf"), "Partner", r.get("combo"), "Tolerierer", r.get("tolerierer"), "Versuch", r.get("versuch"))
        alt = sys.argv; sys.argv = ["vtest.py", "1"] + R.REGELN
        try:
            P = tuple(r.get("combo") or ()); T = tuple(r.get("tolerierer") or ()); kopf = r.get("kopf")
            if T and kopf:
                ang = V.standardangebot(kopf, P, mit_gesetz=False); halter = ang[0] if isinstance(ang, tuple) else ang
                for t in T:
                    try: print("   Tolerierer", t, V.SITZE[t], "Summe", round(V.summe(t, kopf, P + (t,), halter, None, tol=(t,), tolq=[x for x in T if x != t])[0], 1), "Groll gegen Kopf", round(V.groll(t, kopf)), "Beziehungswert", round(V.BW[(t, kopf)]))
                    except Exception as e: print("   Tolerierer", t, "Fehler", e)
            V._MARKS = None; M = V.sondierung()
            for k in V.KANDIDAT:
                opts = [(sum(V.SITZE[f] for f in c), c, m) for c, m in M.items() if c and c[0] == k and sum(V.SITZE[f] for f in c) >= 61]
                opts.sort(key=lambda o: sum(1 for x in o[2].values() if not x[0]))
                for n, c, m in opts[:5]: print("   Mehrheit", k, n, "+".join(c), "nein von", {f: (round(x[1], 1) if len(x) > 1 and isinstance(x[1], (int, float)) else "") for f, x in m.items() if not x[0]})
        finally:
            sys.argv = alt; V._MARKS = None; V._ANG.clear()
    return r
R.bilden = b
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum.year == 2015 and s.datum.month < 4 and not fertig: spiel.woche(s)
