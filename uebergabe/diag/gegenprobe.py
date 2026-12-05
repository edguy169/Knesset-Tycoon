"""Gegenprobe im laufenden Spiel. Rechnet am Stichtag die Wahlabsicht mit Amtsbonus und schaltet dann einzelne Teile ab,
um zu sehen, was eine Partei gegenüber dem Start bewegt. Aufruf: python3 uebergabe/diag/gegenprobe.py Startwert Datum"""
import sys, os, datetime, copy; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from kern import spiel, waehler as W, modell as MM, wahl
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-")))
VG0 = dict(zip(W.PAARE, map(float, W.VG))); 
s = spiel.neues_spiel(sd)
KAND0 = copy.deepcopy(MM.KANDIDATEN); POS0 = copy.deepcopy(W.M.D["positionen"]); ANT0 = copy.deepcopy(W.M.D["anteile"]); SP0 = copy.deepcopy(W.M.D["spannen"]); BET0 = copy.deepcopy(W.M.D["beteiligung"])
while s.datum < bis: spiel.woche(s)
listen = getattr(s, "listen", None) or W._START_LISTEN
def zeige(tag):
    W.AMT_AKTIV[0] = True; W.V = W.vorb(W.P); a, _ = W.anteile_land()
    sz = wahl.knessetwahl(dict(a), W.ANDERE_ANTEIL, [])
    print(f"{tag:34}", " ".join(f"{'+'.join(x[:4] for x in listen.get(L, [L]))[:14]} {100*v:4.1f}" for L, v in sorted(a.items(), key=lambda z: -z[1]) if v > 0.02), flush=True)
zeige("Stand im Spiel")
Z = W.ZUSATZ; W.ZUSATZ = None; zeige("ohne Laune und Themen"); W.ZUSATZ = Z
wk, mw = dict(W.WAHLKAMPF), dict(MM.MOB_WK); 
mob = dict(MM.MOB); MM.MOB.clear(); zeige("ohne Mobilisierung der Politiker"); MM.MOB.update(mob)
vg = np.array(W.VG, float); W.VG = np.array([VG0.get(k, 0.0) for k in W.PAARE]); zeige("Bindung wie beim Start"); W.VG = vg
k = copy.deepcopy(MM.KANDIDATEN); cs = dict(MM.CHEF_STATT)
for L in list(MM.KANDIDATEN):
    if L in KAND0: MM.KANDIDATEN[L] = KAND0[L]
zeige("Kandidaten wie beim Start"); MM.KANDIDATEN.clear(); MM.KANDIDATEN.update(k)
p = copy.deepcopy(W.M.D["positionen"])
for q in POS0: W.M.D["positionen"][q] = POS0[q]
MM._GEO.clear(); zeige("Positionen der Parteien wie beim Start"); W.M.D["positionen"].update(p); MM._GEO.clear()
sp = copy.deepcopy(W.M.D["spannen"]); W.M.D["spannen"].update(copy.deepcopy(SP0)); MM._GEO.clear(); zeige("Spannen der Milieus wie beim Start"); W.M.D["spannen"].update(sp); MM._GEO.clear()
an = copy.deepcopy(W.M.D["anteile"]); W.M.D["anteile"].update(copy.deepcopy(ANT0)); zeige("Anteile wie beim Start"); W.M.D["anteile"].update(an)
be = copy.deepcopy(W.M.D["beteiligung"]); W.M.D["beteiligung"].update(copy.deepcopy(BET0)); zeige("Beteiligung wie beim Start"); W.M.D["beteiligung"].update(be)
t = W._teilung; W._teilung = lambda: None; s_ = dict(W.SICHT); W.SICHT.clear(); zeige("ohne Teilung und Sichtbarkeit"); W._teilung = t; W.SICHT.update(s_)
w = dict(W.WIRK); W.WIRK.clear(); zeige("ohne Abzug an der Hürde"); W.WIRK.update(w)
a_ = dict(W.ASC_VERSATZ); W.ASC_VERSATZ.clear(); zeige("ohne Ausgangswert"); W.ASC_VERSATZ.update(a_)
print("Chefs", {p_: (c[0].split()[-1], c[1], round(c[2])) for p_, c in W.CHEF_AKTUELL.items() if p_ in ("Likud", "Kulanu", "Awoda", "Yesh Atid", "Yisrael Beiteinu")})
