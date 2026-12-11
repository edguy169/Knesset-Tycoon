import sys, os
sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1])
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(1)
ls = getattr(s, "listen", None) or W._START_LISTEN
P4 = ["Hadash", "Ra'am", "Balad", "Ta'al"]
def anteile():
    W.setze_listen(ls); W.anteile_land(); R = W.M.R; out = {}
    for p in P4:
        j = W.PARTEIEN.index(p); num = den = 0.0
        for g, (m, an) in enumerate(MM.GRUPPEN):
            if m != "Arabische Bürger": continue
            gew = W.M.D["anteile"][m][an] * W.M.D["beteiligung"][m][an]
            num += gew * float(R["share_P"][g, j]); den += gew
        out[p] = 100 * num / den
    t = sum(out.values()); return {p: round(100 * v / t, 1) for p, v in out.items()}
print("mit Versatz 2015", anteile())
alt = {p: W.PARTEI_ASC[p] for p in P4}; mitte = sum(alt.values()) / 4
for p in P4: W.PARTEI_ASC[p] = mitte
print("ohne Versatz (alle gleich)", anteile())
for p in P4: W.PARTEI_ASC[p] = alt[p]
print("Versatz", {p: round(v, 2) for p, v in alt.items()})
