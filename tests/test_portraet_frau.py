"""347 Wer einen weiblichen Vornamen aus dem Namensvorrat trägt, bekommt ein Frauenporträt, wer einen männlichen trägt, nicht."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp())
from kern import api, anzeige as AZ
from oberflaeche import namen as N
for v in AZ.N["personennamen"].values():
    for g in "fm":
        for x in v[g]: assert (x.split()[0] in N.FRAU) == (g == "f"), x
print("gruen")
