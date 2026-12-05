"""Quellen des Grolls der Politiker einer Partei gegen Partei und Chef. Aufruf: python3 uebergabe/diag/groll.py Startwert bis Partei"""
import sys, os, datetime, collections, traceback; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, politiker as PO
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-"))); P = sys.argv[3]
C = collections.Counter(); N = collections.Counter(); o1, o2 = PO.groll_partei, PO.groll_person
def wer(): 
    st = traceback.extract_stack(limit=5); return " < ".join(f.name for f in reversed(st[:-2]))[:60]
def g1(p, partei, wert):
    if p.get("partei") == P and partei == P and wert > 0: C[wer()] += wert; N[wer()] += 1
    return o1(p, partei, wert)
def g2(p, gegen, wert):
    ch = PO.chef(S[0], P) if S[0] else None
    if p.get("partei") == P and ch and gegen == ch["name"] and wert > 0: C["P:" + wer()] += wert; N["P:" + wer()] += 1
    return o2(p, gegen, wert)
S = [None]
PO.groll_partei, PO.groll_person = g1, g2
for mod in list(sys.modules.values()):
    if mod and getattr(mod, "__name__", "").startswith("kern."):
        for nm, (alt, neu) in (("groll_partei", (o1, g1)), ("groll_person", (o2, g2))):
            if getattr(mod, nm, None) is alt: setattr(mod, nm, neu)
s = spiel.neues_spiel(sd); S[0] = s
while s.datum < bis: spiel.woche(s)
for k, v in C.most_common(15): print(f"{v:8.0f} {N[k]:5d}  {k}")
print("direkt geschrieben wird nicht erfasst")
