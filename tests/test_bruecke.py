"""Brückenpartei (428), kein verfeindetes Paar und mindestens ein neutrales, gleich für Spieler und Computer"""
import os, sys, warnings; warnings.filterwarnings("ignore"); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel, parteien as P
NR, T, SP, RS, SZ = "Nationalreligiöse", "Traditionelle", "Säkulare Peripherie", "Russischsprachige", "Säkulares Zentrum"
def test_bruecke():
    s = spiel.neues_spiel(1); A = P._A(); w = lambda *z: P.bruecke(list(z), lambda a, b: A.REL[a].get(b, 0))
    assert w(NR, T, SP) is None and w(NR, T, SP, RS) is None and w(SZ, T, RS) is None
    assert w(SP, T) == "ziele_ohne_bruecke" == w(SP) and w(SZ, NR) == "ziele_verfeindet" == w(SZ, NR, SP)
    A.ZIEL["Kulanu"] = [NR, T, SP]; P.typ_neu(s, "Kulanu"); assert A.TYP["Kulanu"] == "Brücke"
    A.ZIEL["Kulanu"] = [SP, T]; P.typ_neu(s, "Kulanu"); assert A.TYP["Kulanu"] != "Brücke"
if __name__ == "__main__": test_bruecke(); print("ok")
