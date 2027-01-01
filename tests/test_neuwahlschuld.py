"""243 Schuld an Neuwahlen, Beziehungen immer, Wähler ab der zweiten, beides nur ohne guten Grund, und der Groll sperrt nichts."""
import datetime, warnings; warnings.filterwarnings("ignore")
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel, neuwahlschuld as NS, regierung
V = regierung._V; s = spiel.neues_spiel(1)
for _ in range(16): spiel.woche(s)
sz = {f: V.SITZE.get(f, 0) for f in V.F}; koal = s.regierung["koalition"]; q = koal[1]; b = lambda a: V.BW[(a, q)]
andere = [f for f in V.F if sz[f] and f != q]; vor = {a: b(a) for a in andere}; n = len(s.reize)
NS.aufgeloest(s, q, [], sz)
assert all(b(a) <= vor[a] + 1e-9 for a in andere) and any(b(a) < vor[a] - 5 for a in andere) and len(s.reize) == n, "erste Neuwahl"
assert all(b(a) >= min(vor[a], NS.BODEN) - 1e-6 for a in andere), "der Groll sperrt keine Koalition"
s.neuwahlen_log = [s.datum - datetime.timedelta(days=200)]
NS.aufgeloest(s, q, [], sz); assert len(s.reize) > n and any("geben " + q in x for _, x in s.chronik[-3:]), "ab der zweiten ärgern sich die Wähler"
n = len(s.reize); alt = s.regierung; s.regierung = dict(alt, koalition=(q,)); NS.aufgeloest(s, q, [], sz); s.regierung = alt
assert len(s.reize) == n, "ohne Mehrheit ist die Auflösung ein guter Grund"
print("ok")
# 257 nach einer Neuwahl sperrt persönlicher Groll die Regierungsbildung nicht mehr, er bleibt als Minus
a, c = koal[0], koal[1]; k = f"{V.CH[a]['name']}|{V.CH[c]['name']}"; V.NEU_GROLL[k] = 80.0
assert V.streit(a, c) >= 60; V.NEIN_PREIS[0] = 10.0; assert V.streit(a, c) == 0 and V.groll(a, c) > 0; V.NEIN_PREIS[0] = 0.0; V.NEU_GROLL.pop(k)
# 256 der Ärger über einen Partner bleibt, solange die Koalition steht
from kern import milieus as M
x = M.koalitionsaerger(s).sum(); s.koal_seit = {p: d - datetime.timedelta(days=728) for p, d in s.koal_seit.items()}; y = M.koalitionsaerger(s).sum(); assert x < 0 and abs(y - x) < 1e-9, (x, y)
print("ok 256, 257")
