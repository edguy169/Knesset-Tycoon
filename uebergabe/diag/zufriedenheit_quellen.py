"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 20:46 Uhr, Punkt 6). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/zufriedenheit_quellen.py LAUF [BIS JJJJ-MM-TT]
Zählt bis zum Datum (Standard 30. Juni 2018) jede Änderung der Zufriedenheit eines Koalitionspartners nach der Stelle im Code, die
sie auslöst, getrennt nach Abzug und Erholung, dazu je Partner den Startwert, den tiefsten Wert und Rauswurf oder Austritt. Nur lesen."""
import sys, datetime, traceback, json, collections; sys.path.insert(0, ".")
from kern import spiel
l = int(sys.argv[1]); bis = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2018, 6, 30)
s = spiel.neues_spiel(l); ab = collections.Counter(); zahl = collections.Counter(); auf = collections.Counter(); tief = {}; start = {}
class Z(dict):
    def __setitem__(self, k, v):
        if k in self:
            d = v - self[k]
            if d:
                st = traceback.extract_stack()[-2]; w = f"{st.filename.split('/')[-1]} {st.name} {st.lineno}"
                if d < 0: ab[w] += -d; zahl[w] += 1
                else: auf[w] += d
        else: start.setdefault(k, round(v))
        tief[k] = min(tief.get(k, 100), v)
        dict.__setitem__(self, k, v)
while s.datum < bis:
    if hasattr(s, "zufrieden") and not isinstance(s.zufrieden, Z): s.zufrieden = Z(s.zufrieden)
    spiel.woche(s)
    if any(x.startswith("Knessetwahl") and d > "2015-04" for d, x in s.chronik[-30:]): break
weg = [d + " " + x[:60] for d, x in s.chronik if (" wirft " in x and "aus der Regierung" in x) or "verlässt die Koalition" in x]
print("##" + json.dumps({"lauf": l, "ende": str(s.datum), "abzug": dict(ab), "zahl": dict(zahl), "erholung": dict(auf), "start": start, "tief": {k: round(v) for k, v in tief.items()}, "weg": weg}, ensure_ascii=False))
