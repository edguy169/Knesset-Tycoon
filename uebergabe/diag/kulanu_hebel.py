"""Messskript zum Bericht v24 (Auftrag Punkt 5). Grundwert von Kulanu am Starttag (ohne Ausgangswert und ohne Bonus für das Amt) bei
geänderter Lage (Positionen auf den Achsen) oder Bindung, im Land und je Milieu, dazu Likud. Nur lesen, nichts wird gespeichert.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/kulanu_hebel.py [ACHSE=WERT ...] [span:MILIEU:ACHSE=LO,HI] [gew:MILIEU:ACHSE=WERT]
ACHSE=WERT setzt die Position von Kulanu, span: die Spanne eines Milieus (Lage der Wähler), gew: das Gewicht einer Achse im Milieu."""
import sys; sys.path.insert(0, ".")
import numpy as np
from kern import spiel as _spiel, waehler as W, modell as MM
_s = _spiel.neues_spiel(0)
A = sys.modules["abgeleitet"]
KURZ_M = {"SP": "Säkulare Peripherie", "SZ": "Säkulares Zentrum", "TR": "Traditionelle", "RU": "Russischsprachige", "NR": "Nationalreligiöse", "DR": "Drusen"}
for arg in [a for a in sys.argv[1:] if a != "amt=1"]:
    k, v = arg.split("=")
    if k in "WRSFN": W.M.D["positionen"]["Kulanu"][k] = float(v); A.POS["Kulanu"][k] = float(v)
    elif k.startswith("span:"):
        _, m, x = k.split(":"); m = KURZ_M.get(m, m); lo, hi = map(float, v.split(","))
        W.M.D["spannen"][m][x] = [lo, hi] + list(W.M.D["spannen"][m][x][2:])
    elif k.startswith("fl:"):   # fl:MILIEU:NR:ACHSE=LO,HI setzt den Bereich eines Flügels
        _, m, nr, x = k.split(":"); m = KURZ_M.get(m, m); lo, hi = map(float, v.split(","))
        W.M.D["fluegel"][m][int(nr)].setdefault("bereich", {})[x] = [lo, hi]
    elif k.startswith("gew:"):
        _, m, x = k.split(":"); m = KURZ_M.get(m, m); W.M.D["gewichte"][m][x] = float(v)
for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
W.AMT_AKTIV[0] = 1 if "amt=1" in sys.argv else 0
W.setze_listen(W._START_LISTEN)
for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
a, _ = W.anteile_land(asc={L: 0.0 for L in W.LN})
R = W.M.R; D = W.M.D; reg = D["regionen"]; P = list(W.PARTEIEN); G = list(MM.GRUPPEN)
gw = np.array([sum(r["wb"] * r["anteile"][m] for r in reg.values()) * D["anteile"][m].get(an, 0.0) * D["beteiligung"][m].get(an, 1.0) for m, an in G])
sh = R["share_P"]; st = gw[:, None] * sh; tot = st.sum()
land = {p: 100 * st[:, j].sum() / tot for j, p in enumerate(P)}
print("Position Kulanu", W.M.D["positionen"]["Kulanu"], "| Land Kulanu %.1f Likud %.1f Yesh Atid %.1f Shas %.1f" % (land["Kulanu"], land["Likud"], land["Yesh Atid"], land["Shas"]))
jk, jl = P.index("Kulanu"), P.index("Likud")
for m in W.MIL:
    gi = [g for g, (mm, an) in enumerate(G) if mm == m]; t_ = st[gi].sum()
    if t_ > 0: print("   %-20s Kulanu %5.1f  Likud %5.1f" % (m, 100 * st[gi, jk].sum() / t_, 100 * st[gi, jl].sum() / t_))

# Sektor Entwicklungsstädte (Mischung wie in kern/modell.py SEKTOR_MIX), echt 2015 Likud 37,8, Kulanu 7,6, Shas 14,7, Yesh Atid 4,2, Union 6,5
mix = {m: 1000.0 * x for m, x in MM.SEKTOR_MIX["Entwicklungsstädte"].items()}
st_, t_ = W.M.region(mix); v_ = st_ / st_.sum()
print("   Entwicklungsstädte  ", " ".join("%s %.1f" % (L[:10], 100 * v_[i]) for i, L in enumerate(W.LN) if 100 * v_[i] >= 2.0))
