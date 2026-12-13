"""FAM 6 (Bericht v36). Summen in der Nachverhandlung um ein Datum, wenn die Vereinte Liste in der Option steht. Nachgespielt mit lauf.py.
Aufruf aus dem Spielordner: PYTHONHASHSEED=0 VERLAUF_ORDNER=/tmp/probe [KT_SAAT_VERSATZ=100] python3 uebergabe/diag/nv_vl_lauf.py Lauf Von Bis"""
import sys, runpy, os; sys.path.insert(0, ".")
import kern.spiel as SP, kern.regierung as RG, kern.koalition as KO
V = RG._V; on = [False]; sOrig = V.summe; nvOrig = KO.nachverhandlung
von, bis = sys.argv[2], sys.argv[3]
def summe2(f, kopf, c, halter, gesetz, *a, **k):
    r = sOrig(f, kopf, c, halter, gesetz, *a, **k)
    if on[0] and "VL" in c:
        print("   summe", f, "Kopf", kopf, "Option", c, "Gesetz", gesetz, "HALTER_OHNE" if V.HALTER_OHNE[0] else "", round(float(r[0]), 1), str(r[1])[:200], flush=True)
    return r
def nv2(s, erweitern=False, ohne=None):
    if von <= s.datum.isoformat() <= bis: on[0] = True
    try: return nvOrig(s, erweitern, ohne)
    finally:
        on[0] = False
        if s.datum.isoformat() > bis: os._exit(0)
V.summe = summe2; KO.nachverhandlung = nv2
sys.argv = ["lauf.py", sys.argv[1]]
runpy.run_path("tests/verlauf/lauf.py", run_name="__main__")
