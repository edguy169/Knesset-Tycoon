import sys, os, datetime
sys.path.insert(0, sys.argv[1]); os.environ.setdefault("PYTHONHASHSEED", "0")
from kern import spiel, politiker as PO, beliebtheit as BL
s = spiel.neues_spiel(int(sys.argv[2])); bis = sys.argv[3]; n = 0
while str(s.datum) < bis:
    spiel.woche(s); n += 1
    if str(s.datum) < "2019-01-01" or n % 4: continue
    p = next((q for q in s.politiker if q["name"] == "Gideon Sa'ar"), None)
    if not p or p.get("status") != "aktiv": print(s.datum, "weg"); break
    ch = PO.chef(s, p["partei"]) if p["partei"] else None
    if not ch: print(s.datum, p["partei"], "kein Chef"); continue
    bil = PO._sitz_bilanz(s, p["partei"]); schw = bil < 0 or BL.umfrage_schwach(s, p["partei"])
    print(s.datum, p["partei"], "Chef", ch["name"], "bek", p["bek"], round(ch["bek"]), "bel", round(p["bel"]), round(ch["bel"]), "schwach", schw, "wartet", p.get("wartet"), "ruhe", s.ruhe_bis.get(p["partei"]), "Groll", round(p["groll_partei"].get(p["partei"], 0)), round(p["groll_person"].get(ch["name"], 0)), "amt", p.get("amt"))
