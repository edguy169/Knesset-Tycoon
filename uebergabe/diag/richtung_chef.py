"""Warum ein Chef (Vorbild Bennett Ende 2018) seine Partei nicht im Streit um die Richtung verlässt. Zeigt für seine Partei Zielmilieus,
ob Platz für ein weiteres ist, welches wegfiele, sein Potenzial je Milieu und Druck gegen Gegendruck.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/richtung_chef.py Startwert Datum [Name]"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, parteien as PA, politiker as PO
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1])); z = datetime.date(*map(int, sys.argv[2].split("-"))); name = sys.argv[3] if len(sys.argv) > 3 else "Naftali Bennett"
while s.datum < z: spiel.woche(s)
A = PA._A(); q = next(x for x in s.politiker if x["name"] == name); p = q["partei"]
ziel = list(MM.ZIELMILIEUS.get(p) or []); L = next((L for L, ps in s.listen.items() if p in ps), p)
mit = s.fin[p].get("mitglieder") or {}; tot = sum(mit.values()); anteil = {m: round(n / tot, 2) for m, n in mit.items() if n}
wmil = getattr(s, "wahl_milieu", None) or {}
stark = lambda m: bool(wmil) and wmil.get(L, {}).get(m, 0.0) > 0 and wmil.get(L, {}).get(m, 0.0) >= max(d.get(m, 0.0) for d in wmil.values())
platz = len(ziel) < PA.PLATZ.get(A.TYP.get(p, "Programm"), 2)
tauschbar = [m for m in ziel if not stark(m) and not PA._gesperrt(s, p, m)]
print(s.datum, name, p, "Typ der Partei", A.TYP.get(p), "Liste", L, s.listen.get(L), "Sitze", s.sitze.get(L))
print("Zielmilieus", ziel, "Platz frei", platz, "stark", [m for m in ziel if stark(m)], "tauschbar", tauschbar, "Mitglieder", anteil)
wb_all = sum(R["wb"] for R in W.M.D["regionen"].values()) or 1
for m in W.MIL:
    if m in ziel: continue
    pot = PA._potenzial_person(s, q, L, m)
    print(f"   {m:20s} Potenzial {PA.NEU_ANTEIL * 120 * pot / wb_all:5.2f} Sitze (Schwelle {PA.POT_SITZE}), Verhältnis {A.REL.get(q['milieu'], {}).get(m, 0)}, passt {PA._passt(q, m)}, gesperrt {PA._gesperrt(s, p, m)}")
