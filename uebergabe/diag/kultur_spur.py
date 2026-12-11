import sys, os
sys.path.insert(0, sys.argv[1]); os.environ.setdefault("PYTHONHASHSEED", "0")
from kern import spiel, land as LD
from kern.vt import abgeleitet as A
s = spiel.neues_spiel(int(sys.argv[2])); last = None
while str(s.datum) < sys.argv[3]:
    spiel.woche(s); y = str(s.datum)[:7]
    if y[5:] in ("01", "07") and y != last:
        last = y; L = s.land; rg = s.regierung.get("ressorts") or {}
        print(y, "Kultur Stufe", LD.kultur_stufe(s), "Kultur bei", rg.get("Kultur und Sport"), "Budget", round(LD.verhaeltnis(s, "Kultur- und Sportbudget"), 2),
              "Wachstum", round(L["wachstum"], 2), "Defizit", round(L["defizit"], 2), "Rating", L["rating"], "Forschung", round(L.get("forschung", 0), 1),
              "Koalition", "+".join(s.regierung.get("koalition") or ()))
