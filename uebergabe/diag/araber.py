"""Arabische Listen. Verdruss, Empörung, Beteiligung und Listenform der arabischen Bürger am 9. April 2019 und am 1. November 2022,
dazu Unruhen. Echt April 2019 Beteiligung 49 %, zwei Listen, 7,8 % der Stimmen. 2015 63,5 %, eine Liste, 10,6 %.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/araber.py Startwert"""
import sys, os, datetime, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
D = datetime.date; m = "Arabische Bürger"; AR = {"Hadash", "Ra'am", "Balad", "Ta'al"}
s = spiel.neues_spiel(int(sys.argv[1])); out = []
def stand():
    a, _ = W.anteile_land(); f = 100 * (1 - W.ANDERE_ANTEIL); ls = getattr(s, "listen", None) or W._START_LISTEN
    ar = {L: ps for L, ps in ls.items() if set(ps) & AR}
    bet = sum(W.M.D["anteile"][m][x] * W.M.D["beteiligung"][m][x] for x in ("prag", "prinz", "kompr")) / sum(W.M.D["anteile"][m][x] for x in ("prag", "prinz", "kompr"))
    return dict(datum=str(s.datum), verdruss=round(s.verdruss[m], 1), empoerung=round(s.empoerung[m], 1), beteiligung=round(100 * bet, 1), listen=len(ar), stimmen=round(sum(f * a.get(L, 0) for L in ar), 1),
                brueche=[d + " " + x[:70] for d, x in s.chronik if ("Vereinte Liste" in x or "Hadash" in x or "Balad" in x) and ("zerbricht" in x or "tritt allein" in x or "verlässt" in x)][-3:])
out.append(stand())
for ziel in (D(2019, 4, 8), D(2022, 10, 31)):
    while s.datum < ziel: spiel.woche(s)
    out.append(stand())
unr = [d[:4] for d, x in s.chronik if x.startswith("Unruhen") and "Arab" in x]
print(json.dumps(dict(sw=int(sys.argv[1]), stand=out, unruhen=len(unr), unruhen_grund=[x[:90] for d, x in s.chronik if x.startswith("Unruhen")][:3]), ensure_ascii=False))
