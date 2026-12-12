"""Schritt 5 (Folgeauftrag zu v34). UTJ zu schwach, je Jahr Größe des Milieus Ultraorthodoxe (Wahlberechtigte), Beteiligung, Anteile von UTJ
und Shas im Milieu und im Land. Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/utj_wachstum.py Startwert [Jahr]"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
s = spiel.neues_spiel(int(sys.argv[1])); ende = int(sys.argv[2]) if len(sys.argv) > 2 else 2020; j = 0
while s.datum < datetime.date(ende, 1, 1):
    if s.datum.year > j and s.datum.month == 1:
        j = s.datum.year
        reg = W.M.D["regionen"]; tot = sum(R["wb"] for R in reg.values())
        uo = sum(R["wb"] * R["anteile"].get("Ultraorthodoxe", 0) for R in reg.values())
        a, bet = W.anteile_land(); st, b2, mil = W.M.land()
        v_ = mil.get("Ultraorthodoxe"); sv = float(v_.sum()); LN = list(W.LN)
        def anteil(L): return 100 * float(v_[LN.index(L)]) / sv if L in LN and sv else 0.0
        print(j, "Wahlberechtigte", round(tot), "Ultraorthodoxe", round(uo), f"{100 * uo / tot:.2f} %", "Beteiligung UO", round(sv / uo, 3) if uo else None, "Land", round(float(bet), 3),
              "UTJ im Milieu", round(anteil("UTJ"), 1), "Shas im Milieu", round(anteil("Shas"), 1),
              "UTJ Land", round(100 * float(a.get("UTJ", 0)), 2), "Shas Land", round(100 * float(a.get("Shas", 0)), 2), flush=True)
    spiel.woche(s)
