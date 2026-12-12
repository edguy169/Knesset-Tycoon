"""Regierungsbildung (Konzept v322, Koalitionen Block 1 und 2 mit Pokern).
Übergangsweise der Verhandlungstest mit den Regeln, die im Doc stehen, als Schalter gesetzt."""
import sys, os, importlib
REGELN = ["--zwei", "--wunschabzug", "--bwhalb", "--mp", "--aergerabstand", "--mitglieder", "--nachbessern", "--typgewichte",
          "--egoist", "--empf_alle", "--sondohnewunsch", "--typen_neu", "--gegner", "--einachse", "--schutz", "--reichweite",
          "--plan", "--uebel", "--hausgroll", "--schwesterbed", "--wunschanteil", "--kompromiss", "--poker"]
# 162 (BN, von Pascal entschieden, Folgeauftrag zu v22). Das Amt des Ministerpräsidenten zählt mit Gewicht 4 gegen den Anteil seiner
# Partei, alle Ansprüche zählen Sitzanteil mal 24 (Topf 20 plus das Amt), und der Kopf gibt in der Verhandlung nichts mehr ab, wenn
# er damit mehr als 1 unter seinem Anspruch läge. Schalter KT_AUS=kopf_mp (alles), kopf_grenze, kopf_topf
import os as _osr
if "kopf_mp" not in (_osr.environ.get("KT_AUS") or "").split(","): REGELN = REGELN + ["--kopfg=4"]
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
    _V.lager_neu()   # 207, die Führenden der Lager folgen den neuen Sitzen
    _V._MARKS = None; _V._ANG.clear(); _V._MIN.clear()

def _praes(s):
    """v338 (Lücke 14) Der Präsident beauftragt zuerst nach seinem Lager, dann nach seinem Groll, sonst nach Empfehlungen."""
    def wahl(kand, zaehl):
        A = sys.modules["abgeleitet"]; lager = getattr(s, "praesident_lager", None)
        passt = [k for k in kand if (A.POS[_V.HAUPT[k]]["S"] >= 50) == (lager == "rechts")]
        if len(passt) == 1: return passt[0]
        pr = next((x for x in s.politiker if x["name"] == getattr(s, "praesident", None)), None)
        def groll(k):
            ch = _V.CH.get(k, {}).get("name"); return pr["groll_person"].get(ch, 0.0) if pr and ch else 0.0
        return min(kand, key=lambda k: (groll(k), -zaehl.get(k, 0)))
    return wahl

import os as _os0
AUS_REG = set((_os0.environ.get("KT_AUS") or "").split(","))
def _bewertung(s):
    """v338 (Lücke 35) Umfrage und Unmut über die alte Regierung für den Regierungswillen der Partner."""
    _V.UMFRAGE_SITZE.clear(); _V.UNMUT.clear(); _V.ALTER_KOPF[0] = None
    if s is None: return
    # Folgeauftrag zu v11 (F, zweiter Teil). Nur Umfragen nach der letzten Wahl zählen. Vorher verglich eine Partei gleich nach der Wahl
    # ihre Sitze mit einer Umfrage von vor der Wahl, also mit deren Messfehler. Kulanu (Umfrage 14, Ergebnis 9) rechnete so mit 5
    # Sitzen Gewinn bei einer Neuwahl und trat 2015 nicht ein. Schalter umfrage_alt
    wahl0 = max([str(d) for d, x in getattr(s, "chronik", []) if x.startswith("Knessetwahl")] or [""])
    nur_neu = "umfrage_alt" not in AUS_REG
    um = (getattr(s, "umfragen", None) or [])[-1:]
    if um and nur_neu and str(um[0][0]) <= wahl0: um = []
    if um:
        for L, n in um[0][1].items():
            f = FRAKTION_DER_LISTE.get(L)
            if f: _V.UMFRAGE_SITZE[f] = _V.UMFRAGE_SITZE.get(f, 0) + n
    # v338 (Lücke 281) jede Fraktion rechnet mit ihrer eigenen Umfrage (Wahlabsicht, Rang 1), sonst mit der öffentlichen
    from . import umfragen as _UM, wahl as _WA, waehler as _W
    for f in list(_V.F):
        x = _UM.letzte(s, _V.HAUPT.get(f))
        if not x: continue
        if nur_neu and str(x[0]) <= wahl0: continue
        roh = x[1]; t = sum(roh.values()) or 1
        try: sl = _WA.knessetwahl({L: a / t for L, a in roh.items()}, _W.ANDERE_ANTEIL, _W.ABKOMMEN)
        except Exception: continue
        _V.UMFRAGE_SITZE[f] = sum(k for L, k in sl.items() if FRAKTION_DER_LISTE.get(L) == f)
    alt = getattr(s, "regierung_vorher", None)
    _V.ALTER_KOPF[0] = alt
    A = sys.modules["abgeleitet"]; emp = getattr(s, "empoerung", {})
    for f in _V.F:
        mils = A.WZ.get(_V.FRAKTIONEN[f][2]) or {}
        e = sum(w * emp.get(m, 0.0) for m, w in mils.items())
        _V.UNMUT[f] = min(30.0, max(0.0, e - 50))

def bilden(seed, s=None):
    """Eine Regierungsbildung mit den gesetzten Sitzen. Ergebnis mit Kopf, Koalition, Ressorts und Versuch."""
    alt = sys.argv; sys.argv = ["vtest.py", "1"] + REGELN   # der Test liest seine Schalter auch während der Rechnung
    _V._BWC[0] = {}   # Laufzeit, Zwischenspeicher für bw nur während dieser Bildung
    _V.PRAES[0] = _praes(s) if s is not None else None
    if s is not None:
        from . import umfragen as _UM
        for f in _V.F:
            if _V.SITZE.get(f) and _V.HAUPT.get(f): _UM.vor_entscheidung(s, _V.HAUPT[f])   # v338 (Lücke 44) Rang 2 vor Verhandlungen
    _bewertung(s)
    # Berichtigung (Folgeauftrag zu v33, Punkt B). Die Wunschressorts der Fraktionen im Verhandlungstest wurden beim Laden einmal
    # gerechnet und nur für neue Fraktionen erneuert. Haltungen und Positionen ändern sich im Lauf (auch die Kulturförderung), die
    # Rangfolge blieb die von 2015. Jetzt vor jeder Bildung neu aus den Gesetzen (Doc, Wunschressorts). Schalter KT_AUS=wr_frisch
    if "wr_frisch" not in AUS_REG:
        A = sys.modules["abgeleitet"]; A.wr_leeren()
        for f_ in _V.F:
            if _V.HAUPT.get(f_) in A.POS: _V.WR[f_] = A.wunschressorts(_V.HAUPT[f_]); _V.RANG[f_] = sorted(A.RESSORTS, key=lambda r: -_V.WR[f_][1][r])
        # Ebenso Prioritäten und Bedingungen, Vorschlag hinter KT_AN=prio_frisch (Frage FW), sie standen bisher auch auf dem Stand von 2015
        if "prio_frisch" in (_os.environ.get("KT_AN") or "").split(","):
            for f_ in _V.F:
                if _V.HAUPT.get(f_) in A.POS: _V.PRIO[f_] = A.prioritaeten(_V.HAUPT[f_]); _V.BED[f_] = _V.bedingung(f_); _V.BEDS[f_] = _V.bedingungen(f_)
    _V.MITGLIED_SITZE.clear()
    if s is not None:
        from . import finanzen as _FI; _V.MITGLIED_SITZE.update(_FI.partei_sitze(s))   # v338 (Abweichung 35)
    try:
        # v338 (Abweichung 13, Doc Sondierung) hat kein Kandidat eine Option mit Mehrheit, stehen die Minderheitsoptionen gleich in der
        # Sondierung, Empfehlungen und Versuche laufen dann über sie (formation_tol mit Toleranz), statt erst nach einem ganzen Lauf
        if "minderheit" not in AUS_REG:
            if _V._MARKS is None: _V._MARKS = _V.sondierung()
            if not any(all(x[0] for x in m.values()) for c, m in _V._MARKS.items()):
                sys.argv = ["vtest.py", "1"] + REGELN + ["--toleranz", "--minderheit_nach_scheitern"]; _V._MARKS = None; _V._ANG.clear()
                rt = _V.formation_tol(seed)
                if rt["combo"]:
                    P, T = _V.teile(rt["combo"])
                    rt["combo"] = P; rt["tolerierer"] = T; rt.setdefault("marks", {})
                    return rt
                sys.argv = ["vtest.py", "1"] + REGELN; _V._MARKS = None; _V._ANG.clear()
        r = _V.formation(seed)
        if s is not None and _V.EMPF_GROLL:   # v338 (Abweichung 35) Groll aus verschiedenen Empfehlungen in einer gemeinsamen Liste
            from . import politiker as _PO
            for p_, q_, w_ in _V.EMPF_GROLL:
                cp, cq = _PO.chef(s, p_), _PO.chef(s, q_)
                if cp and cq: _PO.groll_person(cp, cq["name"], w_ * _PO.UEBERG[cp["typ"]] * _PO.ANTF[cp["anteil"]])
        # v338 (Abweichung 14) der Egoist als dritter Kandidat steht jetzt in formation, sobald keiner auf 61 Empfehlungen kommt
        if r["combo"] or "minderheit" in AUS_REG: return r
        # v338 (Lücke 13) ohne Mehrheitsoption eine Minderheitsregierung mit Tolerierern (Doc Minderheitsregierung)
        sys.argv = ["vtest.py", "1"] + REGELN + ["--minderheit_nach_scheitern"]
        rt = _V.formation_tol(seed)
        if not rt["combo"]: return r
        P, T = _V.teile(rt["combo"])
        rt["combo"] = P; rt["tolerierer"] = T; rt.setdefault("marks", {})
        rt["versuch"] = (rt.get("versuch") or 0) + (r.get("versuch") or 0)   # v338 (Abweichung 13) Versuche des ersten Laufs zählen mit
        return rt
    finally: sys.argv = alt; _V.LETZTER[0] = False; _V._BWC[0] = None   # v338 (Lücke 171)
import os as _os
AUS_REG = set((_os.environ.get("KT_AUS") or "").split(","))

# 242 c (Folgeauftrag 2 zu v29, Punkt 1c, Prüfung Doc gegen Code v1 Zeile 10). Neue Fraktionen bekommen ihre Bedingungen, Wünsche und
# Prioritäten mit denselben Regeln wie die Fraktionen zum Start (REGELN, darin --zwei, zwei Bedingungen). Vorher lief das zur Laufzeit
# ohne die Kommandozeile, also höchstens eine Bedingung. Schalter KT_AN=bed_zwei (nach Messung Standard)
BED_ZWEI = "bed_zwei" not in (_osr.environ.get("KT_AUS") or "").split(",")   # Standard seit Bericht v30, Messschalter KT_AUS=bed_zwei
class mit_regeln:
    """Setzt die Kommandozeile des Verhandlungstests für die Dauer eines Blocks auf die Regeln (wie in bilden)."""
    def __init__(self, an=True): self.an = an
    def __enter__(self):
        self.alt = sys.argv
        if self.an: sys.argv = ["vtest.py", "1"] + REGELN
    def __exit__(self, *x): sys.argv = self.alt

def neue_fraktion(*a, **k):
    with mit_regeln(BED_ZWEI): return _neue_fraktion(*a, **k)
def _neue_fraktion(f, partei, liste, position, stufen, typ, ziel, chef, waehler_mix, mutter=None, streit=None):
    """Eine neue Partei kommt in die Verhandlungen (Dynamisches Parteiensystem). waehler_mix: Milieu -> Anteil an ihren Wählern."""
    A = sys.modules["abgeleitet"]; V = _V
    A.D["POS"][partei] = dict(position); A.D["ST"][partei] = dict(stufen); A.D["TYP"][partei] = typ; A.D["ZIEL"][partei] = list(ziel)
    A.D["CHEFS"][partei] = dict(chef)
    A.D.setdefault("MUTTER", {})[partei] = mutter   # v337 für den Verlaufstest (Lager neuer Parteien)
    from . import parteien
    parteien.haltung_neu(partei, mutter, streit); A.wr_leeren()   # v337 (J) Haltung neuer Parteien, v338 (Lücke 86) Streitgesetz
    if streit and mutter and streit in A.G and streit not in A.KI:   # Streitgesetz mit Achse, Gegenhaltung zur Mutter
        A.HALTUNG_DYN.setdefault(streit, {})[partei] = -A.haltung(mutter, streit) or A.haltung(partei, streit)
    A.WZ[liste] = dict(waehler_mix)
    A.FRAKTIONEN[f] = (partei, 0, liste); V.FRAKTIONEN[f] = (partei, 0, liste)
    V.F.append(f); V.SITZE[f] = 0; V.HAUPT[f] = partei; V.CH[f] = A.D["CHEFS"][partei]
    for x in V.F:
        V.BW[(f, x)] = V.bw(f, x); V.BW[(x, f)] = V.bw(x, f)
        V.LAGER[(f, x)] = A.lagerwert(f, x) >= 0; V.LAGER[(x, f)] = A.lagerwert(x, f) >= 0
    V.lager_neu()   # 207
    V.WR[f] = A.wunschressorts(partei); V.RANG[f] = sorted(A.RESSORTS, key=lambda r: -V.WR[f][1][r])
    V.PRIO[f] = A.prioritaeten(partei); V.BED[f] = V.bedingung(f); V.BEDS[f] = V.bedingungen(f)
    FRAKTION_DER_LISTE[liste] = f
    V._MARKS = None; V._ANG.clear(); V._MIN.clear()

# 293 (R3, Folgeauftrag zu v34, Regel von Pascal, Stärke S). Chance jeder Fraktion, nach der Wahl zu regieren oder zu tolerieren, aus der
# Sondierung der Regierungsbildung mit den Sitzen einer Umfrage (Doc Sondierung, Markierungen ohne verdeckten Wert). Je Kandidat zählen die
# Optionen, bei denen alle ja sagen, mit Mehrheit und, wenn es für ihn keine gibt, als Minderheit mit Tolerierern. Chance der Fraktion
# ist die Summe über beide Kandidaten, Gewicht des Kandidaten Sitze zum Quadrat durch die Summe der Quadrate, mal dem Anteil seiner
# Optionen, in denen die Fraktion Partner oder Tolerierer ist. Der Zustand des Verhandlungstests wird danach wiederhergestellt.
def chance_regieren(sitze_listen):
    if not sitze_listen: return {}
    import itertools as _it
    sv = dict(_V.SITZE); kv = dict(_V.KANDIDAT); lv = dict(_V.LAGER); mv = _V._MARKS; av = dict(_V._ANG); miv = dict(_V._MIN)
    alt = sys.argv; bwc = _V._BWC[0]
    try:
        sys.argv = ["vtest.py", "1"] + REGELN; _V._BWC[0] = {}
        for f in _V.F: _V.SITZE[f] = 0
        for L, n in sitze_listen.items():
            f = FRAKTION_DER_LISTE.get(L)
            if f and f in _V.HAUPT: _V.SITZE[f] = _V.SITZE.get(f, 0) + n
        top = sorted((f for f in _V.F if _V.SITZE.get(f, 0)), key=lambda f: -_V.SITZE[f])[:2]
        if len(top) < 2: return {}
        _V.KANDIDAT.clear(); _V.KANDIDAT.update({f: f for f in top}); _V.lager_neu()
        _V._MARKS = None; _V._ANG.clear(); _V._MIN.clear()
        sys.argv = ["vtest.py", "1"] + REGELN + ["--toleranz"]
        marks = _V.sondierung()
        q = sum(_V.SITZE[k] ** 2 for k in top) or 1
        out = {}
        for k in top:
            ok = [c for c, m in marks.items() if c[0] == k and all(x[0] for x in m.values())]
            if not ok: continue
            w = _V.SITZE[k] ** 2 / q
            for c in ok:
                for x in c: out[x.lstrip("~")] = out.get(x.lstrip("~"), 0.0) + w / len(ok)
        return out
    except Exception:
        return {}
    finally:
        sys.argv = alt; _V._BWC[0] = bwc
        _V.SITZE.clear(); _V.SITZE.update(sv); _V.KANDIDAT.clear(); _V.KANDIDAT.update(kv); _V.LAGER.clear(); _V.LAGER.update(lv)
        _V._MARKS = mv; _V._ANG.clear(); _V._ANG.update(av); _V._MIN.clear(); _V._MIN.update(miv)
def chance_parteien(sitze_listen):
    """293 (R3). Chance je Partei, die Chance ihrer Fraktion (Fraktionen mit mehreren Parteien geben sie jedem Mitglied)."""
    c = chance_regieren(sitze_listen); out = {}
    for f, x in c.items():
        for p in (_V.MITGLIEDER.get(f) or [_V.HAUPT.get(f)]):
            if p: out[p] = max(out.get(p, 0.0), x)
    return out
