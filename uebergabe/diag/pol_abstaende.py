"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 19:56 Uhr, Punkt 3). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/pol_abstaende.py LAUF [BIS JJJJ-MM-TT]
Zeigt bei jedem Ereignis Listen die beiden Führenden der politischen Lager (pol_lager), die Abstände der Positionen der stärksten
Parteien zum Stärksten und zueinander, und wer regiert. Nur lesen."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W, listenereignis as LE
B = LE.B; seed = int(sys.argv[1]); bis = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2020, 1, 1)
s = spiel.neues_spiel(seed); alt = B.ereignis
def neu(sd, log=False):
    r = alt(sd, log=False)
    try:
        P = [p for p in sorted(B.P, key=lambda y: -B.V[y]) if B.TYP.get(p) != "Klientel"][:7]
        B.pol_lager(P[0]); c1, c2, ko = B._BC[("__pol__",)]
        print(seed, s.datum, "Führende", c1, "|", c2, "| regiert", sorted(ko))
        for p in P[1:]:
            print("    %-16s Stärke %4.1f  Abstand zum Stärksten %.3f  Lagerwert %.2f  Lager %s  Position %s" % (p, B.V[p], B.achsabstand(p, c1)[0], B.lagerwert(p, c1), B.pol_lager(p), {a: round(B.POS[p][a]) for a in "SNRWF"}))
        print("    %-16s Stärke %4.1f  Position %s" % (c1, B.V[c1], {a: round(B.POS[c1][a]) for a in "SNRWF"}), flush=True)
    except Exception as e: print("Fehler", repr(e))
    return r
B.ereignis = neu
if not getattr(s, "chronik", None) or True:
    while s.datum < bis: spiel.woche(s)
