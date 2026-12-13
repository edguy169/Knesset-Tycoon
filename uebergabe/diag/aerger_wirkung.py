"""FAE (Folgeauftrag zu v35, Punkt 1 a). Vorschau (vtest.aerger_sitze) gegen Wirkung im Wählermodell (milieus.koalitionsaerger) für eine
gedachte Regierung in einer echten Lage eines Laufs. Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/aerger_wirkung.py Startwert Jahr Monat "Fraktion" "Partner1,Partner2,..." [ALPHA-Faktor]"""
import sys, os, datetime
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, regierung as RG, milieus as MI, waehler as W
V = RG._V
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(int(sys.argv[2]), int(sys.argv[3]), 1): spiel.woche(s)
fak = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
V.PAR["ALPHA"] *= fak; MI.AERGER_STUFE *= fak
def fr(t): return next(f for f in V.F if V.SITZE.get(f) and (f == t or t in f))
f = fr(sys.argv[4]); ptn = [fr(x) for x in sys.argv[5].split(",")]
print(s.datum, "Sitze", {x: V.SITZE.get(x) for x in V.F if V.SITZE.get(x)}, "Regierung", s.regierung.get("koalition"))
vor = V.aerger_sitze(f, ptn); je = {q: round(float(V.aerger_sitze(f, [q])), 2) for q in ptn}
alt = dict(s.regierung); s._ka_key = None
z_alt = MI.koalitionsaerger(s)
s.regierung = dict(alt, koalition=[f] + ptn, tolerierer=[], uebergang=False); s._ka_key = None
z_neu = MI.koalitionsaerger(s)
s.regierung = alt; s._ka_key = None
basis = (W.ZUSATZ if W.ZUSATZ is not None else 0.0) - z_alt
def sitze(Z):
    W.ZUSATZ = Z; a, bet = W.anteile_land()
    return {L: 120 * x for L, x in a.items()}
a0 = sitze(basis); a1 = sitze(basis + z_neu)
W.ZUSATZ = basis + z_alt
listen = {L for L in a0 if any(p in V.MITGLIEDER.get(f, [V.HAUPT[f]]) for p in W.LISTEN.get(L, [L]))} if hasattr(W, "LISTEN") else set()
eig = sum(a0[L] - a1[L] for L in listen)
print(f"Fraktion {f} ({V.SITZE[f]} Sitze), Partner {ptn}, Faktor {fak}")
print(f"  Vorschau {vor:.2f} Sitze, je Partner {je}")
print(f"  Wirkung im Wählermodell {eig:.2f} Sitze (Listen {sorted(listen)}), Verhältnis Wirkung zu Vorschau {eig / vor if vor else 0:.2f}")
print("  Wirkung bei den Partnern", {q: round(sum(a0[L] - a1[L] for L in a0 if any(p in V.MITGLIEDER.get(q, [V.HAUPT[q]]) for p in W.LISTEN.get(L, [L]))), 2) for q in ptn})
