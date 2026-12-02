"""Stufe 4: 2015 bis Mitte 2019 mit Land und Ereignissen."""
import sys, os, time, datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel, land

def lauf(sw=0, zeigen=True):
    t = time.time(); s = spiel.neues_spiel(sw)
    while s.datum < datetime.date(2019, 7, 1): spiel.woche(s)
    if zeigen:
        for d, x in s.chronik:
            if not any(k in x for k in ("wechselt", "tritt", "bringt", "angenommen", "abgelehnt")): print(d, x)
    L = s.land
    print("Land", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in L.items()})
    print("Bedrohung", {e: round(land.bedrohung(s, e)) for e in s.bedrohung}, "Beziehung", {e: round(land.beziehung(s, e)) for e in s.beziehung})
    print("Armut", {m[:6]: round(v, 1) for m, v in s.armut.items()}, "Spannung", {m[:6]: round(v) for m, v in s.spannung.items()})
    print("Anschläge", s.monatsbilanz, "Sekunden", round(time.time() - t, 1))
    return s

if __name__ == "__main__":
    lauf(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
