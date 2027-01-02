"""350 Die Parteien von Gantz, Barak und Bennett heißen in jeder Partie gleich, andere Neugründungen behalten ihren Namen aus dem Vorrat."""
import os, sys, tempfile, datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp())
from kern import spiel, anzeige as AZ
fest = {k: v[0] for k, v in AZ.N["gruender"].items()}; da = set()
for saat in (2, 3):
    s = spiel.neues_spiel(saat)
    while s.datum < datetime.date(2019, 10, 1): spiel.woche(s)
    for p, l in AZ.namen_merken(s)["parteien"].items():
        print(saat, p, l[0])
        if l[0][2] in fest: assert l[0][1] == fest[l[0][2]], l; da.add(l[0][2])
        else: assert l[0][1] not in fest.values(), l
assert da, "keiner der drei hat gegründet"
p = next(p for p, l in AZ.namen_merken(s)["parteien"].items() if l[0][1] in fest.values()); assert AZ.bedeutung(p, "en") if hasattr(AZ, "bedeutung") else True
print("gruen")
