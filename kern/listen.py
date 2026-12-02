"""Verhandlungen zwischen Parteien vor der Wahl (Konzept v322, Block 3 mit Pokern, Inhalte ab Abstand 25).
Übergangsweise der Block-3-Test mit den Regeln aus dem Doc als Schalter."""
import sys, os
os.environ["ROB"] = ",".join(x for x in [os.environ.get("ROB", ""), "INHFENSTER=25"] if x)
REGELN = ["--rangchance", "--fraktionswert", "--klientel", "--blockchance", "--poker"]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vt"))
_alt = sys.argv; sys.argv = ["block3.py", "1"] + REGELN
import block3 as _B
sys.argv = _alt

def bilden(seed):
    """Listenbildung 16 Wochen vor der Wahl 2015. Ergebnis Listen und Form (mit oder ohne Fraktion)."""
    alt = sys.argv; sys.argv = ["block3.py", "1"] + REGELN
    try: return _B.ereignis(seed)
    finally: sys.argv = alt
