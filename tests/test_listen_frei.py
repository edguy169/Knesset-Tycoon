"""Wählermodell mit freien Listen: die Startlisten ergeben wieder 2015, Hatnua mit Meretz verschiebt Sitze."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import waehler as W
from kern.wahl import knessetwahl

def lauf(listen, abk):
    asc = W.setze_listen(listen)
    a, bet = W.anteile_land(asc=asc)
    return knessetwahl(a, W.ANDERE_ANTEIL, abk)

def test_frei():
    start = {L: list(ps) for L, ps in W._START_LISTEN.items()}
    s0 = lauf(start, W.ABKOMMEN); print("Start", s0)
    assert all(s0[L] == W.ECHT_SITZE.get(L, 0) for L in s0)
    neu = {L: ps for L, ps in start.items() if L not in ("Zionistische Union", "Meretz")}
    neu["Awoda"] = ["Awoda"]; neu["Hatnua und Meretz"] = ["Hatnua", "Meretz"]
    s1 = lauf(neu, [("Likud", "Jüdisches Heim"), ("Yisrael Beiteinu", "Kulanu"), ("Awoda", "Hatnua und Meretz"), ("Shas", "UTJ")]); print("Hatnua mit Meretz", s1)
    assert sum(s1.values()) == 120

if __name__ == "__main__":
    test_frei(); print("ok")
