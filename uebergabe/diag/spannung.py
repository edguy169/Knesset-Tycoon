"""Teile der Inneren Spannung eines Milieus über die Zeit, dazu Unruhen. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/spannung.py Startwert bis Milieu"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, land as LD, waehler as W
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-"))); m = sys.argv[3]
s = spiel.neues_spiel(sd); alt = s.melde; n = 0; U = []
def melde(t, *a, **k):
    if t.startswith("Unruhen " + m) and "enden" not in t: U.append(str(s.datum))
    return alt(t, *a, **k)
s.melde = melde
while s.datum < bis:
    spiel.woche(s); n += 1
    if n % 26 == 0:
        an = W.M.D["anteile"][m]
        aerg = sum(-r[1] for r in s.reize if r[0] == m and r[1] < 0 and r[2] == "regierung" and (r[3] if len(r) > 3 else 0) < 0.25)
        fr = sum(r[1] for r in s.reize if r[0] == m and r[1] > 0 and r[2] == "regierung" and (r[3] if len(r) > 3 else 0) < 0.25)
        js = sum(x[1] for x in getattr(s, "spannung_js", [])) if m == "Arabische Bürger" else 0
        G = {f"{g[:22]}={o[:14]}": d[m] for (g, o), d in LD.SPANNUNG_G.items() if LD.opt_name(s, g) == o and m in d}
        print(s.datum, f"Spannung {s.spannung[m]:5.1f} | kompr {100*an['kompr']:.0f} boykott {100*an.get('boykott',0):.0f} | Ärger 3 Monate {aerg:.1f} Freude {fr:.1f} JS {js:.1f} | Gesetze {LD.spannung_gesetze(s).get(m,0):.0f} {G} | Unruhen {len(U)}", flush=True)
