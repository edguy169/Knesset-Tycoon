"""Messskript zum Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/lager_mix.py LAUF DATUM
Zeigt am ersten Montag ab DATUM die Wählermischung der Listen nach Milieu, das Verhältnis jeder Liste zu jeder (so wie die Regel zur
Wahl des Regierungschefs es rechnet) und die Einteilung in Lager. Nur lesen."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W
import kern.modell as MM
seed = int(sys.argv[1]); tag = datetime.date.fromisoformat(sys.argv[2])
s = spiel.neues_spiel(seed)
while s.datum < tag: spiel.woche(s)
mix = W._lager_mix()
def lw(a, b): return sum(mix[a].get(m, 0.0) * mix[b].get(n, 0.0) * (2.0 if m == n else MM.REL_MIL.get(m, {}).get(n, 0.0)) for m in mix[a] for n in mix[b])
Ls = [L for L in mix if mix[L]]
um = (getattr(s, "umfragen", None) or [None])[-1]
print(seed, s.datum, "Lager", dict(W.AMT_LAGER), "| Umfrage", {L: z for L, z in (um[1].items() if um else []) if z >= 4})
for L in Ls: print("  Mischung", L, {m[:14]: round(v, 2) for m, v in sorted(mix[L].items(), key=lambda x: -x[1]) if v >= 0.03})
print("  Verhältnis der Listen (Zeile zu Spalte)")
kurz = [L[:12] for L in Ls]; print("  " + " " * 26 + " ".join(f"{k:>12s}" for k in kurz))
for a in Ls: print("  " + f"{a[:26]:26s}" + " ".join(f"{lw(a, b):12.2f}" for b in Ls))
print("  Verhältnis der Milieus", {m[:12]: {n[:12]: v for n, v in d.items()} for m, d in MM.REL_MIL.items() if m in ("Säkulares Zentrum", "Russischsprachige", "Säkulare Peripherie")})
