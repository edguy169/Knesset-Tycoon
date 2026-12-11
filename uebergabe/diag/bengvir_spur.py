import sys, os
sys.path.insert(0, sys.argv[1]); os.environ.setdefault("PYTHONHASHSEED", "0")
from kern import spiel
s = spiel.neues_spiel(int(sys.argv[2])); last = None
while str(s.datum) < "2022-12-01":
    spiel.woche(s)
    y = str(s.datum)[:7]
    if y[5:] in ("01", "07") and y != last:
        last = y; p = next((q for q in s.politiker if q["name"] == "Itamar Ben-Gvir"), None)
        st = sum(x[0] for x in s.stimmung) if s.stimmung and isinstance(s.stimmung[0], list) else s.stimmung
        print(y, "Ben-Gvir bek", p and round(p["bek"]), "Partei", p and p.get("partei"), "Chef", p and p.get("chef"), "Unruhen bisher", len([m for m in s.chronik if "Unruhen" in m[1] and "enden" not in m[1]]), "Stimmung", st if isinstance(st,(int,float)) else '?')
