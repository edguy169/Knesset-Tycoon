"""Schritt 7 (Folgeauftrag zu v35). Warum steigt die Beteiligung im Land nach 2015? Je Januar und am Tag vor jeder Knessetwahl
Beteiligung je Milieu (land() mit nur diesem Milieu in allen Regionen) und Anteil des Milieus an den Wahlberechtigten, dazu die
Zerlegung der Änderung gegen den Start in Zusammensetzung und Verhalten. Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/beteiligung_zerlegung.py Startwert [Endjahr]"""
import sys, os, datetime, copy
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1])); ende = int(sys.argv[2]) if len(sys.argv) > 2 else 2021
def messen():
    W.anteile_land()   # setzt das Gleichgewicht mit den geltenden Listen
    reg = W.M.D["regionen"]; alt = {r: dict(R["anteile"]) for r, R in reg.items()}
    tot = sum(R["wb"] for R in reg.values())
    c = {m: sum(R["wb"] * R["anteile"].get(m, 0) for R in reg.values()) / tot for m in MM.MIL}
    _, bges, _ = W.M.land()
    T = {}
    try:
        for m in MM.MIL:
            for r, R in reg.items(): R["anteile"] = {k: (v if k == m else 0.0) for k, v in alt[r].items()}
            _, T[m], _ = W.M.land()
    finally:
        for r, R in reg.items(): R["anteile"] = alt[r]
    return bges, c, T
start = None; j = 0; zeilen = []
wahltage = set()
while s.datum < datetime.date(ende, 12, 31):
    t_ = s.termine.get("knesset"); vor_wahl = bool(t_) and 7 <= (t_ - s.datum).days < 14
    if (s.datum.month == 1 and s.datum.year > j) or vor_wahl:
        if s.datum.month == 1: j = s.datum.year
        b, c, T = messen()
        if start is None: start = (b, c, T)
        b0, c0, T0 = start
        zus = sum((c[m] - c0[m]) * T0[m] for m in MM.MIL); ver = sum(c[m] * (T[m] - T0[m]) for m in MM.MIL)
        print(f"{s.datum}{' vor Wahl' if vor_wahl else ''}: Land {100 * b:.1f} (Änderung {100 * (b - b0):+.1f}, Zusammensetzung {100 * zus:+.1f}, Verhalten {100 * ver:+.1f})")
        print("   " + ", ".join(f"{m[:12]} {100 * c[m]:.1f} % / {100 * T[m]:.1f}" for m in MM.MIL))
    spiel.woche(s)
