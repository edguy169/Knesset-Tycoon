"""Diagnose (Rückfrage zu v13). Woher der Groll kommt, mit dem Politiker die Partei wechseln oder austreten. Jeder Zuwachs an Groll gegen
die eigene Partei oder ihren Chef wird mit der Funktion verbucht, die ihn auslöst. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/groll_quelle.py LAUF"""
import sys, datetime, json, collections, inspect; sys.path.insert(0, '.')
from kern import spiel, politiker as PO
s = spiel.neues_spiel(int(sys.argv[1])); buch = collections.defaultdict(lambda: collections.Counter())
a1, a2 = PO.groll_person, PO.groll_partei
def wer():
    st = inspect.stack(); f = st[2]
    if f.function == "_gesammelt": f = st[3]; g = st[4]; return f"{f.function} aus {g.function} ({g.filename.split('/')[-1]})"
    return f"{f.function} ({f.filename.split('/')[-1]})"
def gp(p, gegen, wert):
    if wert > 0: buch[p["name"]][("Person " + gegen, wer())] += wert
    return a1(p, gegen, wert)
def gq(p, partei, wert):
    if wert > 0: buch[p["name"]][("Partei " + partei, wer())] += wert
    return a2(p, partei, wert)
PO.groll_person, PO.groll_partei = gp, gq
import kern
for m in list(sys.modules.values()):
    if getattr(m, "__name__", "").startswith("kern.") and m is not PO:
        if getattr(m, "groll_person", None) is a1: m.groll_person = gp
        if getattr(m, "groll_partei", None) is a2: m.groll_partei = gq
quelle = collections.Counter(); n = 0; pos = 0
while s.datum < datetime.date(2026, 12, 28):
    vor = {p["name"]: (p["partei"], (PO.chef(s, p["partei"]) or {}).get("name")) for p in s.politiker if p["partei"]}
    spiel.woche(s)
    for d, x in s.chronik[pos:]:
        if " wechselt von " in x or (" tritt aus " in x and "Groll" in x):
            name = x.split(" wechselt von ")[0] if " wechselt von " in x else x.split(" tritt aus ")[0]
            pa, ch = vor.get(name, (None, None)); n += 1
            teile = {k: v for k, v in buch[name].items() if k[0] in ("Partei " + str(pa), "Person " + str(ch))}
            if teile:
                gr = max(teile, key=teile.get); quelle[gr[1]] += 1
            else: quelle["kein verbuchter Zuwachs (Startwert oder direkte Zuweisung)"] += 1
    pos = len(s.chronik)
print("##" + json.dumps({"lauf": int(sys.argv[1]), "wechsel_und_austritte": n, "groesste_quelle": quelle.most_common(12)}, ensure_ascii=False))
