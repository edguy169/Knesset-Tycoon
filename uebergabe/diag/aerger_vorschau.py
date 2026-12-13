"""FAE (Folgeauftrag zu v35, Punkt 1 a). Vorschau des Ärgers der Wähler (vtest.aerger_sitze) für Gantz 2020 und Bennett 2021, nachgestellt
in einem Lauf. Die Partei wird mit der Probe aus 294 aus ihrer Liste gelöst und bekommt die Wählermischung der Partei selbst
(wahl_milieu_partei der letzten Umfrage). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/aerger_vorschau.py Startwert Jahr Monat"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, regierung as RG
V = RG._V; A = sys.modules["abgeleitet"]
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(int(sys.argv[2]), int(sys.argv[3]), 1): spiel.woche(s)
wp = getattr(s, "wahl_milieu_partei", None) or {}
def mix(p):
    d = wp.get(p) or {}; t = sum(d.values())
    return {m: d.get(m, 0.0) / t for m in A.MIL} if t else None
def fr(t): return next((f for f in V.F if V.SITZE.get(f) and (f == t or t in f)), None)
def fr_von(p): return next((f for f in V.F if V.SITZE.get(f) and p in (V.MITGLIEDER.get(f) or [V.HAUPT[f]])), None)
print(s.datum, "Fraktionen", {f: (V.SITZE.get(f), V.MITGLIEDER.get(f)) for f in V.F if V.SITZE.get(f)})
def zeige(titel, partei, partner, sitze, echt):
    alt_f = fr_von(partei)
    if alt_f and len(V.MITGLIEDER.get(alt_f) or []) > 1:
        with RG.probe_fraktion(partei, alt_f) as fp:
            m = mix(partei)
            if m: A.WZ[V.FRAKTIONEN[fp][2]] = m
            V.SITZE[fp] = sitze
            ptn = [fr_von(q) if not q.endswith("(Probe)") else q for q in partner]
            ptn = [x for x in ptn if x and x != fp]
            ges = V.aerger_sitze(fp, ptn); je = {q: round(float(V.aerger_sitze(fp, [q])), 2) for q in ptn}
            mx = {k: round(v, 2) for k, v in (m or {}).items() if v > 0.02}
    else:
        fp = alt_f; a = V.SITZE[fp]; V.SITZE[fp] = sitze
        ptn = [x for x in (fr_von(q) for q in partner) if x and x != fp]
        ges = V.aerger_sitze(fp, ptn); je = {q: round(float(V.aerger_sitze(fp, [q])), 2) for q in ptn}; V.SITZE[fp] = a
        mx = {k: round(v, 2) for k, v in A.WZ[V.FRAKTIONEN[fp][2]].items() if v > 0.02}
    print(f"{titel}: {partei} mit {sitze} Sitzen, Wählermix {mx}, Partner {ptn}, Vorschau {ges:.2f} Sitze ({100 * ges / sitze:.0f} %), je Partner {je}, echt {echt}")
zeige("Gantz 2020", "Partei Gantz", ["Likud", "Shas", "UTJ"], 15, "15 auf 8 (47 %)")
zeige("Bennett 2021 mit Ra'am als Haupt der Vereinten Liste", "Partei Bennett", ["Yesh Atid", "Awoda", "Meretz", "Yisrael Beiteinu", "Hadash"], 7, "7 auf etwa 4 (43 %), Wahl 2022 0")
