"""Quellen des Grolls der Gruppen einer Fraktion (führt zu Flügeln und Abspaltungen). Zählt je aufrufender Funktion die Summe
der Zuwächse und Abgänge und zeigt den Stand am Ende. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/gruppengroll.py Startwert von bis Fraktion"""
import sys, os, datetime, collections, traceback; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel
sd = int(sys.argv[1]); von, bis = (datetime.date(*map(int, x.split("-"))) for x in sys.argv[2:4]); F = sys.argv[4]
s = spiel.neues_spiel(sd); C = collections.Counter(); N = collections.Counter(); G = collections.Counter()
class D(dict):
    def __setitem__(self, k, v):
        alt = self.get(k, 0.0)
        if k[0] == F and s.datum >= von and abs(v - alt) > 1e-9:
            st = traceback.extract_stack(limit=5); fn = " < ".join(x.name for x in reversed(st[:-1]))[:60]
            C[fn] += v - alt; N[fn] += 1
            fr = sys._getframe(1)
            while fr and fr.f_code.co_name != "entscheidung": fr = fr.f_back
            if fr and v > alt: G[f"{s.datum} {fr.f_locals.get('g')} {fr.f_locals.get('vorher')} -> {fr.f_locals.get('nach')} | {k[1][:8]} {k[2]}"[:150]] += v - alt
        dict.__setitem__(self, k, v)
from kern import politiker as PO
alt_b = PO.beschluss_groll if hasattr(PO, "beschluss_groll") else None
while s.datum < bis:
    if not isinstance(s.gruppen_groll, D): s.gruppen_groll = D(s.gruppen_groll)
    spiel.woche(s)
print("Summe je Quelle (Zuwachs und Abbau)")
for k, v in sorted(C.items(), key=lambda z: -abs(z[1]))[:12]: print(f"{v:9.1f} {N[k]:5d}  {k}")
for k, v in G.items(): print(f"{v:7.1f}  {k}")
print("Stand", {f"{k[1][:6]} {k[2]}": round(v) for k, v in s.gruppen_groll.items() if k[0] == F and v >= 20})
