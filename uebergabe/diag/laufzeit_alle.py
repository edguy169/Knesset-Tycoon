"""Laufzeit je Lauf und Funktion. Aufruf: lz.py Wurzel Startwert Ausgabeordner"""
import sys, os, time, datetime, collections, json
sys.path.insert(0, sys.argv[1])
from kern import spiel, waehler, buendnis, regierung, koalition, politiker, milieus, listenereignis, land, kommunal, themen, bevoelkerung, ereignisse, wahlkampf, mobil
T = collections.defaultdict(float); N = collections.Counter(); tief = collections.Counter()
def uhr(mod, name):
    alt = getattr(mod, name); key = mod.__name__.split(".")[-1] + "." + name
    def neu(*a, **k):
        t = time.perf_counter(); tief[key] += 1
        try: return alt(*a, **k)
        finally:
            tief[key] -= 1
            if tief[key] == 0: T[key] += time.perf_counter() - t; N[key] += 1
    setattr(mod, name, neu)
extra = [x.split(".") for x in os.environ.get("LZ_EXTRA", "").split(",") if x]
mods = {m.__name__.split(".")[-1]: m for m in (spiel, waehler, buendnis, regierung, koalition, politiker, milieus, listenereignis, land, kommunal, themen, bevoelkerung, ereignisse, wahlkampf, mobil)}
for mod, namen in ((waehler, ["setze_listen", "anteile_land", "probeumfrage"]), (buendnis, ["pruefen"]), (regierung, ["bilden"]), (koalition, ["woche", "misstrauen"]),
                   (politiker, ["woche"]), (milieus, ["woche"]), (listenereignis, ["ereignis_listen", "partei_anteile"]), (spiel, ["umfrage", "knessetwahl"]),
                   (land, ["woche"]), (kommunal, ["woche"]), (themen, ["woche"]), (bevoelkerung, ["woche"]), (ereignisse, ["woche"]), (wahlkampf, ["woche"])):
    for n in namen:
        if hasattr(mod, n): uhr(mod, n)
for m, n in extra:
    if hasattr(mods[m], n): uhr(mods[m], n)
t0 = time.perf_counter(); s = spiel.neues_spiel(int(sys.argv[2]))
while s.datum < datetime.date(2026, 12, 28): spiel.woche(s)
ges = time.perf_counter() - t0
json.dump({"ges": ges, "T": dict(T), "N": dict(N)}, open(os.path.join(sys.argv[3], sys.argv[2] + ".json"), "w"))
