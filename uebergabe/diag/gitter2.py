import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import itertools
from kern import waehler as W, modell as MM
from varianten import bild, amt_an
amt_an()
print(f"{'echt':34}               " + " ".join(f"{L[:4]}{100*x:5.1f}" for L, x in zip(W.LN, MM.ECHT_V)))
for e, ab, eig, br in itertools.product((0.5, 1.0, 1.5), (0.0, 0.6, 1.18), (0.0, 2.0), (10.0, 5.0)):
    W.P["eta"] = e; W.AMT_BETA = ab; W.P["bel_rel"] = br
    for m in MM.MIL: MM.REL_MIL[m][m] = eig
    bild(f"eta {e} amt {ab} eigen {eig} belrel {br}")
