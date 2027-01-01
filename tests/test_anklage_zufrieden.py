"""264 Ein Verfahren trifft einen Politiker bei zufriedenen eigenen Leuten kaum, bei unzufriedenen und bei allen anderen voll. 265 Lobby."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel, personen as PE, waehler as W, wahlneu as N, politiker as PO, koalition as KO
s = spiel.neues_spiel(1)
for _ in range(14): spiel.woche(s)
p = PO.chef(s, "Likud"); j = W.PARTEIEN.index("Likud"); alt = W.ZUSATZ; Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
def fall(z):
    Z[:, j] = z; W.ZUSATZ = Z; return {m: PE.recht_faktor(s, p, m) for m in W.MIL}
gut, schlecht = fall(0.1), fall(-0.4)
assert abs(gut["Traditionelle"] - PE.ANKLAGE_REST) < 1e-9 and gut["Säkulares Zentrum"] == 1.0 and schlecht["Traditionelle"] == 1.0
fall(0.1); v = {m: N.beliebtheit(p, m) for m in W.MIL}; PE._bel_recht(p, -10); n = {m: N.beliebtheit(p, m) for m in W.MIL}; W.ZUSATZ = alt
assert v["Traditionelle"] - n["Traditionelle"] < 3 < v["Säkulares Zentrum"] - n["Säkulares Zentrum"], (v, n)
print("ok")
