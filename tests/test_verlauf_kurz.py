"""Stufe 2: 2015 bis Anfang 2019 ohne Wählerbewegung. Gesetze im Takt, Zufriedenheit, Bestätigung."""
import sys, os, time, datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel

def test_verlauf(sw=0):
    t = time.time(); s = spiel.neues_spiel(sw)
    while s.datum < datetime.date(2019, 7, 1): spiel.woche(s)
    for d, x in s.chronik: print(d, x)
    print("Zufriedenheit", {k: round(v) for k, v in getattr(s, "zufrieden", {}).items()}, "Sekunden", round(time.time() - t, 1))

if __name__ == "__main__":
    test_verlauf(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
