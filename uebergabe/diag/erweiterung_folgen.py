"""Messskript zu CN (8. Dezember 2026). Ein Lauf bis zur ersten Knessetwahl nach 2015 (höchstens bis Ende 2019), zeigt Erweiterung, Ein- und
Austritte, Koalitionsgesetz, Verteidigungsminister und den Tag der Wahl. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/erweiterung_folgen.py LAUF"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed); wahl = None; zuf = []
while s.datum < datetime.date(2019, 12, 31):
    spiel.woche(s)
    if s.datum.month in (1, 7) and s.datum.day <= 7: zuf.append((str(s.datum)[:7], {k: round(v) for k, v in (getattr(s, "zufrieden", {}) or {}).items()}, sum(s.sitze_f.get(x, 0) if hasattr(s, "sitze_f") else 0 for x in ())))
    w = [d for d, x in s.chronik[-60:] if x.startswith("Knessetwahl") and str(d)[:4] >= "2016"]
    if w: wahl = str(w[0])[:10]; break
z = [str(d)[:10] + " " + x[:110] for d, x in s.chronik if any(k in x for k in ("rweiterung", "verlässt die Regierung", "tritt aus der Regierung", "Koalitionsgesetz", "Neuwahl", "löst die Knesset", "Nachverhandlung", "gründet Partei", "Ereignis Listen"))]
print("##", seed, "| Wahl", wahl, "| Erweiterung", [x[:10] + " " + x.split("Regierung ")[-1][:60] for x in z if "Erweiterung, Regierung" in x][:2], "| gescheitert", sum(1 for x in z if "rweiterung" in x and "scheitert" in x))
for x in z[:14]: print("    ", x)
for d, z_, _ in zuf: print("     Zufriedenheit", d, z_)
print("     Groll über die Antwort", [(x[0], x[1], x[2], x[3], x[4], x[5]) for x in getattr(s, "einsatz_groll_log", [])][:14])
print("     Gesetze", [str(d)[:10] + " " + x[:80] for d, x in s.chronik if "Konversion" in x or "Zivilehe" in x or "Wehrdienst" in x][:8])
