"""Messskript zum Bericht v24. Neuwahlanreiz des Likud Woche für Woche bis zur ersten vorgezogenen Wahl, dazu die Sitze nach der
letzten Umfrage, die jetzigen Sitze und ob die Mehrheit wackelt. Ausgegeben werden die letzten 6 Wochen vor der Auflösung und der
höchste Wert vorher. Nur lesen. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/anreiz_likud.py LAUF"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, koalition as KO
s = spiel.neues_spiel(int(sys.argv[1])); log = []
alt = KO.neuwahlanreiz
def na(s_):
    r = alt(s_)
    try:
        sz = KO.sitze_f(s_); koal = s_.regierung.get("koalition") or ()
        um = {}
        for L, n in s_.umfragen[-1][1].items():
            f = KO.FRAKTION_DER_LISTE.get(L)
            if f: um[f] = um.get(f, 0) + n
        k = koal[0] if koal else None
        fest = sum(sz.get(x, 0) for x in koal if x == k or x not in s_.zufrieden or KO.stufe(s_.zufrieden[x], KO._V.CH[x]["typ"]) < 3)
        log.append((str(s_.datum), round(r.get(k, 0), 1) if k else None, k, sz.get(k), um.get(k), fest, {f: round(v, 1) for f, v in r.items() if v > 10}))
    except Exception as e: log.append((str(s_.datum), repr(e)[:60]))
    return r
KO.neuwahlanreiz = na
while s.datum < datetime.date(2018, 7, 1):
    n0 = sum(1 for d, x in s.chronik if x.startswith("Knessetwahl"))
    spiel.woche(s)
    if sum(1 for d, x in s.chronik if x.startswith("Knessetwahl")) > n0 and s.datum > datetime.date(2015, 5, 1): break
    if any(("löst die Knesset auf" in x or "Auflösungsgesetz" in x or "platzen" in x) for d, x in s.chronik[-3:]) : pass
print("höchster Anreiz des Kopfs vorher", max((x for x in log if len(x) > 2 and x[1] is not None), key=lambda x: x[1], default=None))
for x in [x for x in log if len(x) > 2][-6:]: print(x)
print([x for d, x in s.chronik if ("auf" in x and "Knesset" in x) or "Auflösungsgesetz" in x or "platzen" in x][:3])
