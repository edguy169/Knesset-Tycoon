"""Messskript zum Bericht v23 (8. Dezember 2026, Folgeauftrag von 22:39 Uhr, Punkt 1 c). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/liste_vorauswahl.py LAUF [BIS JJJJ-MM-TT]
Prüft, ob die Parteien beim Aushandeln der Listen so rechnen wie die Wähler danach wählen. Bei jedem Ereignis Listen für die
entstandenen und einige gedachte Listen. Summe der Partner getrennt, Schätzung der Parteien für die gemeinsame Liste (listenstimmen,
vor der Sammlung), und was das Wählermodell für die Liste ergibt, wenn sie so antritt (alle anderen Parteien allein). Nur lesen."""
import sys, datetime, json; sys.path.insert(0, ".")
from kern import spiel, waehler as W, listenereignis as LE
B = LE.B; seed = int(sys.argv[1]); bis = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2020, 1, 1)
PROBEN = [("UTJ", "Jüdisches Heim"), ("Shas", "UTJ"), ("UTJ", "Likud"), ("Likud", "Kulanu"), ("Partei Gantz", "Yesh Atid"), ("Yesh Atid", "Kulanu"), ("Likud", "Yisrael Beiteinu"),
          ("Jüdisches Heim", "Tkuma"), ("Awoda", "Meretz"), ("Yesh Atid", "Awoda"), ("Likud", "Jüdisches Heim"), ("Yisrael Beiteinu", "Tkuma"), ("Yachad", "Otzma"), ("Shas", "Yachad")]
s = spiel.neues_spiel(seed); alt = B.ereignis; out = []
def modell(L):
    alt_l = {k: list(ps) for k, ps in (getattr(s, "listen", None) or W._START_LISTEN).items()}
    try:
        neu = {p: [p] for p in W.PARTEIEN if p not in L}; neu["+".join(L)] = list(L)
        asc = W.setze_listen(neu); a, _ = W.anteile_land(asc=asc); f = 100 * (1 - W.ANDERE_ANTEIL)
        return f * float(a["+".join(L)])
    finally: W.setze_listen(alt_l)
def neu(sd, log=False):
    r = alt(sd, log=False)
    try:
        wahr = LE.partei_anteile(s)
        listen = [tuple(L) for L in r[0] if len(L) > 1] + [t for t in PROBEN if all(p in B.P for p in t)]
        for L in dict.fromkeys(listen):
            if not all(p in B.P and p in wahr for p in L): continue
            S = sum(B.V[p] for p in L); E = B.listenstimmen(list(L))[0]; Sw = sum(wahr[p] for p in L); M = modell(L)
            out.append({"lauf": seed, "datum": str(s.datum), "liste": "+".join(L), "entstanden": L in [tuple(x) for x in r[0]], "getrennt": round(S, 1), "schaetzung": round(E, 1), "getrennt_modell": round(Sw, 1), "modell": round(M, 1),
                        "ausschluss": {p: round(B.ausschluss(p, [q for q in L if q != p]), 2) for p in L}, "abneigung": {p: round(B.abneigung(p, [q for q in L if q != p]), 2) for p in L}})
    except Exception as e: out.append({"fehler": repr(e)[:200]})
    return r
B.ereignis = neu
while s.datum < bis: spiel.woche(s)
for o in out: print("##" + json.dumps(o, ensure_ascii=False))
