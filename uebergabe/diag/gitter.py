"""Gitter über Bindung (delta) und Kandidat (eta) im Bild ohne Ausgangswert, mit Bonus für das Amt wie am Wahltag."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import itertools
from kern import waehler as W, modell as MM
from varianten import bild, amt_an
amt_an()
print(f"{'echt':28}               " + " ".join(f"{L[:4]}{100*x:5.1f}" for L, x in zip(W.LN, MM.ECHT_V)))
for d, e in itertools.product((0.9, 1.2, 1.5, 2.0), (1.0, 1.6, 2.3)):
    W.P["delta"] = d; W.P["eta"] = e; bild(f"delta {d} eta {e}")
