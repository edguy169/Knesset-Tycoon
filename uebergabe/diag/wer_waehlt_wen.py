"""Wer wählt wen, je Milieu, Flügel und Anteil (Folgeauftrag zu v7, Punkte 2 und 4). Ohne Ausgangswert, jede Partei allein.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/wer_waehlt_wen.py [ohne_bindung] [alle]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import numpy as np
def bild(ohne_bindung=False):
    from kern import waehler as W, spiel
    import kern.modell as MM
    s = spiel.neues_spiel(0)
    start = {L: list(ps) for L, ps in W._START_LISTEN.items()}; listen = {p: [p] for ps in start.values() for p in ps}
    alt = dict(W.PARTEI_ASC); vg = np.array(W.VG, float)
    for p in W.PARTEI_ASC:
        if W.PARTEI_ASC[p] > -40: W.PARTEI_ASC[p] = 0.0
    if ohne_bindung: W.VG = np.zeros(len(W.VG))
    try:
        W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R
        out = {}
        for m in MM.MIL:
            for f, fl in enumerate(W.M.D["fluegel"][m]):
                for an in MM.ANT:
                    g = MM.GRUPPEN.index((m, an))
                    out[(m, fl["name"], an)] = {p: 100 * float(R["share_PF"][g, f, j]) for j, p in enumerate(W.PARTEIEN)}
    finally:
        W.VG = vg; W.PARTEI_ASC.update(alt); W.anteile_land(asc=W.setze_listen(start))
    return out
if __name__ == "__main__":
    b = bild("ohne_bindung" in sys.argv)
    for (m, fn, an), sh in b.items():
        if "alle" not in sys.argv and m not in ("Säkulares Zentrum", "Traditionelle", "Nationalreligiöse"): continue
        top = sorted(sh.items(), key=lambda kv: -kv[1])[:6]
        print(f"{m[:18]:18s} {fn[:20]:20s} {an:6s} " + "  ".join(f"{p[:9]} {v:4.1f}" for p, v in top if v >= 1.0))
