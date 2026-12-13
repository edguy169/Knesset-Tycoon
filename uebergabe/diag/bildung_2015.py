"""Folgeauftrag zu v37, Punkt 3 a. Zerlegung der Regierungsbildung nach der Wahl 2015 in einem Lauf (nachgespielt mit lauf.py).
Gibt je Aufruf von regierung.bilden bis Ende 2015 die Sitze, die Optionen der Sondierung mit den Markierungen je Partei und den
Grund für ein Nein aus, dazu die Summen der Parteien für die Optionen Likud, Kulanu, JH, Shas, UTJ (mit und ohne YB) und die
Minderheit derselben mit Tolerierer. Aufruf aus dem Spielordner:
PYTHONHASHSEED=0 VERLAUF_ORDNER=/tmp/probe [KT_SAAT_VERSATZ=100] python3 uebergabe/diag/bildung_2015.py Lauf"""
import sys, runpy, os; sys.path.insert(0, ".")
import kern.regierung as RG
V = RG._V; bOrig = RG.bilden; n = [0]
ZIEL = ("Likud", "Kulanu", "JH", "Shas", "UTJ")
def bilden2(seed, s=None):
    if s is None or s.datum.year > 2015: return bOrig(seed, s)
    n[0] += 1
    print(f"== Bildung {n[0]}, {s.datum}, Sitze", {f: V.SITZE[f] for f in V.F if V.SITZE.get(f)}, "Kandidaten", dict(V.KANDIDAT), flush=True)
    alt = sys.argv; sys.argv = ["vtest.py", "1"] + RG.REGELN
    try:
        V._MARKS = None; V._ANG.clear(); V._BWC[0] = {}
        marks = V.sondierung()
        for c, m in sorted(marks.items(), key=lambda x: -sum(1 for v in x[1].values() if v[0])):
            if not any(f in c for f in ZIEL[:1]) and "ZU" not in c: continue
            print("   Option", c, {f: (ok, round(float(w), 1) if isinstance(w, (int, float)) else str(w)[:60]) for f, (ok, w) in m.items()}, flush=True)
        for combo in [ZIEL, ZIEL + ("YB",)]:
            c = tuple(f for f in combo if V.SITZE.get(f))
            if "Likud" not in c: continue
            h = V.verteilen("Likud", c[1:], {f: 1 for f in c}, {}) if hasattr(V, "verteilen") else {}
            print("   Summen", c, "Sitze", sum(V.SITZE[f] for f in c), {f: V.summe(f, "Likud", c, h, None) for f in c}, flush=True)
        c = tuple(f for f in ZIEL if V.SITZE.get(f)); ges = sum(V.SITZE[f] for f in c)
        for t in [f for f in V.F if V.SITZE.get(f) and f not in c]:
            if ges + V.SITZE[t] < 61: continue
            h = V.verteilen("Likud", c[1:], {f: 1 for f in c}, {})
            print("   Minderheit", c, "Tolerierer", t, {f: round(float(V.summe(f, "Likud", c, h, None, tolq=(t,))[0]), 1) for f in c}, "Tolerierer selbst", V.summe(t, "Likud", c, h, None, tol=(t,), tolq=(t,)), flush=True)
    except Exception as e: print("   Fehler", repr(e), flush=True)
    finally: sys.argv = alt; V._MARKS = None; V._ANG.clear()
    r = bOrig(seed, s)
    print("   Ergebnis", {k: r.get(k) for k in ("combo", "tolerierer", "versuch", "kopf")}, flush=True)
    return r
RG.bilden = bilden2
import kern.spiel as SP
if hasattr(SP, "regierung"): SP.regierung.bilden = bilden2
sys.argv = ["lauf.py", sys.argv[1]]
os.environ.setdefault("VERLAUF_BIS", "2016-01-01")
runpy.run_path("tests/verlauf/lauf.py", run_name="__main__")
