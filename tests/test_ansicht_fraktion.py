"""343 Eine Seite ansehen darf die Daten einer Fraktion nicht löschen, die erst dabei entsteht (getrennte Verhandlung, 144)."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp())
from oberflaeche.bruecke import Bruecke
from oberflaeche import ansichten
b = Bruecke(); assert b.neu([{"partei": "Likud"}], {"startwert": 1})["ok"]
from kern import listenereignis as LE
from kern.regierung import _V
echt = ansichten.ansicht; s = b._p.s
def mit_neuer(p, n, **k): LE._fraktion_fuer(["Otzma"], {}); _V.WR["Likud"] = "gestört"; return echt(p, "Main", **k)
alt = _V.WR["Likud"]; ansichten.ansicht = mit_neuer
try: b.ansicht("Main")
finally: ansichten.ansicht = echt
f = "Otzma"   # nicht über _fraktion_fuer, das heilt schon
assert f in _V.F and f in _V.RANG and f in _V.WR, "Werte der neuen Fraktion gelöscht"
assert _V.WR["Likud"] == alt, "Ansehen verändert die Wunschressorts"
del _V.RANG[f], _V.WR[f]; LE._fraktion_fuer(["Otzma"], {}); assert f in _V.RANG and f in _V.WR, "beschädigter Stand nicht geheilt"
print("gruen")
