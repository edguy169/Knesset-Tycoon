"""Regierungsbildung (Konzept v322, Koalitionen Block 1 und 2 mit Pokern).
Übergangsweise der Verhandlungstest mit den Regeln, die im Doc stehen, als Schalter gesetzt."""
import sys, os, importlib
REGELN = ["--zwei", "--wunschabzug", "--bwhalb", "--mp", "--aergerabstand", "--mitglieder", "--nachbessern", "--typgewichte",
          "--egoist", "--empf_alle", "--sondohnewunsch", "--typen_neu", "--gegner", "--einachse", "--schutz", "--reichweite",
          "--plan", "--uebel", "--hausgroll", "--schwesterbed", "--wunschanteil", "--kompromiss", "--poker"]
_alt = sys.argv
sys.argv = ["vtest.py", "1"] + REGELN
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vt"))
import vtest as _V
sys.argv = _alt

FRAKTION_DER_LISTE = {"Likud": "Likud", "Zionistische Union": "ZU", "Vereinte Liste": "VL", "Yesh Atid": "YA", "Kulanu": "Kulanu",
                      "Jüdisches Heim": "JH", "Shas": "Shas", "Yisrael Beiteinu": "YB", "UTJ": "UTJ", "Meretz": "Meretz"}

def setze_sitze(sitze_listen):
    """Sitze aus der Wahl übernehmen (Liste -> Sitze). Fraktionen ohne Sitz fallen aus der Rechnung."""
    for L, f in FRAKTION_DER_LISTE.items(): _V.SITZE[f] = sitze_listen.get(L, 0)
    # v337 (50) Kandidaten für die Regierungsbildung sind die zwei größten Fraktionen nach dieser Wahl
    top = sorted((f for f in _V.F if _V.SITZE.get(f, 0)), key=lambda f: -_V.SITZE[f])[:2]
    if len(top) == 2: _V.KANDIDAT.clear(); _V.KANDIDAT.update({f: f for f in top})
    _V._MARKS = None; _V._ANG.clear(); _V._MIN.clear()

def bilden(seed):
    """Eine Regierungsbildung mit den gesetzten Sitzen. Ergebnis mit Kopf, Koalition, Ressorts und Versuch."""
    alt = sys.argv; sys.argv = ["vtest.py", "1"] + REGELN   # der Test liest seine Schalter auch während der Rechnung
    try:
        r = _V.formation(seed)
        if r["combo"] or "minderheit" in AUS_REG: return r
        # v338 (Lücke 13) ohne Mehrheitsoption eine Minderheitsregierung mit Tolerierern (Doc Minderheitsregierung)
        sys.argv = ["vtest.py", "1"] + REGELN + ["--minderheit_nach_scheitern"]
        rt = _V.formation_tol(seed)
        if not rt["combo"]: return r
        P, T = _V.teile(rt["combo"])
        rt["combo"] = P; rt["tolerierer"] = T; rt.setdefault("marks", {})
        return rt
    finally: sys.argv = alt
import os as _os
AUS_REG = set((_os.environ.get("KT_AUS") or "").split(","))

def neue_fraktion(f, partei, liste, position, stufen, typ, ziel, chef, waehler_mix, mutter=None):
    """Eine neue Partei kommt in die Verhandlungen (Dynamisches Parteiensystem). waehler_mix: Milieu -> Anteil an ihren Wählern."""
    A = sys.modules["abgeleitet"]; V = _V
    A.D["POS"][partei] = dict(position); A.D["ST"][partei] = dict(stufen); A.D["TYP"][partei] = typ; A.D["ZIEL"][partei] = list(ziel)
    A.D["CHEFS"][partei] = dict(chef)
    A.D.setdefault("MUTTER", {})[partei] = mutter   # v337 für den Verlaufstest (Lager neuer Parteien)
    from . import parteien
    parteien.haltung_neu(partei, mutter); A.wr_leeren()   # v337 (J) Haltung neuer Parteien
    A.WZ[liste] = dict(waehler_mix)
    A.FRAKTIONEN[f] = (partei, 0, liste); V.FRAKTIONEN[f] = (partei, 0, liste)
    V.F.append(f); V.SITZE[f] = 0; V.HAUPT[f] = partei; V.CH[f] = A.D["CHEFS"][partei]
    for x in V.F:
        V.BW[(f, x)] = V.bw(f, x); V.BW[(x, f)] = V.bw(x, f)
        V.LAGER[(f, x)] = A.lagerwert(f, x) >= 0; V.LAGER[(x, f)] = A.lagerwert(x, f) >= 0
    V.WR[f] = A.wunschressorts(partei); V.RANG[f] = sorted(A.RESSORTS, key=lambda r: -V.WR[f][1][r])
    V.PRIO[f] = A.prioritaeten(partei); V.BED[f] = V.bedingung(f); V.BEDS[f] = V.bedingungen(f)
    FRAKTION_DER_LISTE[liste] = f
    V._MARKS = None; V._ANG.clear(); V._MIN.clear()
