"""FAL (Folgeauftrag zu v35, Punkt 9). Knappheit des Rennens (waehler.AMT_KNAPP, 4a(1 − a)) in den 16 Wochen vor der ersten Wahl nach 2016,
dazu die Liste mit Gantz und die Sitze der zwei größten Listen. Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 [KT_AN=...] python3 uebergabe/diag/fal_knapp.py Startwert1,Startwert2,..."""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
for sw in [int(x) for x in sys.argv[1].split(",")]:
    s = spiel.neues_spiel(sw); kn = []; n0 = None
    while s.datum < datetime.date(2023, 1, 1):
        t = s.termine.get("knesset")
        n_alt = len([x for x in s.chronik if x[1].startswith("Knessetwahl")])
        spiel.woche(s)
        if s.datum.year >= 2016 and t and 0 <= (t - s.datum).days <= 112: kn.append((s.datum.isoformat(), round(float(W.AMT_KNAPP[0]), 3), [x[0] for x in W.AMT_KAND[:2]]))
        if s.datum.year >= 2016 and len([x for x in s.chronik if x[1].startswith("Knessetwahl")]) > n_alt:
            wahl = [x for x in s.chronik if x[1].startswith("Knessetwahl")][-1]
            gl = next((L for L, ps in s.listen.items() if "Partei Gantz" in ps), None)
            top2 = sorted(s.sitze.values(), reverse=True)[:2]
            print(f"Lauf {sw}, Wahl {wahl[0]}, Knappheit in den 16 Wochen davor min {min(k for _, k, _ in kn) if kn else None}, max {max(k for _, k, _ in kn) if kn else None}, am Ende {kn[-1] if kn else None}")
            print(f"   Liste mit Gantz {gl} {s.listen.get(gl)}, zwei größte Listen {top2} (zusammen {sum(top2)}), {wahl[1][:160]}")
            break
