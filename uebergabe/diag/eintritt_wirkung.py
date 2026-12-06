"""Diagnose (Folgeauftrag zu v11, I). Was kostet der Eintritt in die Regierung im Wählermodell wirklich, gegen die Erwartung der Partei in
der Verhandlung (aerger_sitze)? Lauf bis DATUM, dann tritt FRAKTION ein (oder nicht), 12 Wochen später der wahre Stand in Sitzen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/eintritt_wirkung.py LAUF FRAKTION 0|1"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel, wahl, waehler as W, milieus as MI, koalition as K
from kern.regierung import _V
l = int(sys.argv[1]); f = sys.argv[2]; mit = sys.argv[3] == "1"
s = spiel.neues_spiel(l)
while s.datum < datetime.date(2016, 3, 28): spiel.woche(s)
def stand(): return wahl.knessetwahl(dict(s.umfrage_echt), W.ANDERE_ANTEIL, W.ABKOMMEN)
koal = tuple(s.regierung["koalition"]); vor = stand()
erw = _V.aerger_sitze(f, list(koal)) if f in _V.FRAKTIONEN else None
if mit:
    s.regierung["koalition"] = koal + (f,); s.zufrieden[f] = 60.0; s.runden[f] = 0
    MI.bruch_regierung(s, koal + (f,), (), nur=f); MI.eintritt(s, f, koal)
K.erweiterung = lambda s_: None
ziel = s.datum + datetime.timedelta(weeks=12)
while s.datum < ziel: spiel.woche(s)
nach = stand(); L = _V.FRAKTIONEN[f][2] if f in _V.FRAKTIONEN else f
name = next((k for k in vor if k == L or L in k), None) or next(iter(vor))
print("##", l, f, "Eintritt" if mit else "ohne", "Regierung", koal, "| Liste", name, "vorher", vor.get(name), "12 Wochen später", nach.get(name), "| Erwartung der Partei, Sitze Verlust", None if erw is None else round(erw, 1), "| noch in der Koalition", f in s.regierung["koalition"])
