"""Folgeauftrag zu v63, Punkt 2 (179). Zerlegt, woher das Sinken der Bindung kommt. Je Woche die Änderung von VG für einige Zellen,
getrennt nach dem Jahresschritt der Bevölkerung (Erstwähler bringen die halbe Bindung mit, Doc Erstwähler) und allem übrigen.
Aufruf (im Stand-Ordner) bindung_zerl64.py LAUF"""
import os, sys, datetime, json
sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W, bevoelkerung as BV
lauf = int(sys.argv[1]); s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
Z = [("Traditionelle", "Likud"), ("Säkulare Peripherie", "Likud"), ("Russischsprachige", "Likud"), ("Russischsprachige", "Yisrael Beiteinu"), ("Säkulares Zentrum", "Awoda"), ("Traditionelle", "Shas")]
def v(): return {k: W.bindung_menge(*k) for k in Z}
J = {k: 0.0 for k in Z}; R = {k: 0.0 for k in Z}; WA = {k: 0.0 for k in Z}
_j = BV.jahr
def jahr(s_):
    a = v(); r = _j(s_); b = v()
    for k in Z: J[k] += b[k] - a[k]
    return r
BV.jahr = jahr
start = v(); stand = []
while s.datum < datetime.date(2022, 12, 31):
    a = v(); t = s.termine.get("knesset"); wahlwoche = bool(t and 0 <= (t - s.datum).days < 7)
    j0 = dict(J); spiel.woche(s); b = v()
    for k in Z:
        d_rest = (b[k] - a[k]) - (J[k] - j0[k])
        if wahlwoche or (getattr(s, "letzte_wahl", None) and 0 <= (s.datum - s.letzte_wahl).days < 14): WA[k] += d_rest
        else: R[k] += d_rest
    if s.datum.month == 1 and s.datum.day <= 7: stand.append((str(s.datum), {f"{m[:5]}:{p[:6]}": round(x, 3) for (m, p), x in v().items()}))
ende = v()
print("##" + json.dumps({"start": {f"{m}|{p}": round(x, 3) for (m, p), x in start.items()}, "ende": {f"{m}|{p}": round(x, 3) for (m, p), x in ende.items()},
                         "jahresschritt": {f"{m}|{p}": round(x, 3) for (m, p), x in J.items()}, "um_wahlen": {f"{m}|{p}": round(x, 3) for (m, p), x in WA.items()},
                         "uebrige_wochen": {f"{m}|{p}": round(x, 3) for (m, p), x in R.items()}, "stand": stand}, ensure_ascii=False))
