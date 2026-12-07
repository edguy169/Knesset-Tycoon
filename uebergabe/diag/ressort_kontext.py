"""Entscheidung AW. Wert der Ressorts einer Partei allein (alt) und in einer Koalition (neu), mit den Gesetzen, die ein Partner sperrt.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/ressort_kontext.py Fraktion Partner1,Partner2,... [Startwert Datum]"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, gesetze as GZ, regierung
V = regierung._V; A = GZ.A
s = spiel.neues_spiel(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
if len(sys.argv) > 4:
    z = datetime.date(*map(int, sys.argv[4].split("-")))
    while s.datum < z: spiel.woche(s)
f = sys.argv[1]; combo = [f] + [x for x in sys.argv[2].split(",") if x]; p = V.HAUPT[f]
alt = A.ressortwert(p); neu = GZ.ressortwert_in(f, combo)[1]
print(s.datum, f, p, "in", combo)
for r in sorted(A.RESSORTS, key=lambda r: -alt[r]):
    gs = []
    for g, e in A.G.items():
        w = A.gewicht_gesetz(p, g)
        if w <= 0 or e["ressort"] != r: continue
        d = A.haltung(p, g); cols = {h: GZ.farbe(h, g, d, s.erledigt, 1)[0] for h in combo[1:]} if d else {}
        gs.append(f"{g[:28]} {w:.1f} " + ("gesperrt von " + ",".join(h for h, c in cols.items() if c in ("rot", "schwarz")) if any(c in ("rot", "schwarz") for c in cols.values()) else ("Bedenken " + ",".join(h for h, c in cols.items() if c == "orange") if any(c == "orange" for c in cols.values()) else "frei")))
    print(f"  {r:32s} allein {alt[r]:5.1f}  in der Koalition {neu[r]:5.1f} | " + "; ".join(gs)[:330])
