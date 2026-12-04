import sys, datetime, numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
from kern import spiel, waehler as W
import kern.modell as MM
D = datetime.date
CAP = {}; FLAG = [False]
_orig = W.M.gleichgewicht
def cap(Q, V, *a, **k):
    if FLAG[0] and "neu" not in CAP: CAP["neu"] = (Q, V, list(W.LN))
    return _orig(Q, V, *a, **k)
W.M.gleichgewicht = cap
_al = W.anteile_land
def al(*a, **k):
    FLAG[0] = True; CAP.pop("neu", None)
    try: return _al(*a, **k)
    finally:
        FLAG[0] = False
        if "neu" in CAP: CAP["Q"], CAP["V"], CAP["LN"] = CAP.pop("neu"); CAP["frisch"] = True
W.anteile_land = al
PS = sys.argv[4].split(","); MIL = sys.argv[5]
s = spiel.neues_spiel(int(sys.argv[1])); a, b = [D(*map(int, x.split("-"))) for x in sys.argv[2:4]]; nch = 0
def g_(Q, k, G, Pn):
    x = Q.get(k)
    if x is None: return np.zeros((G, Pn))
    x = np.array(x)
    return np.broadcast_to(x[None, :] if x.ndim == 1 else x, (G, Pn))
while s.datum < b:
    spiel.woche(s)
    ev = [x[1][:100] for x in s.chronik[nch:] if any(p in x[1] for p in PS) and not any(k in x[1] for k in ("Kommunal", "Rat ", "PR-Aktion", "Stimmteilung "))]; nch = len(s.chronik)
    if s.datum >= a and CAP.pop("frisch", False) and len(CAP["LN"]) == len(W.LN):
        Q, V = CAP["Q"], CAP["V"]; G, Pn = len(MM.GRUPPEN), len(MM.PARTEIEN)
        gi = [g for g, (m, an) in enumerate(MM.GRUPPEN) if m == MIL]
        wm = {L: d.get(MIL, 0) for L, d in (getattr(s, "wahl_milieu", {}) or {}).items()}; tot = sum(wm.values()) or 1
        teile = " ".join(f"{L}:{100*x/tot:.0f}" for L, x in sorted(wm.items(), key=lambda z: -z[1])[:3])
        out = []
        for p in PS:
            if p not in MM.PARTEIEN: continue
            j = MM.PARTEIEN.index(p); w = V["wts"]
            L = next((L for L, ps in W.LISTEN.items() if p in ps), None); l = W.LN.index(L) if L in W.LN else None
            for g in gi:
                an = MM.GRUPPEN[g][1]
                iss = float((V["issue"][g, j] * w[g] * V["ok"][g, j]).sum() / max(1e-9, (w[g] * V["ok"][g, j]).sum()))
                comp = dict(iss=iss, ki=Q["gamma"]*V["ki"][g, j], B=Q["delta"]*np.array(Q["fix_B"])[g, j]/100,
                    zus=g_(Q,"zusatz",G,Pn)[g, j], wk=g_(Q,"wk",G,Pn)[g, j], wirk=g_(Q,"wirk",G,Pn)[g, j], vers=g_(Q,"asc_versatz",G,Pn)[g, j],
                    teil=g_(Q,"teilung",G,Pn)[g, j]/V["tau"][g], candp=np.array(V.get("cand_p", np.zeros((G,Pn))))[g, j],
                    cand=V["cand"][g, l] if l is not None else 0, asc=Q.get("asc", {}).get(L, 0))
                comp["SUM"] = sum(comp.values())
                out.append(f"{p[:4]}/{an[:4]} ok{V['ok'][g, j].mean():.1f} " + " ".join(f"{k} {v:+.2f}" for k, v in comp.items()))
        print(s.datum, teile); [print("   ", o) for o in out]
        if ev: print("   EV", ev[:4])
