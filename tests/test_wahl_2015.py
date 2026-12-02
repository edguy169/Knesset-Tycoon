"""Prüffall Stufe 1: die Startwahl März 2015 ergibt die echten Sitze."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import waehler as W
from kern.wahl import knessetwahl

def test_wahl_2015():
    t = time.time()
    anteile, bet = W.anteile_land()
    sitze = knessetwahl(anteile, W.ANDERE_ANTEIL, W.ABKOMMEN)
    assert sitze == W.ECHT_SITZE | {"Yachad": 0} or all(sitze[L] == W.ECHT_SITZE.get(L, 0) for L in sitze), sitze
    print("Sitze", sitze, "Beteiligung", round(bet, 3), "Sekunden", round(time.time() - t, 1))

if __name__ == "__main__":
    test_wahl_2015(); print("ok")
