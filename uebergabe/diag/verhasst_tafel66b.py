"""Folgeauftrag zu v65, Punkt 1 b. Anteil der Prinzipientreuen je Milieu und Flügel, für die eine Partei in Frage kommt (Schmerzgrenze und
Vorauswahl, Feld ok des Wählermodells, mit den Gewichten der Stützstellen), 2015. Nur gelesen."""
import sys, os, numpy as np
sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W, themen as T
import kern.modell as MM
s = spiel.neues_spiel(0); A = sys.modules["abgeleitet"]; f = {}
alt = W.M.gleichgewicht
def gl(Q, V, *a, **k):
    if "V" not in f and V.get("ok") is not None and V.get("konz_f") is not None: f.update(V=V, P=list(W.PARTEIEN))
    return alt(Q, V, *a, **k)
W.M.gleichgewicht = gl; W.anteile_land(); V = f["V"]; P = f["P"]
wahl = [p for p in ("Likud", "Kulanu", "Awoda", "Hatnua", "Yesh Atid", "Meretz", "Yisrael Beiteinu", "Jüdisches Heim", "Tkuma", "Otzma", "Shas", "UTJ", "Yachad", "Zehut", "Ra'am", "Hadash", "Balad", "Ta'al") if p in P]
print("Anteil in Prozent, für den die Partei in Frage kommt. * verhasst nach 332, ! verhasst nach -2")
for a in ("prinz", "prag"):
    print("==", a)
    for m in W.MIL:
        g = MM.GRUPPEN.index((m, a)); ok = np.asarray(V["ok"][g]); w = np.asarray(V["wts"][g]); n = len(w) // 243
        z = []
        for p in wahl:
            j = P.index(p); x = 100 * float((ok[j] * w).sum() / w.sum())
            z.append(f"{p[:9]} {x:.0f}" + ("*" if T._verhasst(m, p) else "") + ("!" if any(A.REL[m].get(q, 0) <= -2 for q in A.ZIEL.get(p, [])) else ""))
        print(f"{m[:16]:16s}", " ".join(z))
        if m == "Säkulares Zentrum":
            for fl in range(n):
                sl = slice(243 * fl, 243 * (fl + 1)); wf = w[sl].sum()
                if wf <= 0: continue
                nm = W.M.D["fluegel"][m][fl]["name"] if fl < len(W.M.D["fluegel"][m]) else str(fl)
                print("     ", nm, " ".join(f"{p[:9]} {100*float((ok[P.index(p)][sl]*w[sl]).sum()/wf):.0f}" for p in wahl))
