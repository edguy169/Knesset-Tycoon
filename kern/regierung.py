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
    neu = {}   # 184 eine Fraktion kann unter mehreren Listennamen stehen (alter und neuer), dann zählt die Summe. Vorher gewann der letzte Name, auch mit 0
    for L, f in FRAKTION_DER_LISTE.items(): neu[f] = neu.get(f, 0) + sitze_listen.get(L, 0)
    _V.SITZE.update(neu)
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

def vorbereiten(s):
    """Umfragen, Unmut, Wunschressorts und Sitze der Mitglieder für eine Verhandlung auf den Stand von heute setzen."""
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

def bilden(seed, s=None):
    """Eine Regierungsbildung mit den gesetzten Sitzen. Ergebnis mit Kopf, Koalition, Ressorts und Versuch."""
    alt = sys.argv; sys.argv = ["vtest.py", "1"] + REGELN   # der Test liest seine Schalter auch während der Rechnung
    vorbereiten(s)
    from . import spieler as SP
    if SP.MENSCHEN and s is not None:
        from .aktionen import bildung as _BI; _V.MENSCH[0] = _BI.Mensch(s)
    _V.memo_an()   # 287
    try:
        # v338 (Abweichung 13, Doc Sondierung) hat kein Kandidat eine Option mit Mehrheit, stehen die Minderheitsoptionen gleich in der
        # Sondierung, Empfehlungen und Versuche laufen dann über sie (formation_tol mit Toleranz), statt erst nach einem ganzen Lauf
        if "minderheit" not in AUS_REG and not _V.NUR[0]:
            if _V._MARKS is None: _V._MARKS = _V.sondierung()
            if _V.MENSCH[0]: _V.MENSCH[0].marken(_V._MARKS)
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
            gebucht = s.__dict__.setdefault("empf_gebucht", set())   # 513 je Regierungsbildung nur einmal, auch wenn sie neu rechnet
            for p_, q_, w_ in _V.EMPF_GROLL:
                cp, cq = _PO.chef(s, p_), _PO.chef(s, q_)
                if cp and cq and (p_, q_) not in gebucht:
                    gebucht.add((p_, q_)); _PO.groll_person(cp, cq["name"], w_ * _PO.UEBERG[cp["typ"]] * _PO.ANTF[cp["anteil"]])
        # v338 (Abweichung 14) der Egoist als dritter Kandidat steht jetzt in formation, sobald keiner auf 61 Empfehlungen kommt
        if r["combo"] or "minderheit" in AUS_REG or _V.NUR[0]: return r
        # v338 (Lücke 13) ohne Mehrheitsoption eine Minderheitsregierung mit Tolerierern (Doc Minderheitsregierung)
        sys.argv = ["vtest.py", "1"] + REGELN + ["--minderheit_nach_scheitern"]
        rt = _V.formation_tol(seed)
        if not rt["combo"]: return r
        P, T = _V.teile(rt["combo"])
        rt["combo"] = P; rt["tolerierer"] = T; rt.setdefault("marks", {})
        rt["versuch"] = (rt.get("versuch") or 0) + (r.get("versuch") or 0)   # v338 (Abweichung 13) Versuche des ersten Laufs zählen mit
        return rt
    finally: _V.memo_an(False); _V.MENSCH[0] = None; sys.argv = alt; _V.LETZTER[0] = False; _V._BWC[0] = None   # v338 (Lücke 171)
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
def sondierung_vorschau(sitze_fr):
    """457 Markierungen der echten Sondierung für den Bildschirm Regierungsbildung, je Koalition und Partner (ja, Summe). Ändert nichts."""
    return chance_regieren(None, sitze_fr, nur_marken=True)
def chance_regieren(sitze_listen, sitze_fr=None, nur_marken=False):
    if not sitze_listen and not sitze_fr: return {}
    import itertools as _it
    sv = dict(_V.SITZE); kv = dict(_V.KANDIDAT); lv = dict(_V.LAGER); mv = _V._MARKS; av = dict(_V._ANG); miv = dict(_V._MIN); tv = dict(_V.TAUSCH)
    alt = sys.argv; bwc = _V._BWC[0]
    try:
        sys.argv = ["vtest.py", "1"] + REGELN; _V._BWC[0] = {}
        for f in _V.F: _V.SITZE[f] = 0
        for L, n in (sitze_listen or {}).items():
            f = FRAKTION_DER_LISTE.get(L)
            if f and f in _V.HAUPT: _V.SITZE[f] = _V.SITZE.get(f, 0) + n
        for f, n in (sitze_fr or {}).items():
            if f in _V.HAUPT: _V.SITZE[f] = _V.SITZE.get(f, 0) + n
        top = sorted((f for f in _V.F if _V.SITZE.get(f, 0)), key=lambda f: -_V.SITZE[f])[:2]
        if len(top) < 2: return {}
        _V.KANDIDAT.clear(); _V.KANDIDAT.update({f: f for f in top}); _V.lager_neu()
        _V._MARKS = None; _V._ANG.clear(); _V._MIN.clear()
        sys.argv = ["vtest.py", "1"] + REGELN + ([] if nur_marken else ["--toleranz"])
        marks = _V.sondierung()
        if nur_marken: return {c: dict(m) for c, m in marks.items()}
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
        if os.environ.get("KT_DBG_CHANCE"): import traceback; traceback.print_exc()
        return {}
    finally:
        sys.argv = alt; _V._BWC[0] = bwc
        _V.SITZE.clear(); _V.SITZE.update(sv); _V.KANDIDAT.clear(); _V.KANDIDAT.update(kv); _V.LAGER.clear(); _V.LAGER.update(lv)
        _V._MARKS = mv; _V._ANG.clear(); _V._ANG.update(av); _V._MIN.clear(); _V._MIN.update(miv); _V.TAUSCH.clear(); _V.TAUSCH.update(tv)
def chance_parteien(sitze_listen):
    """293 (R3). Chance je Partei, die Chance ihrer Fraktion (Fraktionen mit mehreren Parteien geben sie jedem Mitglied)."""
    c = chance_regieren(sitze_listen); out = {}
    for f, x in c.items():
        for p in (_V.MITGLIEDER.get(f) or [_V.HAUPT.get(f)]):
            if p: out[p] = max(out.get(p, 0.0), x)
    return out

# 294 (R5, Folgeauftrag zu v34, Entscheidung 10, Vorschlag hinter KT_AN=chance_liste). Chance zu regieren für eine Partei, die ihre
# Fraktion verlässt, als Probe. Die Partei bekommt für die Dauer der Rechnung eine eigene Fraktion (wie eine neue Fraktion, Daten der
# Partei liegen schon vor), ihre alte Fraktion verliert sie als Mitglied. Danach wird alles zurückgestellt.
import contextlib as _ctx
@_ctx.contextmanager
def probe_fraktion(partei, alt_f):
    """Partei bekommt für die Dauer des Blocks eine eigene Fraktion (Name partei + " (Probe)"), ihre alte Fraktion verliert sie als
    Mitglied. Danach wird alles zurückgestellt (294, auch für Messungen des Ärgers, Bericht v36)."""
    A = sys.modules["abgeleitet"]; V = _V; fp = partei + " (Probe)"; ln = fp
    gespeichert = (list(V.F), dict(V.SITZE), dict(V.HAUPT), dict(V.CH), dict(V.FRAKTIONEN), dict(A.FRAKTIONEN), dict(V.BW), dict(V.LAGER),
                   dict(V.WR), dict(V.RANG), dict(V.PRIO), dict(V.BED), dict(V.BEDS), {k: list(v) for k, v in V.MITGLIEDER.items()},
                   dict(FRAKTION_DER_LISTE), dict(A.WZ))
    try:
        V._BWK[0] = None
        mix = dict(A.WZ.get(V.FRAKTIONEN.get(alt_f, (None, 0, None))[2]) or {}) if alt_f else {}
        A.WZ[ln] = mix
        V.FRAKTIONEN[fp] = (partei, 0, ln); A.FRAKTIONEN[fp] = (partei, 0, ln)
        V.F.append(fp); V.SITZE[fp] = 0; V.HAUPT[fp] = partei; V.CH[fp] = A.D["CHEFS"].get(partei) or V.CH.get(alt_f)
        if alt_f in V.MITGLIEDER:
            V.MITGLIEDER[alt_f] = [x for x in V.MITGLIEDER[alt_f] if x != partei]
            if V.MITGLIEDER[alt_f] and V.HAUPT.get(alt_f) == partei: V.HAUPT[alt_f] = V.MITGLIEDER[alt_f][0]
        for x in V.F:
            V.BW[(fp, x)] = V.bw(fp, x); V.BW[(x, fp)] = V.bw(x, fp)
            V.LAGER[(fp, x)] = A.lagerwert(fp, x) >= 0; V.LAGER[(x, fp)] = A.lagerwert(x, fp) >= 0
        V.WR[fp] = A.wunschressorts(partei); V.RANG[fp] = sorted(A.RESSORTS, key=lambda r: -V.WR[fp][1][r])
        V.PRIO[fp] = A.prioritaeten(partei); V.BED[fp] = V.bedingung(fp); V.BEDS[fp] = V.bedingungen(fp)
        FRAKTION_DER_LISTE[ln] = fp
        yield fp
    finally:
        F_, S_, H_, C_, FR_, AFR_, BW_, LG_, WR_, RG_, PR_, BD_, BS_, MG_, FL_, WZ_ = gespeichert
        V.F[:] = F_
        for d, g in ((V.SITZE, S_), (V.HAUPT, H_), (V.CH, C_), (V.FRAKTIONEN, FR_), (A.FRAKTIONEN, AFR_), (V.BW, BW_), (V.LAGER, LG_),
                     (V.WR, WR_), (V.RANG, RG_), (V.PRIO, PR_), (V.BED, BD_), (V.BEDS, BS_), (V.MITGLIEDER, MG_), (FRAKTION_DER_LISTE, FL_), (A.WZ, WZ_)):
            d.clear(); d.update(g)
        V._AQ.clear(); V._BWK[0] = None

def chance_probe(sitze_fr, partei=None, alt_f=None):
    if partei is None: return chance_regieren(None, sitze_fr)
    try:
        with probe_fraktion(partei, alt_f) as fp:
            sf = dict(sitze_fr); sf[fp] = sf.pop(partei, 0)
            c = chance_regieren(None, sf)
            if fp in c: c[partei] = c.pop(fp)
            return c
    except Exception:
        if os.environ.get("KT_DBG_CHANCE"): import traceback; traceback.print_exc()
        return {}
