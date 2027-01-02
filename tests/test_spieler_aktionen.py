"""Je Aktion des Spielers Wirkung und Ablehnung, alles über kern/api.py. Gespielt wird einmal mit Likud bis die Regierung steht, jede Prüfung
arbeitet auf diesem Stand und stellt ihn danach zurück. Einzelne Lagen (Partner auf Stufe 3, keine Mehrheit) werden im Spielstand gesetzt."""
import sys, os, copy, datetime, contextlib, warnings, pickle
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spieler_bot as SB
from kern import api, spieler as SP, politiker as PO, finanzen as FI, koalition as KO, land as LD, kommunal as KOM, wahlkampf as WK, waehler as W, parteien as PA, umfragen as UM, buendnis as BU
from kern.aktionen import merken, AKTIONEN, liste as aktionen_liste
from kern.regierung import _V as V
A = sys.modules["abgeleitet"]
WOCHE = datetime.timedelta(days=7)
_S = {}

def _antwort(r, f):
    """Ruhiger Spieler, der eine Regierung mit seinem Kandidaten bildet."""
    if f["art"] == "sondierung": return "festlegen", {"marken": {o["id"]: True for o in f["daten"]["optionen"]}}
    if f["art"] == "verhandeln":
        o = max(f["daten"]["optionen"], key=lambda o: (-["gruen", "gelb", "orange", "rot", "schwarz"].index(o["farbe"]), o["sitze"])); return "versuchen", {"koalition": o["id"]}
    if f["art"] == "nachbessern": return "nachgeben", {}
    return SB.antwort(r, f)

@contextlib.contextmanager
def stand(name="regierung"):
    """Partie auf einem fertigen Stand, danach ist alles wie vorher."""
    p = _laden(name); st = merken.Stand(p.s); rest = copy.deepcopy({k: v for k, v in p.__dict__.items() if k != "s"})
    try: yield p, p.s
    finally: st.zurueck(); p.__dict__.update(rest); SP.setzen(p.s)
def _laden(name):
    # je Prozess lebt nur eine Partie, die Prüfungen sind deshalb nach Stand geordnet
    if _S.get("name") == name: return _S["p"]
    import random
    p = api.Partie.neu(10 if name == "regierung" else 3, [{"partei": "Likud"}] if name != "zwei" else [{"partei": "Meretz"}, {"partei": "Awoda"}]); r = random.Random(5)
    SB.GESETZE[:] = sorted(A.G)
    ziel = datetime.date(2015, 1, 5) if name == "start" else datetime.date(2015, 7, 20)
    while p.s.datum < ziel:
        while p.fragen():
            f = p.fragen()[0]; a, par = _antwort(r, f); e = p.antworten(f["id"], a, **par)
            if not e["ok"]: a, par = SB.antwort(r, f); p.antworten(f["id"], a, **par)
        if p.s.datum < ziel: p.zug_beenden()
    while p.fragen():
        f = p.fragen()[0]; a, par = SB.antwort(r, f); p.antworten(f["id"], a, **par)
    _S.update(name=name, p=p); return p
def nein(p, name, grund, **par):
    e = p.pruefen(name, **par); assert not e["ok"] and e["grund"] == grund, (name, par, e)
    e = p.ausfuehren(name, **par); assert not e["ok"] and e["grund"] == grund, (name, par, e)
def ja(p, name, _wahl=None, **par):
    v = p.pruefen(name, **par); assert v["ok"], (name, par, v)
    e = p.ausfuehren(name, **par)
    import random
    r = random.Random(3)
    while e["grund"] == "antwort_noetig" or (p._vorgang and p.fragen()):   # etwa neue Minister
        f = p.fragen()[0]; a, x = (_wahl or {}).get(f["art"]) or _antwort(r, f); e = p.antworten(f["id"], a, **x)
    assert e["ok"], (name, par, e); return e["ergebnis"]
def weiter(p, n=1, wahl=None):
    import random
    r = random.Random(1)
    for _ in range(n):
        b = p.zug_beenden()
        for _ in range(200):
            if not p.fragen(): break
            f = p.fragen()[0]; a, par = (wahl or {}).get(f["art"]) or SB.antwort(r, f); e = p.antworten(f["id"], a, **par)
            if not e["ok"]: a, par = SB.antwort(r, f); p.antworten(f["id"], a, **par)

# ---- Start, Wahlkampf ----
def test_wahlkampf():
    with stand("start") as (p, s):
        nein(p, "werbung_buchen", "werbeart_unbekannt", art="radio"); nein(p, "werbung_buchen", "ziel_ungueltig", art="flyer", ziel="Mars")
        nein(p, "werbung_buchen", "dauer_ungueltig", art="flyer", wochen=99); nein(p, "werbung_buchen", "vor_stichtag", art="flyer", wahl="kommunal", ziel="Haifa")
        nein(p, "werbung_buchen", "kein_internet_kommunal", art="internet", wahl="kommunal", ziel="Haifa"); nein(p, "werbung_buchen", "ausgabengrenze", art="gross", wochen=5, anzahl=20)
        v = p.pruefen("werbung_buchen", art="plakat", ziel="Haifa", wochen=3); assert abs(v["preis"] - 3 * WK.preis_woche(s, "plakat", "Haifa")) < 1
        d = WK.liste_von(s, "Likud"); frei = d["budget"]; ja(p, "werbung_buchen", art="plakat", ziel="Haifa", wochen=3); assert abs(frei - d["budget"] - v["preis"]) < 1
        e = ja(p, "werbung_buchen", art="gross", ziel="Haifa", wochen=2, anzahl=2); assert len(e["termine"]) == 2
        ja(p, "werbung_buchen", art="internet", ziel="Traditionelle", wochen=2)
        frei = d["budget"]; ja(p, "agentur_buchen", stufe=2); assert d["agentur"] == 1.1 and d["budget"] < frei
        nein(p, "agentur_buchen", "schon_gebucht", stufe=3); nein(p, "agentur_buchen", "stufe_ungueltig", stufe=0)
        k = s.fin["Likud"]["konto"]; weiter(p); wk = s.wk["w"]["Likud"]
        assert s.fin["Likud"]["werbung"] and wk["feld"].get(("Haifa", "Traditionelle"), 0) > 0 and wk["netz"].get("Traditionelle", 0) > 0
        s.fin["Likud"]["gesperrt"] = True; nein(p, "werbung_buchen", "konto_gesperrt", art="flyer")
    with stand("start") as (p, s):
        s.fin["Likud"]["konto"] = 0.0; s.fin["Likud"]["schuld"] = 1e12; nein(p, "werbung_buchen", "kein_geld", art="flyer")
def test_wahlkampf_beim_buchen_bezahlt():
    """489 Eine Buchung kostet sofort alles, auch die Agentur, danach nichts mehr. Fehlt Geld, sperrt sie und nennt den Betrag."""
    with stand("start") as (p, s):
        d = WK.liste_von(s, "Likud"); f = s.fin["Likud"]; f["konto"] = 5e7; f["schuld"] = 0.0
        for name, par in (("werbung_buchen", dict(art="plakat", ziel="Haifa", wochen=3)), ("werbung_buchen", dict(art="gross", ziel="Haifa", wochen=2, anzahl=2)), ("agentur_buchen", dict(stufe=1))):
            k = f["konto"]; pr = p.pruefen(name, **par)["preis"]; ja(p, name, **par); assert abs(k - f["konto"] - pr) < 1, name
        assert all(b["bezahlt"] for b in s.buchungen) and d["agentur_bezahlt"]; g = WK.faellig(s, "Likud", "knesset"); assert g and sum(x[3] for x in g) == 0
        f["konto"] = 1000.0; x = p.pruefen("werbung_buchen", art="plakat", wochen=2); assert not x["ok"] and x["grund"] == "kein_geld" and abs(x["folgen"]["fehlt"] - (x["preis"] - 1000)) < 1
        s.buchungen = [dict(b, bezahlt=False) for b in s.buchungen]; f["konto"] = 5e7; assert sum(x[3] for x in WK.faellig(s, "Likud", "knesset")) > 0   # ältere Spielstände zahlen je Woche weiter

# ---- Eigene Partei ----
def test_gebaeude():
    with stand() as (p, s):
        f = s.fin["Likud"]; f["konto"] = 1e9; st = f["zentrale"]; f["bau"] = []; f["buero"] = 0; f["center"] = 0; s.fin["Likud"]["monatsgeld_jahr"] = (s.datum.year, 1e10)
        nein(p, "gebaeude_bauen", "gebaeude_unbekannt", art="schloss", stufe=1); nein(p, "gebaeude_bauen", "stufe_ungueltig", art="zentrale", stufe=st)
        v = p.pruefen("gebaeude_bauen", art="buero", stufe=f["buero"] + 1); e = ja(p, "gebaeude_bauen", art="buero", stufe=f["buero"] + 1); assert abs(1e9 - f["konto"] - v["preis"]) < 1 and e["fertig"]
        nein(p, "gebaeude_bauen", "wird_gebaut", art="buero", stufe=3)
        f["konto"] = 0.0; nein(p, "gebaeude_bauen", "kein_geld", art="center", stufe=f["center"] + 1)
        f["konto"] = 1e9; f["gesperrt"] = True; nein(p, "gebaeude_bauen", "konto_gesperrt", art="center", stufe=f["center"] + 1); f["gesperrt"] = False
        f["monatsgeld_jahr"] = (s.datum.year, 0.0); f["ausgaben_jahr"] = (s.datum.year, 1e12); nein(p, "gebaeude_bauen", "ausgabengrenze", art="center", stufe=f["center"] + 1)
        nein(p, "gebaeude_abstufen", "stufe_ungueltig", art="zentrale", stufe=0); ja(p, "gebaeude_abstufen", art="zentrale", stufe=st - 1); weiter(p, 27); assert f["zentrale"] <= st - 1

def test_finanzen():
    with stand() as (p, s):
        f = s.fin["Likud"]; f["schuld"] = 0.0; f["konto"] = 1000.0; frei = p.pruefen("kredit_aufnehmen", betrag=1)["folgen"]["frei"]
        nein(p, "kredit_aufnehmen", "betrag_ungueltig", betrag=-5); nein(p, "kredit_aufnehmen", "kreditrahmen", betrag=frei + 10); nein(p, "kredit_zurueckzahlen", "keine_schuld", betrag=5)
        ja(p, "kredit_aufnehmen", betrag=5000); assert f["schuld"] == 5000 and f["konto"] == 6000
        nein(p, "kredit_zurueckzahlen", "betrag_ungueltig", betrag=0); ja(p, "kredit_zurueckzahlen", betrag=2000); assert f["schuld"] == 3000 and f["konto"] == 4000
        f["konto"] = 10.0; nein(p, "kredit_zurueckzahlen", "kein_geld", betrag=500); nein(p, "ruecklage_einzahlen", "kein_geld", betrag=500)
        r = f.get("ruecklage", 0.0); ja(p, "ruecklage_einzahlen", betrag=10); assert f["ruecklage"] == r + 10 and f["konto"] == 0
        nein(p, "ruecklage_auszahlen", "ruecklage_zu_klein", betrag=1e12); ja(p, "ruecklage_auszahlen", betrag=10); assert f["konto"] == 10 and f["ruecklage"] == r
        s.umfrage_partei_sitze["Likud"] = 0; alt = FI.partei_sitze; FI.partei_sitze = lambda s: {}
        try: nein(p, "kredit_aufnehmen", "nicht_kreditfaehig", betrag=5)
        finally: FI.partei_sitze = alt

def test_umfragen():
    with stand() as (p, s):
        f = s.fin["Likud"]; f["konto"] = 1e7
        for par in ({"stufe": "wahlabsicht"}, {"stufe": "wahlabsicht", "region": "Haifa"}, {"stufe": "milieu", "milieu": "Traditionelle"}, {"stufe": "detail", "milieu": "Drusen"}, {"stufe": "gesetz", "gesetz": "Mehrwertsteuer"}):
            k = f["konto"]; n = len(s.eigene_umfragen.get("Likud", [])); v = p.pruefen("umfrage_bestellen", **par); e = ja(p, "umfrage_bestellen", **par)
            assert e["werte"] and abs(k - f["konto"] - v["preis"]) < 1 and len(s.eigene_umfragen["Likud"]) == n + 1
        nein(p, "umfrage_bestellen", "umfrage_unbekannt", stufe="alles"); nein(p, "umfrage_bestellen", "milieu_unbekannt", stufe="milieu"); nein(p, "umfrage_bestellen", "gesetz_unbekannt", stufe="gesetz")
        nein(p, "umfrage_bestellen", "region_ungueltig", stufe="wahlabsicht", region="Mars"); f["konto"] = 1.0; nein(p, "umfrage_bestellen", "kein_geld", stufe="wahlabsicht")

def test_thema_und_haltung():
    with stand() as (p, s):
        from kern import themen as TH
        nein(p, "thema_setzen", "gesetz_unbekannt", gesetz="Quatsch"); ja(p, "thema_setzen", gesetz="Mehrwertsteuer"); assert s.partei_thema["Likud"] == "Mehrwertsteuer"
        nein(p, "haltung_aendern", "gesetz_unbekannt", gesetz="Quatsch", haltung=1); nein(p, "haltung_aendern", "haltung_ungueltig", gesetz="Mehrwertsteuer", haltung=77)
        h = A.haltung("Likud", "Mehrwertsteuer"); neu = 1 if h != 1 else -1; ja(p, "haltung_aendern", gesetz="Mehrwertsteuer", haltung=neu); assert A.haltung("Likud", "Mehrwertsteuer") == h   # erst mit dem Wochenwechsel
        weiter(p); assert A.haltung("Likud", "Mehrwertsteuer") == neu
        ja(p, "haltung_aendern", gesetz="Mehrwertsteuer", haltung="auto"); weiter(p); assert ("Likud", "Mehrwertsteuer") not in s.haltung_ziel

def test_thema_neutral():
    """453 Ein Gesetz, bei dem die Partei neutral ist, taugt nicht als Thema."""
    with stand() as (p, s):
        nein(p, "thema_setzen", "thema_neutral", gesetz=next(g for g in A.G if not A.haltung("Likud", g))); ja(p, "thema_setzen", gesetz=None)

def test_vorsitz_an_kandidaten():
    """453 In Arcade gehört der Vorsitz dem, der die Liste angeführt hat. Versprechen gehen auch in Restregionen."""
    import random
    alt = KOM.MODUS
    with stand() as (p, s):
        r = "Restregion Nord"; lk = [q for q in PO.aktive(s, "Likud") if not q.get("amt") and not q.get("chef") and q["bek"] <= 50][:1] or [PO.bedarf(s, "Likud", region=r)]
        schwach = PO.bedarf(s, "Likud", region=r); lk[0]["heimat"] = r; schwach["bek"] = 1; lk[0]["bek"] = 40; bilden = KOM.Rat.bilden
        try:
            KOM.modus_setzen("ein_tag"); assert not KOM.waehlt(r) and KOM.waehlt("Haifa"); KOM.modus_setzen("bezirk"); assert KOM.waehlt(r)
            s.kommunal_spieler[("Likud", r)] = {"kandidat": schwach["name"]}
            KOM.Rat.bilden = lambda self, seed: ("Likud", ("Likud",), None, 1); KOM._rat_bilden(s, r, {"Likud": 20, "Shas": 11}, [["Likud"], ["Shas"]], "Likud", random.Random(1))
            assert schwach["amt"] == "Vorsitz Regionalrat" and not lk[0].get("amt")
        finally: KOM.Rat.bilden = bilden; KOM.modus_setzen("ein_tag" if alt == "realistisch" else "bezirk")

def test_startliste():
    """454 Eine gegründete Partei darf sich vor der ersten Woche einer Liste anschließen, aber nur, wenn dort alle wollen."""
    g = {"name": "Neue Mitte", "typ": "Programm", "position": {"S": 30, "N": 40, "R": 0, "W": 10, "F": -5}, "ziele": ["Säkulares Zentrum"], "chef": {"name": "Dana Test", "milieu": "Säkulares Zentrum", "anteil": "pragmatisch", "typ": "Karrierist", "heimat": "Haifa", "alter": 46, "bekanntheit": 45}}
    _S.clear(); p = api.Partie.neu(3, [{"gruendung": g}]); f = p.fragen()[0]; assert f["art"] == "startliste"; mo = f["daten"]["moeglich"]
    zu, zf = next((x, fo) for x in mo for fo, w in x["will"].items() if not w); auf, form = next((x, fo) for x in mo for fo, w in x["will"].items() if w)
    assert p.antworten(f["id"], "antreten", ziel="+".join(zu["liste"]), form=zf)["grund"] == "partner_will_nicht" and p.antworten(f["id"], "antreten", ziel="x", form=form)["grund"] == "ziel_unbekannt"
    assert p.antworten(f["id"], "antreten", ziel="+".join(auf["liste"]), form=form)["ok"]; L = next(ps for ps in p.s.listen.values() if "Neue Mitte" in ps)
    assert set(L) == set(auf["liste"]) | {"Neue Mitte"} and sorted(x for ps in p.s.listen.values() for x in ps) == sorted(W.PARTEIEN) and ("+".join(p.s.wk and next(k for k, d in p.s.wk["listen"].items() if "Neue Mitte" in d["ps"]).split("+"))) == "+".join(L)
    p = api.Partie.neu(3, [{"gruendung": g}]); f = p.fragen()[0]; assert p.antworten(f["id"], "allein")["ok"] and p.s.listen["Neue Mitte"] == ["Neue Mitte"]
    p = api.Partie.neu(10 if name == "regierung" else 3, [{"partei": "Likud"}]); assert not p.fragen()

def test_milieu_vertreten():
    """460 Mit einer Partei für die Drusen fällt der Bonus der anderen Listen sofort weg, und sie bekommt die schnelle Bindung. Ohne sie bleibt
    er, auch auf einer Liste, die durch den Spieler einen neuen Namen bekommt."""
    from kern import modell as MM
    g = {"name": "Neue Drusen", "typ": "Klientel", "position": {"S": 15, "N": 10, "R": -25, "W": -40, "F": -5}, "ziele": ["Drusen"], "chef": {"name": "Salah Test", "milieu": "Drusen", "anteil": "pragmatisch", "typ": "Volkstribun", "heimat": "Restregion Nord", "alter": 46, "bekanntheit": 35}}
    _S.clear(); p = api.Partie.neu(3, [{"gruendung": g}]); assert "Drusen" not in MM.LISTEN_MILIEU and W.BINDUNG_SCHNELL == {("Drusen", "Neue Drusen"): 2}
    g = {"name": "Neue Mitte", "typ": "Programm", "position": {"S": 10, "N": 20, "R": -50, "W": 20, "F": -20}, "ziele": ["Säkulares Zentrum"], "chef": {"name": "Dana Test", "milieu": "Säkulares Zentrum", "anteil": "pragmatisch", "typ": "Karrierist", "heimat": "Haifa", "alter": 46, "bekanntheit": 45}}
    p = api.Partie.neu(3, [{"gruendung": g}]); assert len(MM.LISTEN_MILIEU["Drusen"]) == 5 and not W.BINDUNG_SCHNELL
    f = p.fragen()[0]; x = next(x for x in f["daten"]["moeglich"] if set(x["liste"]) == {"Awoda", "Hatnua"}); fo = next(k for k, w in x["will"].items() if w)
    assert p.antworten(f["id"], "antreten", ziel="+".join(x["liste"]), form=fo)["ok"] and set(MM.LISTEN_MILIEU["Drusen"]) <= set(p.s.listen) and len(MM.LISTEN_MILIEU["Drusen"]) == 5
    p = api.Partie.neu(10 if name == "regierung" else 3, [{"partei": "Likud"}]); assert "Zionistische Union" in MM.LISTEN_MILIEU["Drusen"]

def test_kerninteressen_nach_laden():
    """459 In einem frischen Prozess kennt das Wählermodell nach dem Laden die Haltung jeder Partei zu den Kerninteressen."""
    import subprocess, tempfile
    from kern import speichern
    _S.clear(); p = api.Partie.neu(10 if name == "regierung" else 3, [{"partei": "Likud"}]); d = os.path.join(tempfile.mkdtemp(), "x.ktspiel"); speichern.sichern(p, d, "x")
    r = subprocess.run([sys.executable, "-W", "ignore", "-c", "import sys; sys.path.insert(0, '.')\nfrom kern import speichern\nspeichern.laden(sys.argv[1])\nassert sys.modules['kern.modell'].KI_HALTUNG is not None", d], cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    assert r.returncode == 0

def test_startliste_sitze():
    """458 Nach der ersten Wahl zählen alle 120 Sitze bei der Regierungsbildung, auch die der neuen gemeinsamen Liste."""
    g = {"name": "Neue Mitte", "typ": "Programm", "position": {"S": 10, "N": 20, "R": -50, "W": 20, "F": -20}, "ziele": ["Säkulares Zentrum"], "chef": {"name": "Dana Test", "milieu": "Säkulares Zentrum", "anteil": "pragmatisch", "typ": "Karrierist", "heimat": "Haifa", "alter": 46, "bekanntheit": 45}}
    from kern import regierung as RG
    for form in ("mit_fraktion", "ohne_fraktion"):
        _S.clear(); p = api.Partie.neu(5, [{"gruendung": g}]); f = p.fragen()[0]; x = next(x for x in f["daten"]["moeglich"] if x["will"].get(form)); assert p.antworten(f["id"], "antreten", ziel="+".join(x["liste"]), form=form)["ok"]
        while not getattr(p.s, "wahlen_gezaehlt", 0):
            p.zug_beenden()
            while not getattr(p.s, "wahlen_gezaehlt", 0) and (q := next((q for q in p.fragen() if q.get("pflicht")), None)):
                assert any(p.antworten(q["id"], a if isinstance(a, str) else a["id"])["ok"] for a in reversed(q["antworten"]))
        assert sum(RG._V.SITZE.values()) == 120 == round(sum(p.s.sitze_parteien.values())) and p.s.sitze_parteien.get("Neue Mitte"), (form, RG._V.SITZE, p.s.sitze_parteien)

def test_listenname():
    """456 Wer eine neue Liste bildet, nennt sie selbst. Eine Liste mit Namen behält ihn, vergebene Namen gehen nicht."""
    if "KT_WAHLNEU" not in os.environ:   # es geht nur um den Namen, mit dem flachen Sockel (vor 337) findet sich ein Partner ohne Liste. Der Wert gilt ab dem Laden
        import subprocess
        r = subprocess.run([sys.executable, "-W", "ignore", os.path.abspath(__file__), "test_listenname"], env=dict(os.environ, KT_WAHLNEU='{"bekannt": 0}'), capture_output=True, text=True)
        assert r.returncode == 0, r.stdout[-800:] + r.stderr[-800:]
        return
    from kern import anzeige as AZ
    from kern.aktionen import listen as AL
    g = {"name": "Neue Mitte", "typ": "Programm", "position": {"S": 45, "N": 50, "R": -50, "W": 30, "F": 10}, "ziele": ["Säkulares Zentrum"], "chef": {"name": "Dana Test", "milieu": "Säkulares Zentrum", "anteil": "pragmatisch", "typ": "Karrierist", "heimat": "Haifa", "alter": 46, "bekanntheit": 45}}
    def neu(ziel, k=3):
        _S.clear(); p = api.Partie.neu(k, [{"gruendung": g}]); f = p.fragen()[0]; x = next((x for x in f["daten"]["moeglich"] if set(ziel) == set(x["liste"])), {"will": {}}); fo = next((fo for fo, w in x["will"].items() if w), None)   # Kulanu steht seit 261 inhaltlich zu weit weg und wird gar nicht angeboten
        if fo is None: return None, None
        assert p.antworten(f["id"], "antreten", ziel="+".join(x["liste"]), form=fo)["ok"]; return p, [q for q in p.fragen() if q["art"] == "listenname"]
    p, q = neu(["Awoda", "Hatnua"])
    if p: assert not q
    p, q = next((p, q) for k in (3, 4, 5, 6, 7) for z in (["Kulanu"], ["Yisrael Beiteinu"], ["Meretz"]) for p, q in [neu(z, k)] if p)
    assert len(q) == 1; q = q[0]; L = q["daten"]["liste"]
    assert p.antworten(q["id"], "benennen", name=AZ.partei("Likud"))["grund"] == "name_vergeben" and p.antworten(q["id"], "benennen", name="a")["grund"] == "name_ungueltig"
    assert p.antworten(q["id"], "benennen", name="Beyachad Test")["ok"] and AZ.liste("+".join(L)) == "Beyachad Test" and not [x for x in p.fragen() if x["art"] == "listenname"]
    AL.namen_fragen(p.s); assert not [x for x in p.fragen() if x["art"] == "listenname"]
    p.s.listen = {k: v for k, v in p.s.listen.items() if v != L}; p.s.listen.update({x: [x] for x in L}); AL.namen_fragen(p.s)
    for x in L: p.s.listen.pop(x)
    p.s.listen["+".join(L)] = L; AL.namen_fragen(p.s); f = next(x for x in p.fragen() if x["art"] == "listenname"); assert f["daten"]["name"] == "Beyachad Test"

def test_bildung_ueber_wochen():
    """461 Mit Spieler Auftrag in der Wahlwoche, dann alle 2 Wochen ein Versuch, dazwischen gesichert. Die Bildung der Milieus bleibt unberührt."""
    import datetime, tempfile, os
    from kern import speichern
    _S.clear(); p = api.Partie.neu(9, [{"partei": "Likud"}]); versuche = []
    for _ in range(40):
        for _ in range(60):
            fr = p.fragen()
            if not fr: break
            f = fr[0]
            if f["art"] == "verhandeln": versuche.append(p.s.datum); assert p.antworten(f["id"], "verzichten")["ok"]; continue
            assert any(p.antworten(f["id"], a)["ok"] for a in f["antworten"]), f["art"]
        if getattr(p.s, "koalsuche", None):
            pf = os.path.join(tempfile.mkdtemp(), "x.ktspiel"); speichern.sichern(p, pf); p = speichern.laden(pf)
        p.zug_beenden()
        if any(x.startswith("Regierung ") for _, x in p.s.chronik) and not p.s.koalsuche: break
    tag = p.s.letzte_wahl; tage = [(v - tag).days for v in versuche]; assert tage and all(t % 14 == 0 and t > 0 for t in tage) and len(set(tage)) == len(tage) <= 6, tage   # wer zuerst dran ist, entscheiden die Empfehlungen
    m = [x for _, x in p.s.chronik]; assert sum(x.startswith("Auftrag zur Regierungsbildung") for x in m) == 1 and 1 <= sum(x.endswith("entfällt") for x in m) <= len(versuche), [x for x in m if "Versuch" in x or "Regierung" in x]
    assert isinstance(getattr(p.s, "bildung", {}), dict)
    if p.s.regierung.get("geschaeftsfuehrend") or not p.s.regierung.get("koalition"): assert (p.s.termine["knesset"] - tag).days >= 200

def test_abspaltung_weiterspielen():
    """239 Nach einer Abspaltung führt der Spieler auf Wunsch die neue Partei, die alte übernimmt der Computer."""
    with stand() as (p, s):
        neu = "Kulanu"; SP.frage_spaeter(s, "Likud", "abspaltung", "Parteizentrale", {"alt": "Likud", "neu": neu}, ["bleiben", "wechseln"], standard="bleiben", wochen=4, intern={"neu": neu})
        f = next(x for x in p.fragen() if x["art"] == "abspaltung"); assert p.antworten(f["id"], "wechseln")["ok"]
        assert SP.ist(neu) and not SP.ist("Likud") and p._partei() == neu
        for _ in range(3):
            for x in p.fragen(): p.antworten(x["id"], x["antworten"][0])
            p.zug_beenden()

def test_hauptmilieu():
    """Hauptmilieu nach der Tabelle, nach der Gründung fest, bei neuen Computerparteien das Milieu des Gründers, sonst das mit den meisten Wählern."""
    from kern import wahlneu as WN, modell as MM, parteien as PA
    from kern.aktionen import partei as PT
    with stand() as (p, s):
        assert WN.hauptmilieu("Likud") == "Traditionelle" == PA.haupt_fest("Likud") and PA.haupt_fest("Kulanu") is None and PA._gesperrt(s, "Likud", "Traditionelle")
        assert PT._ziele(s, "Likud", ["Säkulare Peripherie"]) == "haupt_fest"
        z = list(MM.ZIELMILIEUS["Likud"]); MM.HAUPTZIEL.pop("Likud"); c = next(q for q in s.politiker if q["partei"] == "Likud" and q.get("chef"))
        assert WN.hauptmilieu("Likud") == c["milieu"] in z
        MM.HAUPTZIEL["Likud"] = "Drusen"; d = s.wahl_milieu_partei["Likud"]; assert WN.hauptmilieu("Likud") == max(z, key=lambda m: d.get(m, 0))

def test_minister_ohne_geschaeftsbereich():
    """105 Ohne Ministerium, in der Verhandlung vergeben, höchstens zwei je Regierung, zählt halb so viel wie das kleinste Ministerium."""
    from kern import regierung as RG
    from kern.aktionen import bildung as BI
    with stand() as (p, s), RG.mit_regeln():
        P = ("Likud", "Kulanu", "JH", "Shas", "UTJ"); a = V.standardangebot("Likud", P); n = {f: a["anzahl"][f] for f in P[1:]}; n["UTJ"] = 0
        assert BI.angebot_grund("Likud", P, (), {"anzahl": n, "benannt": {}, "ohne_gb": ["UTJ"]}) is None
        assert BI.angebot_grund("Likud", P, (), {"anzahl": n, "benannt": {}, "ohne_gb": ["Shas"]}) == "ressort_ungueltig"
        assert BI.angebot_grund("Likud", P, (), {"anzahl": {f: 0 for f in P[1:]}, "benannt": {}, "ohne_gb": ["UTJ", "Shas", "JH"]}) == "zu_viele_ohne_gb"
        b, m, g = BI.angebot_lesen("Likud", P, (), {"anzahl": n, "benannt": {}, "ohne_gb": ["UTJ"]}); assert b["_og"] == ("UTJ",)
        h = {r: ("Likud" if x == "UTJ" else x) for r, x in a["halter"].items()}; mit = dict(h, _og=("UTJ",))
        assert V.ohne_gb("Likud", P, mit) == ["UTJ"] and V.summe("UTJ", "Likud", P, mit, None)[0] > V.summe("UTJ", "Likud", P, h, None)[0]
        assert V.summe("Likud", "Likud", P, mit, None)[0] == V.summe("Likud", "Likud", P, h, None)[0]

def test_einzeln_teilt_und_stellt_wieder_her():
    """144 Beim Verhandeln ist jede Partei einer gemeinsamen Fraktion ein eigener Partner, die Auswahl der Option bleibt je Fraktion, danach steht alles wie vorher."""
    from kern import einzeln
    with stand() as (p, s):
        vor = (dict(s.sitze), {f: list(V.MITGLIEDER[f]) for f in V.MITGLIEDER}, {f: n for f, n in V.SITZE.items() if n})
        with einzeln.verhandlung(s) as teile:
            assert teile and sum(s.sitze.values()) == 120 and sum(V.SITZE.values()) == sum(vor[2].values()), (sum(s.sitze.values()), sum(V.SITZE.values()), sum(vor[2].values()))
            for m in teile:
                assert m["p"] not in V.MITGLIEDER[m["f"]] and V.MITGLIEDER[m["fp"]] == [m["p"]] and V.SITZE[m["fp"]] == m["n"]
                c = V.erweitern((m["f"], "Likud"), teile); assert m["fp"] in c and m["f"] in c
        assert vor == (dict(s.sitze), {f: list(V.MITGLIEDER[f]) for f in vor[1]}, {f: n for f, n in V.SITZE.items() if n})

def test_kommunal_listen_verhandlung():
    """484 Kommunal dieselbe Verhandlung wie vor der Knessetwahl, ohne Grenze für die Zahl der Parteien, und Block 3 rechnet danach wieder mit
    dem Stand für das ganze Land. 487 Unterstützung und Vizeposten, 490 Nachricht je Ort."""
    import random
    from kern import kommunal as KM, listen as LI
    from kern.aktionen import stadt as ST
    B = LI._B
    fr = {"daten": {"orte": [{"stadt": "Haifa", "moeglich": [{"liste": ["A", "B", "C"]}], "angebote": [{"id": "D"}]}]}}
    g = lambda *x: ST._p_listen(None, fr, "schicken", {"orte": {"Haifa": list(x)}})
    assert g({"tun": "anbieten", "ziel": "A+B+C", "form": "ohne_fraktion"}, {"tun": "annehmen", "angebot": "D"}) is None
    assert g() == "kein_angebot" and ST._p_listen(None, fr, "weiter", {"orte": {}}) is None
    assert g({"tun": "anbieten", "ziel": "A"}) == "ziel_unbekannt" and g({"tun": "annehmen", "angebot": "A"}) == "angebot_unbekannt" and g({"tun": "gegenangebot", "angebot": "D"}) == "forderung_fehlt"
    with stand() as (p, s):
        ich = next(iter(SP.alle())); vor = (dict(B.V), dict(B.BW), dict(B.LAGER), B.HUERDE, B.PLATZ_W, B.KOMMUNAL, B.STRATEGISCH); regs = ["Haifa", "Restregion Haifa"]; gesehen = []
        def antwort(p_, art, schirm, daten, antworten):
            gesehen.append((art, daten))
            if art == "kommunal_listen":
                w = {o["stadt"]: [{"tun": "anbieten", "ziel": "+".join(x["liste"]), "form": "ohne_fraktion"} for x in o["moeglich"] if x["farbe"]["ohne_fraktion"] in ("gruen", "gelb")] for o in daten["orte"]}
                return "weiter", {"orte": w}
            if art == "kommunal_antreten":
                w = {}
                for o in daten["orte"]:
                    w[o["stadt"]] = {"antreten": True}
                    if o["andere"] and not o["abgelehnt"]: w[o["stadt"]] = {"antreten": True, "stuetzt": o["andere"][0]["partei"], "vize": True}
                assert ST._p_antreten(s, {"daten": daten}, "festlegen", {"orte": w}) is None; return "festlegen", {"orte": w}
            if art == "liste_nachbessern": return "lassen", {}
            raise AssertionError(art)
        alt = SP.frage_jetzt; SP.frage_jetzt = antwort
        try: KM.ereignis_orte(s, regs, random.Random(3))
        finally: SP.frage_jetzt = alt
        assert vor == (dict(B.V), dict(B.BW), dict(B.LAGER), B.HUERDE, B.PLATZ_W, B.KOMMUNAL, B.STRATEGISCH)
        assert [a for a, _ in gesehen].count("kommunal_listen") >= 3 and gesehen[-1][0] == "kommunal_antreten"
        for r in regs:
            da, ls = s.kommunal_plan[r]; B.KOMMUNAL = {"stadt": True}; ok = all(not B.konflikt(l) for l in ls if len(l) > 1); B.KOMMUNAL = None; assert ich in da and ok, ls   # Mitte und Rand gilt nicht vor Ort
            assert sorted(x for l in ls for x in l) == sorted(da)   # niemand auf zwei Listen, jeder Antretende auf einer
        assert any(x[1].startswith("Listen Haifa: ") for x in s.chronik)
        bm = s.kommunal_bm["Haifa"]; assert bm["kandidaten"] and all(q in da or q is None for q in bm["hilfe"].values() for da in [s.kommunal_plan["Haifa"][0]])

def test_vizeposten_zugesagt():
    """487 Hat der Bürgermeister den Vizeposten zugesagt, bekommt ihn der Partner in jeder Koalition mit ihm."""
    with stand() as (p, s):
        rat = KOM.Rat("Haifa", {"Likud": 10, "Kulanu": 6, "Awoda": 5, "Shas": 2}, [], "Likud", True)
        assert rat.angebote(("Likud", "Kulanu", "Shas")) in ([None], ["Kulanu"])   # bevor es scheitert, bekommt der größte Partner den Posten angeboten
        rat.vize = "Shas"; assert rat.angebote(("Likud", "Kulanu", "Shas")) == ["Shas"]

def test_versteigerung_alle_passen():
    """483 Aus zwei Bietern und einem Partner wird nur eine Liste, wenn jede Partei zu jeder anderen passt."""
    B = sys.modules["block3"]; alt = B.konflikt; B.konflikt = lambda L: set(L) == {"Yesh Atid", "Zehut"}   # über die Partei von Gantz passten sie zusammen
    try: assert not B.passen(("Yesh Atid", "Zehut", "Partei Gantz")) and B.passen(("Yesh Atid", "Partei Gantz", "Hatnua"))
    finally: B.konflikt = alt

def test_versteigerung_nachbessern():
    """485 Bieten zwei Listen um denselben Partner, wird der Spieler gefragt, bevor der Partner entscheidet. Was der andere bietet, erfährt er nicht."""
    from kern.aktionen import listen as AL
    from kern import listenereignis as LE
    B = sys.modules["block3"]
    with stand() as (p, s):
        ich = next(iter(SP.alle())); V = {q: v for q, v in LE.partei_anteile(s).items() if v >= 0.3 or SP.ist(q)}; LE.einstellen(s, V); m = AL.Mensch(s); M = [next(q for q in V if q != ich)]; gefragt = []
        alt = SP.frage_jetzt; SP.frage_jetzt = lambda p_, art, b_, d, a: (gefragt.append((art, d)), ("nachbessern", {"platz": 2}))[1]; argv = sys.argv; sys.argv = ["block3.py", "1"] + AL.LI.REGELN
        try: plus = m.nachbessern([ich], M, True, 0)
        finally: SP.frage_jetzt = alt; sys.argv = argv
        assert abs(plus - 10 * B.tg(M[0], 1)) < 1e-9 and gefragt[0][0] == "liste_nachbessern" and "gebot" not in gefragt[0][1] and B.PLATZ_EXTRA[(tuple(sorted([ich] + M)), M[0])] == 2
        # überboten, der Spieler erfährt von wem und welche Liste daraus wurde (486)
        x = next(q for q in V if q not in M and q != ich); m.zug = {tuple(sorted([ich] + M)): ich}; m._beginn([[ich], [x] + M]); assert m.weg_[ich] == [{"partner": M, "von": [x], "liste": [x] + M}]
        m.fertig([[ich], [x] + M], {}); assert any("überbietet " + ich in y[1] for y in s.chronik)

def test_sitze_der_listenpartner():
    """480 Umfrage und Wahl teilen die Sitze einer Liste nach demselben Schlüssel, auch bei Parteien, die noch keine Sitze haben."""
    from kern import listenereignis as LE
    with stand() as (p, s):
        ps = ["Kulanu", "Partei Neu"]; s.listen_schluessel = {"Kulanu+Partei Neu": {"Kulanu": 0.2, "Partei Neu": 0.8}}; s.listen_platz = {}
        assert LE.sitze_in_liste(s, ps, 20) == {"Kulanu": 4, "Partei Neu": 16}
        s.listen_platz = {(("Kulanu", "Partei Neu"), "Kulanu"): 1}; assert LE.sitze_in_liste(s, ps, 20) == {"Kulanu": 5, "Partei Neu": 15}
        s.listen_schluessel = {}; s.listen_staerke = {}; assert LE.sitze_in_liste(s, ps, 20) is None

def test_unpassend_mit_namen():
    """481 Wer nicht passt, steht immer mit Namen da, auch bei einem Rabbiner ohne Rat."""
    from kern.aktionen import listen as AL
    B = AL.B; alt = set(B.RAT_STRENG), set(B.RAT_FUEHRUNG), B.RABBINER_LISTE
    try:
        B.RAT_STRENG.clear(); B.RAT_STRENG.add("Shas"); B.RAT_FUEHRUNG.clear(); B.RAT_FUEHRUNG.update({"Shas", "Yachad"}); B.RABBINER_LISTE = True
        assert AL.unpassend(["Otzma", "Yachad"]) == {"art": "rat", "a": "Yachad", "b": "Otzma"}
    finally: B.RAT_STRENG.clear(); B.RAT_STRENG.update(alt[0]); B.RAT_FUEHRUNG.clear(); B.RAT_FUEHRUNG.update(alt[1]); B.RABBINER_LISTE = alt[2]

def test_pr_aktion_gemeldet():
    """482 PR-Aktionen der eigenen Partei stehen immer in den Nachrichten, mit der Bekanntheit vorher und nachher."""
    from kern import personen as PE
    class R:
        def random(self): return 0.0
    with stand() as (p, s):
        ich = next(iter(SP.alle())); q = next(x for x in PO.aktive(s, ich) if not x.get("chef")); q["typ"] = "Volkstribun"; q["bek"] = 10; n = len(s.chronik); PE.pr_aktionen(s, R())
        assert any(x[1].startswith(f"PR-Aktion von {q['name']}, Bekanntheit 10 auf 1") for x in s.chronik[n:])

def test_mitglieder_bei_erweiterung():
    """488 Erweiterung und Nachverhandlung, der Preis der kleineren Partei wie bei der Regierungsbildung (472)."""
    with stand() as (p, s):
        koal = tuple(s.regierung["koalition"]); f = next(x for x in V.F if x not in koal and V.SITZE.get(x) and not SP.fuehrt(x)); q = "Nebenpartei"; c = koal + (f,)
        alt = V._mitglieder, V._mitglied_wert, V.mitglied_sitze, V.als_mitglied, V.prioritaeten; h0 = {r: koal[0] for r in ("Justiz", "Bildung")}; pr = V.PRIO[f][0]
        @contextlib.contextmanager
        def als(f_, p_): yield
        V._mitglieder = lambda g: [q] if g == f else []; V.als_mitglied = als; V.prioritaeten = lambda x: [pr]
        V._mitglied_wert = lambda f_, p_, k_, c_, T, h, g: -30 + (20 if g == (f, pr) else 0) + 15 * sum(1 for x in h.values() if x == f)
        try:
            V.mitglied_sitze = lambda x: 1; ges = sum(KO.sitze_f(s).get(x, 0) for x in c)
            h, g, verl, bez, weg, an = KO.eintritt_mitglieder(s, c, (f,), h0, None, ["Justiz", "Bildung"], lambda h, g: True, None)
            assert g == (f, pr) and sum(x == f for x in h.values()) == 1 and bez[0][:2] == (f, q) and not weg and an is None
            V.mitglied_sitze = lambda x: ges - 61   # ohne sie reicht es genau
            assert KO.eintritt_mitglieder(s, c, (f,), h0, None, ["Justiz"], lambda h, g: False, None)[4:] == ([(f, q)], None)
            V.mitglied_sitze = lambda x: ges - 60; assert KO.eintritt_mitglieder(s, c, (f,), h0, None, ["Justiz"], lambda h, g: False, None)[5] == q
            assert KO.eintritt_mitglieder(s, c, (f,), h0, None, ["Justiz", "Bildung"], lambda h, g: True, None, lambda *x: False)[5] == q   # ein Spieler lehnt den Preis ab
        finally: V._mitglieder, V._mitglied_wert, V.mitglied_sitze, V.als_mitglied, V.prioritaeten = alt

def test_kommunal_grenze_ueberall():
    """467 Ein Spieler kann in jeder Stadt antreten und werben, auch ohne Sitz und unter 1 %. Ohne Spieler kommt kein Eintrag dazu."""
    import datetime
    from kern import wahlkampf_kommunal as KW, kommunal as KM
    with stand() as (p, s):
        ich = next(iter(SP.alle())); ander = "Awoda" if ich != "Awoda" else "Likud"
        b, (regs, _) = next(iter(KM.BEZIRK.items())); tag = s.datum + datetime.timedelta(weeks=14); s.termine["kommunal " + b] = tag; s.__dict__.pop("wk_kommunal_frist", None); s.__dict__.setdefault("kommunal_plan", {}); KW.frist(s)
        assert all((r, ich) in s.wk_kommunal and s.wk_kommunal[(r, ich)]["grenze"] > 0 for r in regs)
        r = regs[0]; s.wk_kommunal.pop((r, ich)); s.kommunal_plan[r] = ({ander}, [[ander]]); KW.spieler_nachmelden(s); assert (r, ich) not in s.wk_kommunal
        s.kommunal_plan[r] = ({ander, ich}, [[ich, ander]]); KW.spieler_nachmelden(s); assert (r, ich) in s.wk_kommunal

def test_zielmilieus_setzen():
    """451 Der Spieler wechselt seine Zielmilieus selbst, wer wegfällt, bekommt 15 Groll, danach sind beide gesperrt."""
    from kern import modell as MM
    with stand() as (p, s):
        alt = list(MM.ZIELMILIEUS["Likud"]); weg = "Säkulare Peripherie"; fest = ["Traditionelle"]
        neu = next(m for m in W.MIL if m not in alt and all((A.REL[m].get(z, 0) or 0) >= 0 for z in fest)); feind = next((m for m in W.MIL if m not in alt and any((A.REL[m].get(z, 0) or 0) < 0 for z in fest)), None)
        nein(p, "zielmilieus_setzen", "ziele_gleich", ziele=alt); nein(p, "zielmilieus_setzen", "ziele_anzahl", ziele=[]); nein(p, "zielmilieus_setzen", "ziele_ungueltig", ziele=["Quatsch"])
        if feind: nein(p, "zielmilieus_setzen", "ziele_verfeindet", ziele=fest + [feind])
        g0 = s.gruppen_groll.get(("Likud", weg, "prag"), 0.0); ja(p, "zielmilieus_setzen", ziele=fest + [neu])
        assert MM.ZIELMILIEUS["Likud"] == fest + [neu] == A.ZIEL["Likud"] and s.gruppen_groll.get(("Likud", weg, "prag"), 0.0) > g0
        nein(p, "zielmilieus_setzen", "ziele_gesperrt", ziele=alt)

def test_zielmilieu():
    from kern import modell as MM
    with stand() as (p, s):
        ziel = list(MM.ZIELMILIEUS["Likud"]); neu = next(m for m in W.MIL if m not in ziel); weg = ziel[-1] if len(ziel) > 1 else None
        PA._ziel_frage(s, "Likud", neu, weg, "test"); f = next(x for x in p.fragen() if x["art"] == "zielmilieu"); assert p.antworten(f["id"], "vielleicht")["grund"] == "antwort_ungueltig"
        assert p.antworten(f["id"], "aufnehmen")["ok"] and neu in MM.ZIELMILIEUS["Likud"] and weg not in MM.ZIELMILIEUS["Likud"] and not [x for x in p.fragen() if x["art"] == "zielmilieu"]
    with stand() as (p, s):
        PA._ziel_frage(s, "Likud", neu, weg, "test"); f = next(x for x in p.fragen() if x["art"] == "zielmilieu"); g = dict(s.gruppen_groll); p.antworten(f["id"], "ablehnen")
        assert neu not in MM.ZIELMILIEUS["Likud"] and s.gruppen_groll.get(("Likud", neu, "prinz"), 0) > g.get(("Likud", neu, "prinz"), 0)

def test_grossspende():
    with stand() as (p, s):
        for a in ("annehmen", "ablehnen"):
            SP.frage_spaeter(s, "Likud", "grossspende", "Finanzen", {"betrag": 1000}, ["annehmen", "ablehnen"], standard="ablehnen", wochen=4, intern={"betrag": 1000.0})
            f = next(x for x in p.fragen() if x["art"] == "grossspende"); k = s.fin["Likud"]["konto"]; p.antworten(f["id"], a); assert (s.fin["Likud"]["konto"] > k) == (a == "annehmen")

# ---- Politiker ----
def test_anwerben():
    with stand() as (p, s):
        q = dict(copy.deepcopy(next(x for x in PO.aktive(s, "Likud") if not x["chef"] and not x.get("amt"))), name="Test Werber", partei=None, fraktion=None, gebunden=None, bek=45, typ="Karrierist", pos=dict(A.POS["Likud"]),
                 anteil="pragmatisch", milieu=A.ZIEL["Likud"][0], groll_partei={}, groll_person={}, heimat="Haifa"); q.pop("ex", None); q.pop("geworben_bis", None); s.politiker.append(q)
        s.verdeckt_beitritt = {("Test Werber", "Likud"): 0.0}
        nein(p, "anwerben", "politiker_unbekannt", politiker="Niemand"); nein(p, "anwerben", "schon_in_der_partei", politiker=PO.chef(s, "Likud")["name"]); nein(p, "anwerben", "ist_chef", politiker=next(c["name"] for c in PO.aktive(s) if c["chef"] and c["partei"] != "Likud" and not c.get("amt")))
        nein(p, "anwerben", "angebot_unbekannt", politiker="Test Werber", angebot="Geld"); nein(p, "anwerben", "kein_freies_ressort", politiker="Test Werber", angebot="amt_sofort")
        assert p.pruefen("anwerben", politiker="Test Werber", angebot="amt_zusage")["farbe"] in ("gruen", "gelb")
        assert ja(p, "anwerben", politiker="Test Werber", angebot="amt_zusage")["antwort"] == "ja" and q["partei"] == "Likud" and any(z["person"] == "Test Werber" and z["art"] == "Amt" for z in s.zusagen)
        q.update(partei=None, geworben_bis=None); s.verdeckt_beitritt[("Test Werber", "Likud")] = -500.0; s.angebot_am = {}
        assert ja(p, "anwerben", politiker="Test Werber")["antwort"] == "nein"; nein(p, "anwerben", "schon_gefragt", politiker="Test Werber")
        # Gegenangebot, mit der Zusage käme er, ohne nicht
        s.angebot_am = {}; w0, w1 = PO.werbe_wert(s, q, "Likud", "keins"), PO.werbe_wert(s, q, "Likud", "amt_zusage")
        if w1 > w0:
            s.verdeckt_beitritt[("Test Werber", "Likud")] = -(w0 + min(w1, w0 + 14)) / 2; e = ja(p, "anwerben", politiker="Test Werber"); assert e["antwort"] == "gegenangebot"
            f = next(x for x in p.fragen() if x["art"] == "anwerben_gegenangebot"); p.antworten(f["id"], "annehmen"); assert q["partei"] == "Likud"
        q["partei"] = None; q["ex"] = True; q["geworben_bis"] = None; s.angebot_am = {}; s.rat.add("Likud"); nein(p, "anwerben", "rat_nimmt_niemanden", politiker="Test Werber"); s.rat.discard("Likud")
        PO.bewerbung(s, q, "Likud", "test"); f = next(x for x in p.fragen() if x["art"] == "bewerbung"); p.antworten(f["id"], "ablehnen"); assert q["partei"] is None and PO._abgelehnt(s, q, "Likud")
        PO.bewerbung(s, q, "Likud", "test"); f = next(x for x in p.fragen() if x["art"] == "bewerbung"); p.antworten(f["id"], "aufnehmen"); assert q["partei"] == "Likud"

def test_entlassen_und_chef():
    with stand() as (p, s):
        ch = PO.chef(s, "Likud"); q = next(x for x in PO.aktive(s, "Likud") if not x["chef"] and x.get("amt")); nein(p, "politiker_entlassen", "hat_ein_amt", politiker=q["name"]); nein(p, "politiker_entlassen", "ist_chef", politiker=ch["name"])
        nein(p, "politiker_entlassen", "nicht_in_der_partei", politiker="Niemand"); q = next(x for x in PO.aktive(s, "Likud") if not x["chef"] and not x.get("amt")); g = q["groll_person"].get(ch["name"], 0)
        ja(p, "politiker_entlassen", politiker=q["name"]); assert q["partei"] is None and q["groll_person"][ch["name"]] > g
        n = next(x for x in PO.aktive(s, "Likud") if not x["chef"] and x["status"] == "aktiv"); s.ruhe_bis.pop("Likud", None); nein(p, "chef_wechseln", "ist_chef", politiker=ch["name"])
        g = ch["groll_person"].get(n["name"], 0); ja(p, "chef_wechseln", politiker=n["name"]); assert PO.chef(s, "Likud") is n and n["amt"] == "Ministerpräsident" and ch["groll_person"][n["name"]] > g
        nein(p, "chef_wechseln", "sperre_ein_jahr", politiker=ch["name"]); s.ruhe_bis.clear(); s.rat.add("Likud"); nein(p, "chef_wechseln", "rat_bestimmt", politiker=ch["name"])

def _heraus(s):
    ch = PO.chef(s, "Likud"); q = next(x for x in PO.aktive(s, "Likud") if not x["chef"])
    SP.frage_spaeter(s, "Likud", "herausforderung", "Politiker", {}, ["annehmen", "ablehnen"], pflicht=True, schluessel="herausforderung", intern={"herausforderer": q["name"], "chef": ch["name"], "feld": [], "schwach": True}); return ch, q
def test_herausforderung():
    with stand() as (p, s):
        ch, q = _heraus(s); assert p.zug_beenden()["grund"] == "frage_offen"; f = next(x for x in p.fragen() if x["art"] == "herausforderung"); e = p.antworten(f["id"], "annehmen"); assert PO.chef(s, "Likud")["name"] == e["ergebnis"]["sieger"]
    with stand() as (p, s):
        ch, q = _heraus(s); f = next(x for x in p.fragen() if x["art"] == "herausforderung"); g = q["groll_person"].get(ch["name"], 0); p.antworten(f["id"], "ablehnen"); assert PO.chef(s, "Likud") is ch and (q["partei"] is None or q["groll_person"].get(ch["name"], 0) > g)

def test_nominierung():
    with stand() as (p, s):
        q = next(x for x in PO.aktive(s, "Likud") if not x["chef"]); s.praes_kandidaten = {}
        for a in (q["name"], "niemand"):
            s.praes_kandidaten = {}; SP.frage_spaeter(s, "Likud", "nominierung", "Praesident", {}, [q["name"], "niemand"], standard="niemand", wochen=3); f = next(x for x in p.fragen() if x["art"] == "nominierung"); p.antworten(f["id"], a)
            assert s.praes_kandidaten == ({"Likud": q["name"]} if a != "niemand" else {})

def test_aufstellung():
    with stand() as (p, s):
        g = next(a for a in p.aktionen("Politiker") if a["name"] == "aufstellung_festlegen")["parameter"]["plaetze"]["werte"]; k = max(g, key=g.get)
        nein(p, "aufstellung_festlegen", "gruppe_unbekannt", plaetze={"x+y": 1}); nein(p, "aufstellung_festlegen", "plaetze_ungueltig", plaetze={k: 0})
        v = p.pruefen("aufstellung_festlegen", plaetze={k: 1.0}); assert v["folgen"][k] == "zufriedener"; ja(p, "aufstellung_festlegen", plaetze={k: 1.0}); alt = dict(s.gruppen_groll); PO.listenaufstellung(s)
        assert any(s.gruppen_groll.get(("Likud",) + tuple(x.split("+")), 0) > alt.get(("Likud",) + tuple(x.split("+")), 0) for x in g if x != k)
        ja(p, "aufstellung_festlegen", plaetze=None); assert "Likud" not in s.aufstellung

def test_rat():
    with stand() as (p, s):
        nein(p, "rat_ablegen", "kein_rat"); s.rat.add("Likud"); ja(p, "rat_ablegen"); assert "Likud" not in s.rat
    with stand("start") as (p, s):   # Partei der Ultraorthodoxen, der Rat gründet eine neue
        s.menschen = {"Shas": 0}; p.spieler[0]["partei"] = "Shas"; SP.setzen(s); b = W.bindung_menge("Ultraorthodoxe", "Shas"); ch = PO.chef(s, "Shas")
        n = ja(p, "rat_ablegen")["neue_partei"]; assert n in s.rat and "Shas" not in s.rat and PO.chef(s, "Shas") is ch and PO.chef(s, n)["milieu"] == "Ultraorthodoxe"
        assert abs(W.bindung_menge("Ultraorthodoxe", n) - 0.98 * b) < 0.02 and A.POS[n] == A.POS["Shas"]; assert not [q for q in PO.aktive(s, "Shas") if q["milieu"] == "Ultraorthodoxe" and q is not ch]
        nein(p, "rat_ablegen", "kein_rat")

# ---- Knesset ----
def _gesetz(p, ok=True):
    for g in SB.GESETZE or sorted(A.G):
        for d in (-1, 1):
            v = p.pruefen("gesetz_vormerken", gesetz=g, richtung=d)
            if v["ok"] and (v["folgen"]["hindernis"] is None) == ok: return g, d
def test_gesetze():
    with stand() as (p, s):
        nein(p, "gesetz_vormerken", "gesetz_unbekannt", gesetz="Quatsch", richtung=1); nein(p, "vormerkung_loeschen", "nichts_vorgemerkt"); x = _gesetz(p); assert x, "kein Gesetz mit Mehrheit"
        g, d = x; ja(p, "gesetz_vormerken", gesetz=g, richtung=d); assert s.vorgemerkt["Likud"] == {"gesetz": g, "richtung": d}; ja(p, "vormerkung_loeschen"); assert "Likud" not in s.vorgemerkt
        ja(p, "gesetz_vormerken", gesetz=g, richtung=d); s.laufend = None; s.naechste_runde = s.datum; s.regierung["kgesetz"] = None; s.runden = {f: (0 if f == "Likud" else 99) for f in s.runden}
        weiter(p); assert s.laufend and s.laufend[:3] == ("Likud", g, d), s.laufend
        s.laufend = None; s.naechste_runde = s.datum; s.runden = {f: (0 if f == "Likud" else 99) for f in s.runden}; ja(p, "runde_auslassen"); weiter(p); assert not s.laufend or s.laufend[0] != "Likud"
    with stand() as (p, s):
        koal = s.regierung["koalition"]; s.regierung["koalition"] = koal[1:]; nein(p, "gesetz_vormerken", "opposition", gesetz="Mehrwertsteuer", richtung=1)
    with stand() as (p, s):
        s.termine["knesset"] = s.datum + 5 * WOCHE; nein(p, "gesetz_vormerken", "wahlpause", gesetz="Mehrwertsteuer", richtung=1); s.regierung["uebergang"] = True; nein(p, "runde_auslassen", "keine_regierung")

def test_stimme():
    with stand() as (p, s):
        s.laufend = None; s.laufend_not = None; nein(p, "stimme_festlegen", "keine_abstimmung", gesetz="Mehrwertsteuer", stimme="ja"); q = s.regierung["koalition"][1]
        s.laufend = (q, "Mehrwertsteuer", 1, s.datum + 4 * WOCHE); nein(p, "stimme_festlegen", "stimme_ungueltig", gesetz="Mehrwertsteuer", stimme="vielleicht"); KO._vorlage_melden(s)
        f = next(x for x in p.fragen() if x["art"] == "abstimmung" and x["daten"]["gesetz"] == "Mehrwertsteuer"); p.antworten(f["id"], "nein"); assert KO.stimme_mensch(s, "Likud", "Mehrwertsteuer", 1) == "nein"
        ja(p, "stimme_festlegen", gesetz="Mehrwertsteuer", stimme="ja"); assert KO.stimme_mensch(s, "Likud", "Mehrwertsteuer", 1) == "ja"
        s.laufend = ("Likud", "Mehrwertsteuer", 1, s.datum + 4 * WOCHE); nein(p, "stimme_festlegen", "keine_abstimmung", gesetz="Mehrwertsteuer", stimme="ja")

def test_oeffentlich():
    with stand() as (p, s):
        for a in ("oeffentlich", "still"):
            n = len(s.reize); SP.frage_spaeter(s, "Likud", "oeffentlich", "Abstimmung", {}, ["oeffentlich", "still"], standard="still", wochen=2, intern={"f": "Likud", "gewinn": {"Traditionelle": 2.0}, "was": "x", "gegen": [s.regierung["koalition"][1]]})
            f = next(x for x in p.fragen() if x["art"] == "oeffentlich"); p.antworten(f["id"], a); assert (len(s.reize) > n) == (a == "oeffentlich")

def test_notfall():
    with stand() as (p, s):
        alt = LD.druck; LD.druck = lambda s: {k: 0.0 for k in alt(s)}
        try:
            nein(p, "notfall_einbringen", "kein_notfall", gesetz="Mehrwertsteuer"); LD.druck = lambda s: {k: 1.0 for k in alt(s)}; s.laufend_not = None; s.laufend = None; gut = None
            for g in next(a for a in p.aktionen("Abstimmung") if a["name"] == "notfall_einbringen")["parameter"]["gesetz"]["werte"]:
                if p.pruefen("notfall_einbringen", gesetz=g)["ok"]: gut = g; break
            assert gut; ja(p, "notfall_einbringen", gesetz=gut); assert s.laufend[1] == gut; nein(p, "notfall_einbringen", "laeuft_schon", gesetz=gut)
            s.laufend = None; nein(p, "notfall_einbringen", "sperre_ein_jahr", gesetz=gut)
        finally: LD.druck = alt

def _mit_mehrheit(s):
    """In der Testpartie regiert eine tolerierte Minderheit, diese Prüfungen brauchen die Mehrheit."""
    for f in s.regierung.get("tolerierer") or (): s.zufrieden.setdefault(f, copy.deepcopy(next(iter(s.zufrieden.values()))))
    k = s.regierung["koalition"]; s.regierung["koalition"] = k[:1] + tuple(s.regierung.get("tolerierer") or ()) + k[1:]; s.regierung["tolerierer"] = (); s.regierung["minderheit"] = False

def test_neuwahl():
    with stand() as (p, s):
        _mit_mehrheit(s); s.anreiz = {}; nein(p, "aufloesungsgesetz", "keine_mehrheit"); nein(p, "knesset_aufloesen", "mehrheit_steht"); s.anreiz = {f: 50 for f in V.F}; v = p.pruefen("aufloesungsgesetz"); assert v["ok"] and v["farbe"] == "gruen"
        ja(p, "aufloesungsgesetz"); assert s.termine["knesset"] == s.datum + 18 * WOCHE; nein(p, "aufloesungsgesetz", "neuwahl_steht_fest"); nein(p, "knesset_aufloesen", "neuwahl_steht_fest")
    with stand() as (p, s):
        s.regierung["koalition"] = ("Likud",); ja(p, "knesset_aufloesen"); assert s.termine["knesset"] == s.datum + 18 * WOCHE
    with stand() as (p, s):
        s.regierung["koalition"] = s.regierung["koalition"][1:] + ("Likud",); nein(p, "knesset_aufloesen", "nur_ministerpraesident")

def test_misstrauen():
    with stand() as (p, s):
        nein(p, "misstrauensvotum", "nur_oppositionsfuehrer"); s.misstrauen_pause = None; ko = [f for f in s.regierung["koalition"] if f != "Likud"]; s.regierung["koalition"] = tuple(ko); s.regierung["kopf"] = ko[0]; s.regierung["tolerierer"] = ()
        assert KO.oppositionsfuehrer(s) == "Likud"
        nein(p, "misstrauensvotum", "partner_ungueltig", partner=["ZZ"]); nein(p, "misstrauensvotum", "keine_mehrheit", partner=[ko[0]] if V.SITZE[ko[0]] + V.SITZE["Likud"] < 61 else [min(ko, key=V.SITZE.get)])
        import itertools
        wahl = [(c, p.pruefen("misstrauensvotum", partner=list(c))) for n in (2, 3, 4) for c in itertools.combinations([f for f in V.F if V.SITZE.get(f) and f != "Likud"], n) if sum(V.SITZE[f] for f in c) + V.SITZE["Likud"] in range(61, 68)]
        gut = [(c, r) for c, r in wahl if r["ok"]]; assert gut, wahl[:3]; c, r = min(gut, key=lambda x: ["gruen", "gelb", "orange", "rot", "schwarz"].index(x[1]["farbe"])); assert set(r["folgen"]["farben"]) == set(c)
        nein(p, "misstrauensvotum", "ressort_ungueltig", partner=list(c), angebot={"benannt": {"Quatsch": c[0]}})
        if True:
            import random
            rr = random.Random(2); e = p.ausfuehren("misstrauensvotum", partner=list(c))
            for _ in range(200):
                if not p.fragen(): break
                f = p.fragen()[0]; a, par = _antwort(rr, f); e = p.antworten(f["id"], a, **par); assert e["ok"], (f, e)
            erg = e["ergebnis"]; assert (s.regierung["koalition"][0] == "Likud") == erg["erfolg"]; assert not erg["erfolg"] or set(s.regierung["koalition"][1:]) == set(c); print(r["farbe"], erg["erfolg"])
            if not erg["erfolg"]: nein(p, "misstrauensvotum", "sperre_sechs_monate")
    with stand() as (p, s):
        ko = [f for f in s.regierung["koalition"] if f != "Likud"]; s.regierung["koalition"] = tuple(ko) + ("ZU",); alt = KO.alternative_moeglich; KO.alternative_moeglich = lambda s: False
        try:
            if KO.oppositionsfuehrer(s) == "Likud": nein(p, "misstrauensvotum", "mehrheit_steht")
        finally: KO.alternative_moeglich = alt

# ---- Regierung ----
_NICHT = {"angebot": ("ablehnen", {}), "eintritt": ("ablehnen", {})}
def test_austritt():
    with stand() as (p, s):
        nein(p, "koalition_verlassen", "ist_ministerpraesident"); k = s.regierung["koalition"]; s.regierung["koalition"] = k[1:]; nein(p, "koalition_verlassen", "opposition")
    with stand() as (p, s):
        k = s.regierung["koalition"]; s.regierung["koalition"] = k[1:] + ("Likud",); g = dict(s.gedaechtnis); v = p.pruefen("koalition_verlassen"); assert v["folgen"]["bruch"]; ja(p, "koalition_verlassen", _NICHT)   # die Übrigen fragen gleich, ob er zurückkommt
        assert "Likud" not in s.regierung["koalition"] and "Likud" not in (s.regierung.get("ressorts") or {}).values() and s.gedaechtnis != g
    with stand() as (p, s):
        k = s.regierung["koalition"]; s.regierung["koalition"] = k[1:] + ("Likud",); s.austritt_grund = {"Likud": s.datum + WOCHE}; assert not p.pruefen("koalition_verlassen")["folgen"]["bruch"]

def test_bestaetigung():
    """Der Spieler stimmt in der Opposition bei der jährlichen Bestätigung selbst ab."""
    import numpy as np
    erg = {}
    for a in ("dafuer", "dagegen", "enthaltung"):
        with stand() as (p, s):
            k = [f for f in s.regierung["koalition"] if f != "Likud"]; s.regierung["koalition"] = tuple(k); s.bestaetigung = s.datum; s.misstrauen_pause = s.datum + 60 * WOCHE; s.regierung["minderheit"] = True; V.BW[("Likud", k[0])] = np.float64(-10.0); n = len(s.chronik)
            weiter(p, 1, {"bestaetigung": (a, {}), **_NICHT}); x = [t for _, t in s.chronik[n:] if t.startswith("jährliche Bestätigung")]; assert x, s.chronik[n:]; erg[a] = int(float(x[0].split()[2])); n = V.SITZE["Likud"]
    assert erg["dafuer"] - erg["dagegen"] == n and erg["dagegen"] == erg["enthaltung"], erg   # seine Stimmen zählen nur beim Ja dafür

def test_partner_entlassen():
    with stand() as (p, s):
        _drei(s); s.rotation = None; q = s.regierung["koalition"][1]; s.zufrieden = {x: 70.0 for x in s.zufrieden}; nein(p, "partner_entlassen", "nur_bei_stufe_drei", partner=q); s.zufrieden[q] = 1.0; nein(p, "partner_entlassen", "kein_partner", partner="ZZ")
        s.rotation = {"erster": "Likud", "zweiter": q, "wechsel": s.datum + 90 * WOCHE}; z = s.regierung["koalition"][2]; s.zufrieden[z] = 1.0; nein(p, "partner_entlassen", "wechsel_ministerpraesident", partner=q); s.rotation = None
        ja(p, "partner_entlassen", partner=q); k = s.regierung["koalition"]; assert (q not in k and q not in s.zufrieden) or k[0] != "Likud", (q, k, s.chronik[-6:])   # eine Regierung unter einem anderen darf ihn haben

def _drei(s):
    """Eine Regierung mit drei Partnern, egal wie die Bildung ausgegangen ist."""
    s.regierung["koalition"] = ("Likud", "Kulanu", "JH", "Shas", "UTJ"); s.regierung["tolerierer"] = ()
    for f in s.regierung["koalition"][1:]: s.zufrieden.setdefault(f, 60.0)
def _mit_yb(s):
    """Die Testpartie hat eine tolerierte Minderheit, diese Prüfung braucht eine Regierung mit YB als letztem Partner."""
    s.regierung["koalition"] = ("Likud", "ZU", "Kulanu", "YB"); s.regierung["tolerierer"] = ()
    from kern import regierung as RG
    with RG.mit_regeln(): s.regierung["ressorts"] = {r: h for r, h in V.standardangebot("Likud", s.regierung["koalition"])["halter"].items() if not r.startswith("_")}
    for f in s.regierung["koalition"][1:]: s.zufrieden.setdefault(f, copy.deepcopy(next(iter(s.zufrieden.values()))))

def test_erweitern():
    with stand() as (p, s):
        _mit_yb(s); q = s.regierung["koalition"][-1]; sz = KO.sitze_f(s); s.regierung["koalition"] = tuple(x for x in s.regierung["koalition"] if x != q); hr = dict(s.regierung["ressorts"]); s.regierung["ressorts"] = {r: ("Likud" if h == q else h) for r, h in hr.items()}; s.regierung["ressorts"].update({r: "ZU" for r in ("Außen", "Justiz")}); s.zufrieden.pop(q); s.nv_spieler_ab = s.datum
        nein(p, "koalition_erweitern", "partei_ungueltig", parteien=["ZZ"]); nein(p, "koalition_erweitern", "ressort_ungueltig", parteien=[q], ressorts={"Quatsch": q}); nein(p, "koalition_erweitern", "gesetz_ungueltig", parteien=[q], gesetz=[q, "Quatsch"])
        s.zufrieden = {k: 80.0 for k in s.zufrieden}; s.verdeckt_regierung = (s.datum, {(x, "Likud", V.CH[x].get("name")): 200.0 for x in s.regierung["koalition"][1:] + (q,)}); v = p.pruefen("koalition_erweitern", parteien=[q]); assert v["ok"], v
        e = ja(p, "koalition_erweitern", parteien=[q]); assert e["erfolg"] and q in s.regierung["koalition"] and q in s.zufrieden
    with stand() as (p, s):
        _mit_yb(s); q = s.regierung["koalition"][-1]; sz = KO.sitze_f(s); s.regierung["koalition"] = tuple(x for x in s.regierung["koalition"] if x != q); s.regierung["ressorts"] = {r: ("Likud" if h == q else h) for r, h in s.regierung["ressorts"].items()}; s.regierung["ressorts"].update({r: "ZU" for r in ("Außen", "Justiz")}); s.zufrieden.pop(q); s.verdeckt_regierung = (s.datum, {(q, "Likud", V.CH[q].get("name")): -500.0})
        e = ja(p, "koalition_erweitern", parteien=[q]); assert not e["erfolg"] and q not in s.regierung["koalition"]; nein(p, "koalition_erweitern", "sperre_zwei_wochen", parteien=[q])
    with stand() as (p, s):
        _mit_yb(s); s.regierung["koalition"] = s.regierung["koalition"][1:]; nein(p, "koalition_erweitern", "nur_ministerpraesident", parteien=["ZU"])

def test_verteidigung():
    with stand() as (p, s):
        s.regierung["ressorts"]["Verteidigung"] = "Likud"; s.einsatz = None; nein(p, "einsatz_beenden", "kein_einsatz"); nein(p, "einsatz_beginnen", "ziel_ungueltig", ziel="Mond", umfang="groß"); nein(p, "einsatz_beginnen", "umfang_ungueltig", ziel="Iran", umfang="Kontrolle")
        s.status["washington"] = "Demokraten"; nein(p, "einsatz_beginnen", "usa_machen_nicht_mit", ziel="Iran", umfang="groß", usa=True); s.land["aufklaerung"] = 50; nein(p, "einsatz_beginnen", "aufklaerung_zu_niedrig", ziel="Iran", umfang="verdeckt")
        ja(p, "einsatz_beginnen", ziel="Hamas", umfang="begrenzt"); assert s.einsatz["ziel"] == "Hamas"; nein(p, "einsatz_beginnen", "einsatz_laeuft", ziel="Hamas", umfang="begrenzt"); ja(p, "einsatz_beginnen", ziel="Hisbollah", umfang="groß"); assert len(LD.einsaetze(s)) == 2 and s.einsatz["ziel"] == "Hisbollah" and s.land["einsatz"] == "gross"
        ja(p, "einsatz_beenden", ziel="Hisbollah"); assert s.einsatz["ziel"] == "Hamas"; ja(p, "einsatz_beenden", ziel="Hamas"); assert s.einsatz is None
        s.land["aufklaerung"] = 100; b = s.bedrohung["Iran"]["basis"]; ja(p, "einsatz_beginnen", ziel="Iran", umfang="verdeckt"); assert s.bedrohung["Iran"]["basis"] < b; nein(p, "einsatz_beginnen", "sperre_ein_jahr", ziel="Iran", umfang="verdeckt")
        ja(p, "dauerbefehl_setzen", an=False); assert LD.dauerbefehl(s, "Likud") is False and not LD.kzk(s); nein(p, "dauerbefehl_setzen", "parameter_ungueltig", an="ja")
        q = s.regierung["koalition"][1]; s.regierung["ressorts"]["Verteidigung"] = q; nein(p, "dauerbefehl_setzen", "nur_verteidigung", an=True)
        alt = A.POS[V.HAUPT[q]]["S"]; A.POS[V.HAUPT[q]]["S"] = -100; V.CH[q]["anteil"] = "kompromisslos"; e = p.ausfuehren("einsatz_beginnen", ziel="Hamas", umfang="Kontrolle"); assert e["grund"] == "veto" and s.einsatz is None; A.POS[V.HAUPT[q]]["S"] = alt
        s.regierung["koalition"] = s.regierung["koalition"][1:]; nein(p, "einsatz_beginnen", "nur_verteidigung", ziel="Hamas", umfang="groß")

def test_gemeinsamer_staat():
    with stand() as (p, s):
        nein(p, "staat_benennen", "kein_gemeinsamer_staat", staatsname="Land"); s.gemeinsamer_staat_da = True; nein(p, "staat_benennen", "name_ungueltig", staatsname=""); nein(p, "staat_benennen", "flagge_unbekannt", staatsname="Land", flagge="x")
        ja(p, "staat_benennen", staatsname="Bundesland", flagge="entwurf_1"); assert s.staat == {"name": "Bundesland", "flagge": "entwurf_1"}

# ---- Bündnisse ----
def test_buendnis():
    from kern.aktionen import buendnisse as AB
    with stand() as (p, s):
        nein(p, "buendnis_anbieten", "partei_unbekannt", partei="Quatsch"); nein(p, "buendnis_anbieten", "partei_hat_rat", partei="Shas"); q = "Kulanu"
        nein(p, "buendnis_anbieten", "form_ungueltig", partei=q, form="liste"); nein(p, "buendnis_anbieten", "chef_ungueltig", partei=q, form="fusion", chef="Niemand"); nein(p, "buendnis_anbieten", "plaetze_ungueltig", partei=q, plaetze=50)
        s.verdeckt_paar = {tuple(sorted(("Likud", q))): -900.0}; assert ja(p, "buendnis_anbieten", partei=q)["antwort"] == "nein"; nein(p, "buendnis_anbieten", "sperre_nach_absage", partei=q); s.buendnis_nein = {}
        alt = AB._rechnen; AB._rechnen = lambda *a: 5.0
        try: s.verdeckt_paar = {tuple(sorted(("Likud", q))): 0.0}; assert ja(p, "buendnis_anbieten", partei=q)["antwort"] == "ja" and q in BU.RUHEND and not PO.aktive(s, q)
        finally: AB._rechnen = alt
    with stand() as (p, s):   # Gegenangebot
        alt = AB._rechnen; AB._rechnen = lambda s, p, q, d: -5.0 + 5 * d["plaetze"]; s.verdeckt_paar = {tuple(sorted(("Likud", "Kulanu"))): 0.0}
        try: e = ja(p, "buendnis_anbieten", partei="Kulanu"); assert e == dict(e, antwort="gegenangebot", verlangt={"plaetze": 2}); f = next(x for x in p.fragen() if x["art"] == "buendnis_gegenangebot"); p.antworten(f["id"], "annehmen"); assert "Kulanu" in BU.RUHEND
        finally: AB._rechnen = alt
    with stand() as (p, s):   # Angebot eines Computers
        for a in ("ablehnen", "annehmen"):
            SP.frage_spaeter(s, "Likud", "buendnis", "Verhandlung", {}, ["annehmen", "ablehnen"], standard="ablehnen", wochen=4, intern={"partei": "Kulanu", "form": "anschluss"}); f = next(x for x in p.fragen() if x["art"] == "buendnis"); p.antworten(f["id"], a)
            assert ("Kulanu" in BU.RUHEND) == (a == "annehmen")
        nein(p, "fraktion_aufloesen", "keine_gemeinsame_fraktion"); nein(p, "fraktion_verlassen", "keine_gemeinsame_fraktion"); s.wk = {"listen": {}}; nein(p, "buendnis_anbieten", "im_wahlkampf", partei="Meretz"); s.wk = None

def test_zwei_spieler():
    """Fusion zweier Spieler, ohne Rechnung, einer fällt weg. Dazu der Austritt aus der gemeinsamen Fraktion."""
    with stand("zwei") as (p, s):
        assert p.am_zug == 0; ja(p, "buendnis_anbieten", partei="Awoda", form="fusion", bleibt=0); assert not p.fragen(); p.zug_beenden(); assert p.am_zug == 1
        f = next(x for x in p.fragen() if x["art"] == "buendnis_spieler"); assert p.antworten(f["id"], "gegenangebot", plaetze=1)["ok"]; assert not [x for x in p.fragen() if x["art"] == "buendnis_spieler"]
        f = [x for x in s.fragen if x["partei"] == "Meretz" and x["art"] == "buendnis_spieler"]; assert f; p.am_zug = 0; assert p.antworten(f[0]["id"], "annehmen")["ok"]
        assert [(x["nr"], x["partei"]) for x in p.spieler] == [(0, "Awoda")] and p.am_zug == 0 and "Meretz" in BU.RUHEND
    with stand("zwei") as (p, s):
        nein(p, "fraktion_verlassen", "keine_gemeinsame_fraktion"); s.menschen = {"Hatnua": 0, "Awoda": 1}; p.spieler[0]["partei"] = "Hatnua"; SP.setzen(s); n = sum(s.sitze.values())
        s.termine["knesset"] = s.datum + datetime.timedelta(weeks=40)   # 501 ab 14 Wochen vor der Wahl verlässt niemand mehr eine Liste
        ja(p, "fraktion_verlassen"); assert not any(set(ps) >= {"Hatnua", "Awoda"} for ps in s.listen.values()); assert SP.fraktion("Hatnua") != SP.fraktion("Awoda") and sum(s.sitze.values()) == n; p.am_zug = 1; assert p.pruefen("fraktion_verlassen")["grund"] in ("fuehrt_die_fraktion", "keine_gemeinsame_fraktion")
    with stand("zwei") as (p, s):   # 504 wer die Fraktion führt, löst sie samt Liste auf
        s.menschen = {"Awoda": 0, "Meretz": 1}; p.spieler[0]["partei"] = "Awoda"; SP.setzen(s); n = sum(s.sitze.values())
        s.termine["knesset"] = s.datum + datetime.timedelta(weeks=10); assert p.pruefen("fraktion_aufloesen")["grund"] == "liste_fest"   # 501
        s.termine["knesset"] = s.datum + datetime.timedelta(weeks=40)
        ja(p, "fraktion_aufloesen"); assert SP.fraktion("Hatnua") != SP.fraktion("Awoda") and sum(s.sitze.values()) == n and not any(set(ps) >= {"Hatnua", "Awoda"} for ps in s.listen.values())

# ---- Rahmen ----
def test_rahmen():
    """Zuschauer, gesperrte Aktionen, unbekannte Namen, falsche Eingaben und ungültige Starts."""
    g = lambda **k: dict({"name": "Neue Mitte", "typ": "Programm", "position": dict(S=0, N=0, R=-50, W=20, F=-20), "ziele": ["Säkulares Zentrum"], "chef": dict(name="Dana Regev", milieu="Säkulares Zentrum", anteil="pragmatisch", heimat="Haifa", typ="Karrierist", alter=45, bekanntheit=55)}, **k)
    pr = api.Partie.start_pruefen
    assert pr([{"partei": "Likud"}]) is None and pr([]) is None and pr([{"partei": "Zehut"}]) is None and pr([{"partei": "X"}]) == "partei_unbekannt" and pr([{"partei": "Likud"}] * 2) == "partei_doppelt" and pr([{"partei": "Likud"}] * 5) == "zu_viele_spieler"
    assert pr([], {"ereignisse": "x"}) == "option_ungueltig" and pr([{"gruendung": g()}]) is None and pr([{"gruendung": g(name="Likud")}]) == "name_vergeben" and pr([{"gruendung": g(ziele=["Säkulares Zentrum", "Drusen", "Traditionelle"])}]) == "ziele_anzahl"
    assert pr([{"gruendung": g(chef=dict(g()["chef"], alter=20))}]) == "chef_alter" and pr([{"gruendung": g(position={})}]) == "position_ungueltig" and pr([{"gruendung": g(stufen={a: 3 for a in "SNRWF"})}]) == "stufen_kernachsen"
    with stand() as (p, s):
        assert p.pruefen("quatsch")["grund"] == "unbekannte_aktion" and p.pruefen("thema_setzen", x=1)["grund"] == "parameter_ungueltig" and p.antworten("s999", "ja")["grund"] == "frage_unbekannt"
        assert len({a["name"] for a in p.aktionen()}) == len(AKTIONEN) and all(set(a) == {"name", "bereich", "parameter", "erlaubt", "grund"} for a in p.aktionen())
        for f in p.__dict__: pickle.dumps(p.__dict__[f]) if f != "s" else None
        pickle.dumps(s.__dict__)   # nichts darin, was sich nicht sichern lässt

def test_optionen():
    from kern import ereignisse as ER
    with stand() as (p, s):
        assert p.option_setzen("kommunal", "bezirk")["grund"] == "nur_beim_start" and p.option_setzen("ereignisse", "x")["grund"] == "option_ungueltig"
        assert p.option_setzen("ereignisse", "locker")["ok"] and ER.MODUS == "locker" and s.ereignis_fertig and all(ER.LISTE[i][0] < s.datum for i in s.ereignis_fertig); weiter(p, 2)
        assert p.option_setzen("ereignisse", "aus")["ok"] and ER.MODUS == "aus"; weiter(p); assert p.option_setzen("ereignisse", "historisch")["ok"]; weiter(p)
        assert p.option_setzen("sprache", "en")["ok"] and p.optionen["sprache"] == "en"

def test_lesen():
    """Angaben nur zum Anzeigen, Institute, Gründe der Mitglieder, Großveranstaltungen, Umfrage im Detail."""
    with stand() as (p, s):
        assert len(s.umfragen_institute) == 3 and all(sum(x.values()) == 120 for x in s.umfragen_institute); g = s.fin["Likud"]["mitglieder_gruende"]; assert g["abgang"] < 0 and "buero" in g
        assert s.veranstaltungen and any(L != "Likud" for _, L, _ in s.veranstaltungen); s.fin["Likud"]["konto"] = 1e7; w = ja(p, "umfrage_bestellen", stufe="detail", milieu="Traditionelle")["werte"]
        assert set(w["lebenslagen"]) == set(UM.LEBENSLAGEN) and set(w["laune"]) == {"prag", "prinz", "kompr"} and w["internet"] > 0

def test_sondierung_einmal():
    """Eine Antwort in der Sondierung gilt weiter, gefragt wird nur nach neuen oder geänderten Optionen."""
    import random
    p = api.Partie.neu(4, [{"partei": x} for x in ("Kulanu", "Shas", "UTJ", "Yesh Atid")]); _S.clear(); SB.GESETZE[:] = sorted(A.G); r = random.Random(1); s = p.s; n = 0; gesehen = {}; tage = set()
    while s.datum < datetime.date(2015, 8, 3):
        while p.fragen():
            f = p.fragen()[0]
            if f["art"] == "sondierung":
                k = (f["partei"], s.datum); assert k not in tage, ("zweite Sondierung in derselben Woche", k); tage.add(k)   # 479
                n += 1; lage = [(o["id"], tuple(sorted((k, v) for k, v in o["andere"].items() if not SP.in_fraktion(k)))) for o in f["daten"]["optionen"]]; assert set(lage) - gesehen.setdefault((f["partei"], s.regierung.get("koalition")), set()), "nichts Neues"; gesehen[(f["partei"], s.regierung.get("koalition"))] |= set(lage)
            a, par = SB.antwort(r, f); e = p.antworten(f["id"], a, **par)
        p.zug_beenden()
    print(n, "Fragen zur Sondierung"); assert n <= 12

def test_sichern():
    """Mit kern/speichern.py (Teil 2) lässt sich eine Partie sichern, sobald es da ist. Bis dahin reicht, dass keine Lambda im Weg steht."""
    from kern import spiel
    assert all(f is None or f.__name__ != "<lambda>" for x in spiel.SCHRITTE for f in x)

def test_pruefen_aendert_nichts():
    """pruefen und aktionen verbrauchen keinen Zufall und ändern den weiteren Verlauf nicht."""
    import random
    erg = []
    for schauen in (False, True):
        with stand() as (p, s):
            if schauen:
                z = s.zufall.getstate(); r = random.Random(4)
                for a in p.aktionen() * 3:
                    par = SB.parameter(r, a) if a["erlaubt"] else {}; p.pruefen(a["name"], **par)
                assert s.zufall.getstate() == z
            weiter(p, 6); erg.append((s.chronik[-60:], sorted(s.sitze.items()), s.zufall.getstate(), sorted(s.umfrage_partei_sitze.items())))
    assert erg[0] == erg[1]

def test_alle_aktionen_geprueft():
    """Jede Aktion kommt in dieser Datei mit Wirkung und Ablehnung vor."""
    t = open(__file__, encoding="utf-8").read(); aktionen_liste()
    ohne_ablehnung = {"ruecklage_einzahlen"}   # nur Vollständigkeit der Namen
    assert not [a for a in AKTIONEN if f'ja(p, "{a}"' not in t and f'ausfuehren("{a}"' not in t]
    assert not [a for a in AKTIONEN if f'nein(p, "{a}"' not in t and a not in ohne_ablehnung]

def teardown_module(): _S.clear(); api.frisch(); SP.MENSCHEN.clear()   # damit andere Prüfungen im selben Prozess wie nach dem Start rechnen

if __name__ == "__main__":
    import traceback, time
    rot = 0; name = sys.argv[1:]
    for k, f in list(globals().items()):
        if not k.startswith("test_") or (name and k not in name): continue
        t = time.time()
        try: f(); print("ok ", k, round(time.time() - t, 1), flush=True)
        except BaseException: rot += 1; print("ROT", k, flush=True); print("\n".join(traceback.format_exc().strip().split("\n")[-7:]), flush=True)
    sys.exit(1 if rot else 0)
