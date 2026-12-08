"""Messskript aus dem Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/zehut_verlauf.py LAUF [weitere Angaben wie im Kopf der Schleife]"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed); letzte = None; n0 = 1
def anteil(p):
    u = getattr(s, "umfrage_echt", None) or {}
    L = next((L for L, ps in (s.listen or W._START_LISTEN).items() if p in ps), None)
    return 100 * u.get(L, 0.0), L
while s.datum < datetime.date(2020, 3, 1):
    spiel.woche(s)
    n = sum(1 for d, x in s.chronik if x.startswith("Knessetwahl"))
    if n > n0:
        va = getattr(s, "valle_wahl", {}) or {}
        print(seed, s.datum, "WAHL Zehut", {k: round(v, 2) for k, v in va.items() if "Zehut" in k}, "| Listen mit Zehut", [L for L, ps in s.listen.items() if "Zehut" in ps], "| Wahlanteile", {k: round(100 * v, 2) for k, v in (getattr(s, "wahl_anteile", None) or {}).items() if "Zehut" in k or "Yachad" in k or "Bennett" in k}, flush=True)
        if s.datum.year >= 2019: break
        n0 = n
    if s.datum.year >= 2018 and (letzte is None or (s.datum - letzte).days >= 56):
        letzte = s.datum; a, L = anteil("Zehut"); f = next((q for q in s.politiker if q["name"] == "Moshe Feiglin"), None)
        print(seed, s.datum, "Zehut %.2f %%" % a, "Liste", L, "| Feiglin", f and (f.get("partei"), round(f["bek"]), round(f["bel"]), f.get("status")), "| Thema", getattr(s, "thema", None) if not isinstance(getattr(s, "thema", None), dict) else list(getattr(s, "thema").items())[:2], "| Wahlkampf", bool(getattr(s, "wk", None)), flush=True)
