"""R1 (Bericht v35). Summen in der Nachverhandlung im März 2021, Lauf 13. Aufruf aus dem Spielordner: PYTHONHASHSEED=0 VERLAUF_ORDNER=/tmp/probe python3 uebergabe/diag/r1_lauf13_nv.py 13"""
import sys, runpy, os; sys.path.insert(0, ".")
import kern.spiel as SP, kern.regierung as RG, kern.koalition as KO
V = RG._V; on = [False]; sOrig = V.summe; nvOrig = KO.nachverhandlung
def summe2(f, kopf, c, halter, gesetz, *a, **k):
    r = sOrig(f, kopf, c, halter, gesetz, *a, **k)
    if on[0] and "VL" in c and f in ("VL", "Likud", "Partei Gantz+Yesh Atid"):
        print("   summe", f, "Option", c, "Gesetz", gesetz, "HALTER_OHNE gesetzt" if V.HALTER_OHNE[0] else "", round(float(r[0]), 1), r[1] if len(str(r[1])) < 300 else str(r[1])[:300], flush=True)
    return r
def nv2(s, erweitern=False, ohne=None):
    if s.datum.isoformat() >= "2021-03-08" and s.datum.isoformat() <= "2021-03-15": on[0] = True
    try: return nvOrig(s, erweitern, ohne)
    finally:
        on[0] = False
        if s.datum.isoformat() >= "2021-03-15": os._exit(0)
V.summe = summe2; KO.nachverhandlung = nv2
sys.argv = ["lauf.py", sys.argv[1]]
runpy.run_path("tests/verlauf/lauf.py", run_name="__main__")
