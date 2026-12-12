"""R1 (Bericht v35). Lauf nachstellen bis eine Regierung die Vereinte Liste aufnimmt, Summen der Beteiligten. Aufruf aus dem Spielordner: PYTHONHASHSEED=0 VERLAUF_ORDNER=/tmp/probe python3 uebergabe/diag/r1_lauf13.py 13"""
import sys, runpy, os; sys.path.insert(0, ".")
import kern.spiel as SP, kern.regierung as RG
V = RG._V; orig = SP.woche; done = [False]
def w2(s):
    k0 = tuple(s.regierung.get("koalition") or ())
    orig(s)
    k = tuple(s.regierung.get("koalition") or ()); t = tuple(s.regierung.get("tolerierer") or ())
    if not done[0] and "VL" in k and "VL" not in k0:
        done[0] = True
        alt = sys.argv; sys.argv = ["vtest.py", "1"] + RG.REGELN
        print(s.datum, "neu", k, "Tol", t, "Chronik", [x for d, x in s.chronik[-8:]], flush=True)
        kopf = k[0]; halter = {r: h for r, h in (s.regierung.get("ressorts") or {}).items()}
        for f in k + t:
            try:
                sm, why = V.summe(f, kopf, k if f in k else k + (f,), halter, None, tolq=t if f in k else [x for x in t if x != f], **({} if f in k else {"tol": (f,)}))
                print("  ", f, "Summe", round(float(sm), 1), "Grenze", V.grenze(f), "Teile", why, flush=True)
            except Exception as e: print("  ", f, "Fehler", repr(e)[:200])
        sys.argv = alt
        os._exit(0)
SP.woche = w2
sys.argv = ["lauf.py", sys.argv[1]]
runpy.run_path("tests/verlauf/lauf.py", run_name="__main__")
