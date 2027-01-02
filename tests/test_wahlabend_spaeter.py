"""348 Der Wahlabend behält die Lager vom Wahltag, auch wenn danach eine Koalition über die Lager hinweg regiert. Dazu keine deutschen Namen auf Englisch."""
import os, sys, tempfile, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp())
from oberflaeche.bruecke import Bruecke
b = Bruecke(); b.sprache_setzen("en"); assert b.neu([], {"startwert": 2})["ok"]; s = b._p.s
from kern import spiel
while not getattr(s, "wahlen_gezaehlt", 0): spiel.woche(s)
vor = b.ansicht("Wahlabend")["lager"]; print(vor); assert sum(vor.values()) == 120 and vor["links"] >= 40, vor
s.regierung = {"kopf": "Likud", "koalition": ("Likud", "Awoda", "Hatnua", "Kulanu"), "ressorts": {}, "ab": s.datum}
assert b.ansicht("Wahlabend")["lager"] == vor
def sammle(x):
    if isinstance(x, dict): return [z for k, y in x.items() if k not in ("stufen", "gesetze", "gesetztexte", "ressorts") for z in sammle(y)]
    if isinstance(x, list): return [z for y in x for z in sammle(y)]
    return [x] if isinstance(x, str) and "§" not in x else []
for v in ("ArchivWahlen", "ArchivRegierungen", "ArchivAemter", "Archiv", "Parlament"):
    t = [x for x in sammle(b.ansicht(v)) if any(w in x for w in (" mit ", "später ", " bis 2", " und ")) and "Infrastruktur" not in x and "Soziales" not in x]; assert not t, (v, t[:5])
from oberflaeche import namen as N
assert N.partei("Awoda+Hatnua", b._p) == N.partei("Zionistische Union", b._p); assert " with " in N.partei("Meretz+Kulanu", b._p), N.partei("Meretz+Kulanu", b._p)
assert N.partei("Shas") == "Shomrim"
print("gruen")
