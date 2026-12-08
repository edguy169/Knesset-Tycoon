"""Messskript aus dem Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/amt_wahlkampf_2019.py LAUF [weitere Angaben wie im Kopf der Schleife]"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed); vw = 1; letzte = None
def bild(tag):
    k = {p: round(c, 2) for p, c in W.AMT_KAND if c >= 0.03}
    lag = {}
    for L, x in W.AMT_LAGER.items(): lag.setdefault(x, []).append(L[:14])
    um = getattr(s, "umfragen_aufrichtig", None) or []
    auf = {L[:14]: round(sum(u.get(L, 0) for u in um) / len(um)) for L in (um[-1] if um else {}) if sum(u.get(L, 0) for u in um) / max(1, len(um)) >= 4}
    ch = {q["partei"]: (q["name"].split()[-1], round(q["bek"]), round(q["bel"])) for q in s.politiker if q.get("chef") and q.get("partei") in k}
    print(seed, s.datum, tag, "Bonus", W.AMT_AKTIV[0], "Knappheit", round(W.AMT_KNAPP[0], 2), "| Chance", k, "| Lager", lag, "| Eignung", {L[:14]: round(v, 2) for L, v in W.AMT_EIGNUNG.items() if v >= 0.02}, "| ohne Bonus Sitze", auf, "| Chefs", ch, flush=True)
while s.datum < datetime.date(2020, 3, 1):
    spiel.woche(s)
    n = sum(1 for d, x in s.chronik if x.startswith("Knessetwahl"))
    if n > vw:
        print(seed, s.datum, "WAHL", [x for d, x in s.chronik if x.startswith("Knessetwahl")][-1][12:260], flush=True); break
    if s.datum.year == 2019 and W.AMT_AKTIV[0] == 1.0 and (letzte is None or (s.datum - letzte).days >= 28): letzte = s.datum; bild("Wahlkampf")
    elif s.datum.year == 2019 and s.datum.month in (1, 6) and (letzte is None or (s.datum - letzte).days >= 60) and W.AMT_AKTIV[0] != 1.0: letzte = s.datum; bild("davor")
