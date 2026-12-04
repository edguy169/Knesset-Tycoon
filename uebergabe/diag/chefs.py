"""Chef und seine Beliebtheit je Partei im Zeitverlauf. Aufruf: python3 uebergabe/diag/chefs.py Startwert bis Partei,Partei"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, politiker as PO, beliebtheit as BE
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-"))); PS = sys.argv[3].split(",")
s = spiel.neues_spiel(sd); mon = None; orig = BE.stoss; LOG = []
def st(p, d):
    if abs(d) >= 3 and p.get("partei") in PS and PO.chef(s, p.get("partei")) is p:
        import traceback; f = traceback.extract_stack(limit=3)[0]
        LOG.append(f"{s.datum} {p['name']} {d:+.0f} ({f.name})")
    return orig(p, d)
BE.stoss = st
for mod in list(sys.modules.values()):
    if mod and getattr(mod, "__name__", "").startswith("kern.") and getattr(mod, "stoss", None) is orig: mod.stoss = st
while s.datum < bis:
    spiel.woche(s)
    if (s.datum.year, (s.datum.month - 1) // 3) != mon:
        mon = (s.datum.year, (s.datum.month - 1) // 3)
        print(s.datum, " | ".join(f"{p[:6]} {(PO.chef(s, p) or {}).get('name', '-').split()[-1][:9]} {(PO.chef(s, p) or {}).get('bel', 0):.0f}/{(PO.chef(s, p) or {}).get('ruhe', 0):.0f}" for p in PS))
        if LOG: print("    ", "; ".join(LOG[:12])); LOG.clear()
