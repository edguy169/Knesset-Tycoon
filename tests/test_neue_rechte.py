"""Prüfpunkt Parteiidentifikation neuer Parteien: Bennett und Shaked spalten sich vom JH ab (Ziel etwa 3 % und JH 3,5 bis 4 %)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import waehler as W

def test():
    bennett = {"S": 85, "N": 80, "R": 40, "W": 60, "F": 50}
    W.neue_partei("Neue Rechte", bennett, ["Nationalreligiöse", "Traditionelle"], mutter="Jüdisches Heim", gruppen_milieus=["Nationalreligiöse"])
    import kern.modell as MM
    MM.KANDIDATEN["Neue Rechte"] = ("Bennett", 90, 60, "Nationalreligiöse")
    MM.KANDIDATEN["Jüdisches Heim"] = ("Peretz", 30, 50, "Nationalreligiöse")
    listen = {L: list(ps) for L, ps in W._START_LISTEN.items()}; listen["Neue Rechte"] = ["Neue Rechte"]
    asc = W.setze_listen(listen)
    a, bet = W.anteile_land(asc=asc)
    print({L: round(100 * v * (1 - W.ANDERE_ANTEIL), 2) for L, v in a.items()})

if __name__ == "__main__":
    test()
