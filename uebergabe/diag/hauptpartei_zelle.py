"""Nächste Partei mit Wahlgeschichte je Milieu, Flügel und Anteil (Folgeauftrag zu v7, Punkt 2). Nähe ist die mittlere Nähe der
Partei zu den Stützstellen der Gruppe im Flügel. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/hauptpartei_zelle.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import numpy as np
def naehe():
    from kern import waehler as W
    import kern.modell as MM
    V = W.V; D = W.M.D; out = {}
    for m in MM.MIL:
        for f, fl in enumerate(D["fluegel"][m]):
            for an in MM.ANT:
                g = MM.GRUPPEN.index((m, an)); w = V["wts"][g, 243 * f:243 * (f + 1)]
                out[(m, f, an)] = {p: float((V["issue"][g, W.PARTEIEN.index(p), 243 * f:243 * (f + 1)] * w).sum() / w.sum()) for p in W.KAND[m]}
    return out
if __name__ == "__main__":
    from kern import waehler as W
    for (m, f, an), d in naehe().items():
        r = sorted(d.items(), key=lambda kv: -kv[1])
        print(f"{m[:18]:18s} {W.M.D['fluegel'][m][f]['name'][:20]:20s} {an:6s} " + "  ".join(f"{p[:9]} {v:.3f}" for p, v in r[:4]) + f"   (Milieu: {W.ANKER.get(m)})")
