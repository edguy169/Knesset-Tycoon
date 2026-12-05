"""Wo die Zeit eines Laufs hingeht, mit der Uhr gemessen statt mit dem Profiler (der Schleifen in Python überzeichnet).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/laufzeit.py Startwert"""
import sys, os, time, datetime, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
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
for mod, namen in ((waehler, ["setze_listen", "anteile_land", "probeumfrage"]), (buendnis, ["pruefen"]), (regierung, ["bilden"]), (koalition, ["woche", "misstrauen"]),
                   (politiker, ["woche"]), (milieus, ["woche"]), (listenereignis, ["ereignis_listen", "partei_anteile"]), (spiel, ["umfrage", "knessetwahl"]),
                   (land, ["woche"]), (kommunal, ["woche"]), (themen, ["woche"]), (bevoelkerung, ["woche"]), (ereignisse, ["woche"]), (wahlkampf, ["woche"]), (mobil, ["politiker", "wirksamkeit", "sichtbarkeit"])):
    for n in namen:
        if hasattr(mod, n): uhr(mod, n)
t0 = time.perf_counter(); s = spiel.neues_spiel(int(sys.argv[1])); t1 = time.perf_counter()
while s.datum < datetime.date(2026, 12, 28): spiel.woche(s)
ges = time.perf_counter() - t0
print(f"gesamt {ges:.1f} s, davon Start {t1 - t0:.1f} s")
for k, v in sorted(T.items(), key=lambda z: -z[1]): print(f"  {k:32s} {v:6.1f} s  {100 * v / ges:4.1f} %  Aufrufe {N[k]}")
