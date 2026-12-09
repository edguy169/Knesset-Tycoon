"""Messskript zum Bericht v24 (Auftrag Punkt 2). Warum der Likud gemeinsame Listen eingeht. Bei jedem Ereignis Listen eines Laufs
wird jede Rechnung von block3.summe für eine Liste mit dem Likud zeilenweise verfolgt, so dass jeder Beitrag zur Summe einer Zeile im
Code zugeordnet ist (Sitze, Chance auf das Amt, Spitze, Fraktion, Inhalte, Beziehung, Groll, Lager, Gruppen). Ausgegeben wird die
Zerlegung der letzten Rechnung je Liste und Partei für die Listen, die danach antreten. Nur lesen.
Aufruf: PYTHONHASHSEED=0 [KT_AUS=...] python3 uebergabe/diag/likud_liste_teile.py LAUF [BIS JJJJ-MM-TT]"""
import sys, datetime, collections; sys.path.insert(0, ".")
from kern import spiel, listenereignis as LE
B = LE.B
lauf = int(sys.argv[1]); bis = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2026, 12, 28)
s = spiel.neues_spiel(lauf)
code = B.summe.__code__; ZEILEN = {}
import linecache
def zeile(n): return linecache.getline(code.co_filename, n).strip()[:70]
aktuell = {}
def tracer(frame, ev, arg):
    if frame.f_code is not code: return None
    loc = frame.f_locals
    if ev == "call":
        L = loc.get("L"); p = loc.get("p")
        if not L or "Likud" not in L or len(L) < 2 or loc.get("voll"): return None
        frame.f_trace_lines = True; aktuell[id(frame)] = [tuple(L), p, None, collections.OrderedDict()]
        return tracer
    st = aktuell.get(id(frame))
    if st is None: return tracer
    if ev in ("line", "return"):
        sv = loc.get("s")
        if isinstance(sv, (int, float)) and st[2] is not None and sv != st[2][1]:
            st[3][st[2][0]] = st[3].get(st[2][0], 0.0) + (sv - st[2][1])
        if ev == "line": st[2] = (frame.f_lineno, sv if isinstance(sv, (int, float)) else (st[2][1] if st[2] else 0.0)) if isinstance(sv, (int, float)) or st[2] else None
        if ev == "line" and st[2] is None and isinstance(sv, (int, float)): st[2] = (frame.f_lineno, sv)
        if ev == "return":
            ZEILEN[(st[0], st[1])] = (arg, dict(st[3])); aktuell.pop(id(frame), None)
    return tracer
alt = B.ereignis
def ereignis(*a, **k):
    ZEILEN.clear(); sys.settrace(tracer)
    try: r = alt(*a, **k)
    finally: sys.settrace(None)
    formed = [tuple(L) for L in r[0] if len(L) > 1 and "Likud" in L]
    for L in formed:
        for (L_, p), (ges, teile) in ZEILEN.items():
            if set(L_) != set(L): continue
            print(f"{s.datum} Liste {'+'.join(L)}, Summe von {p} {ges if not isinstance(ges, tuple) else ges}")
            for n, d in sorted(teile.items(), key=lambda z: -abs(z[1])):
                if abs(d) >= 0.5: print(f"     {d:+7.1f}  Zeile {n}: {zeile(n)}")
    return r
B.ereignis = ereignis
while s.datum < bis: spiel.woche(s)
