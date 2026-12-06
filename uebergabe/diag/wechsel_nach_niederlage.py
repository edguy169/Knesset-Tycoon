"""Diagnose (Rückfrage zu v13). Wie viele Wechsel aus Groll folgen direkt auf eine verlorene Herausforderung, und wie viele
Herausforderungen fallen in die 16 Wochen vor einer Knessetwahl. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/wechsel_nach_niederlage.py LAUF"""
import sys, datetime, json; sys.path.insert(0, '.')
from kern import spiel
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2026, 12, 28): spiel.woche(s)
D = lambda d: d if isinstance(d, datetime.date) else datetime.date.fromisoformat(str(d)[:10])
C = [(D(d), x) for d, x in s.chronik]; wahl = [d for d, x in C if x.startswith("Knessetwahl")]
verl = [(d, x.split(" fordert ")[0]) for d, x in C if "heraus und verliert" in x]
wechsel = [(d, x.split(" wechselt von ")[0]) for d, x in C if " wechselt von " in x]
austritt = [(d, x.split(" tritt aus ")[0]) for d, x in C if " tritt aus " in x]
nach = sum(1 for d, n in wechsel + austritt if any(n == m and 0 <= (d - d2).days <= 28 for d2, m in verl))
her = [(d, x) for d, x in C if "heraus und verliert" in x or (" stürzt " in x and " als Chef von " in x)]
print("##" + json.dumps({"lauf": int(sys.argv[1]), "herausforderungen": len(her), "verloren": len(verl), "wechsel_aus_groll": len(wechsel), "austritte": len(austritt),
                         "wechsel_oder_austritt_binnen_4_wochen_nach_niederlage": nach, "herausforderungen_16_wochen_vor_wahl": sum(1 for d, x in her if any(0 < (w - d).days <= 112 for w in wahl)),
                         "abgeworben": sum(1 for d, x in C if " wirbt " in x and "Zusage" in x), "abgeworben_aus_partei": sum(1 for d, x in C if " wirbt " in x and " von " in x)}))
