"""Koalitionszufriedenheit, Abstimmungen im Takt, jährliche Bestätigung (Konzept v322).
Übergang: Neuwahlanreiz und Rauswurf fehlen noch, Nachverhandlung über eine neue Regierungsbildung."""
import datetime, os
from .regierung import _V, FRAKTION_DER_LISTE
from . import gesetze as GZ
from . import waehler as _W
from . import spieler as SP
from . import ansehen as _AN
# 242 a (Folgeauftrag 2 zu v29, Punkt 1a, Prüfung Doc gegen Code v1 Zeile 1, Widerspruch zwischen Doc und Code). Die Verhandlungsregeln
# aus dem Doc (REGELN in kern/regierung.py, Amt des Ministerpräsidenten, Gewichte nach Typ, Wunschressorts, Groll im eigenen Haus u. a.)
# liest der Verhandlungstest aus der Kommandozeile, gesetzt wurde sie nur bei der Regierungsbildung. Jetzt gelten sie auch bei
# Nachverhandlung, Erweiterung, Rauswurf, Misstrauen und Neuwahlanreiz. Schalter KT_AN=regeln_immer (nach Messung Standard)
import functools as _ft
_REGELN_IMMER = "regeln_immer" not in (os.environ.get("KT_AUS") or "").split(",")   # Standard seit Bericht v30, Messschalter KT_AUS=regeln_immer
def _mit_regeln(fn):
    @_ft.wraps(fn)
    def w(*a, **k):
        if not _REGELN_IMMER: return fn(*a, **k)
        import sys as _sy
        from . import regierung as _Rg
        alt = _sy.argv; _sy.argv = ["vtest.py", "1"] + _Rg.REGELN
        try: return fn(*a, **k)
        finally: _sy.argv = alt
    return w


STRESS = float(__import__("os").environ.get("KT_STRESS", "3")); STRESS_BIS = 40.0   # 274
def stufe(z, typ):
    if z >= 50: return 1
    if z >= 30: return 2
    if z >= 15: return 3
    return 3 if (typ == "Karrierist" and z >= 5) else 4

def start(s, r):
    """Startwert 60 plus halbe Summe aus der Sondierung, gekappt auf 40 bis 90."""
    beilegen(s, r["combo"])   # 64
    s.zufrieden = {}; s.runden = {f: 0 for f in r["combo"]}; s.runden_innen = {}; s.erledigt = getattr(s, "erledigt", {})
    m = (r.get("marks") or {}).get(r["combo"], {})
    s.regierung["tolerierer"] = tuple(r.get("tolerierer") or ())
    from . import politiker as _PO; _PO.koalition_groll(s)   # v338 (Lücke 36)
    from . import milieus as _MIb; _MIb.bruch_regierung(s, r["combo"], s.regierung["tolerierer"])   # Bindung mit Bedingung (Punkt 3)
    if "gespraech" not in _MIb.W._os_aus():   # Groll der Gruppen beim Eintritt, nach der ganzen Regierung (Folgeauftrag zu v9, Punkt 4)
        from . import politiker as _POg
        for f_ in r["combo"]:
            if f_ not in _V.FRAKTIONEN: continue
            for m_, a_, w_ in _MIb.gruppen_gross(f_):
                x_ = _MIb._groll_regierung(m_, [q for q in r["combo"] if q != f_]) - (s.__dict__.setdefault("gespraech_groll", {})).pop((f_, m_, a_), 0.0)
                # Folgeauftrag zu v13, Punkt 2. Wer sich tolerieren lässt, bekommt den Groll seiner Gruppen gegen die Tolerierer zur
                # Hälfte, wie die Wähler beim Ärger über Koalitionen (S). Vorher zählten Tolerierer hier gar nicht. Vorbild März 2020,
                # Hendel, Hauser und Levy verweigerten eine Regierung mit Stütze der Vereinten Liste. Schalter KT_AUS=groll_tolerierer
                if s.regierung.get("tolerierer") and "groll_tolerierer" not in _MIb.W._os_aus():
                    x_ += 0.5 * _MIb._groll_regierung(m_, [q for q in s.regierung["tolerierer"] if q in _V.FRAKTIONEN])
                if x_ > 0: _POg.gruppen_groll_plus(s, f_, m_, a_, x_)
    # v338 (Abweichung 59) Groll aus dem Pokern in der Regierungsbildung, +15 vom Verhandler gegen den Pokernden und +15 vom
    # Verlierer gegen den Verhandler, mit den Faktoren von Typ und Anteil
    for kopf_, pok_, verl_ in r.get("poker") or ():
        ck_, cp_ = _PO.chef(s, _V.HAUPT.get(kopf_)), _PO.chef(s, _V.HAUPT.get(pok_))
        if ck_ and cp_: _PO.groll_person(ck_, cp_["name"], 15 * _PO.UEBERG[ck_["typ"]] * _PO.ANTF[ck_["anteil"]])
        for v_ in verl_:
            cv_ = _PO.chef(s, _V.HAUPT.get(v_))
            if cv_ and ck_ and cv_ is not ck_: _PO.groll_person(cv_, ck_["name"], 15 * _PO.UEBERG[cv_["typ"]] * _PO.ANTF[cv_["anteil"]])
    from . import parteien as _PA; _PA.protest_regiert(s)   # v338 (Lücke 42)
    if getattr(s, "nachverhandeln", False): s.nachverhandeln = False
    if s.regierung["tolerierer"]: s.regierung["minderheit"] = True; s.regierung["minderheit_seit"] = s.datum
    for f in r["combo"][1:]:
        if SP.fuehrt(f): continue   # ein Spieler hat keine Koalitionszufriedenheit (Doc Mehrere Spieler)
        summe = m.get(f, (True, 0.0))[1]
        s.zufrieden[f] = max(40.0, min(90.0, 60 + summe / 2))
    s.zufrieden_start = dict(s.zufrieden)   # v338 (Lücke 33) Erholung Richtung Startwert
    s.regierung["chefs0"] = {f: _V.CH[f].get("name") for f in tuple(r["combo"]) + s.regierung["tolerierer"]}   # v338 (Lücke 100, Abweichung 7)
    s.regierung["tol_bruch"] = set()
    ab = s.regierung.get("ab", s.datum); ab = max(ab, s.datum)
    s.naechste_runde = ab + datetime.timedelta(weeks=8); s.laufend = None; s.laufend_not = None
    s.bestaetigung = ab + datetime.timedelta(days=365)
    # v338 (Lücke 12) Koalitionsgesetz aus der Verhandlung, eine Computerregierung bringt es als Erstes ein, Frist ein Jahr
    kg = r.get("gesetz")
    from . import politiker as _POa
    for f in tuple(r["combo"])[1:]: _POa.beitritt_anliegen(s, f, r.get("halter") or r.get("ressorts"), kg)   # FJ, nur mit KT_AN=anliegen_beitritt
    s.regierung["kgesetz"] = ({"fuer": kg[0], "gesetz": kg[1], "frist": s.datum + datetime.timedelta(days=365)}
                              if kg and (kg[0] in r["combo"] or kg[0] in s.regierung["tolerierer"]) and kg[1] in GZ.A.G else None)   # v338 (Abweichung 13) auch für Tolerierer
    if s.regierung["kgesetz"]: s.naechste_runde = ab + datetime.timedelta(weeks=1); s.regierung["kgesetz"]["frist"] = ab + datetime.timedelta(days=365)
    if s.regierung["kgesetz"]:
        # v338 (Abweichung 36) das Koalitionsgesetz ist ein Zugeständnis der übrigen Partner, Groll gegen sie bei allen Politikern,
        # deren Position es widerspricht
        kgx = s.regierung["kgesetz"]; d_ = GZ.richtung(kgx["fuer"], kgx["gesetz"], s.erledigt)
        s.melde(f"Koalitionsgesetz für {kgx['fuer']} vereinbart, {kgx['gesetz']} kommt als erste Vorlage")   # 79
        from . import politiker as _PO2
        _PO2.groll_gegen(s, kgx["gesetz"], d_, [x for f_ in r["combo"] if f_ != kgx["fuer"] for x in _V.MITGLIEDER.get(f_, [_V.HAUPT.get(f_)])])
        # Bindung mit Bedingung (Punkt 3), das Zugeständnis trifft die Partner, die das Gesetz selbst nicht wollten
        _MIb.bruch_gesetz(s, [x for f_ in r["combo"] if f_ != kgx["fuer"] for x in _V.MITGLIEDER.get(f_, [_V.HAUPT.get(f_)]) if x in GZ.A.POS and GZ.A.haltung(x, kgx["gesetz"]) != d_],
                          kgx["gesetz"], d_, "Koalitionsgesetz " + kgx["gesetz"])

def sitze_f(s):
    out = {f: 0 for f in FRAKTION_DER_LISTE.values()}
    out.update({FRAKTION_DER_LISTE[L]: n for L, n in s.sitze.items() if L in FRAKTION_DER_LISTE})
    return out

def wer_ist_dran(s):
    koal = s.regierung["koalition"]; sz = sitze_f(s)
    return max(koal, key=lambda f: sz[f] / (s.runden[f] + 1))

def LD_LL():
    from . import land as _LDx; return list(_LDx.LL_GESETZE.values())

def _kg_bruch(s, kg, grund, brecher=None):
    """Frist verpasst oder ein Partner lässt es scheitern, gebrochene Zusage, Zufriedenheit eine Stufe tiefer (20, S), Gedächtnis.
    v338 (Lücke 286) lässt ein Partner es scheitern, merkt sich das Gedächtnis das gegen ihn, sonst gegen den Kopf."""
    from . import gedaechtnis
    f = kg["fuer"]; kopf = s.regierung["koalition"][0]
    if SP.fuehrt(f): s.__dict__.setdefault("austritt_grund", {})[f] = s.datum + datetime.timedelta(weeks=26)
    if f in s.zufrieden: s.zufrieden[f] = max(0.0, s.zufrieden[f] - 30)   # v338 (Lücke 33) −30
    for b in ([x for x in (brecher or []) if x != f] or [kopf]): gedaechtnis.bruch(s, b, [f])
    s.regierung["kgesetz"] = None
    if f in (s.regierung.get("tolerierer") or ()): s.regierung.setdefault("tol_bruch", set()).add(f)   # v338 (Abweichung 7)
    for b in ([x for x in (brecher or []) if x != f] or [kopf]): _AN.koalitionsgesetz_bruch(s, b, f)   # 69
    s.melde(f"Koalitionsgesetz {kg['gesetz']} für {f} gebrochen ({grund})")

# ---- Spieler in Knesset und Koalition ----
def stimme_mensch(s, q, g, d, kg=False):
    """Stimme der Fraktion eines Spielers, was er für diese Vorlage festgelegt hat, sonst nach seiner Haltung, beim Koalitionsgesetz als
    Partner sonst ja."""
    p = SP.fuehrt(q); x = (getattr(s, "stimmen", None) or {}).get((p, g, d))
    if x: return x
    if kg: return "ja"
    if p in (getattr(s, "stimme_auto", None) or ()):   # 207 er lässt den Computer abstimmen, nach denselben Regeln wie eine Computerpartei
        koal = s.regierung.get("koalition") or ()
        if q in koal: return "ja" if GZ.farbe(q, g, d, s.erledigt, stufe(s.zufrieden.get(q, 60), _V.CH[q]["typ"]))[0] in ("grün", "orange") else "nein"
        return stimme_aussen(s, q, g, d, auto=True)
    h = GZ.stimmrichtung(_V.HAUPT[q], g, d, s.erledigt)
    return "enthaltung" if h == 0 else ("ja" if h == d else "nein")
_STIMME_FARBE = {"ja": ("grün", 0.0), "nein": ("rot", 0.0), "enthaltung": ("grau", 0.0)}
def farbe_partner(s, q, g, d, kg=False):
    """Farbe eines Partners bei einer Vorlage. Beim Spieler ist es seine Stimme, sonst die Rechnung aus dem Doc Farben der Partner."""
    if SP.fuehrt(q): return _STIMME_FARBE[stimme_mensch(s, q, g, d, kg)]
    return GZ.farbe(q, g, d, s.erledigt, stufe(s.zufrieden.get(q, 60), _V.CH[q]["typ"]))

def zustimmen(s, h, f, g, d, art="Ressort", frage=True):
    """Zustimmung des Inhabers h, wenn f ein Gesetz aus seinem Bereich einbringt. Gibt (geht, Abzug) zurück. Ein Spieler wird gefragt, aber
    nur, wenn seine Haltung nicht dagegen ist, und nach einem Nein zu derselben Vorlage ein halbes Jahr nicht wieder (Doc Zustimmung
    eines zweiten Ressorts, die Frist ist ein Vorschlag, S). Ein Nein kostet nichts."""
    p = SP.fuehrt(h)
    if not p:
        c, v = farbe_partner(s, h, g, d)
        return c not in ("rot", "schwarz"), (v if c == "orange" else 0.0)
    nein = s.__dict__.setdefault("zustimmung_nein", {})
    if GZ.richtung(h, g, s.erledigt) == -d or nein.get((p, g, d), s.datum) > s.datum: return False, 0.0
    if not frage: return True, 0.0
    a, _ = SP.frage_jetzt(p, "zustimmung", "Zustimmung", {"gesetz": g, "richtung": d, "von": f, "anlass": art, "stufe": stufe_nach(g, d)}, ["ja", "nein"])
    if a == "ja": return True, 0.0
    nein[(p, g, d)] = s.datum + datetime.timedelta(weeks=26); return False, 0.0

def stufe_nach(g, d):
    """Name der Stufe, zu der ein Schritt d führt, None bei Beträgen."""
    ax = GZ.A.G[g]["achsen"]
    if not ax: return None
    e = next(iter(ax.values()))
    return None if e["betrag"] else e["opts"][max(0, min(len(e["opts"]) - 1, e["start"] + d))][0]

def noetige_zustimmung(s, f, g, d, wmp=None):
    """Wessen Zustimmung f für diese Vorlage braucht, als (Fraktionen, fremdes Ressort)."""
    koal = s.regierung["koalition"]; halter = s.regierung.get("ressorts") or {}
    if wmp is None:
        rot = getattr(s, "rotation", None); wmp = bool(rot) and rot.get("zweiter") == f and f != koal[0]
    noetig = set(); r_g = GZ.A.G[g]["ressort"]
    if (f == koal[0] or wmp) and r_g != "Amt des Ministerpräsidenten" and halter.get(r_g) not in (None, f): noetig.add(halter[r_g])
    if wmp and halter.get(r_g) != f: noetig.add(koal[0])   # er braucht dafür auch die Zustimmung des Ministerpräsidenten
    fremd = f != koal[0] and not wmp and halter.get(r_g) not in (None, f) and r_g != "Amt des Ministerpräsidenten"
    if fremd: noetig.add(halter[r_g]); noetig.add(koal[0])   # v338 (Befund 122) fremdes Ressort
    r2 = GZ.A.ZUSTIMMUNG.get(g)
    if r2 and halter.get(r2) not in (None, f): noetig.add(halter[r2])
    if GZ.A.finanz_zustimmung(g, d) and halter.get("Finanzen") not in (None, f): noetig.add(halter["Finanzen"])   # Änderung 152 (AZ Schritt 1)
    return noetig, fremd

def einbringbar(s, f, g, d, frage=False):
    """Prüfung einer Vorlage der Fraktion eines Spielers mit denselben Regeln wie beim Computer. Gibt (Grund oder None, Angaben) zurück."""
    from . import land as LD
    koal = tuple(s.regierung.get("koalition") or ()); halter = s.regierung.get("ressorts") or {}; sz = sitze_f(s); info = {}
    if g not in GZ.A.G or d not in (-1, 1): return "gesetz_unbekannt", info
    if f not in koal: return "opposition", info
    if halter.get(GZ.A.G[g]["ressort"], f) is None: return "ressort_unbesetzt", info
    if GZ.A.G[g]["ressort"] == "Amt des Ministerpräsidenten" and f != koal[0]:
        rot = getattr(s, "rotation", None)
        if not (rot and rot.get("zweiter") == f): return "nur_ministerpraesident", info
    if not GZ.bedingung_ok(s, g, d): return "stufe_nicht_moeglich", info
    if not GZ.A.G[g]["achsen"] and g not in GZ.A.WIRKUNG and g not in GZ.A.KI_BETRAG_OHNE_ACHSE and (s.erledigt.get(g) or -1) == d: return "stufe_nicht_moeglich", info
    if not LD.bezahlt(s, g, d): return "defizit", info
    noetig, fremd = noetige_zustimmung(s, f, g, d); halter_g = halter.get(GZ.A.G[g]["ressort"]); abzug = {}
    for h in sorted(noetig):
        if h not in koal: continue
        ok, v = zustimmen(s, h, f, g, d, "Ressort", frage)
        if not ok: info["blockiert"] = h; return "zustimmung_fehlt", info
        if v: abzug[h] = v * (2 if (fremd and h == halter_g) else 1)
    fa, ja, nein = schaetzung(s, f, g, d, koal, sz); noetig_n = max(61, mehrheit_noetig(g, d))
    info.update(abzug=abzug, farben={q: c for q, (c, v) in fa.items()}, ja=ja, nein=nein, noetig=noetig_n, zustimmung=sorted(noetig))
    ksz = sum(sz.get(x, 0) for x in koal)
    schwarz = [q for q, (c, v) in fa.items() if c == "schwarz" and ksz - sz.get(q, 0) < 61]
    if schwarz: info["blockiert"] = schwarz[0]; return "partner_schwarz", info
    if not (ja > nein and ja >= noetig_n): return "keine_mehrheit", info
    return None, info

def vorlage_einbringen(s, f, g, d, abzug):
    """Eine Vorlage auf den Weg bringen, für Computer und Spieler dieselben Folgen. Abgestimmt wird 4 Wochen später."""
    for h, v in abzug.items():
        if h in s.zufrieden: s.zufrieden[h] = max(0.0, s.zufrieden[h] + v)   # Abzug für den Eingriff (v ist negativ)
    from . import politiker as _PO; _PO.einbringen_groll(s, g, d, f)   # v338 (Lücke 36)

def _vorlage_melden(s):
    """Fragt die Spieler nach ihrer Stimme zur laufenden Vorlage. Ohne Antwort stimmen sie nach ihrer Haltung."""
    if not SP.MENSCHEN: return
    for lauf in (getattr(s, "laufend", None), getattr(s, "laufend_not", None)):
        if not lauf: continue
        f, g, d, tag = lauf[:4]; koal = s.regierung.get("koalition") or ()
        for q in _V.F:
            if not _V.SITZE.get(q) or q == f: continue
            kopf = SP.fuehrt(q)
            for p in sorted(SP.alle()):
                if p in (getattr(s, "stimme_auto", None) or ()): continue
                if p == kopf: st = stimme_mensch(s, q, g, d, len(lauf) > 4 and q in koal)
                elif SP.fraktion(p) == q and (getattr(s, "sitze_parteien", None) or {}).get(p) and len(lauf) <= 4:   # 497 auch wer die Fraktion nicht führt, stimmt für seine Sitze selbst (abstimmen, Lücke 155)
                    st = (getattr(s, "stimmen", None) or {}).get((p, g, d)) or ("nein" if GZ.stimmrichtung(p, g, d) == -d else "ja")
                else: continue
                SP.frage_spaeter(s, p, "abstimmung", "Abstimmung", {"gesetz": g, "richtung": d, "stufe": stufe_nach(g, d), "von": f, "am": tag, "koalitionsgesetz": len(lauf) > 4,
                                 "nach_haltung": st}, ["ja", "nein", "enthaltung"], standard=st, wochen=max(1, (tag - s.datum).days // 7), schluessel=(g, d), intern={"gesetz": g, "richtung": d})

def _runde_spieler(s, f, partei, koal):
    """Runde eines Spielers (Doc Reihenfolge der Gesetze, Vormerken beim Spieler). Vorgemerktes wird eingebracht, ist es blockiert oder
    ist nichts vorgemerkt, fragt das Spiel nach."""
    vm = (getattr(s, "vorgemerkt", None) or {}).get(partei) or {}
    gp = s.__dict__.setdefault("runde_gepasst", {})
    if gp.get(partei) == s.datum: return False   # wer passt, wird in derselben Woche nicht noch einmal gefragt
    if vm.get("passen"): s.vorgemerkt.pop(partei); gp[partei] = s.datum; return False
    g, d = vm.get("gesetz"), vm.get("richtung"); grund = None
    for _ in range(20):
        if g:
            grund, info = einbringbar(s, f, g, d)
            if grund is None: grund, info = einbringbar(s, f, g, d, frage=True)   # erst wenn alles andere passt, wird ein Spieler gefragt
            if grund is None:
                vorlage_einbringen(s, f, g, d, info["abzug"]); s.laufend = (f, g, d, s.datum + datetime.timedelta(weeks=4))
                _schwarz_eingebracht(s, f, g, d); s.melde(f"{partei if partei != _V.HAUPT[f] else f} bringt {g} ein"); _vorlage_melden(s)
                SP.frage_spaeter(s, partei, "gesetzinfo", "Politik", {"gesetz": g, "richtung": d, "tag": s.laufend[3]}, ["ok"], standard="ok", wochen=1, schluessel=f"e {g}")   # 13
                if getattr(s, "vorgemerkt", None): s.vorgemerkt.pop(partei, None)
                return True
        a, par = SP.frage_jetzt(partei, "runde", "Politik", {"vorgemerkt": {"gesetz": g, "richtung": d} if g else None, "hindernis": grund}, ["einbringen", "passen"])
        if a == "passen": gp[partei] = s.datum; return False
        g, d = par.get("gesetz"), par.get("richtung")
    return False

def _schwarz_eingebracht(s, f, g, d):
    """v338 (Abweichung 60, Doc Gedächtnis) Gesetz eingebracht, das für einen Partner schwarz ist, −20 bei ihm gegen die
    einbringende Partei, schon beim Einbringen."""
    from . import gedaechtnis as _GD
    if g == "Zukunft von Judäa und Samaria" and d < 0 and GZ.A.POS[_V.HAUPT[f]]["N"] >= 30 and next(iter(GZ.A.G[g]["achsen"].values()))["start"] + d <= 2:
        from .politiker import gruppen, gruppen_groll_plus   # 87 die eigenen Leute tragen das nicht mit
        for m_, a_, _ in gruppen(f): gruppen_groll_plus(s, f, m_, a_, 30)
    for q in s.regierung.get("koalition") or ():
        if q == f or SP.fuehrt(q): continue
        c, v = GZ.farbe(q, g, d, s.erledigt, stufe(s.zufrieden.get(q, 60), _V.CH[q]["typ"]))
        if c == "schwarz": _GD.aendern(s, q, f, -20)

def schaetzung(s, f, g, d, koal, sz):
    """Ja und Nein vor dem Einbringen, Partner nach Farbe, außerhalb nach Inhalt und Beziehung (Lücke 11)."""
    fa = {q: farbe_partner(s, q, g, d) for q in koal if q != f}
    ja = sz[f] + sum(sz[q] for q, (c, v) in fa.items() if c in ("grün", "orange"))
    nein = sum(sz[q] for q, (c, v) in fa.items() if c not in ("grün", "orange", "grau"))
    for q, n in sz.items():
        if q in koal or not n: continue
        x = stimme_aussen(s, q, g, d)
        if x == "ja": ja += n
        elif x == "nein": nein += n
    return fa, ja, nein

def _richtung_p(s, partei, g):
    """Richtung für eine Partei statt einer Fraktion (Parteien in gemeinsamer Fraktion, Minister aus einer Zusage)."""
    h = GZ.A.haltung(partei, g) if partei in GZ.A.POS else 0
    if any(e["betrag"] for e in GZ.A.G[g]["achsen"].values()) or g in GZ.A.WIRKUNG or g in GZ.A.KI_BETRAG_OHNE_ACHSE: return h
    return 0 if s.erledigt.get(g) == h and h != 0 else h

def reihenfolge(s, partei, ress):
    """v338 (Lücke 101, Doc was die Partei einbringt) eine Reihenfolge für alle Gesetze in den Ressorts, nach dem Gewinn bei den
    eigenen Zielmilieus, also Gewicht (Stufe der Achse, Kerninteresse) mal 2 bei einem aktuellen Thema (S). In ruhiger Lage stehen die
    Prioritäten oben, dafür bekommen sie das höchste Gewicht der übrigen dazu (Ü). Druck kommt getrennt davor."""
    if partei not in GZ.A.POS: return []
    themen = {t[0] for t in getattr(s, "themen", [])}
    kand = [g for g in GZ.A.G if (ress == "alle" or GZ.A.G[g]["ressort"] in ress) and _richtung_p(s, partei, g) != 0]
    if not kand: return []
    prio = set(GZ.A.prioritaeten(partei)); gw = {g: GZ.A.gewicht_gesetz(partei, g) for g in kand}
    bonus = max([gw[g] for g in kand if g not in prio] or [0.0])
    key = {g: gw[g] * (2 if g in themen else 1) + (bonus if g in prio else 0) for g in kand}
    # v338 (Abweichung 23) ein Kerninteresse mit Betrag unter dem Bezugswert steht vorn, eines darüber rutscht ans Ende der Prioritäten
    from . import milieus as _MI
    mx = max([gw[g] for g in kand if g in prio] or [0.0])
    for g in kand:
        if g not in prio: continue
        ub = _MI.unter_bezug(s, g, partei)
        if ub is True: key[g] += mx + bonus
        elif ub is False: key[g] -= mx
    return sorted(kand, key=lambda g: -key[g])

def _innen(s, f):
    """v338 (Lücke 101) Runden innerhalb einer Fraktion. Gemeinsame Fraktion nach den Sitzen jeder Partei (Bader-Ofer), Minister aus einer
    Zusage mit dem Anteil seines Amts an den Ministern der Partei. Rückgabe die Einbringer der Reihe nach, (partei, person oder None)."""
    from . import finanzen as _FI, politiker as _PO
    ps = [p for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]])] or [_V.HAUPT[f]]
    psz = _FI.partei_sitze(s)
    gew = {(p, None): psz.get(p, 0) for p in ps}
    if sum(gew.values()) <= 0: gew = {(p, None): 1.0 for p in ps}
    zus = [q for q in s.politiker if q.get("status") == "aktiv" and q.get("zusage_bei") == f and bool(q.get("amt"))]   # v338 (Abweichung 9) auch mit Ressort
    if zus:
        n_min = sum(1 for q in s.politiker if q.get("status") == "aktiv" and q.get("amt") and q.get("partei") in ps) + len(zus)
        t = sum(gew.values())
        for q in zus: gew[(q["partei"] or _V.HAUPT[f], q["name"])] = t / max(1, n_min)
    ri = s.__dict__.setdefault("runden_innen", {})
    return sorted(gew, key=lambda k: -gew[k] / (ri.get((f,) + k, 0) + 1))

def mehrheit_noetig(g, d):
    """v338 (Lücken 122, 153, Doc Gesetzesliste) Wahlen verschieben braucht 80 Stimmen. Religiöse Gerichte brauchen 61 für die Trennung
    und für religiöses Recht über staatlichem. Eine Verfassung mit Grundrechten (Richterwahl) kann nur mit 80 geändert werden."""
    if g not in GZ.A.G or not GZ.A.G[g]["achsen"]: return 0
    e = next(iter(GZ.A.G[g]["achsen"].values()))
    if e["betrag"]: return 0
    i = max(0, min(len(e["opts"]) - 1, e["start"] + d)); ziel = e["opts"][i][0]; jetzt = e["opts"][e["start"]][0]
    if g == "Wahlen verschieben" and ziel == "ja": return 80
    if g == "Religiöse Gerichte" and (i == 0 or i == len(e["opts"]) - 1): return 61
    if g == "Richterwahl und Gerichte" and jetzt.startswith("Verfassung"): return 80
    return 0

def ressorts_neu(s, q, sz):
    """v338 (Lücken 57, 120, Abweichung 120, Doc freie Ressorts) Hat die Koalition ohne den Partner noch eine Mehrheit, übernimmt die
    größte Partei der Koalition seine Ressorts. Sonst bleiben sie leer, bis nachverhandelt ist, und aus ihnen kommen keine neuen
    Gesetze. In der Nachverhandlung sind sie die erste Verhandlungsmasse, nach 3 gescheiterten Versuchen gehen sie an die größte."""
    frei = [r for r, h in (s.regierung.get("ressorts") or {}).items() if h == q]
    rest = [x for x in s.regierung["koalition"]]
    if not rest or not frei: return
    if sum(sz.get(x, 0) for x in rest) >= 61: _freie_an_groesste(s, sz, frei)
    else:
        for r in frei: s.regierung["ressorts"][r] = None
        s.regierung["frei_versuche"] = 0; s.melde("Freie Ressorts bleiben bis zur Nachverhandlung leer: " + ", ".join(frei))

def _freie_an_groesste(s, sz, frei=None):
    halter = s.regierung.get("ressorts") or {}
    frei = frei if frei is not None else [r for r, h in halter.items() if h is None]
    if not frei or not s.regierung.get("koalition"): return
    g = max(s.regierung["koalition"], key=lambda x: sz.get(x, 0))
    for r in frei: halter[r] = g
    s.regierung.pop("frei_versuche", None); s.melde(f"{g} übernimmt die freien Ressorts " + ", ".join(frei))

def einbringen(s):
    koal = s.regierung["koalition"]; halter = s.regierung["ressorts"] or {}; sz = sitze_f(s)
    kg = s.regierung.get("kgesetz")
    if kg:
        if kg["fuer"] not in koal and kg["fuer"] not in (s.regierung.get("tolerierer") or ()): s.regierung["kgesetz"] = None
        else:
            d = GZ.richtung(kg["fuer"], kg["gesetz"], s.erledigt)
            if d == 0: s.regierung["kgesetz"] = None   # schon erledigt
            else:
                s.laufend = (kg["fuer"], kg["gesetz"], d, s.datum + datetime.timedelta(weeks=4), "kg"); _schwarz_eingebracht(s, kg["fuer"], kg["gesetz"], d)
                s.melde(f"{kg['fuer']} bringt das Koalitionsgesetz {kg['gesetz']} ein"); _vorlage_melden(s); return
    anreiz = getattr(s, "anreiz", {}) or {}
    for _ in range(len(koal)):
        f = wer_ist_dran(s); s.runden[f] += 1
        rot_ = getattr(s, "rotation", None)
        wmp = bool(rot_) and rot_.get("zweiter") == f and f != koal[0]   # v338 (Lücke 154) Wechsel-Ministerpräsident
        ress = "alle" if (f == koal[0] or wmp) else [r for r, h in halter.items() if h == f]
        if ress == "alle" and any(h is None for h in halter.values()):   # v338 (Abweichung 120) leere Ressorts bringen nichts ein
            ress = sorted({GZ.A.G[g]["ressort"] for g in GZ.A.G} - {r for r, h in halter.items() if h is None})
        from . import land as LD
        druck = LD.druck_gesetze(s, ress, f)
        # v334: ein Gesetz unter Druck höchstens einmal im Jahr, Erhöhungen von Budgets nur, wenn sie bezahlt sind (Defizit unter 3 %) (S)
        zuletzt = getattr(s, "druck_zuletzt", {})
        druck = [(g, d) for g, d in druck if not (g in zuletzt and s.datum < zuletzt[g])
                 and LD.bezahlt(s, g, d) and not (g == "Wohnungsbau" and d > 0 and LD.bau_unterwegs(s))]
        # Gewinn gegen Kosten (Doc Druck durch schlechte Kennzahlen, Zeilen Parteien und Regierung). Unter Druck einer Kennzahl oder
        # aus Washington bringt eine Partei ein Gesetz nur ein, wenn der Druck (6 mal Druck) die Kosten bei den eigenen Gruppen
        # deckt (Kernachse 3, bei Kompromisslosen doppelt). Rücknahme für Protestierende und Pflicht beim Defizit bleiben ohne Prüfung
        from . import politiker as _POk
        dw = dict(getattr(s, "_druck_wert", {}) or {})
        druck = [(g, d) for g, d in druck if (g, d) not in dw or dw[(g, d)] >= _POk.gruppen_kosten(s, f, g, d)]
        sperre = getattr(s, "druck_sperre", {})
        def gesperrt_(g, d):
            return (g in sperre and d == -sperre[g][1]
                    and (sperre[g][2] == s.status.get("washington_amt", 0) or sperre[g][0] == tuple(s.regierung.get("koalition") or ())))
        # v338 (Lücke 101) Runden innerhalb der Fraktion, Partei der gemeinsamen Fraktion oder Minister aus einer Zusage, passt einer,
        # geht die Runde an den nächsten innerhalb der Fraktion
        ri = s.__dict__.setdefault("runden_innen", {})
        innen = _innen(s, f)
        ri[(f,) + innen[0]] = ri.get((f,) + innen[0], 0) + 1
        will_wahl = anreiz.get(f, 0) > 0   # v338 (Lücke 101) will die Partei wählen, fällt die Prüfung weg
        for partei, person in innen:
            if person is None and SP.ist(partei):
                if _runde_spieler(s, f, partei, koal): return
                continue
            normal = [(g, _richtung_p(s, partei, g)) for g in reihenfolge(s, partei, ress)]
            # auch aus eigenem Antrieb bringt eine Regierungspartei nur ein, was bezahlt ist (Defizit des laufenden Jahres mit dem
            # Schritt unter 3 %). Ein Defizit über 3 % kostet am Jahresende jeden Partner 20 Punkte Zufriedenheit und alle Wähler
            normal = [(g, d) for g, d in normal if d and not gesperrt_(g, d) and LD.bezahlt(s, g, d)]
            # Gewinn gegen Kosten (Doc Kerninteressen, Zeile Computer). Löst der Schritt eine rote Linie neu aus, bringt die Partei
            # ihn nur ein, wenn ihr das Gesetz mindestens so viel wert ist wie der Reiz kostet, Inhalte nach dem Typ des Chefs
            from . import rotelinien as _RLk
            def rot_ok(g, d):
                k = _RLk.kosten(s, g, d)
                return k <= 0 or GZ.A.gewicht_gesetz(partei, g) * TG.get(_V.CH[f]["typ"], (1, 1, 1))[0] >= k
            normal = [(g, d) for g, d in normal if rot_ok(g, d)]
            # v338 (Befund 122, Entscheidung 4.12.) ein Partner darf auch ein Gesetz aus einem fremden Ressort einbringen, mit Zustimmung
            # dessen, der es hält, des Ministerpräsidenten und eines zweiten Ressorts. Eigene zuerst
            fremd_ok = ress != "alle"   # v338 (Entscheidung 4.12.) ohne Grenze je halbes Jahr, kleine Parteien sind ohnehin selten dran
            if fremd_ok:
                fr_r = sorted({r for r, h in halter.items() if h not in (None, f) and r != "Amt des Ministerpräsidenten"})
                fr_ = [(g, _richtung_p(s, partei, g)) for g in reihenfolge(s, partei, fr_r)]
                normal += [(g, d) for g, d in fr_ if d and not gesperrt_(g, d) and (g, d) not in normal and LD.bezahlt(s, g, d) and rot_ok(g, d)]
            # v335: unter einer neuen Regierung in Washington darf sie zurück bis zur Stufe vor dem Druck, den auslösenden Schritt
            # erst mit einer neuen eigenen Koalition (Ü: über die Koalition als Sperre, da der Schritt die Rücknahme umkehrt)
            kand = (druck if person is None else []) + normal
            s._druck_kand = set(druck)
            # 265 (Pascal, 31. Dezember 2026) Eine Partei macht Lobby für ihre eigenen Milieus. Zuerst kommt, was sie wollen, das Hauptmilieu zählt
            # doppelt. Was sie mehr ablehnen als wollen, bringt sie nur ein, wenn es ihr eigenes Kerninteresse ist
            from . import themen as _THl
            _hm = _W._WN.hauptmilieu(partei) if _W._WN.AN and partei in GZ.A.POS else None
            def lobby(g, d): return sum((2 if m == _hm else 1) * (_THl.haltung_milieu(m, g) or 0) * d for m in GZ.A.ZIEL.get(partei) or [])
            _lob = {x: lobby(*x) for x in kand}
            if not will_wahl: kand = sorted([x for x in kand if _lob[x] >= 0 or GZ.A.ki_eigen(partei, x[0])], key=lambda x: -(_lob[x] > 0))
            treffer = []   # (Wert, g, d, abzug)
            _vorgemerkt = []   # 316 neu, blockierte Vorhaben (Wert, g, d, Blockierer)
            for i, (g, d) in enumerate(kand):
                if not GZ.bedingung_ok(s, g, d): continue   # v338 (Lücke 91)
                if will_wahl: treffer.append((0.0, g, d, {})); break
                # v338 (Lücke 34) Zustimmung des Ressortinhabers beim Eingriff des Ministerpräsidenten und des zweiten Ressorts
                noetig, fremd_g = noetige_zustimmung(s, f, g, d, wmp); r_g = GZ.A.G[g]["ressort"]
                abzug = {}; _blocker = None
                for h in sorted(noetig):
                    if h not in koal: continue
                    if SP.fuehrt(h):
                        if not zustimmen(s, h, f, g, d, frage=False)[0]: abzug = None; _blocker = h; break
                        continue
                    c, v = GZ.farbe(h, g, d, s.erledigt, stufe(s.zufrieden.get(h, 60), _V.CH[h]["typ"]))
                    if c in ("rot", "schwarz"):
                        abzug = None; _blocker = h; break
                    if c == "orange": abzug[h] = v * (2 if (fremd_g and h == halter.get(r_g)) else 1)   # v338 (Befund 122b) Übergriff eines Partners zählt doppelt
                if abzug is None:          # blockiert, der Computer versucht es nicht
                    # 316 neu (326). Vorgemerkt wird die Blockade nur, wenn das Gesetz an einem Kerninteresse oder einer Lebenslage hängt, die
                    # Blockade die einzige war (c) und das Vorhaben sonst eine Mehrheit hätte. Ob es versucht war (a), entscheidet unten der
                    # Wert, es zählt nur, wenn es vor dem eingebrachten Gesetz gelegen hätte
                    from . import verhindern as _VH
                    if _VH.AN and _blocker and (g in GZ.A.KI_MIL or any(g == x for k_ in LD_LL() for x, _ in k_)):
                        _andere = [h2 for h2 in noetig if h2 in koal and h2 != _blocker and farbe_partner(s, h2, g, d)[0] in ("rot", "schwarz")]
                        if not _andere:
                            fa_, ja_, ne_ = schaetzung(s, f, g, d, koal, sz)
                            if ja_ > ne_ and ja_ >= max(61, mehrheit_noetig(g, d)):
                                gw_ = 100.0 if (g, d) in s._druck_kand else 10 * GZ.A.gewicht_gesetz(partei, g) if partei in GZ.A.POS else 0.0
                                _vorgemerkt.append((gw_ + sum(v for q, (c, v) in fa_.items() if c == "orange"), g, d, _blocker))
                    continue
                fa, dafuer, dagegen = schaetzung(s, f, g, d, koal, sz)   # v338 (Lücke 11) mit Enthaltungen von außen
                # v338 (Lücke 211) 61 in der Anzeige, kein Partner schwarz, den die Mehrheit der Koalition braucht
                ksz = sum(sz.get(x, 0) for x in koal)
                schwarz_noetig = any(c == "schwarz" and ksz - sz.get(q, 0) < 61 for q, (c, v) in fa.items())
                if dafuer > dagegen and dafuer >= max(61, mehrheit_noetig(g, d)) and not schwarz_noetig:
                    # v338 (Lücke 101) bei Orange zählt der Abzug beim Partner gegen den Wert, Gewinn als Gewicht mal 10 (S),
                    # Druckgesetze stehen davor (Wert 100, S). Geprüft werden höchstens die ersten 5 Treffer (Ü)
                    gwert = 100.0 if (g, d) in s._druck_kand else 10 * GZ.A.gewicht_gesetz(partei, g) if partei in GZ.A.POS else 0.0
                    orange = sum(v for q, (c, v) in fa.items() if c == "orange") + sum(abzug.values())
                    treffer.append((gwert + orange + (100.0 if _lob.get((g, d), 0) > 0 else 0.0), g, d, abzug))
                    if not orange or len(treffer) >= 5: break
            # 316 neu (326), a, versucht war ein blockiertes Vorhaben, wenn es vor allem lag, was eingebracht wird (sonst wäre es gekommen)
            if _vorgemerkt:
                from . import verhindern as _VH
                _best = max([t_[0] for t_ in treffer] or [float("-inf")])
                for w_, g_, d_, h_ in _vorgemerkt:
                    if w_ > _best: _VH.blockade(s, h_, g_, d_, [f], "Kabinett")
            if not treffer: continue
            if SP.MENSCHEN:   # braucht der beste Vorschlag die Zustimmung eines Spielers und sagt er nein, folgt der nächste
                treffer.sort(key=lambda t: -t[0])
                treffer = next(([t] for t in treffer if all(zustimmen(s, h, f, t[1], t[2])[0] for h in sorted(noetige_zustimmung(s, f, t[1], t[2], wmp)[0]) if h in koal and SP.fuehrt(h))), [])
                if not treffer: continue
            _, g, d, abzug = max(treffer, key=lambda t: t[0])
            vorlage_einbringen(s, f, g, d, abzug)
            from . import umfragen as _UM; _UM.gesetz_umfrage(s, partei, g)   # v338 (Lücke 44) Rang 4
            if (g, d) in s._druck_kand:   # v338 (Befund 93) unter Druck höchstens einmal im Jahr eingebracht, gezählt ab dem Einbringen
                s.__dict__.setdefault("druck_zuletzt", {})[g] = s.datum + datetime.timedelta(days=365)
            s.laufend = (f, g, d, s.datum + datetime.timedelta(weeks=4)); _schwarz_eingebracht(s, f, g, d)
            s.melde(f"{person or (partei if partei != _V.HAUPT[f] else f)} bringt {g} ein"); _vorlage_melden(s); return
        s.melde(f"{f} passt")

def abstimmen(s):
    f, g, d = s.laufend[:3]; ist_kg = len(s.laufend) > 4; s.laufend = None; _werte = _AN.gesetz_werte(g, d)   # 69
    koal = s.regierung["koalition"]; sz = sitze_f(s)
    schwarz_m = set()
    if SP.MENSCHEN:
        SP.frage_weg(s, "abstimmung", schluessel=(g, d))
        schwarz_m = {q for q in koal if SP.fuehrt(q) and q != f and GZ.farbe(q, g, d, s.erledigt, 1)[0] == "schwarz"}
    fa = {q: farbe_partner(s, q, g, d, ist_kg) for q in koal if q != f}
    if ist_kg:
        # Koalitionsgesetz, alle Partner stimmen zu. v338 (Lücke 100) ein neuer Chef eines Partners stimmt nur dagegen, wenn das Gesetz
        # jenseits seiner Schmerzgrenze liegt, Kernachse 80, 60, 40, Nebenachse 90, 70, 50 nach seinem Anteil, Randachse nie
        chefs0 = s.regierung.get("chefs0") or {}
        neu_fa = {}
        for q in fa:
            if SP.fuehrt(q): neu_fa[q] = fa[q]; continue
            ch_q = _V.CH[q].get("name")
            nein = False
            if chefs0.get(q) and ch_q != chefs0[q]:
                from . import politiker as _PO
                cq = _PO.person(s, ch_q); ax = GZ.A.G[g]["achsen"]
                if cq and ax:
                    a, e = next(iter(ax.items()))
                    if not e["betrag"]:
                        i = max(0, min(len(e["opts"]) - 1, e["start"] + d)); wert = e["opts"][i][1]
                        st = GZ.A.w(_V.HAUPT[q], a)
                        gr = {3: {"pragmatisch": 80, "prinzipientreu": 60, "kompromisslos": 40}, 2: {"pragmatisch": 90, "prinzipientreu": 70, "kompromisslos": 50}}.get(st, {}).get(cq["anteil"])
                        nein = gr is not None and abs(wert - cq["pos"][a]) > gr
            neu_fa[q] = ("rot", -10.0) if nein else ("grün", 0.0)
        fa = neu_fa
    ja = sz[f] + sum(sz[q] for q, (c, v) in fa.items() if c in ("grün", "orange"))
    nein = sum(sz[q] for q, (c, v) in fa.items() if c not in ("grün", "orange", "grau"))
    # v338 (Lücke 155) eine gemeinsame Fraktion stimmt nach der Mehrheit ihrer Sitze, eine Partei darin, die das Gesetz auf einer
    # Kernachse oder als Kerninteresse gegen sich hat, stimmt einzeln dagegen wie ein unzufriedener Partner (Ü)
    if not ist_kg:
        from . import finanzen as _FI
        psz = _FI.partei_sitze(s)
        for q in [f] + [q for q, (c, v) in fa.items() if c in ("grün", "orange")]:
            mitgl = _V.MITGLIEDER.get(q, [_V.HAUPT.get(q)])
            if len(mitgl) < 2: continue
            tot = sum(psz.get(x, 0) for x in mitgl) or 1
            for x in mitgl:
                if SP.ist(x) and x != _V.HAUPT.get(q):   # ein Spieler in einer gemeinsamen Fraktion stimmt für seine Sitze selbst
                    st_x = (getattr(s, "stimmen", None) or {}).get((x, g, d)) or ("nein" if GZ.stimmrichtung(x, g, d) == -d else "ja")
                    if st_x != "ja":
                        n_x = sz.get(q, 0) * psz.get(x, 0) / tot; ja -= n_x; nein += n_x if st_x == "nein" else 0.0
                    continue
                if x == _V.HAUPT.get(q) or x not in GZ.A.POS or GZ.stimmrichtung(x, g, d) != -d: continue
                ax = list(GZ.A.G[g]["achsen"]) or []
                if GZ.A.ki_eigen(x, g) or any(GZ.A.w(x, a) == 3 for a in ax):
                    n_x = sz.get(q, 0) * psz.get(x, 0) / tot; ja -= n_x; nein += n_x
                    s.__dict__.setdefault("_frak_ueberstimmt", []).append((q, x, 20 if GZ.A.ki_eigen(x, g) else 10))
    aussen = {q: stimme_aussen(s, q, g, d) for q, n in sz.items() if q not in koal and n and q != f}   # f zählt schon (auch als Tolerierer)
    ja += sum(sz[q] for q, x in aussen.items() if x == "ja"); nein += sum(sz[q] for q, x in aussen.items() if x == "nein")
    if SP.MENSCHEN and not ist_kg:   # 497 ein Spieler, der seine Fraktion nicht führt, stimmt auch in der Opposition für seine Sitze selbst
        from . import finanzen as _FI
        psz = _FI.partei_sitze(s)
        for q, x in aussen.items():
            mitgl = _V.MITGLIEDER.get(q, [_V.HAUPT.get(q)]); tot = sum(psz.get(y, 0) for y in mitgl) or 1
            for y in mitgl:
                if not SP.ist(y) or y == _V.HAUPT.get(q) or not psz.get(y): continue
                st_y = (getattr(s, "stimmen", None) or {}).get((y, g, d)) or ("nein" if GZ.stimmrichtung(y, g, d) == -d else "ja"); n_y = sz[q] * psz[y] / tot
                ja += n_y * ((st_y == "ja") - (x == "ja")); nein += n_y * ((st_y == "nein") - (x == "nein"))
    durch = ja > nein   # v337 (Lücke 11) Mehrheit der Abstimmenden, Enthaltung und Fernbleiben zählen nicht
    # v338 (Abweichung 29, Doc Trennung mit Fraktion) Zufriedenheit mit der Fraktion, sie sinkt, wenn die Partei in der Fraktion
    # überstimmt wird oder ein Partner ein Kerninteresse ihrer Milieus verletzt, die eigene Basis zählt doppelt (Ü Wert mal 2)
    fz = s.__dict__.setdefault("frak_zufrieden", {})
    # 274 (Pascal, 31. Dezember 2026, Stress in der Fraktion, wenn man sich nicht einig ist, wie man abstimmt) Will ein Partner das Gegenteil des
    # Fraktionsführers, kostet jede Abstimmung beide Seiten etwas Stimmung, auch in der Opposition. Allein davon zerbricht nichts (bis 40, S)
    schwer_ = {(q_, x_) for q_, x_, _w in s.__dict__.get("_frak_ueberstimmt", [])}
    for q_, ps_ in _V.MITGLIEDER.items():
        k_ = _V.HAUPT.get(q_)
        if len(ps_) < 2 or not sz.get(q_) or k_ not in GZ.A.POS: continue
        for x_ in ps_:
            if x_ == k_ or x_ not in GZ.A.POS or (q_, x_) in schwer_ or GZ.stimmrichtung(x_, g, d) * GZ.stimmrichtung(k_, g, d) >= 0: continue
            v_ = fz.get((q_, x_), 60.0)
            if v_ > STRESS_BIS: fz[(q_, x_)] = max(STRESS_BIS, v_ - STRESS)
    for q_, x_, w_ in s.__dict__.pop("_frak_ueberstimmt", []):
        if durch: fz[(q_, x_)] = max(0.0, fz.get((q_, x_), 60.0) - 2 * w_)
    if g in GZ.A.GRUND61 and ja < 61: durch = False   # v338 Grundgesetze und Sperrklausel brauchen 61 Stimmen
    if ja < mehrheit_noetig(g, d): durch = False   # v338 (Lücken 122, 153) 80 und 61 nach Option
    if durch and g == "Zukunft von Judäa und Samaria" and ja < 80:
        # v338 (Lücke 77) wer Land mit israelischem Recht abgibt (Ostjerusalem), braucht 80 Stimmen oder eine Volksabstimmung
        e = GZ.A.G[g]["achsen"]["S"]; i = max(0, min(len(e["opts"]) - 1, e["start"] + d))
        if i <= 1:
            import sys as _sy
            W_ = _sy.modules["kern.waehler"]; reg = W_.M.D["regionen"]
            tot = sum(R["wb"] for R in reg.values()) or 1
            dafuer_v = sum(R["wb"] * R["anteile"][m] for R in reg.values() for m in W_.MIL
                           if (W_.M.D["spannen"][m]["S"][0] + W_.M.D["spannen"][m]["S"][1]) / 2 <= e["opts"][i][1] + 20) / tot
            durch = dafuer_v > 0.5
            s.melde(f"Volksabstimmung über {e['opts'][i][0]}, {'angenommen' if durch else 'abgelehnt'} ({dafuer_v * 100:.0f} %)")
    if durch and (g, d) in getattr(s, "_druck_kand", set()):
        # v333: unter Druck beschlossen, ein Jahr lang wird die Gegenrichtung nicht aus den Prioritäten eingebracht (S)
        s.druck_zuletzt = getattr(s, "druck_zuletzt", {}); s.druck_zuletzt[g] = s.datum + datetime.timedelta(days=365)
        # v334: unter Druck der USA zurückgenommen, bleibt es gesperrt, bis in Washington eine neue Regierung im Amt ist
        s.druck_sperre = getattr(s, "druck_sperre", {}); s.druck_sperre[g] = (tuple(s.regierung.get("koalition") or ()), d, s.status.get("washington_amt", 0))
    if durch:
        from . import milieus
        ax = GZ.A.G[g]["achsen"]
        vorher = {a: (e["start"] if e["betrag"] else e["opts"][e["start"]][1]) for a, e in ax.items()}
        from . import land as _LDV; s._betrag_vorher = {g: _LDV.verhaeltnis(s, g)}   # v338 (Lücke 23) Betrag vor dem Beschluss
        _LDV.inkraft_merken(s, g)   # v338 (Abweichung 77) die Wirkung aufs Land beginnt mit dem Inkrafttreten
        _kv_alt = _LDV.kultur_stufe(s) if (KLEINE_MIN_K and g == "Verteilung der Kulturförderung") else None   # Nachtrag 4, B3 e
        from . import themen as _THh; _hm_vor = {m_: _THh.haltung_milieu(m_, g) or 0 for m_ in _W.MIL}   # 282 was die Milieus vor dem Beschluss wollten
        GZ.anwenden(g, d, s.erledigt)
        if _kv_alt is not None: _LDV.kultur_beschluss(s, _kv_alt)
        if g == "Sperrklausel": from . import land as _LD; _LD.huerde_setzen(s)
        from . import land as _LD2; _LD2.einmalig(s, g, d)   # v338 (Lücke 48)
        if g == "Wahlen verschieben" and GZ.A.G[g]["achsen"]["F"]["opts"][GZ.A.G[g]["achsen"]["F"]["start"]][0] == "ja" and s.termine.get("knesset"):
            # v338 (Lücke 122) die nächste Wahl rückt nach hinten, um ein Jahr (S, das Doc nennt keine Dauer)
            s.termine["knesset"] = s.termine["knesset"] + datetime.timedelta(days=365); s.melde(f"Die Knessetwahl wird auf {s.termine['knesset'].isoformat()} verschoben")
        if g == "Wahlen verschieben" and GZ.A.G[g]["achsen"]["F"]["opts"][GZ.A.G[g]["achsen"]["F"]["start"]][0] == "ja":
            # Folgeauftrag zu v33, Punkt C a. Das Gesetz verschiebt auch Kommunalwahlen, die im nächsten Jahr anstehen, um dieselbe Zeit
            # (S wie bei der Knesset). Echt wurde die Kommunalwahl vom Oktober 2023 wegen des Krieges auf Februar 2024 verschoben
            for k_, t_ in list(s.termine.items()):
                if k_.startswith("kommunal ") and t_ and (t_ - s.datum).days <= 365:
                    s.termine[k_] = t_ + datetime.timedelta(days=365); s.melde(f"Die Kommunalwahl ({k_[9:]}) wird auf {s.termine[k_].isoformat()} verschoben")
        if g == "Cannabis" and d < 0: s.cannabis_ab = s.datum + datetime.timedelta(days=270)   # v338 (Lücke 77) Richtung legal
        s._d = d; _n = len(s.reize); s._beschluss_aerger = {}; milieus.beschluss(s, g, vorher)
        # v338 (Lücke 50) die einbringende Partei bekommt bei Freude ein Viertel zusätzlich
        _zf = GZ.A.ZIEL.get(_V.HAUPT.get(f)) or []; _ki_f = _V.HAUPT.get(f) in GZ.A.POS and GZ.A.ki_eigen(_V.HAUPT[f], g)
        for r in s.reize[_n:]:
            if r[1] > 0 and len(r) > 5 and r[5] == "beschluss": s.reize.append([r[0], (1.0 if _ki_f and r[0] in _zf else 0.5) * r[1], f, 0.0])   # 68 (Pascal) bei einem Kernanliegen der eigenen Zielmilieus so viel wie die Freude selbst
        from . import beliebtheit; beliebtheit.gesetz(s, g, _n)
        from . import themen; themen.empoerung_beschluss(s, g, d, vorher)
        # 256 (Pascal, 31. Dezember 2026) Wer ein Gesetz durchbringt, das ein Milieu will, gewinnt dort spürbar, jede Partei der Regierung wie
        # der Opposition. Vorher war die Freude bei den meisten Gesetzen so klein, dass Regieren nur Wähler kosten konnte
        _ax = next(iter(GZ.A.G[g]["achsen"]), None)
        for m_ in _W.MIL:
            # 282 (Eichrunde 1.2, Berichtigung) gefragt wird, was das Milieu vor dem Beschluss wollte. Danach gerechnet ging leer aus, wer mit
            # dem letzten Schritt genau den Wunsch erfüllte, und eine Erhöhung knapp über die Mitte galt als Ärger (95)
            hm_ = d * _hm_vor[m_]
            if not hm_: continue
            hat_ = sum(r[1] for r in s.reize[_n:] if r[0] == m_ and r[2] == f); soll_ = GESETZ_KERN if _ax is None or milieus._stufe(m_, _ax) == "kern" else GESETZ_NEBEN
            if hm_ > 0 and hat_ < soll_: s.reize.append([m_, soll_ - hat_, f, 0.0])
            if hm_ < 0: s.reize.append([m_, -soll_, f, 0.0])   # wer es einbringt, bekommt auch den Ärger am stärksten ab
        # 321 (Pascal) Gesetze auf der Achse, die gerade dran ist, zählen mehr, Freude wie Ärger
        from . import wichtigkeit as _WI
        if _ax:
            _dr = max(_WI.dran(s, a_) for a_ in GZ.A.G[g]["achsen"])
            for r in s.reize[_n:]: r[1] *= _dr
            for a_ in GZ.A.G[g]["achsen"]: _WI.anlass(s, a_, 0.05)   # ein Beschluss macht seine Achse selbst zum Thema (S)
        from . import politiker
        dafuer = [f] + [q for q, (c, v) in fa.items() if c in ("grün", "orange")] + [q for q, x in aussen.items() if x == "ja"]
        politiker.entscheidung(s, g, vorher, dafuer)
        from . import spiel as _SPk
        if g in GZ.A.KI_MIL: s.__dict__.setdefault("ki_beschluesse", []).append((s.datum.isoformat(), g, d, list(dafuer)))   # nur Messung (Bericht v32, Punkt C)
        if _SPk.KI_STIMME and g in GZ.A.KI_MIL:   # 254, Abstimmungsverhalten bei Kerninteressen
            # Enthaltung zählt nicht (Berichtigung v32), dagegen wie bei verrat unten
            dagegen_ = [q for q, (c, v) in fa.items() if c not in ("grün", "orange", "grau")] + [q for q, x in aussen.items() if x == "nein"]
            for q_ in [x for x in _V.F if _V.SITZE.get(x) and (x in dafuer or x in dagegen_)]:
                for p_ in _V.MITGLIEDER.get(q_, [_V.HAUPT.get(q_)]):
                    if p_: _SPk.KI_STIMMEN[(g, p_)] = (d if q_ in dafuer else -d, s.datum)
        from . import finanzen as _FI   # v338 (Lücke 43) Enttäuschung der Mitglieder der Parteien, die dafür stimmten
        for q in dafuer:
            for p_ in _V.MITGLIEDER.get(q, [_V.HAUPT.get(q)]):
                ki_weg = GZ.A.TYP.get(p_) == "Klientel" and GZ.A.ki_eigen(p_, g) and GZ.A.haltung(p_, g) == -d
                _FI.enttaeuschung(s, p_, {m: (0.9 if ki_weg and m in (GZ.A.ZIEL.get(p_) or []) else 0.01 * x) for m, x in s._beschluss_aerger.items()})
        from . import verhaeltnisse; verhaeltnisse.diskriminierung_gesetz(s, g, [_V.HAUPT[x] for x in dafuer if x in _V.HAUPT])   # v338 (Lücke 20)
        if f in s.zufrieden: s.zufrieden[f] += 10 if _V.CH[f]["typ"] == "Strippenzieher" else 5
    elif f in s.zufrieden and any(c not in ("grün", "orange", "grau") for q, (c, v) in fa.items() if q != f):
        s.zufrieden[f] -= 10   # v338 (Lücke 173) nur, wenn ein Partner das Scheitern verursacht
    _AN.abstimmung(s, f, g, _werte, durch, [q for q, (c, v) in fa.items() if c in ("grün", "orange")] + [q for q, x in aussen.items() if x == "ja"],
                   [q for q, (c, v) in fa.items() if c not in ("grün", "orange", "grau")] + [q for q, x in aussen.items() if x == "nein"])   # 69
    verrat(s, g, d, [f] + [q for q, (c, v) in fa.items() if c in ("grün", "orange")] + [q for q, x in aussen.items() if x == "ja"],
           [q for q, (c, v) in fa.items() if c not in ("grün", "orange", "grau")] + [q for q, x in aussen.items() if x == "nein"])
    if SP.MENSCHEN:   # ein Spieler, dem ein Gesetz schwarz war, darf danach ohne den Vorwurf des Bruchs gehen
        for q in koal:
            if q in schwarz_m and durch and fa[q][0] == "rot": s.__dict__.setdefault("austritt_grund", {})[q] = s.datum + datetime.timedelta(weeks=26)
        for k_ in [k_ for k_ in (getattr(s, "stimmen", None) or {}) if k_[1:] == (g, d)]: s.stimmen.pop(k_)
    for q, (c, v) in fa.items():
        if q in s.zufrieden and (c == "orange" or (c == "rot" and durch)): s.zufrieden[q] += v
        if c == "schwarz" and durch:
            s.zufrieden[q] = -1   # v338 (Abweichung 60) das Gedächtnis −20 zählt schon beim Einbringen (_schwarz_eingebracht)
    for q in s.zufrieden: s.zufrieden[q] = max(0.0, min(100.0, s.zufrieden[q]))   # Skala 0 bis 100
    if not durch:   # 316, wer mit seinem Nein den Ausschlag gab, hat die Vorlage verhindert
        from . import verhindern as _VH
        if _VH.AN:
            _ja_f = [f] + [q for q, (c, v) in fa.items() if c in ("grün", "orange")] + [q for q, x in aussen.items() if x == "ja"]
            for q in [q for q, (c, v) in fa.items() if c not in ("grün", "orange", "grau")] + [q for q, x in aussen.items() if x == "nein"]:
                n_q = sz.get(q, 0)
                if ja + n_q > nein - n_q and ja + n_q >= max(61, mehrheit_noetig(g, d)): _VH.blockade(s, q, g, d, _ja_f, "Abstimmung")
    enth = max(0, round(sum(sz.values()) - ja - nein))   # zählt nicht mit, steht aber da (Entscheidung vom 26. Dezember 2026)
    s.melde(f"{g} {'angenommen' if durch else 'abgelehnt'} ({round(ja)} dafür, {round(nein)} dagegen, Enthaltungen {enth})")
    if SP.MENSCHEN and SP.fuehrt(f):   # 13 wer das Gesetz eingebracht hat, sieht das Ergebnis in einem Fenster
        SP.frage_spaeter(s, SP.fuehrt(f), "gesetzinfo", "Politik", {"gesetz": g, "richtung": d, "durch": durch, "ja": round(ja), "nein": round(nein), "enth": enth}, ["ok"], standard="ok", wochen=2, schluessel=f"a {g}")
    kg = s.regierung.get("kgesetz")
    if ist_kg and kg:
        if durch: s.regierung["kgesetz"] = None
        else: _kg_bruch(s, kg, "abgelehnt", brecher=[q for q, (c, v) in fa.items() if c not in ("grün", "orange", "grau")])

def verrat(s, g, d, ja, nein):
    """v338 (Lücke 21, Doc Aktuelle Themen Zeile Wirkung, Laune und Tempo). Stimmt eine Partei gegen ihre eigene angezeigte Haltung,
    ärgern sich die Milieus mit dieser Haltung über sie, 7,5 auf einer Kernachse, 2,5 Nebenachse, 1 Randachse. Bei einem Kerninteresse
    ist es ein gebrochenes Versprechen, Ärger 15 bei den Milieus mit dem Kerninteresse. Gilt für aktuelle Themen und Kerninteressen."""
    import sys
    A = sys.modules["abgeleitet"]
    from . import themen as TH, milieus as MI
    thema = any(t[0] == g for t in getattr(s, "themen", []))
    ax = next(iter(A.G[g]["achsen"]), None)
    for q, rtg in [(x, d) for x in ja] + [(x, -d) for x in nein]:
        p = _V.HAUPT.get(q)
        if p not in A.POS: continue
        h = A.haltung(p, g) or (-d if GZ.will_stand(p, g, d) else 0)
        if h == 0 or rtg != -h: continue
        ki = A.ki_eigen(p, g)
        if not (thema or ki): continue
        for m in A.ZIEL.get(p) or []:
            if ki and g in A.KI_MIL and m in A.KI_MIL[g][0]: x = 15.0
            elif thema and TH.haltung_milieu(m, g) == h: x = {"kern": 7.5, "neben": 2.5, "rand": 1.0}[MI._stufe(m, ax)] if ax else 1.0
            else: continue
            s.reize.append([m, -x, q, 0.0])
        if ki: s.melde(f"{q} bricht beim Kerninteresse {g} ein Versprechen")

def stimme_auto_setzen(s, p, an):
    """207 Abstimmungen beim Vorspulen dem Computer überlassen. Danach fragt das Spiel wieder, auch zur laufenden Vorlage."""
    a = set(getattr(s, "stimme_auto", None) or ()); (a.add if an else a.discard)(p); s.stimme_auto = a
    if not an: _vorlage_melden(s)
def _opp(s, q): return q not in (s.regierung.get("tolerierer") or ()) and not s.regierung.get("uebergang")
def stimme_aussen(s, q, g, d, auto=False):
    """v337 (Lücke 11, Doc Notizen Schritt 7) Eine Partei außerhalb der Regierung verrechnet den Gewinn aus dem Inhalt mit einem
    Abschlag aus dem Beziehungswert zur Regierung. Gewinn wie bei den Farben, je Stufe zur Wunschstufe hin Kern 20, Neben 10,
    weg davon ebenso negativ. Abschlag ist der negative Teil des Beziehungswerts zum Kopf durch 5 (S). Ab +5 dafür, ab −5
    dagegen, dazwischen Enthaltung (S). Ist ihr das Gesetz egal, enthält sie sich, bei Beziehungswert unter −30 dagegen (S)."""
    import sys
    A = sys.modules["abgeleitet"]
    kopf = s.regierung["koalition"][0]; p = _V.HAUPT[q]
    if SP.ist(p) and not auto: return stimme_mensch(s, q, g, d)
    h = GZ.stimmrichtung(p, g, d, s.erledigt)   # 455 weg von der Wunschstufe ist dagegen, auch wenn sie der heutige Stand ist
    ax = GZ.wegachsen(p, g, d) or list(A.G[g]["achsen"]) or ["R"]
    k = {3: 20, 2: 10, 1: 0}[max(A.w(p, a) for a in ax)]
    gewinn = 0.0 if h == 0 else (k if h == d else -k)
    bw = _V.BW.get((q, kopf), 0.0)
    if gewinn == 0: return "nein" if bw < (30 if _opp(s, q) else -30) else "enthaltung"   # 41 ist es ihr egal, stimmt sie gegen die Regierung, außer man versteht sich gut
    # v338 (Abweichung 11) die Haltung der Anteile verstärkt oder dämpft den Abschlag, Faktor wie in der Verhandlung (pragmatisch
    # 0,5, prinzipientreu 1, kompromisslos 2) nach dem Anteil des Chefs (Ü)
    antf = 0.5   # 157 (Pascal) bei Abstimmungen für alle halb, die Strenge gehört in die Verhandlungen
    netto = gewinn - antf * max(0.0, -bw) / 5
    # 41 (Pascal) Die Opposition hilft der Regierung nicht ohne Not. Ja sagt sie nur, wenn es ihr wirklich wichtig ist, sonst enthält sie sich
    if _opp(s, q): netto -= 8
    return "ja" if netto >= 5 else ("nein" if netto <= -5 else "enthaltung")

TG = {"Loyalist": (1, 1, 1), "Karrierist": (0.5, 2, 1), "Egoist": (0.5, 1.5, 1.5), "Überzeugter": (2, 0.5, 0.5),
      "Volkstribun": (1, 0.5, 2), "Strippenzieher": (1, 1.5, 1)}
GEWICHT_R = {"Verteidigung": 3, "Finanzen": 3, "Außen": 3, "Justiz": 2, "Bildung": 2, "Inneres": 2, "Bau, Verkehr und Infrastruktur": 2,
             "Gesundheit": 1, "Wirtschaft und Soziales": 1, "Religionsangelegenheiten": 1}
KLEINE_MIN_K = "kleine_ministerien" in os.environ.get("KT_AN", "").split(",")   # Nachtrag 4, Punkt B, wie abgeleitet.KLEINE_MIN
if KLEINE_MIN_K: GEWICHT_R.update({r_: 0.5 for r_ in ("Kultur und Sport", "Wissenschaft und Technologie", "Tourismus", "Landwirtschaft", "Aliyah und Integration", "Energie")})

def _wille(f, kopf):
    """Regierungswille aus Block 1 (Parteityp, Typ des Chefs, Lager), wie in der Summe der Verhandlung."""
    import sys
    A = sys.modules["abgeleitet"]; p = _V.HAUPT[f]; typ = _V.CH[f]["typ"]
    rw = {"Klientel": 20, "Brücke": 20, "Programm": 0, "Personen": 0, "Protest": -20}.get(A.TYP.get(p, "Programm"), 0)
    if A.TYP.get(p) == "Protest" and _V.SITZE.get(f, 0) >= 15: rw = 0   # v338 (Lücke 171) ab 15 Sitzen 0
    rw += {"Karrierist": 10, "Strippenzieher": 5, "Loyalist": 0, "Egoist": 0, "Überzeugter": -5, "Volkstribun": -10}.get(typ, 0)
    rw += 10 if (f == kopf or _V.LAGER.get((f, kopf))) else -10
    return rw

@_mit_regeln
def wuerde_sprengen(s, r):
    """Folgeauftrag zu v10, Entscheidung B. Wer in eine Regierung eintritt oder sie toleriert, rechnet vorher mit demselben Anreiz zur
    Neuwahl, mit dem er sie später auflösen würde. Gibt die Fraktionen zurück, die diese Regierung gleich wieder sprengen würden (über
    das Auflösungsgesetz mit 61 Sitzen oder als Partner, ohne den die Mehrheit fehlt). Leer, wenn sie hält."""
    alt_reg, alt_zuf, alt_t = s.regierung, getattr(s, "zufrieden", {}), s.termine.get("knesset")
    tol = tuple(r.get("tolerierer") or ()); koal = tuple(r["combo"])
    s.regierung = {"kopf": r["kopf"], "koalition": koal, "ressorts": r.get("halter"), "ohne_gb": tuple(r.get("og") or ()), "tolerierer": tol, "ab": s.datum}
    s.zufrieden = {f: 60.0 for f in koal[1:]}; s.termine["knesset"] = s.datum + datetime.timedelta(days=4 * 365)
    try: a = neuwahlanreiz(s); roh_ = getattr(s, "anreiz_kopf_roh", 0.0)
    finally:
        s.regierung, s.zufrieden = alt_reg, alt_zuf
        if alt_t is None: s.termine.pop("knesset", None)
        else: s.termine["knesset"] = alt_t
    sz = sitze_f(s); a = {f: x for f, x in a.items() if not SP.fuehrt(f)}   # 191 für einen Spieler zählt, was er gesagt hat
    wollen = [f for f, n in sz.items() if n and a.get(f, 0) > 10]
    if sum(sz[f] for f in wollen) >= 61: return [f for f in wollen if f in koal or f in tol] or wollen
    ges = sum(sz.get(x, 0) for x in koal + tol)   # die Mehrheit, auf die sich die Regierung stützt, mit den Tolerierern
    wer = [q for q in koal[1:] + tol if a.get(q, 0) > 10 and ges - sz.get(q, 0) < 61]
    # Entscheidung V b, zweiter Teil (Folgeauftrag zu v16, Punkt 5). Im Notfall vergleicht der Ministerpräsident die Minderheit mit
    # einer Neuwahl nach seinem Neuwahlanreiz, über 10 zieht er die Neuwahl vor. Vorbild Mai 2019. Schalter KT_AUS=minderheit_neuwahl
    # Der Anreiz des Ministerpräsidenten ist mit Mehrheit bei 0 gedeckelt (Befund 119), hier zählt der Wert ohne Deckel
    if tol and not wer and roh_ > 10 and "minderheit_neuwahl" not in _W._os_aus(): wer = [koal[0]]
    return wer

def amt_koalition(s):
    """203 (Zusatz zu 198). Parteien der Regierung, zuerst die des Ministerpräsidenten, für das Lager beim Bonus des Amts."""
    reg = getattr(s, "regierung", None) or {}; ko = reg.get("koalition") or ()
    return [q for f in ko for q in (_V.MITGLIEDER.get(f) or [_V.HAUPT.get(f)]) if q]
_ROT_CACHE = {}
def rotation_chance(erster, zweiter, combo, halter):
    """Entscheidung AH (7. Dezember 2026). Chance, dass der Erste einer Rotation die Regierung bei der Übergabe nicht sprengt. Gerechnet
    wird sein Neuwahlanreiz in der Lage nach dem Wechsel (der Zweite ist Ministerpräsident, er selbst Wechsel-Ministerpräsident mit
    seinen Ressorts, die halbe Wahlperiode ist um) mit den heutigen Umfragen. Bis Anreiz 0 ist die Chance 1, ab 20 ist sie 0, dazwischen
    gerade, an der Schwelle 10 also 0,5 (S). Schalter KT_AUS=rot_chance."""
    from . import personen as _PEr
    s = _PEr._SPIEL[0] if getattr(_PEr, "_SPIEL", None) else None
    if s is None or "rot_chance" in _MIb_aus() or erster not in combo or zweiter not in combo: return 1.0
    key = (id(s), s.datum, erster, zweiter, tuple(combo), tuple(sorted(r for r, h in halter.items() if h == erster)))
    if key in _ROT_CACHE: return _ROT_CACHE[key]
    if len(_ROT_CACHE) > 5000: _ROT_CACHE.clear()
    alt = (s.regierung, getattr(s, "zufrieden", {}), s.termine.get("knesset"), getattr(s, "rotation", None), getattr(s, "anreiz_kopf_roh", 0.0))
    koal = (zweiter, erster) + tuple(x for x in combo if x not in (erster, zweiter))
    s.regierung = {"kopf": zweiter, "koalition": koal, "ressorts": {r: h for r, h in halter.items() if not str(r).startswith("_")}, "tolerierer": (), "ab": s.datum}
    s.zufrieden = {f: 60.0 for f in koal[1:]}; s.termine["knesset"] = s.datum + datetime.timedelta(days=2 * 365)
    s.rotation = dict(erster=zweiter, zweiter=erster, wechsel=datetime.date(9999, 1, 1), getauscht=True)
    try: a = (neuwahlanreiz(s) or {}).get(erster, 0.0)
    except Exception: a = 0.0
    finally:
        s.regierung, s.zufrieden, s.rotation, s.anreiz_kopf_roh = alt[0], alt[1], alt[3], alt[4]
        if alt[2] is None: s.termine.pop("knesset", None)
        else: s.termine["knesset"] = alt[2]
    ch = max(0.0, min(1.0, 1.0 - a / 20.0))
    _ROT_CACHE[key] = ch
    return ch
_V.ROT_CHANCE[0] = rotation_chance

# Folgeauftrag zu v24, Punkt A (Behebung eines Fehlers, Entscheidung vom 4. Dezember 2026 durchgesetzt). Für den Ministerpräsidenten
# zählen unzufriedene Partner nicht, weder beim Verlust noch bei der Chance noch beim Auflösen aus eigenem Recht. Er löst nur ohne
# Mehrheit auf (nach 12 Wochen erfolgloser Suche) oder in der Ausnahme 186, und die gilt nur, wenn in dieser Legislatur ein Partner
# von sich aus gegangen ist. In der Ausnahme kommt der Wert der breiteren Mehrheit zum gedeckelten Anreiz hinzu. Vorbild 2015 bis
# Mai 2016, Netanyahu regierte mit 61 Sitzen und guten Umfragen und löste nicht auf, Dezember 2018 nach dem Austritt Liebermans
# schon. Messschalter KT_AUS=aufloesung_a stellt den alten Stand her
_A_NEU = "aufloesung_a" not in (os.environ.get("KT_AUS") or "").split(",")
ANREIZ_WARTEN = "anreiz_warten" not in (os.environ.get("KT_AUS") or "").split(",")   # 307 (Bericht v38, Punkt 3), Standard, KT_AUS=anreiz_warten für den alten Stand
def _wahl0(s): return max([str(d) for d, x in s.chronik if x.startswith("Knessetwahl")] or [""])
def _austritt_frei(s):
    """Punkt A. Ist in dieser Legislatur ein Partner von sich aus ausgetreten (Austritt oder Bruch, kein Rauswurf)?"""
    return getattr(s, "austritt_legislatur", None) == _wahl0(s)
from . import neuwahlschuld as NS
GESETZ_KERN, GESETZ_NEBEN = (float(x) for x in (os.environ.get("KT_GESETZ_BRINGT") or "5,2.5").split(","))   # (S) 256 Punkte Laune für die einbringende Partei, Thema ist dem Milieu sehr wichtig oder weniger wichtig. 1. Januar 2027 von 8 und 4 gesenkt, mit gefüllter Kasse (320) und Achsengewicht (321) wurde der Likud sonst 38 bis 40
# 332 (Pascal, 1. Januar 2027: „Anreiz für Neuwahl, wenn man was zu gewinnen hat, und außerdem wenn deine Wähler sauer sind“) Die Wähler der Partner lagen
# über Jahre bei 25 bis 45 von 100, die Partner selbst bei 75 bis 90, weil nur ein plötzlicher Sprung der Empörung zählte. Jetzt zieht dauernder
# Frust der eigenen Wähler die Zufriedenheit mit der Koalition herunter (BASIS_ZUG je Punkt unter 50) und zählt als Anreiz zu gehen (BASIS_DRUCK)
BASIS_ZUG, BASIS_DRUCK = (float(x) for x in (os.environ.get("KT_BASIS_DRUCK") or "2.5,4").split(","))   # (S)
SCHONZEIT = 2.0   # (S) Jahre nach der Wahl, bis der Frust voll zählt. Ohne sie platzte 2016 in jedem zweiten Lauf die Regierung
def basis_laune(f):
    """Wie zufrieden die eigenen Milieus mit ihrer Partei sind, 0 bis 100, das Hauptmilieu zählt doppelt."""
    from . import wahlneu as _WN
    w = z = 0.0
    for p in _V.MITGLIEDER.get(f) or [_V.HAUPT.get(f)]:
        for i, m in enumerate(GZ.A.ZIEL.get(p) or []):
            g = 2.0 if i == 0 else 1.0; w += g; z += g * _WN.zufriedenheit(p, m)
    return z / w if w else 50.0
def neuwahlanreiz(s, warten=False):
    """Neuwahlanreiz je Fraktion nach dem Doc (v337, 67). Gewinn sind die Sitze nach der letzten Umfrage minus die jetzigen
    je Sitz 5 mal Stimmengewicht, dazu die erwarteten Ämter danach, also Sitzanteil an 61 mal 20 mal Chance zu regieren,
    je Punkt 5 mal Ämtergewicht, dazu der Regierungswille mal der Chance zu regieren. Verlust sind die Ressorts, der
    Ministerpräsident und für Regierungsparteien ihr Regierungswille. Bei wackelnder Mehrheit zählt der Verlust für den Kopf
    halb, ohne Mehrheit für keinen. Ü: die Chance zu regieren ist 1, wenn das Lager des Ministerpräsidenten in der Umfrage
    61 Sitze hat und die Partei dazugehört, sonst 0,5 im eigenen Lager und 0,2 außerhalb (S)."""
    if not s.umfragen or not s.regierung.get("koalition"): return {}
    s.anreiz_breiter = None   # 186 (CO b)
    poll = {}
    for L, n in s.umfragen[-1][1].items():
        if L in FRAKTION_DER_LISTE: poll[FRAKTION_DER_LISTE[L]] = poll.get(FRAKTION_DER_LISTE[L], 0) + n
    sz = sitze_f(s); koal = s.regierung["koalition"]; kopf = koal[0]; halter = s.regierung.get("ressorts") or {}
    t = s.termine.get("knesset"); rest = max(0.0, (t - s.datum).days / (4 * 365)) if t else 0.0
    lager_poll = sum(n for f, n in poll.items() if f == kopf or _V.LAGER.get((f, kopf)))
    seit_wahl = (s.datum - datetime.date.fromisoformat(_wahl0(s)[:10])).days / 365 if _wahl0(s) else 2.0
    mehrheit = sum(sz.get(x, 0) for x in koal + tuple(s.regierung.get("tolerierer") or ()))   # die Mehrheit, auf die sich die Regierung stützt
    fest = sum(sz.get(x, 0) for x in koal if x == kopf or x not in getattr(s, "zufrieden", {}) or stufe(s.zufrieden[x], _V.CH[x]["typ"]) < 3)
    out = {}
    from . import umfragen as _UM, wahl as _WA, waehler as _W
    wahl0 = max([d for d, x in s.chronik if x.startswith("Knessetwahl")] or [""])
    def _frak(sitze_l):
        out_ = {}
        for L, k in sitze_l.items():
            if L in FRAKTION_DER_LISTE: out_[FRAKTION_DER_LISTE[L]] = out_.get(FRAKTION_DER_LISTE[L], 0) + k
        return out_
    nach_wahl_ = [_frak(x) for d, x in s.umfragen if d > wahl0]
    # Bezug sind die ersten drei öffentlichen Umfragen nach der Wahl. Gibt es noch keine sechs Umfragen seit der Wahl, wartet jede Partei
    basis = None
    if len(nach_wahl_) >= 6:
        b3 = nach_wahl_[:3]; basis = {g: sum(r.get(g, 0) for r in b3) / 3 for g in set().union(*b3)}
    def eigene(f):
        """v338 (Lücke 32) jede Partei rechnet mit ihrer eigenen Umfrage, sonst mit der öffentlichen. v338 (Befund 101) mit dem Mittel
        der letzten drei Umfragen seit der letzten Wahl, eigene vor öffentlichen. Gibt es noch keine drei, rechnet sie mit den
        jetzigen Sitzen und wartet so von selbst (Ü)."""
        eig = [(d, x) for d, a, x in s.eigene_umfragen.get(_V.HAUPT.get(f), []) if a == "Wahlabsicht" and d.isoformat() > wahl0]
        reihe = []
        for d, roh in eig[-3:]:
            tt = sum(roh.values()) or 1
            reihe.append(_frak(_WA.knessetwahl({L: a / tt for L, a in roh.items()}, _W.ANDERE_ANTEIL, _W.ABKOMMEN)))
        if len(reihe) < 3:
            for d, sitze_l in reversed(s.umfragen):
                if len(reihe) >= 3 or d <= wahl0: break
                reihe.append(_frak(sitze_l))
        if len(reihe) < 3 or basis is None: return dict(sz)
        alle_f = set().union(*reihe)
        pf_ = {g: sum(r.get(g, 0) for r in reihe) / len(reihe) for g in alle_f}
        # Erwartete Sitze sind die jetzigen Sitze plus die Veränderung der Umfragen seit den ersten drei Umfragen nach der Wahl.
        # Zwischen den Wahlen zeigen die Umfragen die aufrichtige Wahl, am Wahltag stärken die Wähler die Bewerber um das Amt
        # (Wahl des Regierungschefs). Die große Partei steht deshalb in jeder Umfrage unter ihren Sitzen und die kleinen darüber,
        # ohne dass sich etwas bewegt hat. Wer Umfrage gegen Sitze rechnet, sieht einen Gewinn, den es am Wahltag nicht gibt.
        # Eine Fraktion, die es bei den ersten Umfragen noch nicht gab, rechnet mit der Umfrage selbst
        return {g: (max(0.0, sz.get(g, 0) + pf_[g] - basis[g]) if g in basis else pf_[g]) for g in alle_f}
    # Lager des Ministerpräsidenten in erwarteten Sitzen, dieselbe Rechnung mit den letzten drei öffentlichen Umfragen
    lager_erw = sum(n_ for f_, n_ in sz.items() if f_ == kopf or _V.LAGER.get((f_, kopf)))
    if basis is not None:
        l3 = nach_wahl_[-3:]; jetzt_ = {g: sum(r.get(g, 0) for r in l3) / 3 for g in set().union(*l3)}
        lager_erw = sum((max(0.0, sz.get(g, 0) + v - basis[g]) if g in basis else v) for g, v in jetzt_.items() if g == kopf or _V.LAGER.get((g, kopf)))
    for f, n in sz.items():
        if not n: continue
        if SP.fuehrt(f):   # ob er Neuwahlen will, entscheidet der Spieler
            out[f] = 0.0
            if f == kopf: s.anreiz_kopf_roh = 0.0
            continue
        tg = TG[_V.CH[f]["typ"]]
        im_lager = f == kopf or _V.LAGER.get((f, kopf))
        chance = (1.0 if lager_erw >= 61 else 0.5) if im_lager else 0.2
        pf = eigene(f); neu_s = pf.get(f, 0)
        from . import politiker as _POc
        if _POc.CHANCE_UMFRAGE: chance = _POc.chance_regieren(s, f, sitze_f={g: round(v, 1) for g, v in pf.items()})   # 242 b, mit den eigenen erwarteten Sitzen
        if f in koal and f != kopf: chance *= 0.5   # v337 (67) wer bricht, weiß nicht, ob man ihn danach noch nimmt (S)
        # v338 (Befund 101, Entscheidung vom 3. Dezember 2026) der Kopf hat am meisten zu verlieren, er rechnet wie ein brechender Partner nur mit der halben
        # Chance, danach wieder zu regieren und Ministerpräsident zu werden, außer seine Mehrheit wackelt ohnehin
        kopf_risiko = 0.5 if (f == kopf and (mehrheit if _A_NEU else fest) >= 61) else 1.0   # Punkt A, für den Kopf zählt die Mehrheit
        chance *= kopf_risiko
        gewinn = (neu_s - n) * 5 * tg[2] + neu_s / 61 * __import__("sys").modules["abgeleitet"].ges_gewicht() * chance * 5 * tg[1] + _wille(f, kopf) * chance   # Punkt D, Gesamtgewicht statt fest 20
        # Entscheidung F (Folgeauftrag zu v11). Ein Tolerierer rechnet mit Ämtern nach einer Neuwahl nur, wenn er dann auch eintreten
        # würde. Er hat den Eintritt in diese Regierung gerade abgelehnt, solange sich seine erwarteten Sitze nicht um mehr als einen
        # ändern, bleibt es dabei (Ü, ohne die Bildung nach der Neuwahl durchzurechnen)
        ist_tol = f in (s.regierung.get("tolerierer") or ())
        if ist_tol and abs(neu_s - n) <= 1 and "tol_aemter" not in _MIb_aus(): gewinn = (neu_s - n) * 5 * tg[2]
        # v338 (Lücke 32) für Kandidaten die Chance auf das Amt des Ministerpräsidenten mal 50, beim Egoisten dreifach.
        # Kandidat ist, wer in seiner eigenen Umfrage die größte Fraktion seines Lagers stellt (Ü), Chance wie oben
        lager_f = [g for g in pf if g == f or _V.LAGER.get((f, g))]
        if lager_f and max(lager_f, key=lambda g: pf.get(g, 0)) == f and neu_s > 0 and not (ist_tol and abs(neu_s - n) <= 1 and "tol_aemter" not in _MIb_aus()):
            lp = sum(pf.get(g, 0) for g in lager_f)
            _ch_amt = _POc.chance_kandidat(s, f, {g: round(v, 1) for g, v in pf.items()}) if (_POc.CHANCE_UMFRAGE and f in _V.F) else (1.0 if lp >= 61 else 0.3)   # 242 b
            gewinn += _ch_amt * kopf_risiko * 50 * (3 if _V.CH[f]["typ"] == "Egoist" else tg[1])
        verlust = 0.0
        if f in koal:
            verlust = sum(GEWICHT_R[r] for r, h in halter.items() if h == f) * 5 * tg[1] + _wille(f, kopf)
            # Zu Entscheidung AG (Doc-Änderung 135, Entscheidung offen). Der Verlust zählt nach denselben Werten wie in der Verhandlung,
            # also mit dem eigenen Wert der Ressorts nach dem Wunsch der Partei. Sonst war dem Partner sein Ressort beim Eintritt viel
            # wert und beim Bruch nichts, das Jüdische Heim verließ die Regierung 2015 wegen einer einzelnen Umfrage. Vorbild November
            # 2018, Bennett drohte und blieb. Schalter KT_AUS=verlust_wunsch
            if f != kopf and "verlust_wunsch" not in _W._os_aus(): verlust += _V.ressort_eigenwert(f, [r for r, h in halter.items() if h == f]) * tg[1]
            if f == kopf: verlust += 50 * (3 if _V.CH[f]["typ"] == "Egoist" else tg[1])
            rot_ = getattr(s, "rotation", None)
            if rot_ and rot_.get("zweiter") == f and f != kopf: verlust += 4 * 5 * tg[1]   # v338 (Lücke 202) Posten des Wechsel-Ministerpräsidenten
            if f != kopf and BASIS_DRUCK: gewinn += BASIS_DRUCK * min(1.0, seit_wahl / SCHONZEIT) * max(0.0, 50.0 - basis_laune(f)) * tg[2]   # 332, nach einer Wahl haben die Wähler erst Geduld
            if mehrheit < 61: verlust = 0.0
            elif f == kopf and fest < 61 and not _A_NEU: verlust *= 0.5   # Punkt A, für den Kopf nicht mehr
        # v338 (Befund 119, Entscheidung vom 4. Dezember 2026) der Ministerpräsident will Neuwahlen nur, wenn er keine Mehrheit mehr hat.
        # Er hat am meisten zu verlieren, auch gute Umfragen und unzufriedene Partner ändern daran nichts
        # v338 (Befund 124, Entscheidung 4.12.) ohne Mehrheit sucht er zuerst neue Partner, erst nach 12 Wochen erfolgloser
        # Nachverhandlung will er Neuwahlen (S)
        seit_ = s.regierung.get("minderheit_seit") or s.datum
        if f == kopf: s.anreiz_kopf_roh = (gewinn - verlust) * rest   # ohne die Deckelung, für V b zweiter Teil in wuerde_sprengen
        # 186 (CO b, Entscheidung von Pascal vom 8. Dezember 2026, Ausnahme zur Entscheidung vom 4. Dezember). Der Ministerpräsident
        # will Neuwahlen, wenn seine Koalition höchstens 62 Sitze hat, die Erweiterung gescheitert ist und die Umfragen seinem Lager
        # eine breitere Mehrheit versprechen. Derselbe Wert wie bei CN (5 je Sitz, den das Lager in den Umfragen über der Koalition
        # liegt, höchstens für 6). Der Wert gilt für die nächste Wahlperiode und schrumpft deshalb nicht mit der Restzeit, der
        # Verlust schon. Im ersten Jahr überwiegt der Verlust, im letzten nicht mehr. Schalter KT_AUS=neuwahl_breiter
        if f == kopf and mehrheit >= 61 and "neuwahl_breiter" not in _MIb_aus():
            ks_ = sum(sz.get(x, 0) for x in koal)
            if ks_ <= 62 and s.regierung.get("erw_gescheitert") and lager_erw > ks_ and not s.regierung.get("minderheit") and (not _A_NEU or _austritt_frei(s)):
                # Punkt A, der Wert der breiteren Mehrheit kommt zum gedeckelten Anreiz hinzu und ersetzt den Deckel nicht
                _roh = (gewinn - verlust) * rest
                out[f] = (min(0.0, _roh) if _A_NEU else _roh) + _V.MINDERHEIT_KOSTEN * min(ERW_SITZE, lager_erw - ks_)
                s.anreiz_breiter = out[f]; continue
        if f == kopf and (mehrheit >= 61 or (s.datum - seit_).days < 84): out[f] = min(0.0, (gewinn - verlust) * rest); continue
        out[f] = (gewinn - verlust) * rest
    # 307 (Bericht v38, Punkt 3). Doc Wissen „Gibt es noch keine sechs Umfragen seit der Wahl, rechnet sie mit ihren jetzigen Sitzen und
    # wartet so von selbst“. Mit den jetzigen Sitzen allein wartete der Kandidat nicht, seine Chance auf das Amt (+50) und die erwarteten
    # Ämter hängen nicht an der Veränderung der Sitze. Die Zionistische Union trat 2015 in der Woche ihres Eintritts aus und erzwang die
    # zweite Wahl 2015. Bis zur sechsten Umfrage seit der Wahl gibt es deshalb keinen positiven Anreiz. Schalter KT_AUS=anreiz_warten
    # Nur bei der wirklichen Entscheidung jede Woche (warten=True). Die Rechnungen vorab, ob jemand eine neue Regierung gleich wieder
    # sprengen würde (Entscheidung B) und ob der Erste die Rotation hält, rechnen mit dem Anreiz nach dem Warten, wie er später gilt
    # 243 (Pascal, 31. Dezember 2026) Ab der zweiten Neuwahl in zwei Jahren kostet sie den Schuldigen Wähler, damit rechnet jeder. Hat die
    # Regierung keine Mehrheit mehr, ist das ein guter Grund, vor dem Eintritt in eine neue Regierung nicht
    preis = 0.0 if warten and mehrheit < 61 else NS.PREIS * NS.stufe(s)
    if preis: out = {f_: a_ - preis for f_, a_ in out.items()}
    if warten and basis is None and ANREIZ_WARTEN: out = {f_: min(0.0, a_) for f_, a_ in out.items()}
    return out

def _aufloesung(s, von):
    """v337 (H) Auflösung vor dem Wechsel, der Zweite wird Ministerpräsident bis zur Wahl, außer die Auflösung kommt von ihm."""
    rot = getattr(s, "rotation", None)
    if rot and not rot.get("getauscht") and von != rot["zweiter"] and rot["zweiter"] in s.regierung["koalition"]:
        k = s.regierung["koalition"]; s.regierung["koalition"] = (rot["zweiter"],) + tuple(x for x in k if x != rot["zweiter"])
        s.regierung["kopf"] = rot["zweiter"]; s.rotation = None
        s.melde(f"{rot['zweiter']} wird bis zur Wahl Ministerpräsident")

def wer_bleibt(s, q, fragen=True):
    """151 Verlässt die Fraktion q die Koalition, entscheidet jede andere Partei in ihr selbst. Sie bleibt, wenn sich die Regierung für sie
    allein weiter lohnt, dieselbe Rechnung wie bei der Regierungsbildung. Spieler werden gefragt."""
    from . import regierung as RG, finanzen as FI
    ps = [p for p in _V.MITGLIEDER.get(q) or [] if p != _V.HAUPT.get(q)]; koal = tuple(s.regierung["koalition"]); T = tuple(s.regierung.get("tolerierer") or ())
    if not ps or q not in koal or q == koal[0]: return []
    psz = getattr(s, "sitze_parteien", None) or FI.partei_sitze(s); halter = {r: h for r, h in (s.regierung.get("ressorts") or {}).items() if h}; out = []
    for p in ps:
        if round(psz.get(p, 0)) <= 0: continue
        if SP.ist(p):
            if fragen and SP.frage_jetzt(p, "mitgehen", "Koalition", {"fraktion": q, "kopf": koal[0], "koalition": koal}, ["bleiben", "mitgehen"])[0] == "bleiben": out.append(p)
        elif p in _V.D["CHEFS"]:
            with RG.mit_regeln():
                if _V._mitglied_wert(q, p, koal[0], koal, T, halter, None) >= 0: out.append(p)
    return out
def _trennen_und_bleiben(s, q, sz):
    from . import listenereignis as LE, finanzen as FI
    for p in wer_bleibt(s, q):
        L = next((L for L, g in LE.FRAKTION_DER_LISTE.items() if g == q and s.sitze.get(L)), None); je = s.regierung.get("ressort_partei") or {}
        if not L or not LE.fraktion_verlassen(s, p, L, q, getattr(s, "sitze_parteien", None) or FI.partei_sitze(s), aufloesen=True): continue
        LE.von_der_liste(s, [p]); fp = LE.FRAKTION_DER_PARTEI[p]; n = sitze_f(s).get(fp, 0); sz[fp] = n; sz[q] = sz.get(q, 0) - n
        s.regierung["koalition"] = tuple(s.regierung["koalition"]) + (fp,); s.zufrieden[fp] = s.zufrieden.get(q, 60.0); s.runden[fp] = s.runden.get(q, 0)
        for r, h in (s.regierung.get("ressorts") or {}).items():
            if h == q and je.get(r) == p: s.regierung["ressorts"][r] = fp
        s.melde(f"{p} bleibt in der Regierung und verlässt die gemeinsame Fraktion {q}")

def austreten(s, q, sz, text, treu=None):
    """Ein Partner verlässt die Koalition von sich aus. treu sind die Partner, die bleiben wollten, dann zählt es als Bruch."""
    if "bleiber" not in _W._os_aus(): _trennen_und_bleiben(s, q, sz)
    s.regierung_vorfall = {"art": "austritt", "wer": q, "tag": s.datum}   # 171
    koal = tuple(s.regierung["koalition"]); s.regierung["koalition"] = tuple(x for x in koal if x != q); s.zufrieden.pop(q, None)
    from . import verhindern as _VH; _VH.austritt(s, q, koal, sz)   # 316
    s.austritt_legislatur = _wahl0(s)   # Punkt A, ein Partner ist von sich aus gegangen
    s.melde(text); ressorts_neu(s, q, sz)   # v338 (Lücke 120)
    if treu is not None: _bruch_folgen(s, q, treu)
    _AN.verlaesst(s, q, treu is None)   # 69
    from . import politiker as _PO; _PO.aemter(s)

def ohne_mehrheit_pruefen(s, sz, wahlpause):
    """Hat die Koalition nach einem Austritt keine Mehrheit mehr, folgt die Nachverhandlung (v338 Abweichung 31). True, wenn eine neue Regierung steht."""
    if sum(sz[x] for x in s.regierung["koalition"]) < 61 and not wahlpause:
        s.melde("Koalition ohne Mehrheit"); s.regierung["minderheit"] = True
        if SP.MENSCHEN: s.regierung.setdefault("minderheit_seit", s.datum)
        return misstrauen_pruefen(s)
    return False

def rauswerfen(s, q, sz):
    """Der Ministerpräsident entlässt einen Partner. Folgen wie im Doc (Rauswurf), gebrochene Zusage und Groll des Chefs."""
    koal = s.regierung["koalition"]; s.regierung_vorfall = {"art": "rauswurf", "wer": q, "durch": koal[0], "tag": s.datum}   # 171
    s.regierung["koalition"] = tuple(x for x in koal if x != q); s.zufrieden.pop(q, None)
    ressorts_neu(s, q, sz)
    _AN.rauswurf(s, q, koal[0])   # 69
    s.melde(f"{koal[0]} wirft {q} aus der Regierung"); koal = s.regierung["koalition"]
    from . import gedaechtnis; gedaechtnis.bruch(s, koal[0], [q])   # Rauswurf zählt als gebrochene Zusage (Doc)
    from . import politiker as _PO
    cq, ck = _PO.chef(s, _V.HAUPT.get(q)), _PO.chef(s, _V.HAUPT.get(koal[0]))
    if cq and ck: _PO.groll_person(cq, ck["name"], 50 * _PO.UEBERG[cq["typ"]] * _PO.ANTF[cq["anteil"]])   # v338 (Lücke 57) Groll des Chefs +50
    _PO.aemter(s)

def misstrauen_pruefen(s):
    """misstrauen mit Spielern. Wer als Spieler die Opposition führt, versucht die Alternativregierung selbst (Aktion misstrauensvotum),
    dann läuft hier nur die Nachverhandlung des Ministerpräsidenten."""
    if SP.MENSCHEN:
        koal = s.regierung["koalition"]; sz = sitze_f(s); tol = s.regierung.get("tolerierer") or ()
        opp = [f for f in _V.F if f not in koal and sz.get(f, 0) and f not in tol]
        if opp and SP.fuehrt(max(opp, key=lambda f: sz[f])) and sum(sz.get(x, 0) for x in koal) < 61: return bool(nachverhandlung(s))
    return misstrauen(s)

def aufloesen(s, von, wie, sz=None, dafuer=()):
    """Die Knesset löst sich auf, Wahl 18 Wochen später. wie ist gesetz (61 Stimmen) oder amt (Ministerpräsident)."""
    from .spiel import neuwahl
    NS.aufgeloest(s, von, dafuer, sz or sitze_f(s))   # 243
    _AN.aufgeloest(s, von)   # 69
    if wie == "gesetz":
        s.melde(f"{von} bringt das Auflösungsgesetz ein")
        from . import verhindern as _VH; _VH.austritt(s, von, tuple(s.regierung.get("koalition") or ()), {x: (0 if x == von else sz.get(x, 0)) for x in sz})   # 316
    else: s.melde(f"{von} löst die Knesset auf")
    _aufloesung(s, von); neuwahl(s)

def aufloesung_spieler(s, wollen, sz):
    """Fehlen einem Auflösungsgesetz der Computerparteien nur noch Stimmen von Spielern, werden sie gefragt, höchstens alle 26 Wochen (S,
    Vorschlag)."""
    n = sum(sz[f] for f in wollen); out = []
    m = sorted([f for f in sz if sz[f] and SP.fuehrt(f)], key=lambda f: -sz[f])
    if n >= 61 or n + sum(sz[f] for f in m) < 61: return out
    for f in m:
        p = SP.fuehrt(f); bis = s.__dict__.setdefault("aufloesung_nein", {})
        if n >= 61 or bis.get(p, s.datum) > s.datum: continue
        if SP.frage_jetzt(p, "aufloesung", "Neuwahl", {"von": wollen, "stimmen": n, "fehlen": 61 - n, "schuld": NS.stufe(s) if sum(sz.get(x, 0) for x in s.regierung["koalition"]) >= 61 else -1}, ["dafuer", "dagegen"])[0] == "dafuer": out.append(f); n += sz[f]
        else: bis[p] = s.datum + datetime.timedelta(weeks=26)
    return out if n >= 61 else []

def _bruch_folgen(s, brecher, treu):
    from . import gedaechtnis, milieus, land as LD
    import sys
    A = sys.modules["abgeleitet"]
    gedaechtnis.bruch(s, brecher, treu)
    # v337 (67) Chef gegen Chef, +30 Groll des Chefs der Regierungspartei gegen den Chef des Brechers (S, Entscheidung vom 3. Dezember 2026)
    from . import politiker as PO
    kopf = s.regierung["koalition"][0]
    ck = PO.chef(s, _V.HAUPT[kopf]); cb = PO.chef(s, _V.HAUPT[brecher])
    if ck and cb: PO.groll_person(ck, cb["name"], 30 * PO.UEBERG[ck["typ"]] * PO.ANTF[ck["anteil"]])   # v338 (Lücke 230)
    L = milieus.laune(s)
    for m in A.ZIEL.get(_V.HAUPT[brecher], []):
        lm = sum(L.get((m, a), 0.0) for a in ("prag", "prinz", "kompr")) / 3
        w = min(7.5, abs(lm) / 4)   # (S) Wähler, die die Regierung mochten, ärgern sich, unzufriedene freuen sich
        if w >= 0.5: (LD.aerger if lm > 0 else LD.freude)(s, m, w, brecher)
    s.melde(f"{brecher} lässt die Regierung platzen")

def erweiterung(s):
    """Erweiterung bei knapper Mehrheit (Folgeauftrag zu v9, Punkt 3, Werte S, Vorbild Mai 2016). Eine Regierung mit Mehrheit, die an
    einzelnen Abgeordneten oder an einem unzufriedenen Partner hängt, versucht, sich zu verbreitern, mit dem Verfahren der
    Nachverhandlung (Angebot sind Ressorts und ein Koalitionsgesetz, Summen, verdeckter Wert, Gegenangebot), auch an Parteien des
    anderen Lagers, je Versuch eine Partei. Knapp heißt, die Koalition hat höchstens 62 Sitze, oder ein Partner, ohne den die Mehrheit
    fehlt, ist unzufrieden (Stufe 3 oder schlechter). Ein Versuch alle 26 Wochen. Scheitert er nach ernsthaften Gesprächen, folgt der
    nächste mit der nächstbesten Partei nach 2 Wochen. Die Ressorts der Neuen gehen in der Reihenfolge der Nachverhandlung ab, wer
    eines verliert, zählt es als gebrochene Zusage. Nicht in den 16 Wochen vor einer Wahl."""
    from . import waehler as _Wk
    if "erweiterung" in _Wk._os_aus() or SP.fuehrt((s.regierung.get("koalition") or (None,))[0]): return   # der Spieler erweitert selbst (Aktion koalition_erweitern)
    koal = tuple(s.regierung.get("koalition") or ())
    # Berichtigung (8. Dezember 2026, als Frage CU vorgelegt). Wer dieser Regierung schon angehört hat und gegangen ist oder
    # hinausgeworfen wurde, wird bei der Erweiterung nicht wieder gefragt. Gemessen v178, Lauf 0, der Likud wirft Yisrael Beiteinu
    # am 24. Dezember 2018 hinaus und nimmt die Partei am 31. Dezember über die Erweiterung wieder auf, im Februar und Juli 2019
    # noch einmal. Schalter KT_AUS=erw_sperre
    s.regierung.setdefault("alle_partner", set()).update(koal)
    if not koal or s.regierung.get("minderheit") or s.regierung.get("tolerierer"): return
    t = s.termine.get("knesset")
    # 240 Erweiterung und neue Gesetze enden mit dem Wahlkampf am Stichtag (14 Wochen), vorher am Ereignis Listen (16 Wochen)
    from . import politiker as _POk
    if t is not None and s.datum >= t - datetime.timedelta(weeks=(16 if _POk._LISTEN_ALT else _POk.STICHTAG_WOCHEN)): return
    if s.datum < getattr(s, "erw_naechster", s.datum): return
    if s.datum < s.regierung.get("ab", s.datum) + datetime.timedelta(weeks=26): return   # der erste Versuch ein halbes Jahr nach Amtsantritt
    sz = sitze_f(s); ks = sum(sz.get(x, 0) for x in koal)
    if ks < 61: return
    wackelt = any(ks - sz.get(x, 0) < 61 and x in getattr(s, "zufrieden", {}) and stufe(s.zufrieden[x], _V.CH[x]["typ"]) >= 3 for x in koal[1:])
    if ks > 62 and not wackelt: return
    s.__dict__.setdefault("erw_log", []).append((s.datum.isoformat(), ks))
    r = nachverhandlung(s, erweitern=True)
    s.erw_naechster = s.datum + datetime.timedelta(weeks=2 if r == "ernst" else 26)
    # 186 (CO b). Die gescheiterte Erweiterung merkt sich die Regierung, sie zählt im Neuwahlanreiz des Ministerpräsidenten
    if r is not True: s.regierung["erw_gescheitert"] = s.datum
    else: s.regierung.pop("erw_gescheitert", None)

def _MIb_aus():
    from . import waehler as _Wa; return _Wa._os_aus()
ERW_RANG = "erw_rang" not in (os.environ.get("KT_AUS") or "").split(",")   # 366 (FCL, Pascal 18. Dezember 2026, Standard, Messschalter KT_AUS=erw_rang)
ERW_SITZE = float(os.environ.get("KT_ERW_SITZE", "6"))   # (S) Entscheidung CN, so viele Sitze des Neuen zählen für den Regierungschef
_DBG_ERW = bool(os.environ.get("KT_DBG_ERW"))
ERW_VERGLEICH = "erw_vergleich" not in os.environ.get("KT_AUS", "").split(",")   # 310
NV_VERGLEICH = "nv_vergleich" not in os.environ.get("KT_AUS", "").split(",")   # 304 (FAN 1), Standard seit Bericht v38, KT_AUS=nv_vergleich für den alten Stand
NV_MITGLIEDER = "nv_mitglieder" not in os.environ.get("KT_AUS", "").split(",")   # 312
NV_MITGL_GESETZ = "nv_mitglieder_gesetz" in os.environ.get("KT_AN", "").split(",")   # Nachtrag 1 zu v64, Messschalter
def _mitgl_summen(V, f, kopf, c, halter, gesetz):
    """312. Summen der weiteren Mitglieder einer gemeinsamen Fraktion, je mit den Daten des Mitglieds (vtest.als_mitglied)."""
    out = []
    for p_ in (V.MITGLIEDER.get(f) or [])[1:]:
        if p_ not in V.D["CHEFS"]: continue
        try:
            with V.als_mitglied(f, p_): out.append((p_, V.summe(f, kopf, c, halter, gesetz)[0]))
        except Exception: pass
    return out

def eintritt_mitglieder(s, c, neu, halter, gesetz, pool, boden, hv, fragen=None):
    """488 Wie bei der Regierungsbildung (472) auch bei Erweiterung und Nachverhandlung. Hat die neue Fraktion zugesagt, prüft jede kleinere
    Partei darin die Koalition für sich. Unter −15 nennt sie einen Preis, das Koalitionsgesetz oder ein Ressort, höchstens zwei
    Zugeständnisse. Zahlt der Verhandler nicht, geht sie allein in die Opposition, oder die Verhandlung scheitert, wenn es ohne sie nicht
    reicht. pool sind die Ressorts in der Reihenfolge, in der sie abgegeben werden, boden(halter, gesetz) sagt, ob der Verhandler und die
    anderen dabei bleiben, fragen(p, f, Forderung, reicht ohne, Sitze) die Antwort eines Spielers. Gibt (Ressorts, Gesetz, wer etwas verliert,
    bezahlt, geht, scheitert an) zurück."""
    V = _V; kopf = c[0]; koal = tuple(s.regierung["koalition"]); sz = sitze_f(s); ges = sum(sz.get(x, 0) for x in c); verl = set(); bez = []; weg = []; pool = list(pool)
    wert = lambda f, p, h, g: V._mitglied_wert(f, p, kopf, c, (), h, g)
    for f in neu:
        if SP.fuehrt(f): continue
        for p in V._mitglieder(f):
            if wert(f, p, halter, gesetz) >= -15: continue
            with V.als_mitglied(f, p): wunsch = [r for r in V.wichtig(f)[:3] if r in pool]; prio = V.prioritaeten(p)[:1]
            h, g, art = dict(halter), gesetz, []
            for _ in range(2):
                moegl = [("gesetz", prio[0], h, (f, prio[0]))] if prio and (g is None or g[0] == f) and g != (f, prio[0]) else []
                moegl += [("ressort", r, dict(h, **{r: f}), g) for r in wunsch + [r for r in pool if r not in wunsch] if h.get(r) != f]
                moegl = [(wert(f, p, m[2], m[3]),) + m for m in moegl if boden(m[2], m[3])]; jetzt = wert(f, p, h, g)
                best = max((m for m in moegl if m[0] > jetzt), key=lambda m: m[0], default=None)
                if best is None: break
                h, g = best[3], best[4]; art.append((best[1], best[2]))
                if best[0] >= 0: break
            n = V.mitglied_sitze(p); reicht = ges - n >= 61; preis = bool(art) and wert(f, p, h, g) >= 0
            if preis and fragen: preis = fragen(p, f, {"ressorts": [w for a, w in art if a == "ressort"], **{"gesetz": w for a, w in art if a == "gesetz"}}, reicht, n)
            if preis:
                verl |= {halter[r] for a, r in art if a == "ressort" and halter.get(r) in koal[1:]}; halter, gesetz = h, g; bez.append((f, p, art)); continue
            if wert(f, p, halter, gesetz) >= -15 - V.TRENN: continue   # 49
            if not reicht: return halter, gesetz, verl, bez, weg, p
            ges -= n; weg.append((f, p))
    return halter, gesetz, verl, bez, weg, None
def ressorts_merken(s, bez):
    """49. Ein ausgehandeltes Ressort geht an die Partei, die es verlangt hat."""
    for _, p, art in bez:
        for a, w in art:
            if a == "ressort": s.regierung.setdefault("ressort_partei", {})[w] = p

def allein_bereit(s, f, kopf, c, halter, gesetz, ja):
    """49. Lehnt die Fraktion ab, will eine Partei darin die Koalition aber so sehr, dass sie den Verlust der Fraktion hinnimmt, verlässt sie
    die Fraktion und verhandelt selbst. Nur wenn die Regierung mit ihr eine Mehrheit hat."""
    from . import listenereignis as LE
    sz = sitze_f(s); ks = sum(sz.get(x, 0) for x in s.regierung["koalition"])
    for p, x in _mitgl_summen(_V, f, kopf, c, halter, gesetz):
        L = next((L for L, g in LE.FRAKTION_DER_LISTE.items() if g == f and s.sitze.get(L)), None)
        sp = getattr(s, "sitze_parteien", None) or {}
        if SP.ist(p) or not L or x < ja + _V.TRENN or ks + _V.mitglied_sitze(p) < 61: continue
        if LE.fraktion_verlassen(s, p, L, f, sp, will=True): return True
    return False

def eintritt_folgen(s, bez, weg):
    """Meldungen und Kündigungen dazu, dieselben wie nach der Regierungsbildung."""
    from . import listenereignis as LE
    ressorts_merken(s, bez)
    for f, p, art in bez:
        s.melde(f"{p} lässt sich den Eintritt in die Regierung bezahlen, " + " und ".join(("Gesetz " if a == "gesetz" else "Ressort ") + w for a, w in art)); s.__dict__.setdefault("preis_log", []).append((s.datum.isoformat(), f, p, [list(x) for x in art]))
    for f, p in weg:
        L = next((L for L, g in LE.FRAKTION_DER_LISTE.items() if g == f and s.sitze.get(L)), None)
        if L and LE.fraktion_verlassen(s, p, L, f, s.sitze_parteien, opposition=True): s.__dict__.setdefault("kuendigung_log", []).append((s.datum.isoformat(), f, p))

def nv_verdeckt(s, kopf):
    """Verdeckter Wert je Partner in der Nachverhandlung, ein halbes Jahr der aus der Regierungsbildung, dann neu gewürfelt."""
    V = _V; vd = getattr(s, "verdeckt_regierung", None); fest = dict(vd[1]) if (vd and s.datum < vd[0] + datetime.timedelta(days=182)) else {}
    def hv(f):
        k3 = (f, kopf, V.CH[f].get("name"))
        if k3 not in fest: fest[k3] = 0.5 * (s.zufall.uniform(-10, 10) + s.zufall.uniform(-10, 10)); V.VERDECKT_NEU[k3] = fest[k3]
        return fest[k3]
    return hv

def ausgleich_ressort(s, kopf):
    """52. Das Ressort, das der Regierungschef als Ausgleich hergeben kann. Sein wichtigstes und mindestens eines dazu behält er."""
    wichtig = _V.wichtig(kopf)[0] if kopf in _V.F else None
    eigene = [r for r, h in (s.regierung.get("ressorts") or {}).items() if h == kopf and r != wichtig]
    if len(eigene) < 2: return None
    return min(eigene, key=lambda r: _V.WR[kopf][1].get(r, 0.0) if kopf in _V.WR else 0.0)

def ausgleich(s, q, kopf):
    r = ausgleich_ressort(s, kopf)
    if not r: return
    s.regierung["ressorts"][r] = q; s.regierung.get("ressort_partei", {}).pop(r, None)
    s.melde(f"{q} bekommt als Ausgleich das Ressort {r}")
    from . import politiker as PO; PO.aemter(s)

def ressort_genommen(s, q, kopf):
    """52. Wer ein Ressort abgeben muss, dessen Leute nehmen es dem Regierungschef übel. Geht er deshalb, ist es kein Bruch durch ihn."""
    from . import politiker as PO
    ck = PO.chef(s, _V.HAUPT.get(kopf))
    for m in _V.MITGLIEDER.get(q, [_V.HAUPT.get(q)]):
        c_ = PO.chef(s, m)
        if c_ and ck and c_ is not ck: PO.groll_person(c_, ck["name"], 30)
    p = SP.fuehrt(q)
    if not p: ausgleich(s, q, kopf)
    if p: SP.frage_spaeter(s, p, "ressort_genommen", "Kabinett", {"kopf": kopf}, ["bleiben", "gehen"] + (["ausgleich"] if ausgleich_ressort(s, kopf) else []), standard="bleiben", wochen=4, schluessel=f"rg{s.datum.isoformat()}", intern={"f": q})

def beilegen(s, c):
    """64. Wer wieder gemeinsam regiert, hat den Bruch beigelegt. Der Groll der Chefs untereinander fällt unter die Sperre."""
    from . import politiker as PO
    chefs = [x for x in (PO.chef(s, _V.HAUPT.get(f)) for f in c) if x]
    for a in chefs:
        for b in chefs:
            if a is not b and a["groll_person"].get(b["name"], 0.0) > 20: a["groll_person"][b["name"]] = 20.0

def nv_vollziehen(s, c, neu, halter, gesetz, sums, verl, erweitern):
    """Die Nachverhandlung oder Erweiterung ist gelungen, für Computer und Spieler dieselben Folgen."""
    kopf = s.regierung["koalition"][0]
    from . import milieus as _MIg
    for f in neu: _MIg.eintritt(s, f, tuple(x for x in c if x != f))   # Kosten des Eintritts bei Gruppen und Bindung
    from . import politiker as _POa
    for f in neu: _POa.beitritt_anliegen(s, f, halter, gesetz if isinstance(gesetz, tuple) else None)   # FJ, nur mit KT_AN=anliegen_beitritt
    # Erfolg, die neuen Partner kommen dazu, die Ressorts wechseln, Verlierer zählen es wie eine gebrochene Zusage
    from . import gedaechtnis
    s.regierung["koalition"] = c; s.regierung["ressorts"] = {r: h for r, h in halter.items()}
    s.regierung["minderheit"] = False; s.regierung.pop("frei_versuche", None)
    tol_ = tuple(x for x in s.regierung.get("tolerierer") or () if x not in c)   # 55 braucht es die Tolerierer noch
    if tol_ and sum(sitze_f(s).get(x, 0) for x in c) >= 61:
        s.melde(f"Die Regierung braucht {', '.join(tol_)} nicht mehr zur Tolerierung"); tol_ = ()
    s.regierung["tolerierer"] = tol_
    if tol_: s.regierung["minderheit"] = True
    for f in neu:
        s.runden.setdefault(f, 0)
        if not SP.fuehrt(f): s.zufrieden[f] = max(40.0, min(90.0, 60 + sums[f] / 2))
    for q in sorted(verl):
        if q in s.zufrieden: s.zufrieden[q] = max(0.0, s.zufrieden[q] - 30)
        gedaechtnis.bruch(s, kopf, [q])
        ressort_genommen(s, q, kopf)   # 52
    if gesetz and gesetz[1] in GZ.A.G:
        neu_kg = {"fuer": gesetz[0], "gesetz": gesetz[1], "frist": s.datum + datetime.timedelta(days=365)}
        if s.regierung.get("kgesetz"): s.regierung.setdefault("kgesetz_warten", []).append(neu_kg)   # ein weiteres, nicht statt
        else: s.regierung["kgesetz"] = neu_kg
    s.melde(("Erweiterung, Regierung " if erweitern else "Nachverhandlung, Regierung ") + "+".join(c))
    if gesetz and gesetz[1] in GZ.A.G: s.melde(f"{gesetz[0]} bekommt das Koalitionsgesetz {gesetz[1]}, alle Partner sind informiert")   # 52
    _freie_an_groesste(s, sitze_f(s), [r for r in GZ.A.RESSORTS if (s.regierung["ressorts"] or {}).get(r) is None])   # 45 keine leeren Ressorts
    beilegen(s, c)   # 64
    s.__dict__.setdefault("ressort_log", []).append((s.datum.isoformat(), "Erweiterung" if erweitern else "Nachverhandlung", tuple(c), tuple(neu), {r: h for r, h in halter.items()}))   # nur Messung
    from . import politiker; politiker.aemter(s)
    if getattr(s, "chroniken", None) is not None: s.chroniken["Regierungen"].append((s.datum.isoformat(), kopf, tuple(c)))

def nv_gescheitert(s, c, neu, ernst, erweitern):
    from . import milieus as _MIg
    for f in ernst: _MIg.gespraech(s, f, tuple(x for x in c if x != f))
    s.melde(("Erweiterung der Regierung um " if erweitern else "Nachverhandlung mit ") + "+".join(neu) + " scheitert" + (" nach ernsthaften Gesprächen" if ernst else ""))

def angebot_an_spieler(s, f, kopf, c, halter, gesetz, pool, erweitern):
    """Ein Angebot des Computers in der Nachverhandlung an die Partei eines Spielers. Er nimmt an, lehnt ab oder verlangt etwas, höchstens 2
    Runden. Gibt (angenommen, ernst, halter, gesetz, was abgegeben wurde) zurück."""
    V = _V; p = SP.fuehrt(f); verl = set(); koal = tuple(s.regierung["koalition"]); bescheid = None
    for runde in range(3):
        a, par = SP.frage_jetzt(p, "eintritt", "Erweiterung", {"kopf": kopf, "koalition": c, "ressorts": [r for r, h in halter.items() if h == f], "gesetz": gesetz,
                                "runde": runde + 1, "verteilung": halter, "bisher": dict(s.regierung.get("ressorts") or {}), "erweiterung": bool(erweitern), "frei": list(pool), "bescheid": bescheid}, ["annehmen", "ablehnen"] + (["gegenangebot"] if runde < 2 else []))
        if a == "annehmen": return True, True, halter, gesetz, verl
        if a == "ablehnen": return False, runde > 0, halter, gesetz, verl
        # Gegenangebot, der Ministerpräsident gibt nach, solange er nicht unter 0 fällt und kein alter Partner unter −15
        h2 = dict(halter); g2 = gesetz; r = par.get("ressort"); g = par.get("gesetz"); v2 = set(); mehr = [x for x in par.get("ressorts") or [] if h2.get(x) != f and x in pool]
        for x in mehr:   # 450 Paket
            if h2.get(x) in koal[1:]: v2.add(h2[x])
            h2[x] = f
        if r in pool:
            if h2.get(r) in koal[1:]: v2.add(h2[r])
            h2[r] = f
        elif par.get("gewicht") and pool:
            r = pool[0]
            if h2.get(r) in koal[1:]: v2.add(h2[r])
            h2[r] = f
        if g and g in GZ.A.G: g2 = (f, g)
        try: ok = V.summe(kopf, kopf, c, h2, g2)[0] >= 0 and all(V.summe(q, kopf, c, h2, g2)[0] >= -15 for q in koal[1:])
        except Exception: ok = False
        if ok:
            halter, gesetz = h2, g2; verl |= v2
            for x in {r, *mehr}:
                if x in pool: pool.remove(x)
        bescheid = "ja" if ok else "nein"
    return False, True, halter, gesetz, verl

def nachverhandlung(s, erweitern=False, ohne=None):
    """v338 (Abweichung 31, Doc Nachverhandlung) Hat die Koalition zu wenig Sitze, verhandelt der Ministerpräsident für die ganze
    Koalition mit Parteien außerhalb. Optionen sind die Koalition plus so wenige Parteien wie nötig, höchstens eine überzählig.
    Alte Partner stimmen nicht ab, rechnen ihre Summe aber neu, unter −15 wird die Option nicht versucht. Angebot sind Ressorts und
    ein neues Koalitionsgesetz, keine Rotation. Abgegeben werden zuerst die freien Ressorts, dann die der Partei des Ministerpräsidenten
    (ohne sein wichtigstes, außer ein harter Chef wird so einen Rivalen los, Ü ohne diese Ausnahme), dann der Partner mit den meisten
    Ressorts je Sitz, für ihn eine gebrochene Zusage. Ein Versuch alle 2 Wochen, eine gescheiterte Option erst wieder, wenn sich die
    Summen verbessert haben oder der verdeckte Wert neu ist (Ü nach 6 Monaten). Rückgabe True bei Erfolg."""
    import itertools as _it
    V = _V; koal = tuple(s.regierung["koalition"]); kopf = koal[0]; sz = sitze_f(s)
    if ohne is None and SP.fuehrt(kopf): return False   # der Spieler verhandelt selbst (Aktionen nachverhandeln und koalition_erweitern)
    if ohne is not None: koal = tuple(x for x in koal if x != ohne)   # Entscheidung AL, Probe ohne Folgen
    elif not erweitern:
        if s.datum < getattr(s, "nv_naechster", s.datum): return False
        s.nv_naechster = s.datum + datetime.timedelta(weeks=2)
    tol = set(s.regierung.get("tolerierer") or ())
    halter0 = {r: (h if h != ohne or ohne is None else None) for r, h in (s.regierung.get("ressorts") or {}).items()}
    for r in GZ.A.RESSORTS: halter0.setdefault(r, kopf)
    aussen = [f for f in V.F if f not in koal and sz.get(f, 0) and f not in tol and f != ohne]
    if erweitern and "erw_sperre" not in _MIb_aus(): aussen = [f for f in aussen if f not in (s.regierung.get("alle_partner") or ())]
    if ohne is None: aussen = [f for f in aussen if SP.fuehrt(f) or getattr(s, "neuwahl_gegangen", {}).get(f) != (kopf, _wahl0(s))]   # wer Neuwahlen erzwingen will, lässt sich nicht nach einer Woche zurückholen
    ks = sum(sz.get(x, 0) for x in koal)
    vd = getattr(s, "verdeckt_regierung", None); hv = nv_verdeckt(s, kopf)
    versucht = s.__dict__.setdefault("erw_versucht" if erweitern else "nv_versucht", {})
    def pool_fuer(c, neu):
        """Ressorts in der Reihenfolge, in der sie abgegeben werden."""
        frei = [r for r, h in halter0.items() if h is None or h not in koal]
        schutz = V.wichtig(kopf)[0] if kopf in V.F else None
        # Folgeauftrag zu v14, Punkt 3. Ausnahme aus dem Doc (Nachverhandlung), ein harter Chef gibt auch sein wichtigstes Ressort ab,
        # wenn er so einen Rivalen los wird. Hart ist der Egoist, Rivale wie bei der Vergabe (führt einen Flügel an oder hat 80 % vom
        # Politikerwert des Chefs und ist kein Loyalist). Vorbild Mai 2016, Verteidigung von Ya'alon an Lieberman. Schalter rivale_ressort
        if schutz and "rivale_ressort" not in _MIb_aus():
            from . import politiker as _POr
            ch_ = _POr.chef(s, V.HAUPT.get(kopf)); inh_ = next((q for q in s.politiker if q.get("amt") == schutz and q.get("partei") == V.HAUPT.get(kopf) and q.get("status") == "aktiv"), None)
            if ch_ and inh_ and inh_ is not ch_ and ch_["typ"] == "Egoist" and inh_["typ"] != "Loyalist" and (inh_.get("fluegel_anfuehrer") or _POr.pw(inh_) >= 0.8 * _POr.pw(ch_)): schutz = None
        pm = [r for r, h in halter0.items() if h == kopf and r != schutz and r not in frei]
        # Nachtrag 4, Punkt B (Paket kleine Ministerien, S). Der Ministerpräsident gibt von seinen Ressorts zuerst die ab, die ihm am
        # wenigsten wert sind (das Doc nennt keine Reihenfolge innerhalb seiner Ressorts). Vorbild 2016, Aliyah ging von Elkin (Likud) an
        # Landver (Yisrael Beiteinu). Ohne das Paket bleibt die Reihenfolge der Ressortliste
        if KLEINE_MIN_K and kopf in V.WR: pm.sort(key=lambda r: V.WR[kopf][1].get(r, 0.0))
        andere = sorted([x for x in koal[1:]], key=lambda x: -sum(1 for h in halter0.values() if h == x) / max(1, sz.get(x, 1)))
        rest = [r for x in andere for r, h in halter0.items() if h == x and r not in (V.BEDS.get(x) or [])]
        return frei + pm + rest
    beste = None; _CN = "erw_gesetz" not in _MIb_aus()
    for n in ((1,) if erweitern else (1, 2)):
        for neu in _it.combinations(aussen, n):
            c = koal + neu; ges = ks + sum(sz[x] for x in neu)
            if ges < 61 or (not erweitern and sum(1 for x in c if ges - sz.get(x, 0) >= 61) > 1): continue
            alt_v = versucht.get(c)
            pool = pool_fuer(c, neu); halter = dict(halter0); verl = set()
            for f in neu:
                wunsch = [r for r in V.wichtig(f) if r in pool] if f in V.F else []
                erw = max(1, round(sz[f] / ges * 10)) if not KLEINE_MIN_K else None
                if erw is None:   # Nachtrag 4, B1 b, Erwartung nach Gewicht (Gamson mit gewichteten Ressorts), Ressorts bis zum Anspruch
                    _ziel = sz[f] / ges * sum(GEWICHT_R.values()); _wl = (wunsch + [x for x in pool if x not in wunsch]); erw = 0; _gs = 0.0
                    for _r in _wl:
                        if _gs >= _ziel - 0.25: break
                        _gs += GEWICHT_R.get(_r, 1); erw += 1
                    erw = max(1, erw)
                for r in (wunsch + [x for x in pool if x not in wunsch])[:erw]:
                    if halter.get(r) in koal[1:]: verl.add(halter[r])
                    halter[r] = f; pool.remove(r)
            gesetz = (neu[0], V.PRIO[neu[0]][0]) if V.PRIO.get(neu[0]) else None
            try:
                if _CN:
                    # Entscheidung CN (Pascal, 8. Dezember 2026). Der Neue bekommt als Koalitionsgesetz seine höchste Priorität, die kein
                    # alter Partner ablehnen muss. Die alten Partner rechnen ihre Summe mit diesem Gesetz, unter −15 (oder gegen ein
                    # Kerninteresse) scheidet es aus, dann die nächste Priorität, zuletzt kein Gesetz. Schalter KT_AUS=erw_gesetz
                    gesetz = None
                    # 366 (FCL, von Pascal entschieden, Standard, Messschalter KT_AUS=erw_rang). Kommt keine der drei Prioritäten des Neuen in Frage, folgen die
                    # Kerninteressen seiner Zielmilieus, zu denen er eine Haltung hat, nach dem Gewicht des Gesetzes. Vorbild Mai 2016,
                    # Yisrael Beiteinu trat für Verteidigung und den Rentenzuschlag für Einwanderer ein (Doc, Prüfliste der Prioritäten)
                    _kand = list(V.PRIO.get(neu[0]) or [])
                    if ERW_RANG and neu[0] in V.HAUPT:
                        _h = V.HAUPT[neu[0]]
                        _kand += sorted([g2 for g2 in GZ.A.G if g2 not in _kand and GZ.A.haltung(_h, g2) != 0 and GZ.A.ki_eigen(_h, g2)], key=lambda g2: -GZ.A.gewicht_gesetz(_h, g2))
                    for g_ in _kand:
                        # 295 (Berichtigung nach dem Doc zu 182, Bericht v35). Das Gesetz scheidet auch aus, wenn es ein Kerninteresse eines
                        # alten Partners trifft (der Neue will es bewegen, der alte Partner mit diesem Kerninteresse nicht in diese Richtung). Im Code galt das nur über die Summe der Klientelparteien
                        # (−999), für alle anderen fehlte es. Schalter KT_AUS=erw_ki
                        if "erw_ki" not in _MIb_aus() and GZ.A.haltung(V.HAUPT[neu[0]], g_) != 0 and any(GZ.A.ki_eigen(V.HAUPT[q], g_) and GZ.A.haltung(V.HAUPT[q], g_) != GZ.A.haltung(V.HAUPT[neu[0]], g_) for q in koal if q in V.HAUPT): continue
                        if all(V.summe(q, kopf, c, halter, (neu[0], g_))[0] >= -15 for q in koal[1:]): gesetz = (neu[0], g_); break
                    alt_ok = gesetz is not None or all(V.summe(q, kopf, c, halter, None)[0] >= -15 for q in koal[1:])
                else: alt_ok = all(V.summe(q, kopf, c, halter, None)[0] >= -15 for q in koal[1:])
                # 312 (Folgeauftrag zu v40, Punkt 6 b, Berichtigung). Die Sondierung rechnet jede Partei einer gemeinsamen Fraktion
                # einzeln (--mitglieder, mark_ok), Nachverhandlung und Erweiterung rechneten nur mit dem Kopf der Liste. Doc Trennung,
                # ein Mitglied kann eine Koalition blockieren. Jetzt rechnet auch hier jedes Mitglied seine Summe neu, unter −15 keine
                # Option. Schalter KT_AUS=nv_mitglieder
                if alt_ok and NV_MITGLIEDER:
                    # Nachtrag 1 zu Folgeauftrag zu v64 (Messschalter KT_AN=nv_mitglieder_gesetz, Frage FED). Die Köpfe der alten Partner rechnen
                    # mit dem Koalitionsgesetz (CN, 366), die weiteren Mitglieder ihrer Fraktion rechneten ohne Gesetz. Mit dem Schalter rechnen
                    # beide mit demselben Angebot
                    alt_ok = all(sp_ >= -15 for q in koal[1:] for _, sp_ in _mitgl_summen(V, q, kopf, c, halter, gesetz if NV_MITGL_GESETZ else None))
                if not alt_ok: continue
                own = V.summe(kopf, kopf, c, halter, gesetz)[0]
                # 304 (FAN 1, Entscheidung von Pascal vom 13. Dezember 2026, Änderung am Doc, Schalter KT_AUS=nv_vergleich). Eine Minderheitsregierung mit Tolerierer
                # vergleicht die neue Mehrheit mit dem Weiterregieren als Minderheit (ihre Summe mit dem Tolerierer, mit den Kosten der
                # Minderheit nach 303) statt mit 0. Die Option zählt nur, wenn der Kopf mit ihr besser fährt
                if NV_VERGLEICH and tol and not erweitern:
                    try: own = min(own, own - V.summe(kopf, kopf, koal, halter0, None, tolq=tuple(tol))[0])
                    except Exception: pass
                # 310 (Folgeauftrag zu v38, Punkt 3 b, Berichtigung, die Prüfung aus 304 fehlte bei der Erweiterung). Die Erweiterung hat
                # immer eine Mehrheit, ihre Alternative ist das Weiterregieren mit der jetzigen Koalition, nicht die Neuwahl. Der Kopf
                # vergleicht die breitere Regierung mit seiner Summe in der jetzigen (der Wert der breiteren Mehrheit aus 182 kommt
                # danach dazu). Vorher zählte jede Summe über 0, der Likud prüfte 2015 die Erweiterung um die Vereinte Liste mit 36 gegen
                # 117 für das Weiterregieren (Lauf 1). Schalter KT_AUS=erw_vergleich
                if ERW_VERGLEICH and erweitern:
                    try: own = min(own, own - V.summe(kopf, kopf, koal, halter0, None)[0])
                    except Exception: pass
                # Entscheidung CN. Eine breitere Mehrheit hat für den Regierungschef einen eigenen Wert, solange seine Koalition
                # höchstens 62 Sitze hat. Je Sitz des Neuen so viel, wie ein fehlender Sitz die Minderheit kostet (5, Entscheidung V),
                # höchstens für 6 Sitze (S). Schalter KT_AUS=erw_wert
                if erweitern and ks <= 62 and "erw_wert" not in _MIb_aus(): own += V.MINDERHEIT_KOSTEN * min(ERW_SITZE, sum(sz[x] for x in neu))
                if _DBG_ERW:   # nur Ausgabe (Folgeauftrag zu v38, Punkt 3 b)
                    try: print("DBG-ERW", s.datum, "erweitern" if erweitern else "nv", "+".join(c), "own", round(own, 1), "jetzt", round(V.summe(kopf, kopf, koal, halter0, None, tolq=tuple(tol))[0], 1), "tol", sorted(tol), flush=True)
                    except Exception as _e: print("DBG-ERW fehler", repr(_e)[:80], flush=True)
                V.HALTER_OHNE[0] = dict(halter0) if "inhalt_unterschied" not in _MIb_aus() else None; V.HALTER_OHNE[1] = koal
                try: sums = {f: V.summe(f, kopf, c, halter, gesetz)[0] for f in neu}
                finally: V.HALTER_OHNE[0] = None
            except Exception: continue
            if ohne is None and alt_v and alt_v[0] == bool(vd and vd[0] == alt_v[2]) and all(sums[f] <= alt_v[1].get(f, -999) for f in neu): continue
            ch = 1.0
            for f in neu: ch *= 1 - V.dreieck_cdf(-15 - sums[f])
            w = max(own, 0.1) * ch
            if own >= 0 and (beste is None or w > beste[0]): beste = (w, c, neu, halter, gesetz, sums, verl, pool)
    if ohne is not None: return beste[0] if beste else None
    if not beste: return False
    _, c, neu, halter, gesetz, sums, verl, pool = beste
    _erw_w = V.MINDERHEIT_KOSTEN * min(ERW_SITZE, sum(sz[x] for x in neu)) if (erweitern and ks <= 62 and "erw_wert" not in _MIb_aus()) else 0.0
    ok = True; ernst_m = []
    for f in neu:
        if SP.fuehrt(f):
            ja_, ernst_, halter, gesetz, verl_ = angebot_an_spieler(s, f, kopf, c, halter, gesetz, pool, erweitern); verl |= verl_
            if not ja_:
                ok = False
                if ernst_: ernst_m.append(f)
            continue
        # 312, jedes Mitglied einer gemeinsamen Fraktion, die neu dazukommt, muss selbst ja sagen (Ja-Grenze seines Chefs)
        if NV_MITGLIEDER and not V.MITGLIED_PREIS and any(sp_ < (5 if (V.D["CHEFS"].get(p_) or {}).get("typ") == "Strippenzieher" else 0) for p_, sp_ in _mitgl_summen(V, f, kopf, c, halter, gesetz)):
            ok = False; continue
        v = sums[f] + hv(f); ja = 5 if V.CH[f]["typ"] == "Strippenzieher" else 0
        if v >= ja: continue
        if v >= ja - 15 and pool:   # Gegenangebot, ein weiteres Ressort aus derselben Reihenfolge
            r = pool.pop(0)
            if halter.get(r) in koal[1:]: verl.add(halter[r])
            halter[r] = f
            # 310, auch beim Gegenangebot zählt für den Kopf die breitere Regierung gegen das Weiterregieren
            _jetzt = 0.0
            if ERW_VERGLEICH and erweitern:
                try: _jetzt = max(0.0, V.summe(kopf, kopf, koal, halter0, None)[0])
                except Exception: _jetzt = 0.0
            if V.summe(kopf, kopf, c, halter, gesetz)[0] - _jetzt + _erw_w >= 0 and V.summe(f, kopf, c, halter, gesetz)[0] + hv(f) >= ja: continue
        ok = False
        if NV_MITGLIEDER: allein_bereit(s, f, kopf, c, halter, gesetz, ja)   # 49
    bez_m = weg_m = ()
    if ok and NV_MITGLIEDER and V.MITGLIED_PREIS:   # 488
        def _boden(h, g):
            j_ = 0.0
            if ERW_VERGLEICH and erweitern: j_ = max(0.0, V.summe(kopf, kopf, koal, halter0, None)[0])
            return V.summe(kopf, kopf, c, h, g)[0] - j_ + _erw_w >= 0 and all(SP.fuehrt(f) or V.summe(f, kopf, c, h, g)[0] + hv(f) >= (5 if V.CH[f]["typ"] == "Strippenzieher" else 0) for f in neu)
        halter, gesetz, verl_, bez_m, weg_m, an_ = eintritt_mitglieder(s, c, neu, halter, gesetz, pool, _boden, hv); verl |= verl_; ok = an_ is None
    if not ok:
        versucht[c] = (False, dict(sums), vd[0] if vd else None)
        # Ernsthafte Gespräche (die Partei lehnt nicht sofort ab, ihre Summe liegt im Bereich eines Gegenangebots) kosten einen Teil
        # dessen, was der Eintritt kosten würde (Folgeauftrag zu v9, Punkt 4)
        ernst = [f for f in neu if (f in ernst_m if SP.fuehrt(f) else sums[f] + hv(f) >= (5 if V.CH[f]["typ"] == "Strippenzieher" else 0) - 15)]
        nv_gescheitert(s, c, neu, ernst, erweitern)
        return "ernst" if (erweitern and ernst) else False
    eintritt_folgen(s, bez_m, weg_m)
    nv_vollziehen(s, c, neu, halter, gesetz, sums, verl, erweitern)
    return True

# 417 (Entscheidung von Pascal vom 24. Dezember 2026). Eine Alternativregierung ist auch möglich, wenn die Regierung ihre Mehrheit noch hat,
# aber ein Partner auf Stufe 3 (Blockade) steht. Gilt für Spieler und
# Computer gleich (Entscheidung von Pascal vom 25. Dezember 2026), aus mit KT_AUS=misstrauen_stufe3
MISSTRAUEN_STUFE3 = "misstrauen_stufe3" not in (os.environ.get("KT_AUS") or "").split(",")
NUR_OPP = "nur_opposition" not in (os.environ.get("KT_AUS") or "").split(",")
def partner_blockiert(s):
    """Steht ein Partner der Koalition auf Stufe 3 (oder kurz vor dem Austritt auf 4)?"""
    return any(q in s.zufrieden and stufe(s.zufrieden[q], _V.CH[q]["typ"]) >= 3 for q in s.regierung["koalition"][1:])
def misstrauen(s, nur_opposition=False):
    """v337 (H) Nachverhandlung und konstruktives Misstrauensvotum. Gibt es mit den Sitzen dieser Knesset eine Regierung mit 61,
    löst sie die alte ohne Neuwahl ab. Sonst regiert die alte als Minderheit weiter."""
    from .regierung import bilden, _V as V
    # v338 (Lücke 31, Doc Nachverhandlung, Alternativregierung) Zuerst verhandelt der Ministerpräsident nach, gelingt das nicht,
    # versucht der Oppositionsführer eine Alternativregierung. Scheitern beide, 6 Monate Pause bis zum nächsten Versuch.
    # Ü: die Verhandlung rechnet die ganze Koalition neu, freie Ressorts zuerst und möglichst wenige Parteien folgen aus der Summe.
    alt = s.regierung["koalition"]; sz = sitze_f(s)
    ohne_mehrheit = sum(sz.get(x, 0) for x in alt) < 61
    if ohne_mehrheit and nachverhandlung(s): return True   # v338 (Abweichung 31) zuerst der Ministerpräsident für die Koalition
    if getattr(s, "misstrauen_pause", None) and s.datum < s.misstrauen_pause: return False
    s._halter_alt = dict(s.regierung.get("ressorts") or {}); s.regierung_vorher = alt[0]
    opp = [f for f in V.F if f not in alt and sz.get(f, 0) and f not in (s.regierung.get("tolerierer") or ())]
    # ohne Mehrheit versucht danach nur noch der Oppositionsführer eine Alternativregierung, mit Mehrheit (neuer Chef) wie bisher
    # 417 mit nur_opposition verhandelt auch bei stehender Mehrheit nur der Oppositionsführer, der Ministerpräsident hat keinen Anlass
    kandidaten = ([] if ohne_mehrheit or nur_opposition else [alt[0]]) + ([max(opp, key=lambda f: sz[f])] if opp else [])
    kalt = dict(V.KANDIDAT); r = {"combo": None}
    # v338 (Lücke 172) der verdeckte Wert bleibt aus der Regierungsbildung und wird nach 6 Monaten neu gewürfelt, mit neuem Chef sofort
    # (der Schlüssel enthält den Namen des Chefs)
    vd = getattr(s, "verdeckt_regierung", None)
    V.VERDECKT_FEST.clear()
    if vd and s.datum < vd[0] + datetime.timedelta(days=182): V.VERDECKT_FEST.update(vd[1])
    else: V.VERDECKT_NEU.clear()
    try:
        for k in kandidaten:
            V.KANDIDAT.clear(); V.KANDIDAT[k] = k
            other = [x for x in kalt if x != k][:1] or [f for f in kandidaten if f != k][:1]
            for o in other: V.KANDIDAT[o] = o
            V._MARKS = None; V._ANG.clear()
            # 426 (Entscheidung von Pascal vom 25. Dezember 2026) der Oppositionsführer verhandelt allein, wie beim Spieler (alternativregierung).
            # Vorher verhandelte der Ministerpräsident mit und meist zuerst, gelang ihm eine Koalition, galt der Versuch der Opposition als
            # gescheitert, ohne dass sie verhandelt hatte
            V.NUR[0] = k if NUR_OPP and k != alt[0] else None
            r = bilden(s.zufall.randrange(10**9), s)
            # 98 gilt auch hier (dasselbe System wie in der Regierungsbildung), wer die neue Regierung gleich wieder sprengen würde, weil er
            # Neuwahlen will, tritt nicht ein, höchstens 6 Wiederholungen
            if NUR_OPP and k != alt[0]:
                for _ in range(6):
                    if not r["combo"]: break
                    if not wuerde_sprengen(s, r): break
                    V.NICHT.add(frozenset(tuple(r["combo"]) + tuple("~" + t for t in (r.get("tolerierer") or ())))); V._MARKS = None; V._ANG.clear(); V._MIN.clear()
                    r = bilden(s.zufall.randrange(10**9), s)
                else:
                    if r["combo"] and wuerde_sprengen(s, r): r = {"combo": None}
            # v338 (Lücke 183) eine Alternativregierung braucht 61 Ja, also keine Tolerierer und mindestens 61 Sitze
            if r["combo"] and r["kopf"] == k and (k == alt[0] or (not r.get("tolerierer") and sum(sz.get(x, 0) for x in r["combo"]) >= 61)): break
            r = {"combo": None}
    finally:
        V.NUR[0] = None; V.NICHT.clear(); V.KANDIDAT.clear(); V.KANDIDAT.update(kalt); V._MARKS = None; V._ANG.clear(); V.VERDECKT_FEST.clear()
    if not (vd and s.datum < vd[0] + datetime.timedelta(days=182)): s.verdeckt_regierung = (s.datum, dict(V.VERDECKT_NEU))
    if not r["combo"]:
        if opp and max(opp, key=lambda f: sz[f]) in kandidaten: _AN.misstrauen(s, max(opp, key=lambda f: sz[f]), False)   # 69
        s.misstrauen_pause = s.datum + datetime.timedelta(days=182)
        if any(h is None for h in (s.regierung.get("ressorts") or {}).values()):   # v338 (Abweichung 120) nach 3 Versuchen
            s.regierung["frei_versuche"] = s.regierung.get("frei_versuche", 0) + 1
            if s.regierung["frei_versuche"] >= 3: _freie_an_groesste(s, sz)
        return False
    s.regierung = {"kopf": r["kopf"], "koalition": r["combo"], "ressorts": r.get("halter"), "ohne_gb": tuple(r.get("og") or ()), "versuch": r["versuch"], "ab": s.datum}   # 346 sonst fehlt das Datum im Kabinett
    if r["kopf"] != alt[0]: _AN.misstrauen(s, r["kopf"], True)   # 69
    s.melde(("Konstruktives Misstrauensvotum, " if r["kopf"] != alt[0] else "Nachverhandlung, ") + "Regierung " + "+".join(r["combo"]))
    halter_alt = dict(getattr(s, "_halter_alt", {}) or {})
    start(s, r); s.regierung_seit = s.datum
    for f in r["combo"][1:]:   # v338 (Lücke 33) Bedingung fällt weg, −30
        if f in s.zufrieden and any(halter_alt.get(b) == f and (r.get("halter") or {}).get(b) != f for b in (V.BEDS.get(f) or [])):
            s.zufrieden[f] = max(0.0, s.zufrieden[f] - 30); s.melde(f"{f} verliert in der Nachverhandlung eine Bedingung")
    from . import politiker; politiker.aemter(s)
    from . import themen as _TH, beliebtheit as _BE; _TH.empoerung_regierung(s); _BE.koalition_verhasst(s)   # v338 (Lücke 184)
    if getattr(s, "chroniken", None) is not None: s.chroniken["Regierungen"].append((s.datum.isoformat(), r["kopf"], tuple(r["combo"])))
    return True

def oppositionsfuehrer(s):
    """Fraktion, die die Opposition führt, die größte außerhalb der Koalition ohne Tolerierer (wie in misstrauen)."""
    koal = s.regierung.get("koalition") or (); sz = sitze_f(s); tol = s.regierung.get("tolerierer") or ()
    opp = [f for f in _V.F if f not in koal and sz.get(f, 0) and f not in tol]
    return max(opp, key=lambda f: sz[f]) if opp else None

def alternative_moeglich(s):
    """Misstrauensvotum geht ohne Mehrheit der Regierung oder wenn ein Partner auf Stufe 3 blockiert (Änderung 417)."""
    koal = s.regierung["koalition"]; sz = sitze_f(s)
    return sum(sz.get(x, 0) for x in koal) < 61 or any(x in s.zufrieden and stufe(s.zufrieden[x], _V.CH[x]["typ"]) >= 3 for x in koal[1:])

def alternative_vorschau(s, k, partner):
    """Was die gewählten Partner zu einer Alternativregierung sagen würden, ohne verdeckten Wert, mit dem Standardangebot. Nur in einer Probe
    aufrufen. Gibt (Grund, Sitze, Summe je Partner oder None bei roter Linie, Standardangebot) zurück."""
    from .regierung import vorbereiten
    V = _V; sz = sitze_f(s); V.KANDIDAT.clear(); V.KANDIDAT.update({k: k, s.regierung["koalition"][0]: s.regierung["koalition"][0]}); V._ANG.clear(); s.regierung_vorher = s.regierung["koalition"][0]
    vorbereiten(s); n = sum(sz.get(f, 0) for f in (k,) + tuple(partner)); c = next((c for c in V.kombis(k) if set(c[1:]) == set(partner)), None)
    if n < 61: return "keine_mehrheit", n, {}, None
    if c is None: return "koalition_unmoeglich", n, {}, None   # etwa eine Partei zu viel oder der Größere wäre der Kopf
    V.set_reich(c); a = V.standardangebot(k, c); rl = V.rote_linie(c)
    return None, n, {f: None if rl else V.s_partner(f, k, c, (), a["halter"], a["gesetz"]) for f in c[1:]}, a

def alternativregierung(s, k, partner, angebot=None):
    """Der Oppositionsführer k verhandelt als Spieler mit den Partnern seiner Wahl eine Alternativregierung mit 61 Sitzen ohne Tolerierer (Doc
    Wege zur vorgezogenen Neuwahl, Misstrauensvotum), ein Versuch mit höchstens 2 Runden Gegenangeboten. Dieselbe Verhandlung und dieselben Folgen wie in misstrauen, beide sollten später zusammengelegt werden.
    Scheitert er, 6 Monate Pause."""
    from .regierung import bilden
    V = _V; alt = s.regierung["koalition"]; sz = sitze_f(s); kalt = dict(V.KANDIDAT); vd = getattr(s, "verdeckt_regierung", None); r = {"combo": None}
    s._halter_alt = dict(s.regierung.get("ressorts") or {}); s.regierung_vorher = alt[0]; frisch = bool(vd) and s.datum < vd[0] + datetime.timedelta(days=182)
    V.VERDECKT_FEST.clear()
    if frisch: V.VERDECKT_FEST.update(vd[1])
    else: V.VERDECKT_NEU.clear()
    try:
        V.KANDIDAT.clear(); V.KANDIDAT.update({k: k, alt[0]: alt[0]}); V.NUR[0] = k; V.WUNSCH[0] = {"partner": tuple(partner), "angebot": angebot}; V._MARKS = None; V._ANG.clear()
        r = bilden(s.zufall.randrange(10**9), s)
    finally: V.NUR[0] = V.WUNSCH[0] = None; V.KANDIDAT.clear(); V.KANDIDAT.update(kalt); V._MARKS = None; V._ANG.clear(); V.VERDECKT_FEST.clear()
    if not frisch: s.verdeckt_regierung = (s.datum, dict(V.VERDECKT_NEU))
    if not r["combo"] or r["kopf"] != k or r.get("tolerierer") or sum(sz.get(x, 0) for x in r["combo"]) < 61 or wuerde_sprengen(s, r):   # 98
        s.misstrauen_pause = s.datum + datetime.timedelta(days=182); s.melde(f"Misstrauensvotum von {_V.HAUPT[k]} scheitert"); _AN.misstrauen(s, k, False); return False
    s.regierung = {"kopf": k, "koalition": r["combo"], "ressorts": r.get("halter"), "ohne_gb": tuple(r.get("og") or ()), "versuch": r["versuch"], "ab": s.datum}   # 346 sonst fehlt das Datum im Kabinett
    _AN.misstrauen(s, k, True)
    s.melde("Konstruktives Misstrauensvotum, Regierung " + "+".join(r["combo"])); start(s, r); s.regierung_seit = s.datum
    from . import politiker, themen as _TH, beliebtheit as _BE; politiker.aemter(s); _TH.empoerung_regierung(s); _BE.koalition_verhasst(s)
    if getattr(s, "chroniken", None) is not None: s.chroniken["Regierungen"].append((s.datum.isoformat(), k, tuple(r["combo"])))
    return True

@_mit_regeln
def woche(s, neuwahl):
    """Takt, Abstimmung, Erholung, Austritt, Bestätigung. neuwahl(s) wird bei Scheitern aufgerufen."""
    if not s.regierung.get("koalition") or s.regierung.get("uebergang") or s.regierung.get("geschaeftsfuehrend"): return
    if s.datum < s.regierung.get("ab", s.datum): return   # v338 (Lücke 14) die Regierung steht erst nach ihrem Versuch
    t = s.termine.get("knesset")
    from . import politiker as _POk
    wahlpause = t is not None and s.datum >= t - datetime.timedelta(weeks=(16 if _POk._LISTEN_ALT else _POk.STICHTAG_WOCHEN))   # 240 ab dem Stichtag kein neues Gesetz (vorher ab dem Ereignis Listen, 16 Wochen)
    erweiterung(s)   # Erweiterung bei knapper Mehrheit (Folgeauftrag zu v9, Punkt 3)
    # v338 (Lücke 33) alle 4 Wochen +2 Richtung Startwert, Ärger der eigenen Basis −5 je Stufe Empörung der Zielmilieus
    for k_ in list(getattr(s, "frak_zufrieden", {})):   # Erholung wie bei der Koalition, 0,5 je Woche Richtung 60
        s.frak_zufrieden[k_] += max(-0.5, min(0.5, 60.0 - s.frak_zufrieden[k_]))
    if True:   # v338 (Lücke 124) je Woche ein Viertel, also 0,5
        st0 = getattr(s, "zufrieden_start", {})
        for q in s.zufrieden:
            z0 = st0.get(q, 60.0); z0 = max(0.0, z0 - BASIS_ZUG * max(0.0, 50.0 - basis_laune(q))) if BASIS_ZUG else z0   # 332
            d = z0 - s.zufrieden[q]
            s.zufrieden[q] += max(-0.5, min(0.5, d))
    emp = getattr(s, "empoerung", {}); alt = getattr(s, "_emp_alt", None) or dict(emp)
    for m, v in emp.items():
        dv = v - alt.get(m, v); stf = 3 if dv >= 30 else (2 if dv >= 15 else (1 if dv >= 5 else 0))
        if not stf: continue
        for q in list(s.zufrieden):
            if m in (GZ.A.ZIEL.get(_V.HAUPT.get(q)) or []): s.zufrieden[q] = max(0.0, s.zufrieden[q] - 5 * stf)
        # v338 (Abweichung 29) dieselbe Regel für die Zufriedenheit mit der Fraktion, die eigene Basis zählt doppelt
        for f_, ps_ in _V.MITGLIEDER.items():
            if len(ps_) < 2: continue
            for p_ in ps_:
                if m in (GZ.A.ZIEL.get(p_) or []):
                    fzk = s.__dict__.setdefault("frak_zufrieden", {}); fzk[(f_, p_)] = max(0.0, fzk.get((f_, p_), 60.0) - 2 * 5 * stf)
    s._emp_alt = dict(emp)
    if getattr(s, "nachverhandeln", False):
        s.nachverhandeln = False; s.misstrauen_pause = None; s.melde("Neuer Chef beim Ministerpräsidenten, Nachverhandlung")
        if misstrauen_pruefen(s): return    # v338 (Lücke 41)
    if s.laufend and s.datum >= s.laufend[3]: abstimmen(s)
    # v338 (Lücke 58) Notfall, bei vollem Druck darf der Ressortinhaber ein zweites Gesetz sofort einbringen, auch wenn ein anderes
    # läuft, will er nicht, der Ministerpräsident mit dem Veto des Ministers
    ln = getattr(s, "laufend_not", None)
    if ln and s.datum >= ln[3]:
        alt_l = s.laufend; s.laufend = ln; s.laufend_not = None; abstimmen(s); s.laufend = alt_l
    elif not ln and not wahlpause:   # v338 (Abweichung 58) auch wenn gerade nichts läuft, dann sofort als laufendes Gesetz
        from . import land as _LDN
        koal_ = s.regierung["koalition"]; halter_ = s.regierung.get("ressorts") or {}; _not_gesetzt = False
        for k_, d_ in _LDN.druck(s).items():
            if d_ < 1.0: continue
            _wege = _LDN.VERBESSERT.get(k_, [])
            if k_ == "defizit": _wege = sorted(_wege, key=lambda x: GZ.stimmrichtung(_V.HAUPT[koal_[0]], x[0], x[1], s.erledigt) == -x[1])   # 324 zuerst, was der Ministerpräsident nicht ablehnt
            for g_, r_ in _wege:
                if g_ not in GZ.A.G or (s.laufend and s.laufend[1] == g_) or not GZ.bedingung_ok(s, g_, r_): continue
                # v338 (Befund 93) auch im Notfall dasselbe Gesetz unter Druck höchstens einmal im Jahr, ein Budget nur bei Defizit unter 3 %
                if g_ in getattr(s, "druck_zuletzt", {}) and s.datum < s.druck_zuletzt[g_]: continue
                if not _LDN.bezahlt(s, g_, r_): continue
                if GZ.A.G[g_]["ressort"] in halter_ and halter_[GZ.A.G[g_]["ressort"]] is None: continue   # v338 (Abweichung 120)
                h_ = halter_.get(GZ.A.G[g_]["ressort"]) or koal_[0]
                if h_ not in koal_: continue
                wer = h_ if GZ.stimmrichtung(_V.HAUPT[h_], g_, r_, s.erledigt) != -r_ and not SP.fuehrt(h_) else koal_[0]
                if SP.fuehrt(wer): continue   # ein Spieler bringt es selbst ein (Aktion notfall_einbringen)
                if wer != h_ and SP.fuehrt(h_):
                    if not zustimmen(s, h_, wer, g_, r_, frage=False)[0]: continue
                elif wer != h_:
                    c_, v_ = GZ.farbe(h_, g_, r_, s.erledigt, stufe(s.zufrieden.get(h_, 60), _V.CH[h_]["typ"]))
                    if c_ in ("rot", "schwarz"): continue
                # v338 (Befund 101, Doc Lücke 211) auch im Notfall nur mit 61 in der Anzeige und ohne einen schwarzen Partner, den die
                # Mehrheit der Koalition braucht. Der Notfall ändert nur den Zeitpunkt, nicht die Regeln des Einbringens
                sz_n = sitze_f(s); fa_n, ja_n, nein_n = schaetzung(s, wer, g_, r_, koal_, sz_n)
                ksz_n = sum(sz_n.get(x, 0) for x in koal_)
                if any(c == "schwarz" and ksz_n - sz_n.get(q, 0) < 61 for q, (c, v) in fa_n.items()): continue
                if not (ja_n > nein_n and ja_n >= max(61, mehrheit_noetig(g_, r_))): continue
                if wer != h_ and SP.fuehrt(h_) and not zustimmen(s, h_, wer, g_, r_, "Notfall")[0]: continue
                if s.laufend: s.laufend_not = (wer, g_, r_, s.datum + datetime.timedelta(weeks=4))
                else: s.laufend = (wer, g_, r_, s.datum + datetime.timedelta(weeks=4))
                s.runden[wer] = s.runden.get(wer, 0) + 1; _schwarz_eingebracht(s, wer, g_, r_)
                s.naechste_runde = s.datum + datetime.timedelta(weeks=8)
                s.__dict__.setdefault("druck_zuletzt", {})[g_] = s.datum + datetime.timedelta(days=365)   # v338 (Befund 93)
                s.melde(f"Notfall, {wer} bringt {g_} ein ({k_})"); _vorlage_melden(s); _not_gesetzt = True; break
            if _not_gesetzt: break
    kg = s.regierung.get("kgesetz")
    if kg and s.datum > kg["frist"] and not (s.laufend and len(s.laufend) > 4): _kg_bruch(s, kg, "Frist verpasst")
    if not s.regierung.get("kgesetz") and s.regierung.get("kgesetz_warten"):   # v338 (Abweichung 31) weiteres Koalitionsgesetz
        kgw = s.regierung["kgesetz_warten"].pop(0); kgw["frist"] = s.datum + datetime.timedelta(days=365); s.regierung["kgesetz"] = kgw
    if not s.laufend and not wahlpause and s.datum >= s.naechste_runde:
        einbringen(s); s.naechste_runde = s.datum + datetime.timedelta(weeks=8)
    sz = sitze_f(s)
    # v338 (Lücke 99) ein Loyalist verlässt die Koalition spätestens, wenn ein eigener Flügel Groll 80 erreicht
    for q in list(s.zufrieden):
        if _V.CH[q]["typ"] == "Loyalist" and any(v >= 80 for (fq, m, a), v in getattr(s, "gruppen_groll", {}).items() if fq == q):
            s.zufrieden[q] = 0.0
    qs = s.regierung.pop("rauswurf_streit", None)   # 96 nach dem zweiten Veto des Verteidigungsministers
    if qs in s.zufrieden and qs in s.regierung["koalition"][1:] and sum(sz.get(x, 0) for x in s.regierung["koalition"] if x != qs) >= 61 and not wahlpause and qs != (getattr(s, "rotation", None) or {}).get("zweiter"): rauswerfen(s, qs, sz)
    for q in list(s.zufrieden):
        if stufe(s.zufrieden[q], _V.CH[q]["typ"]) == 4:
            austreten(s, q, sz, f"{q} verlässt die Koalition")
            # v338 (Abweichung 31, Doc Nachverhandlung) der Austritt löst die Nachverhandlung aus, scheitert sie, regiert die Koalition
            # als Minderheit weiter
            if ohne_mehrheit_pruefen(s, sz, wahlpause): return
    if sum(sz.get(x, 0) for x in s.regierung["koalition"]) < 61 and not wahlpause and not s.termine.get("knesset") <= s.datum + datetime.timedelta(weeks=18):
        if not s.regierung.get("minderheit"):
            s.melde("Koalition ohne Mehrheit"); s.regierung["minderheit"] = True; s.regierung["minderheit_seit"] = s.datum
            if misstrauen_pruefen(s): return
            # v337 (H) Scheitert die Nachverhandlung, regiert die Koalition als Minderheit weiter (Auflösung, Bestätigung, Misstrauensvotum)
    elif s.regierung.get("minderheit") and sum(sz.get(x, 0) for x in s.regierung["koalition"]) >= 61: s.regierung["minderheit"] = False
    if s.regierung.get("minderheit") and not wahlpause and sum(sz.get(x, 0) for x in s.regierung["koalition"]) < 61:
        if nachverhandlung(s): return   # v338 (Abweichung 31) ein Versuch alle 2 Wochen
    if s.regierung.get("minderheit") and s.datum.toordinal() % 91 < 7 and not wahlpause:   # Ü, einmal im Quartal
        if misstrauen_pruefen(s): return
    # 417 im selben Takt wie bei einer Regierung ohne Mehrheit, nach einem Fehlschlag 6 Monate Pause (misstrauen_pause)
    if MISSTRAUEN_STUFE3 and not s.regierung.get("minderheit") and s.datum.toordinal() % 91 < 7 and not wahlpause and partner_blockiert(s):
        if misstrauen(s, nur_opposition=True): return
    # v337 (H) Rotation, Wechsel zur Halbzeit. v338 (Lücke 56) fällt der Zweite weg, endet sie, stirbt oder stürzt der Erste,
    # übernimmt der Zweite sofort
    rot = getattr(s, "rotation", None)
    if rot and rot["zweiter"] not in s.regierung["koalition"]:
        s.rotation = None; s.melde(f"Die Rotation endet, {rot['zweiter']} ist nicht mehr in der Regierung"); rot = None
    if rot:
        from . import politiker as _PO
        ch1 = _PO.chef(s, _V.HAUPT.get(rot["erster"]))
        if rot.get("chef_erster") is None and ch1: rot["chef_erster"] = ch1["name"]
        elif ch1 is None or (rot.get("chef_erster") and ch1["name"] != rot["chef_erster"]): rot["wechsel"] = s.datum
        # v338 (Abweichung 56) fällt der Zweite weg, bleibt der Anspruch bei seiner Partei, ihr neuer Chef wird Zweiter, wenn der Erste
        # zustimmt (Ü nach dem Beziehungswert ab 0). Lehnt er ab, gilt die Rotation als gebrochen
        ch2 = _PO.chef(s, _V.HAUPT.get(rot["zweiter"]))
        if rot.get("chef_zweiter") is None and ch2: rot["chef_zweiter"] = ch2["name"]
        elif ch2 and rot.get("chef_zweiter") and ch2["name"] != rot["chef_zweiter"]:
            if (_V.BW.get((rot["erster"], rot["zweiter"]), 0) >= 0 if not SP.fuehrt(rot["erster"]) else SP.frage_jetzt(SP.fuehrt(rot["erster"]), "rotation_anspruch",
                    "KabinettRotation", {"partner": rot["zweiter"], "neuer_chef": ch2["name"]}, ["ja", "nein"])[0] == "ja"):
                rot["chef_zweiter"] = ch2["name"]; s.melde(f"{ch2['name']} übernimmt den Anspruch auf die Rotation")
            else:
                from . import gedaechtnis
                gedaechtnis.bruch(s, rot["erster"], [rot["zweiter"]])
                if rot["zweiter"] in s.zufrieden: s.zufrieden[rot["zweiter"]] = max(0.0, s.zufrieden[rot["zweiter"]] - 30)
                s.melde(f"{rot['erster']} lehnt den neuen Chef von {rot['zweiter']} ab, die Rotation ist gebrochen"); s.rotation = None; rot = None
    if rot and s.datum >= rot["wechsel"] and rot["zweiter"] in s.regierung["koalition"]:
        k = s.regierung["koalition"]; s.regierung["koalition"] = (rot["zweiter"],) + tuple(x for x in k if x != rot["zweiter"])
        s.regierung["kopf"] = rot["zweiter"]
        # v338 (Lücke 156) beim Wechsel tauschen beide die Posten, der bisherige Ministerpräsident wird Wechsel-Ministerpräsident
        s.rotation = dict(erster=rot["zweiter"], zweiter=rot["erster"], wechsel=datetime.date(9999, 1, 1), getauscht=True)
        s.melde(f"Rotation, {rot['zweiter']} übernimmt das Amt des Ministerpräsidenten")
        from . import politiker; politiker.aemter(s)
    if not wahlpause:   # v338 (Lücke 124) wöchentlich
        # Rauswurf (S, Übergang): ein Partner auf Stufe 3 fliegt, wenn die Regierung ohne ihn weiter 61 hat
        koal = s.regierung["koalition"]
        rot_ = getattr(s, "rotation", None)
        for q in [x for x in koal[1:] if x in s.zufrieden and stufe(s.zufrieden[x], _V.CH[x]["typ"]) == 3 and not SP.fuehrt(koal[0])]:   # als Ministerpräsident wirft der Spieler selbst raus
            if rot_ and q == rot_.get("zweiter"): continue   # v338 (Lücke 57) nie den Partner des Wechsel-Ministerpräsidenten
            fest = [x for x in koal if x != q and x not in (getattr(s, "einheit", None) or [])]   # v337 (51b) Einheitsparteien zählen nicht
            gewollt = (getattr(s, "anreiz", None) or {}).get(koal[0], 0) > 10   # Neuwahl gewollt, dann darf die Mehrheit fallen
            mehrheit = sum(sz.get(x, 0) for x in fest) >= 61
            # Frage DL (Vorschlag, Entscheidung offen, Standard aus, KT_AN=rauswurf_gewollt). Der Ministerpräsident wirft einen
            # unzufriedenen Partner nicht schon deshalb hinaus, weil er ohne ihn noch 61 Sitze hat. Er tut es nur, wenn er die
            # Neuwahl will oder eine bessere Koalition findet. Gemessen v199, bis 2018 wirft der Likud in 36 Läufen 21 mal einen
            # Partner hinaus (echt 2015 bis 2018 nie, Lieberman ging im November 2018 selbst), in 5 der 7 frühen Wahlen von v198
            # begann es damit. Gegenprobe Dezember 2014, Netanyahu entließ Lapid und Livni, weil er die Neuwahl wollte
            if "rauswurf_gewollt" in (_W.os.environ.get("KT_AN") or "").split(","): mehrheit = False
            besser = False
            if not mehrheit and not gewollt:
                # v338 (Lücke 57) braucht er ihn, nur wenn eine Nachverhandlung ohne ihn mindestens +10 mehr bringt (Ü: es gibt eine
                # Mehrheitsoption ohne ihn mit dem Ministerpräsidenten als Kopf und seine Zufriedenheit ist tief, S)
                # Folgeauftrag zu v16, Punkt 8. Eine Mehrheitsoption ist nur eine, bei der in der Sondierung alle ja gesagt haben. Vorher
                # reichte jede Kombination mit 61 Sitzen, auch eine, die niemand wollte. Schalter KT_AUS=rauswurf_option
                _alle = "rauswurf_option" in _W._os_aus()
                if "rauswurf_sondierung" in _W._os_aus():
                    besser = s.zufrieden.get(q, 60) < 20 and any(c[0] == koal[0] and q not in c and (_alle or all(x[0] for x in m.values())) for c, m in (_V._MARKS or {}).items() if sum(_V.SITZE.get(x, 0) for x in c) >= 61)
                else:
                    # Entscheidung AL (7. Dezember 2026). Der Ministerpräsident sondiert neu, bevor er einen Partner hinauswirft, den er
                    # braucht. Wie im Doc (Rauswurf), eine Nachverhandlung ohne ihn muss nach Wert mal Erfolgschance mindestens +10 (S)
                    # mehr bringen als die jetzige Koalition. Vorher galt die Sondierung der letzten Regierungsbildung, deren Optionen es
                    # oft nicht mehr gab. Vorbild November 2018, Netanyahu behielt Bennett. Schalter KT_AUS=rauswurf_sondierung
                    try:
                        _h0 = dict(s.regierung.get("ressorts") or {})
                        for _r in GZ.A.RESSORTS: _h0.setdefault(_r, koal[0])
                        _jetzt = _V.summe(koal[0], koal[0], tuple(koal), _h0, None)[0]
                        _neu = nachverhandlung(s, ohne=q)
                        besser = _neu is not None and _neu >= _jetzt + 10
                    except Exception: besser = False
            if mehrheit or gewollt or besser:
                rauswerfen(s, q, sz); koal = s.regierung["koalition"]
                if not mehrheit and not gewollt: misstrauen_pruefen(s)   # Nachverhandlung wie bei einem Austritt
        s.anreiz = neuwahlanreiz(s, warten=True); koal = s.regierung["koalition"]
        from . import umfragen as _UM   # v338 (Abweichung 44) Rang 2 vor einer Neuwahlentscheidung
        for f_, a_ in s.anreiz.items():
            if a_ > 10 and _V.HAUPT.get(f_): _UM.vor_entscheidung(s, _V.HAUPT[f_])
        # v338 (Lücke 119) das Auflösungsgesetz darf jede Partei einbringen, auch aus der Opposition, wenn die Anzeige 61 dafür zeigt.
        # Ein, wer den höchsten Anreiz hat (Ü)
        wollen = [f for f, n in sz.items() if n and s.anreiz.get(f, 0) > 10]
        if SP.MENSCHEN and wollen: wollen += aufloesung_spieler(s, wollen, sz)
        if sum(sz[f] for f in wollen) >= 61:
            von = max(wollen, key=lambda f: s.anreiz.get(f, 0))
            aufloesen(s, von, "gesetz", sz, wollen); return
        # v338 (Lücke 119) ein Partner, der Neuwahlen will, tritt aus, wenn sein Austritt die Mehrheit kostet
        for q in koal[1:]:
            if s.anreiz.get(q, 0) > 10 and q in s.zufrieden and sum(sz.get(x, 0) for x in koal) >= 61 and sum(sz.get(x, 0) for x in koal if x != q) < 61:
                treu = [x for x in koal if x != q and s.anreiz.get(x, 0) <= 10]
                austreten(s, q, sz, f"{q} verlässt die Koalition, um Neuwahlen zu erzwingen", treu)
                NS.zahlen(s, [q], [])   # 243 den Partnern hat er schon die Zusage gebrochen, es fehlen die Wähler
                s.__dict__.setdefault("neuwahl_gegangen", {})[q] = (koal[0], _wahl0(s))   # kommt zu diesem Regierungschef bis zur Wahl nicht zurück
                koal = s.regierung["koalition"]; break
        # v337 (H) Auflösung durch den Ministerpräsidenten bei wackelnder Mehrheit
        # wackelnd heißt, ohne die Partner auf Stufe 3 oder 4 gibt es keine Mehrheit mehr (Doc Neuwahlanreiz)
        wackelt = sum(sz.get(x, 0) for x in koal if x == koal[0] or x not in s.zufrieden or stufe(s.zufrieden[x], _V.CH[x]["typ"]) < 3) < 61
        if _A_NEU: wackelt = sum(sz.get(x, 0) for x in koal) < 61   # Punkt A, der Kopf löst aus eigenem Recht nur ohne Mehrheit auf
        _schon = bool(getattr(s, "neuwahl_ab", None)) and s.neuwahl_ab[1] == s.termine.get("knesset")   # die Neuwahl ist schon beschlossen
        _breiter = s.anreiz.get(koal[0], 0) > 10 and getattr(s, "anreiz_breiter", None) == s.anreiz.get(koal[0]) and "neuwahl_breiter" not in _MIb_aus() and not _schon   # 186 (CO b)
        if (wackelt or _breiter) and s.anreiz.get(koal[0], 0) > 10:
            rot = getattr(s, "rotation", None)
            if not (rot and rot["erster"] != koal[0] and rot["zweiter"] == koal[0] and s.anreiz.get(rot["erster"], 0) <= 10):   # Veto des Ministerpräsidenten
                aufloesen(s, koal[0], "amt"); return
    anreiz = getattr(s, "anreiz", {})
    if s.datum >= s.bestaetigung and not wahlpause:
        stimme_ = {}
        for x, n in sz.items():   # Spieler stimmen selbst ab, der Ministerpräsident für sich
            if n and SP.fuehrt(x) and x != s.regierung["koalition"][0]:
                stimme_[x] = SP.frage_jetzt(SP.fuehrt(x), "bestaetigung", "Bestaetigung", {"regierung": s.regierung["koalition"], "rolle": "partner" if x in s.regierung["koalition"]
                                            else ("tolerierer" if x in (s.regierung.get("tolerierer") or ()) else "opposition")}, ["dafuer", "dagegen", "enthaltung"])[0]
        ja = sum(sz[x] for x in s.regierung["koalition"] if x == s.regierung["koalition"][0] or (stufe(s.zufrieden.get(x, 60.0), _V.CH[x]["typ"]) < 3 and anreiz.get(x, 0) <= 10))
        # v337 (Lücke 7) Mehrheit der Abstimmenden. Tolerierer enthalten sich, außer sie wollen Neuwahlen. Die Opposition stimmt
        # dagegen, außer ihr Beziehungswert zum Kopf liegt ab 30 (S), dann enthält sie sich
        kopf_ = s.regierung["koalition"][0]; tol = set(s.regierung.get("tolerierer") or ())
        nein_s = sum(sz[x] for x in s.regierung["koalition"] if x != kopf_ and not (stufe(s.zufrieden.get(x, 60.0), _V.CH[x]["typ"]) < 3 and anreiz.get(x, 0) <= 10))
        for x, n in sz.items():
            if x in s.regierung["koalition"] or not n: continue
            if x in tol:
                # v338 (Abweichung 7) nein auch bei gebrochener Zusage oder neuem Chef
                neu_ch = (s.regierung.get("chefs0") or {}).get(x) not in (None, _V.CH[x].get("name"))
                nein_s += n if (anreiz.get(x, 0) > 10 or x in (s.regierung.get("tol_bruch") or ()) or neu_ch) else 0
            elif _V.BW.get((x, kopf_), 0.0) < 30 or anreiz.get(x, 0) > 10: nein_s += n
        for x, a_ in stimme_.items():
            alt_ja = x in s.regierung["koalition"]; alt_nein = not alt_ja and x not in tol and _V.BW.get((x, kopf_), 0.0) < 30
            ja += sz[x] * (int(a_ == "dafuer") - int(alt_ja)); nein_s += sz[x] * (int(a_ == "dagegen") - int(alt_nein))
        nein = [x for x in s.regierung["koalition"][1:]
                if not (stufe(s.zufrieden.get(x, 60.0), _V.CH[x]["typ"]) < 3 and anreiz.get(x, 0) <= 10)]
        s.melde(f"jährliche Bestätigung {ja} dafür" + (", dagegen " + ", ".join(nein) if nein else ""))
        if ja <= nein_s:
            s.melde("Bestätigung gescheitert"); s.bestaetigung += datetime.timedelta(days=365)
            # v337 (67) wer zufrieden ist und aus Kalkül mit Nein stimmt, bricht die Koalition. Gedächtnis −20 beim Kopf und bei den
            # Partnern, die bleiben wollten, die Wähler urteilen nach ihrer Laune gegenüber der Regierung
            koal = s.regierung["koalition"]
            brecher = [x for x in koal[1:] if stufe(s.zufrieden.get(x, 60.0), _V.CH[x]["typ"]) < 3 and anreiz.get(x, 0) > 10 or stimme_.get(x) == "dagegen"]
            treu = [x for x in koal if x not in brecher and (x == koal[0] or anreiz.get(x, 0) <= 10)]
            for b in brecher: _bruch_folgen(s, b, treu)
            if brecher: s.austritt_legislatur = _wahl0(s)   # Punkt A, Bruch zählt als Gehen aus eigenem Willen
            # v338 (Lücke 261) vor dem Wechsel wird der Zweite bis zur Wahl Ministerpräsident, außer die Ablehnung kommt von ihm
            rot_ = getattr(s, "rotation", None); nein_p = [x for x in koal[1:] if not (stufe(s.zufrieden.get(x, 60.0), _V.CH[x]["typ"]) < 3 and anreiz.get(x, 0) <= 10)]
            _aufloesung(s, rot_["zweiter"] if (rot_ and rot_["zweiter"] in nein_p) else (brecher[0] if brecher else None))
            neuwahl(s); return
        s.bestaetigung += datetime.timedelta(days=365)
