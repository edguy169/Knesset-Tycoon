"""Verhandlungen zwischen Parteien vor der Wahl (Konzept v322, Block 3 mit Pokern, Inhalte ab Abstand 25).
Übergangsweise der Block-3-Test mit den Regeln aus dem Doc als Schalter."""
import sys, os
os.environ["ROB"] = ",".join(x for x in [os.environ.get("ROB", ""), "INHFENSTER=25"] if x)
REGELN = ["--rangchance", "--fraktionswert", "--klientel", "--blockchance", "--poker"]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vt"))
_alt = sys.argv; sys.argv = ["block3.py", "1"] + REGELN
import block3 as _B
sys.argv = _alt

LISTEN_2013 = [["Jüdisches Heim", "Tkuma"], ["Ra'am", "Ta'al"]]

def bilden(seed):
    """Listenbildung 16 Wochen vor der Wahl 2015. Ergebnis Listen und Form (mit oder ohne Fraktion)."""
    alt = sys.argv; sys.argv = ["block3.py", "1"] + REGELN
    # Listen der Wahl 2013 als erstes Angebot (Doc Ereignis Listen, Zeile Angebote). Das Jüdische Heim trat 2013 mit Tkuma an,
    # Ra'am mit Ta'al (Ü, Ergebnisse 2013). Likud und Yisrael Beiteinu hatten ihre Liste im Juli 2014 aufgelöst. Vorher begann die
    # Listenbildung 2015 ohne alte Listen, Tkuma blieb nur über die Not an der Hürde beim Jüdischen Heim
    alt_l, alt_f, alt_k = list(_B.ALT_LISTEN), dict(_B.ALT_FORM), dict(_B.ALT_KEY)
    _B.ALT_LISTEN[:] = [L for L in LISTEN_2013 if all(p in _B.P for p in L)]; _B.ALT_FORM.clear(); _B.ALT_KEY.clear()
    try: return _B.ereignis(seed)
    finally:
        sys.argv = alt; _B.ALT_LISTEN[:] = alt_l; _B.ALT_FORM.clear(); _B.ALT_FORM.update(alt_f); _B.ALT_KEY.clear(); _B.ALT_KEY.update(alt_k)
