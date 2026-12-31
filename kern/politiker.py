"""Politiker und Parteien, Stufe 3 (Konzept v322: Politiker, Was die Typen tun, Übergangen, Groll, Austritt,
Herausforderung und Chef, Abspaltung, Zugang und Abgang, Bekanntheit). Alle Wochenwerte aus den 4-Wochen-Regeln umgerechnet (v322)."""
import json, os, math, datetime
from .regierung import _V, FRAKTION_DER_LISTE
from . import waehler as W, spieler as SP
import sys
A = sys.modules["abgeleitet"]
_DATEN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten")

UEBERG = {"Loyalist": .5, "Karrierist": 1.5, "Egoist": 1.5, "Überzeugter": .5, "Volkstribun": 1, "Strippenzieher": 1}
ENTSCH = {"Loyalist": .5, "Karrierist": .5, "Egoist": 1, "Überzeugter": 1.5, "Volkstribun": 1, "Strippenzieher": .5}
AUSTRITT = {"Loyalist": (80, None), "Karrierist": (60, 90), "Egoist": (50, 70), "Überzeugter": (60, 80), "Volkstribun": (50, 80), "Strippenzieher": (70, 90)}
ANTF = {"pragmatisch": .5, "prinzipientreu": 1, "kompromisslos": 2}
TOLR = {"Loyalist": 1, "Überzeugter": 1, "Strippenzieher": 1, "Volkstribun": 0, "Karrierist": 0, "Egoist": -1}
NACHTR = {"versöhnlich": 2.0, "normal": 1.0, "nachtragend": 0.5}
RUHE_TYP = {"Egoist": .5, "Volkstribun": .5}
TOD = [(30, .0005), (40, .001), (50, .002), (60, .004), (70, .01), (75, .02), (80, .035), (85, .06), (90, .11), (999, .20)]
RUHE = [(70, 0), (75, .01), (80, .02), (999, .04)]          # je 4 Wochen
BEK = [(10, 1 / 2), (30, 1 / 3), (50, 1 / 4), (70, 1 / 6), (80, 1 / 8), (90, 1 / 10), (99, 1 / 30)]
GROSSE3 = ("Verteidigung", "Finanzen", "Außen")
ANT_KURZ = {"pragmatisch": "prag", "prinzipientreu": "prinz", "kompromisslos": "kompr"}
FRAKTION_DER_PARTEI = {}
for _f, _ps in {**{f: [_V.HAUPT[f]] for f in _V.F}, **_V.MITGLIEDER}.items():
    for _p in _ps: FRAKTION_DER_PARTEI[_p] = _f

def wochen_chance(p_jahr, wochen=52): return 1 - (1 - p_jahr) ** (1 / max(1, wochen))
# 240 (Entscheidung von Pascal im Folgeauftrag zu v29, Punkt 2). Ereignis Listen 7 Wochen vor der Wahl wie die echte Frist für die
# Listen (47 Tage, im April 2019 am 21. Februar), vorher 16. Der Stichtag bleibt 14 Wochen vor der Wahl (STICHTAG_WOCHEN), der Wahlkampf
# beginnt also vor dem Ereignis Listen. Schalter KT_AUS=listen_7 (16 Wochen, Gründung 2 Wochen davor wie vorher)
_LISTEN_ALT = "listen_7" in (__import__("os").environ.get("KT_AUS") or "").split(",")
LISTEN_WOCHEN = 16 if _LISTEN_ALT else 7   # Ereignis Listen, Wochen vor der Wahl (Doc Ablauf vor jeder Wahl)
STICHTAG_WOCHEN = 14   # Stichtag, der Wahlkampf beginnt (Doc, echt der 101. Tag vor der Wahl)
def listen_fest(s):
    """Nach dem Ereignis Listen stehen die Listen fest (Doc Ablauf vor jeder Wahl, zum Start „das Ereignis Listen ist vorbei“). Wer danach
    gründet, könnte bei dieser Wahl nicht mehr antreten, gegründet wird deshalb vorher oder nach der Wahl. Der Code ließ Gründungen bis
    zum Wahltag zu, in 2 bis 4 von 36 Läufen trat so bei der Startwahl 2015 eine Partei an, die es im Januar noch nicht gab.
    Schalter KT_AUS=listen_fest"""
    t = s.termine.get("knesset")
    # 240 zum Start ist das Ereignis Listen der Wahl 2015 vorbei (echt Frist am 29. Januar 2015, die Startdaten sind die fertigen Listen).
    # Mit 7 Wochen läge es sonst nach dem Start am 5. Januar 2015
    if t and "listen_fest" not in _AUS and not _LISTEN_ALT and getattr(s, "wahlen_gezaehlt", 0) < 1: return True
    return bool(t) and "listen_fest" not in _AUS and (t - s.datum).days < LISTEN_WOCHEN * 7
def gruend_fenster(s):
    """Wochen, in denen vor dieser Wahl gegründet werden kann. Regulär das letzte Jahr bis zum Ereignis Listen, bei einer vorgezogenen
    Neuwahl die Zeit von der Auflösung bis zum Ereignis Listen (Doc, sofort, wenn eine vorgezogene Neuwahl ansteht)."""
    t = s.termine.get("knesset"); ab = getattr(s, "neuwahl_ab", None)
    if "listen_fest" in _AUS or not t: return 52
    if ab and ab[1] == t: return max(1, round(((t - datetime.timedelta(weeks=LISTEN_WOCHEN)) - ab[0]).days / 7))
    return 52 - LISTEN_WOCHEN
import os as _os_; _AN = set(filter(None, _os_.environ.get("KT_AN", "").split(","))); _AUS = set(filter(None, _os_.environ.get("KT_AUS", "").split(",")))
KNESSET_NEIN = ("Raed Salah",)
def pw(p): return 3 * p["bek"] + 2 * p["bel"]
def alter(s, p): return s.datum.year - p["jahrgang"]

RUHE_STARTDATEN = "ruhe_startdaten" in (os.environ.get("KT_AN") or "").split(",")
def neu(s):
    _SPIEL[0] = s
    s.politiker = json.load(open(os.path.join(_DATEN, "politiker_2015.json"), encoding="utf-8"))
    if "lieberman_strippenzieher" in (os.environ.get("KT_AN") or "").split(","):   # Messschalter, Stand vor 319
        for p in s.politiker:
            if p["name"] == "Avigdor Lieberman": p["typ"] = "Strippenzieher"
    for p in s.politiker:
        p["status"] = "ruhestand" if "Ruhestand" in p["name"] else "aktiv"; p["amt"] = None; p["chef"] = "Chef" in p["posten"] or "Ministerpräsident" in p["posten"]
        if p["name"] == "Orly Levy" and "levy_prinz" in (os.environ.get("KT_AN") or "").split(","): p["anteil"] = "prinzipientreu"   # Frage FJ, Vorschlag hinter Schalter
        # 237 frühere Generalstabschefs mit Bekanntheit mindestens 90 (Ü, Gantz lag im November 2015 im Zweikampf mit Netanyahu bei 44 %,
        # im Dezember 2018 nannten ihn 39 % der jüdischen Israelis als Wunsch für das Amt, Quellen im Bericht v29)
        if SPITZEN_BEK and "Generalstabschef" in (p.get("spitzenamt") or ""): p["bek"] = max(p["bek"], 90)
        from . import modell as _MM_A
        if p["name"] in _MM_A.ANSEHEN_EIGNUNG:
            # Folgeauftrag zu v64, Punkt 1 d (Messung, Frage FEB). Doc 344 „Ruhewerte aus den Startdaten bleiben“. Ohne eigenen Ruhewert in
            # den Daten wurde der Startwert aus der Eignung auch zum Ruhewert (Herzog 57 statt 45 aus der Personentabelle). Mit dem Schalter
            # bleibt der Wert der Personentabelle der Ruhewert. Schalter KT_AN=ruhe_startdaten
            if RUHE_STARTDATEN and "ruhe" not in p: p["ruhe"] = float(p["bel"])
            p["bel"] = _MM_A.ANSEHEN_EIGNUNG[p["name"]]   # 344, Ansehen aus der Eignung (Startwerte 2015)
        p["max_bek"] = p["bek"]; p["groll_partei"] = {}; p["groll_person"] = {}; p["fraktion"] = FRAKTION_DER_PARTEI.get(p["partei"])
        if W._WN.AN: W._WN.start_setzen(p)   # 69
        p["rueckhalt_plus"] = float(p.get("rueckhalt", p["bel"])) - float(p["bel"])   # 199 (DA), Abstand des Rückhalts in der eigenen Partei zur Beliebtheit
        # 163 (BT, von Pascal entschieden). Wer Wahlen zur Knesset ablehnt, tritt keiner Partei bei, lässt sich nicht anwerben und
        # gründet keine. Zum Start Raed Salah (Ü, nördliche Islamische Bewegung, sie boykottiert die Wahlen seit der Spaltung 1996
        # und ist seit November 2015 verboten). Schalter KT_AUS=knesset_nein
        if p["name"] in KNESSET_NEIN: p["knesset_nein"] = True
        # Frage FL (Bericht v33, Vorschlag, Daten nach dem Doc, Personentabelle „2014 Pause von der Politik“). Wer zum Start eine Pause von
        # der Politik macht, ist bis zu ihrem Ende gesperrt wie nach einer Sperre, ohne Amt, ohne Anspruch, ohne Kandidatur. Sa'ar bis zur
        # Rückkehr am 3. April 2017 (Ynet, Israel Hayom). Ohne die Pause ist er nach 262 zum Start ein übergangener Rivale und geht 2015.
        # Schalter KT_AUS=pause
        if p.get("pause_bis") and "pause" not in _AUS: p["sperre_bis"] = p["pause_bis"]
        # 265 (Nachtrag 3, FG, Widerspruch zwischen Doc und Daten, Personentabelle). Gantz bei Religion −40 wie im Doc, die Daten hatten
        # −50. Schalter KT_AUS=gantz_r (alter Wert, nur zum Vergleich)
        if p["name"] == "Benny Gantz" and "gantz_r" in _AUS: p["pos"]["R"] = -50.0
        if "Bürgermeister" in p["posten"]: p["amt"] = "Bürgermeister"
        if "Staatspräsident" in p["posten"]: p["amt"] = "Staatspräsident"
        # v338 (Lücke 109) Startämter Januar 2015 aus der Personentabelle, Ministerpräsident, Minister und Oppositionsführer
        erstes = p["posten"].split(",")[0].strip()
        # v338 (Abweichung 109) Ressorts mit Komma im Namen (Bau, Verkehr und Infrastruktur) vollständig erkennen
        voll = next((r for r in A.RESSORTS if p["posten"].startswith(r)), None)
        if voll: erstes = voll
        if erstes in ("Ministerpräsident", "Oppositionsführer") or erstes in A.RESSORTS: p["amt"] = erstes
        # v338 (Lücke 206) Heimat mit den Doc-Namen der Restregionen auf die Regionsschlüssel des Codes übersetzen
        from .kommunal import NAME as _KN
        _umk = {v: k for k, v in _KN.items()}
        if p.get("heimat") in _umk: p["heimat"] = _umk[p["heimat"]]
    # Übergangsregierung, freie Ressorts führt der Ministerpräsident mit
    halter = {r: "Likud" for r in A.RESSORTS}
    for p in s.politiker:
        if p["amt"] in A.RESSORTS: halter[p["amt"]] = FRAKTION_DER_PARTEI.get(p["partei"], p["partei"])
    if getattr(s, "regierung", None) and s.regierung.get("uebergang"): s.regierung["ressorts"] = halter
    for k, v in A.D["GROLL"].items():
        a, b = k.split("|"); pa = person(s, a)
        if pa: pa["groll_person"][b] = v
    s.gruppen_groll = {}      # (fraktion, milieu, anteil) -> Groll der Gruppe gegen die eigene Partei
    s.ruhe_bis = {}           # Partei -> Datum, bis zu dem keine Herausforderung kommt
    s.abspaltungen = []
    W.STREIT.clear(); s.streit_ereignisse = []
    rabbiner(s)   # v338 Rabbiner zum Start (Mazuz bei Yishai)

def person(s, name): return next((p for p in s.politiker if p["name"] == name), None)
from . import treue as _TR   # Nachtrag 1 zu v43, Punkt 2, Treue zum Chef (Schalter KT_AN=chef_treue)
def chefs_fortschreiben(s, start=False):
    """515 Wer von wann bis wann eine Partei geführt hat, für die Parteiseite, ohne Wirkung auf die Rechnung. von None heißt seit Spielbeginn."""
    log = s.__dict__.setdefault("chefs_log", {}); tag = s.datum.isoformat()
    jetzt = {p["partei"]: p["name"] for p in s.politiker if p.get("chef") and p["status"] == "aktiv" and p.get("partei")}
    for partei, L in log.items():
        if L and L[-1][2] is None and jetzt.get(partei) != L[-1][0]: L[-1][2] = tag
    for partei, name in jetzt.items():
        L = log.setdefault(partei, [])
        if not L or L[-1][2] is not None: L.append([name, None if start else tag, None])
def stationen(s, start=False):
    """161, 230 Ämter und Parteien jeder Person mit Daten, nur für die Anzeige. von None heißt schon vor Beginn der Aufzeichnung."""
    log = s.__dict__.setdefault("stationen_log", {}); tag = s.datum.isoformat(); erst = start or not log
    for p in s.politiker:
        da = p["status"] == "aktiv"; L = log.get(p["name"])
        if L is None:
            if not da: continue
            L = log[p["name"]] = {"amt": [], "partei": []}; neu_ = None if erst or p.get("lebenslauf_alt") else tag
        else: neu_ = tag
        for k, wert in (("amt", p.get("amt")), ("partei", p.get("partei"))):
            if not da: wert = None
            l = L[k]
            if l and l[-1][2] is None and l[-1][0] != wert: l[-1][2] = tag
            if wert and (not l or l[-1][2] is not None): l.append([wert, neu_, None] + ([p.get("heimat") if wert in ("Bürgermeister", "Vize-Bürgermeister", "Vorsitz Regionalrat") else None] if k == "amt" else []))

def vakanz(s, rnd):
    """192 Hat ein Ressort einen Halter, aber keinen Minister (Tod, Anklage, Wechsel), besetzt seine Partei es neu, für alle gleich."""
    r_ = s.regierung or {}
    if r_.get("uebergang") or not r_.get("ressorts"): return
    from . import personen as _PE
    besetzt = {p["amt"] for p in aktive(s) if p.get("amt")}; psz = getattr(s, "sitze_parteien", None) or {}
    for r, f in r_["ressorts"].items():
        if not f or r in besetzt or f not in _V.HAUPT: continue
        mitgl = _V.MITGLIEDER.get(f, [_V.HAUPT[f]]); wer = (r_.get("ressort_partei") or {}).get(r)
        if not mitgl: continue   # Fraktion hat sich in derselben Woche aufgelöst (Absturz in der Eichrunde, Startwert 13)
        if wer not in mitgl: wer = max(mitgl, key=lambda q: psz.get(q, 0))
        rang = sorted([p for p in aktive(s, wer) if not p.get("amt") and alter(s, p) >= 21 and not _gesperrt(s, p) and not ohne_ministeramt(s, p) and not _PE.angeklagt(s, p)], key=lambda p: (not p["chef"], -pw(p)))
        if not rang: rang = [bedarf(s, wer, regierung=True)]
        if SP.ist(wer) and len(rang) > 1: rang = minister_wahl(s, wer, f, [r], rang, {})
        rang[0]["amt"] = r; s.melde(f"{rang[0]['name']} ({wer}) übernimmt das Ressort {r}")

def chef(s, partei): return next((p for p in s.politiker if p["partei"] == partei and p["chef"] and p["status"] == "aktiv"), None)
def aktive(s, partei=None): return [p for p in s.politiker if p["status"] == "aktiv" and (partei is None or p["partei"] == partei)]

_SPIEL = [None]   # v338 (O2) laufendes Spiel für die Sitze je Partei
def obergrenze(p):
    a = p["amt"] or ""
    if a in ("Ministerpräsident", "Wechsel-Ministerpräsident"): return 99   # v338 (Lücke 156) wie beim Ministerpräsidenten bis 99
    if a == "Staatspräsident": return 95
    if a in GROSSE3 or a == "Oppositionsführer": return 90
    if a and a != "Bürgermeister": return 80
    # v338 (Entscheidung vom 4. Dezember 2026, O2) der Parteichef ohne Amt wächst nach der Stärke seiner Partei (Sitze in der Knesset),
    # ab 15 bis 80, ab 10 bis 70, ab 7 bis 60, ab 4 bis 50, mit 1 bis 3 bis 40, ohne Sitz wie ohne Amt bis 30 (S). Vorher wuchs jeder
    # Parteichef bis 70, auch Marzel als Chef von Otzma ohne Sitz
    if p["chef"]: return grenze_partei(p.get("partei"))
    if a == "Bürgermeister": return 70 if p.get("heimat") in ("Jerusalem", "Tel Aviv-Jaffa", "Haifa") else 55   # v338 (Lücke 65, Abweichung) übrige Städte 55
    if a == "Vorsitz Regionalrat": return 45
    if a == "Vize-Bürgermeister": return 35
    # v338 (Entscheidung vom 4. Dezember 2026) ohne Amt 30 unter der Grenze des Chefs nach Parteistärke, mindestens 30. In einer Partei
    # ohne Sitz und ohne Partei bis 20 (Prominente liegen ohnehin darüber und sinken nur langsam)
    if not p.get("partei"): return 20
    g = grenze_partei(p["partei"])
    return 20 if g <= 30 else max(30, g - 30)

def grenze_partei(pt):
    """v338 (Entscheidung vom 4. Dezember 2026, O2) Grenze des Parteichefs ohne Amt nach Sitzen der Partei in der Knesset, ab 15 bis 80,
    ab 10 bis 70, ab 7 bis 60, ab 4 bis 50, mit 1 bis 3 bis 40, ohne Sitz bis 30 (S)"""
    s_ = _SPIEL[0]
    n = ((getattr(s_, "sitze_vor_wahl", None) or {}).get(pt) or (getattr(s_, "sitze", None) or {}).get(pt) or 0.0) if s_ is not None else 0.0
    return 80 if n >= 15 else 70 if n >= 10 else 60 if n >= 7 else 50 if n >= 4 else 40 if n >= 1 else 30

# ---- Ämter nach einer Regierungsbildung (Übergangen, Anspruch nach Erwartung, v316) ----
# 241 (Berichtigung, Widerspruch zwischen Doc und Code, Doc Übergangen, Zeile Vergabe). Minister werden nie entlassen, umgebildet wird
# nur bei einer Nachverhandlung, und übergangen ist dabei nur, wer sein Amt verliert, obwohl er nach Rang noch Anspruch hätte. Der Code
# gab bei jeder Vergabe (Erweiterung, Nachverhandlung, Austritt eines Partners, Rotation) allen ohne Amt mit Anspruch erneut +30, so
# summierte sich der Groll (Lauf 1, Erweiterung Oktober 2015, Regev und Danon Groll 100). Jetzt gilt der volle Groll nur bei der
# Bildung einer Regierung, sonst nur für den, der sein Amt verliert. Schalter KT_AN=uebergangen_neu (nach Messung Standard)
ANSPRUCH_RANG = "anspruch_rang" not in _AUS   # 262
AMT_ENTZUG = "amt_entzug" not in _AUS   # 274 (FI, Entscheidung vom 12. Dezember 2026), Messschalter KT_AUS=amt_entzug
_UEBERG_NEU = "uebergangen_neu" not in _AUS   # Standard seit Bericht v30, Messschalter KT_AUS=uebergangen_neu
PLAETZE_GEWICHT = "plaetze_gewicht" in _AN   # Vorschlag EW (Bericht v32)
def aemter(s, neu=False):
    _amt_alt = {p["name"]: p.get("amt") for p in s.politiker if p.get("amt") and p.get("status") == "aktiv"}
    # Folgeauftrag zu v16, AB (Vorschlag, Entscheidung offen). Fortführung, wer ein Ressort hält, behält es, solange seine Fraktion es
    # hält. Das Doc sagt, Minister werden nie entlassen, umgebildet wird nur bei einer Nachverhandlung. Vorher verteilte jede
    # Regierungsbildung alle Ämter neu, Ya'alon verlor 2015 die Verteidigung an Sa'ar oder Shalom. Von Pascal entschieden (AI,
    # 7. Dezember 2026), Schalter KT_AUS=fortfuehrung nur zum Vergleich
    _vorher = {} if "fortfuehrung" in _AUS else {p["amt"]: p for p in s.politiker if p.get("amt") and p.get("status") == "aktiv"}
    for p in s.politiker:
        if p["amt"] not in ("Bürgermeister", "Staatspräsident", "Vize-Bürgermeister", "Vorsitz Regionalrat"): p["amt"] = None
    koal = s.regierung.get("koalition") or (); halter = s.regierung.get("ressorts") or {}
    sz = {FRAKTION_DER_LISTE[L]: n for L, n in s.sitze.items() if L in FRAKTION_DER_LISTE}
    ges = sum(sz.get(f, 0) for f in koal) or 1
    for f in koal:
        mitgl = _V.MITGLIEDER.get(f, [_V.HAUPT[f]])
        ps = [p for p in aktive(s) if p["fraktion"] == f or p["partei"] in mitgl]   # 49 die Leute aller Parteien der Fraktion
        _sp = getattr(s, "sitze_parteien", None) or {}; teile = [q for q in mitgl if _sp.get(q)]; mehrere = len(teile) > 1
        if not mitgl: continue   # 282 die Partei hat sich gerade aufgelöst (Absturz, wie in vakanz)
        ch = chef(s, mitgl[0])
        ress = sorted([r for r, h in halter.items() if h == f], key=lambda r: _V.RANG[f].index(r) if r in _V.RANG[f] else 99)
        rot_ = getattr(s, "rotation", None)
        if ch and rot_ and f == rot_.get("zweiter") and f != koal[0]:
            ch["amt"] = "Wechsel-Ministerpräsident"   # v338 (Lücke 56) Posten mit Gewicht 4
        elif ch and ch.get("amt") == "Bürgermeister": pass   # 154 (BJ) erst nach dem Einzug in die Knesset
        elif ch:
            if f == koal[0]: ch["amt"] = "Ministerpräsident"
            elif ress and not SP.fuehrt(f) and not ohne_ministeramt(s, ch):   # 46 beim Spieler wird auch das Ressort des Chefs gefragt
                gross3 = [r for r in ress if r in ("Verteidigung", "Finanzen", "Außen")]   # v338 (Lücke 97) große drei zuerst
                r0 = next((r for r in ress if _vorher.get(r) is ch), None) or (gross3[0] if gross3 else ress[0]); ress.remove(r0); ch["amt"] = r0   # 46 Computerchefs behalten ihr Ressort
        # v338 (Abweichung 9) eine Zusage aus Anschluss oder Verzicht ist ein Ressort der Partei, die sie gegeben hat, und zählt gegen
        # ihren Ressortanteil (Vorbild Kahlon 2019 mit Finanzen). Ü das Ressort mit dem niedrigsten Rang
        for q in [x for x in s.politiker if x.get("status") == "aktiv" and x.get("zusage_bei") == f and x is not ch]:
            if ress: q["amt"] = ress.pop(-1)
            else: q["amt"] = "Minister"
        rang = sorted([p for p in ps if p is not ch and p["amt"] is None and alter(s, p) >= 21
                       and not (p.get("sperre_bis") and s.datum.isoformat() < p["sperre_bis"]) and not ohne_ministeramt(s, p)], key=lambda p: -pw(p))   # v337 (I) Sperre
        # v338 (Lücke 62) Vergabe nach Führungsstil, Gefolgsleute zuerst zieht die eigene Gruppe nach vorn, hart schiebt Rivalen ans Ende
        mensch_ = SP.fuehrt(f)   # der Spieler wählt seine Minister selbst, der Typ seines Chefs entscheidet nichts
        if mensch_ and ch and not ch["amt"] and ch.get("status") == "aktiv" and not ohne_ministeramt(s, ch): rang = [ch] + rang   # 46
        if mehrere: pass   # 49 je Partei weiter unten
        elif mensch_: rang = minister_wahl(s, mensch_, f, ress, rang, _vorher)
        elif ch and ch["typ"] in ("Karrierist", "Volkstribun"):
            rang.sort(key=lambda p: (0 if (p["milieu"], p["anteil"]) == (ch["milieu"], ch["anteil"]) else 1))
        elif ch and ch["typ"] == "Egoist":
            # v338 (Abweichung 62) Rivale ist, wer einen Flügel anführt oder 80 % vom Politikerwert des Chefs hat und ihm nicht loyal ist.
            # Loyal ist ein Loyalist, dem der Chef näher ist als die Partei
            pp = A.POS.get(_V.HAUPT[f]) or {}
            def _loyal(p):
                if p["typ"] != "Loyalist" or not pp: return False
                return sum(abs(p["pos"][a] - ch["pos"][a]) for a in "SNRWF") < sum(abs(p["pos"][a] - pp.get(a, 0)) for a in "SNRWF")
            rang.sort(key=lambda p: (1 if (p.get("fluegel_anfuehrer") or pw(p) >= 0.8 * pw(ch)) and not _loyal(p) else 0))
        _behalten = 0
        for r_ in list(ress):
            q_ = _vorher.get(r_)
            if q_ is not None and q_ in rang and q_.get("fraktion") == f: q_["amt"] = r_; ress.remove(r_); rang.remove(q_); _behalten += 1
        # für Karrieristen und Egoisten zuerst die großen drei
        gross3 = [r for r in ress if r in ("Verteidigung", "Finanzen", "Außen")] if not mensch_ else []
        if gross3:
            ke = [p for p in rang[:len(ress)] if p["typ"] in ("Karrierist", "Egoist")]
            andere = [r for r in ress if r not in gross3]
            ress = gross3[:len(ke)] + [r for r in ress if r not in gross3[:len(ke)]] if ke else ress
            rang = ke + [p for p in rang if p not in ke] if ke else rang
        n_erw = round(sz.get(f, 0) / ges * len(A.RESSORTS)) - (0 if f == koal[0] else 1)   # Nachtrag 4, B1 b, Plätze Sitzanteil mal Zahl der Posten (10, mit kleinen Ministerien 16)
        if f == koal[0] and _V.KOPFG is not None: n_erw = max(1, round((sz.get(f, 0) / ges * _V.TOPF - _V.KOPFG) / 2))   # AZ 2 a (Prüfung, KT_AN=kopf_mp)
        # 246 (ES b, von Pascal entschieden, Folgeauftrag zu v30). Wer sein Ressort nach der Fortführung behält, besetzt einen der
        # erwarteten Plätze und ist nicht übergangen. Der Rang der übrigen zählt ab dem ersten freien Platz, die Erwartung deshalb ohne
        # die behaltenen. Schalter KT_AUS=platz_fortf
        if "platz_fortf" not in _AUS: n_erw -= _behalten
        # Vorschlag EW (Bericht v32, Punkt E, Entscheidung offen, KT_AN=plaetze_gewicht, S). Leere Plätze zählen nur, wenn die Partei
        # weniger Gewicht bekommen hat, als ihr nach Sitzanteil zusteht (wie das Standardangebot in Block 1, Sitzanteil mal Topf, die
        # Partei des Ministerpräsidenten mit dem Amt als 4). Der Likud 2015 hat 3 der 10 Ressorts, aber die schweren (Verteidigung 3,
        # Außen 3, Bau 2) und das Amt, zusammen 12 bei 11,8 erwartet. Dann ist niemand übergangen, nur weil das Spiel 10 Ressorts hat
        if PLAETZE_GEWICHT and n_erw > len(ress):
            erh_ = sum(A.GEWICHT.get(r, 0) for r, h in halter.items() if h == f) + ((_V.KOPFG or 0) if f == koal[0] else 0)
            soll_ = sz.get(f, 0) / ges * (_V.TOPF if _V.KOPFG is not None else A.ges_gewicht())   # Punkt D
            if erh_ >= soll_ - 1: n_erw = len(ress)
        # v338 (Abweichung 62) Zusagen aus der Anwerbung werden zuerst erfüllt, wer dafür nach hinten rückt, kann übergangen sein
        zus0 = {z["person"] for z in getattr(s, "zusagen", []) if z.get("art") in ("Amt", "Ministeramt") and z.get("partner") == _V.HAUPT.get(f)}
        if zus0 and not mensch_: rang = [p for p in rang if p["name"] in zus0] + [p for p in rang if p["name"] not in zus0]
        # v338 (Lücke 63) Bedarf, kann niemand einen gewonnenen Posten übernehmen, kommt ein Mitglied dazu
        while len(rang) < len(ress):
            q = bedarf(s, _V.HAUPT[f], regierung=True)   # v338 (Lücke 247) ohne Mindestbekanntheit
            q["name"] = f"Bedarf {_V.HAUPT[f]} {s.datum.isoformat()} {len(rang)}"; rang.append(q)
        if mehrere and ress: rang = posten_je_partei(s, f, teile, ress, rang, _sp, _vorher)
        zus = {z["person"] for z in getattr(s, "zusagen", []) if z.get("art") in ("Amt", "Ministeramt") and z.get("partner") == _V.HAUPT.get(f)}
        # 262 (Berichtigung, Widerspruch zwischen Doc und Code, Doc Übergangen, Zeilen Rang, Anspruch, Vergabe, Groll). Der Anspruch
        # folgt dem Rang nach Politikerwert, der Führungsstil ändert nur die Vergabe. Wen ein harter Chef als Rivalen ans Ende schiebt,
        # der landet hinter seinem Anspruch und ist übergangen. Der Code nahm den Platz nach der Vergabe als Anspruch, ein Rivale war so
        # nie übergangen (Ya'alon 2016, Lauf 0, Platz 8 nach der Vergabe). Schalter KT_AUS=anspruch_rang nur zum Vergleich
        _pw_rang = sorted(rang, key=lambda x: -pw(x)) if ANSPRUCH_RANG else None
        for i, p in enumerate(rang):
            if i < len(ress):
                p["amt"] = ress[i]; x_ = p.pop("abgesetzt", None)   # 102 ein Ministerium macht das verlorene Bürgermeisteramt wieder gut
                if x_: p["groll_person"][x_[0]] = max(0.0, p["groll_person"].get(x_[0], 0.0) - x_[1])
            # Vorschlag ES a (10. Dezember 2026, Entscheidung offen, KT_AN=minister_rest). Bekommt die Partei weniger Ressorts, als sie
            # Plätze erwartet, besetzt sie die leeren Plätze mit Ministern ohne eines der 10 Ressorts im Spiel (echt kleine Ministerien,
            # Regev 2015 Kultur und Sport, der Likud hatte 12 Minister bei 3 der 10 Ressorts). Dann gilt kein Amt trotz Anspruch nicht,
            # wer hinter seinem Anspruch landet, bekommt die +10 je Platz wie bei den Ressorts
            elif "minister_rest" in _AN and ch and i < n_erw: p["amt"] = "Minister"
            anspr = (_pw_rang.index(p) if ANSPRUCH_RANG else i) + TOLR[p["typ"]]
            # v338 (Abweichung 62, Doc 1198) beim Karrieristen halbiert ein Amt über seinem Anspruch den Groll gegen den Chef sofort,
            # hatte er nach Rang keinen Anspruch, reicht jedes Amt. Anspruch ist sein Platz nach Politikerwert (Ü)
            if p["typ"] == "Karrierist" and i < len(ress) and ch and p is not ch:
                platz = sorted(rang, key=lambda x: -pw(x)).index(p)
                if platz >= max(0, n_erw) or i < platz:
                    p["groll_person"][ch["name"]] = p["groll_person"].get(ch["name"], 0.0) / 2
            if anspr < max(0, n_erw):
                roh = 30 if (i >= len(ress) and not p["amt"]) else (min(20, 10 * (i - anspr)) if i > anspr else 0)
                if _UEBERG_NEU and not neu and not (_amt_alt.get(p["name"]) and not p["amt"]): roh = 0   # 241
                if roh and ch: groll_person(p, ch["name"], roh * UEBERG[p["typ"]] * ANTF[p["anteil"]])
            # 274 (FI, Entscheidung von Pascal vom 12. Dezember 2026, Messschalter KT_AUS=amt_entzug). Wer in einer Nachverhandlung sein Ressort verliert,
            # obwohl er Anspruch hätte, bekommt Groll wie bei einer gebrochenen Zusage (+60) gegen den Chef, ohne den Faktor des Typs für
            # übergangen, weil ihm etwas genommen wird, das er hatte. Vorbild Ya'alon 2016 (Doc Nachverhandlung, Zeile Schutz)
            if AMT_ENTZUG and not neu and ch and p is not ch and _amt_alt.get(p["name"]) and not p["amt"] and anspr < max(0, n_erw):
                groll_person(p, ch["name"], 60 * ANTF[p["anteil"]])
            if p["name"] in zus and not p["amt"] and ress and ch:
                groll_person(p, ch["name"], 60 * UEBERG[p["typ"]] * ANTF[p["anteil"]])   # v338 (Lücke 62) gebrochene Zusage +60
                s.zusagen = [z for z in s.zusagen if z["person"] != p["name"]]
                # v338 (Abweichung 29) in einer gemeinsamen Fraktion senkt eine gebrochene Zusage die Zufriedenheit mit der Fraktion
                if p.get("partei") and p["partei"] != _V.HAUPT.get(f) and p["partei"] in _V.MITGLIEDER.get(f, []):
                    fzk = s.__dict__.setdefault("frak_zufrieden", {}); fzk[(f, p["partei"])] = max(0.0, fzk.get((f, p["partei"]), 60.0) - 30)
    for x in s.regierung.get("ohne_gb") or ():   # 105 Minister ohne Geschäftsbereich, der Chef, sonst der Bekannteste, der darf
        f = FRAKTION_DER_PARTEI.get(x)
        if f not in koal or any(p.get("partei") == x and p.get("status") == "aktiv" and p.get("amt") in A.RESSORTS for p in s.politiker): continue
        ch = chef(s, x); kann = [p for p in aktive(s) if p["partei"] == x and p["amt"] is None and alter(s, p) >= 21 and not ohne_ministeramt(s, p)]
        q_ = _vorher.get("Minister"); q_ = q_ if q_ in kann else ch if ch in kann else max(kann, key=pw, default=None)
        if q_: q_["amt"] = "Minister"
    # Oppositionsführer, Chef der größten Partei außerhalb
    opp = [f for f in sz if f not in koal and sz[f]]
    if opp:
        f = max(opp, key=lambda x: sz[x]); ch = chef(s, _V.MITGLIEDER.get(f, [_V.HAUPT[f]])[0])
        if ch and ch["amt"] is None: ch["amt"] = "Oppositionsführer"

def posten_je_partei(s, f, teile, ress, rang, sitze, vorher):
    """49. In einer gemeinsamen Fraktion gehen die Ressorts nach Stärke an die Parteien (D'Hondt), eine ausgehandelte Forderung an die
    Partei, die sie gestellt hat. Jede Spielerpartei wählt ihre Leute selbst."""
    halter = s.regierung.get("ressorts") or {}; fest = s.regierung.get("ressort_partei") or {}
    hat = {q: sum(1 for p in s.politiker if p.get("status") == "aktiv" and p.get("partei") == q and p.get("amt") and (halter.get(p["amt"]) == f or p["amt"] == "Ministerpräsident")) for q in teile}
    an = {}
    for r in ress:
        q = fest.get(r) if fest.get(r) in teile else max(teile, key=lambda x: sitze.get(x, 0) / (hat[x] + 1))
        an[r] = q; hat[q] += 1
    wahl = {}; vergeben = []
    for q in teile:
        rq = [r for r in ress if an[r] == q]; leute = [p for p in rang if p.get("partei") == q]
        if not rq: continue
        ch_ = next((p for p in leute if p.get("chef")), None)   # 199 der Parteichef zuerst, er nimmt das wichtigste Ressort seiner Partei
        if ch_ is not None: leute = [ch_] + [p for p in leute if p is not ch_]
        rq.sort(key=lambda r: _V.RANG[f].index(r) if r in _V.RANG.get(f, ()) else 99)
        if SP.ist(q) and leute: leute = minister_wahl(s, q, f, rq, leute, vorher)
        for r, p in zip(rq, leute): wahl[r] = p; vergeben.append(p)
    rest = [p for p in rang if not any(p is x for x in vergeben)]
    vorne = [wahl[r] if r in wahl else (rest.pop(0) if rest else None) for r in ress]
    return [p for p in vorne if p is not None] + rest

def minister_wahl(s, partei, f, ress, rang, vorher):
    """Der Spieler besetzt die neuen Ressorts seiner Partei (Doc Verteilung der übrigen Ressorts, Zeile Minister). Wer sein Ressort schon
    hält, behält es, entlassen gibt es nicht. Gibt die Reihenfolge zurück, in der aemter die Ressorts vergibt. Folgen für Übergangene wie
    beim Computer."""
    # 46 (1.1.2) gefragt wird für jedes Ressort der Partei, sobald eines neu zu besetzen ist, der bisherige Inhaber steht als Vorschlag da
    alt_ = {r: vorher[r] for r in ress if vorher.get(r) is not None and any(vorher[r] is p for p in rang)}
    if not rang or len(alt_) == len(ress): return rang
    neu_ = list(ress); frei = list(rang)
    rest_ = [p for p in frei if not any(p is q for q in alt_.values())]
    vor = {r: (alt_[r]["name"] if r in alt_ else (rest_.pop(0)["name"] if rest_ else None)) for r in neu_}
    will = {p["name"] for p in sorted(frei, key=lambda x: -pw(x))[:len(neu_)]}
    info = {p["name"]: [round(p.get("bek", 0)), round(p.get("bel", 50)), p["name"] in will] for p in frei}
    _, par = SP.frage_jetzt(partei, "ministeramt", "Kabinett", {"ressorts": neu_, "kandidaten": [p["name"] for p in frei], "vorschlag": vor, "info": info}, ["festlegen"])
    wahl = dict(vor, **(par.get("minister") or {})); gewaehlt = []
    for r in neu_:
        q = next((p for p in frei if p["name"] == wahl.get(r) and p not in gewaehlt), None)
        gewaehlt.append(q or next((p for p in frei if p not in gewaehlt and p["name"] not in wahl.values()), None) or next((p for p in frei if p not in gewaehlt), None))
    gewaehlt = [q for q in gewaehlt if q is not None]
    return gewaehlt + [p for p in rang if p not in gewaehlt]

# Bericht v33, Punkt B, nur Messung. Woher der Groll kommt, aufsummiert je (Art, gegen, Quelle). Quelle ist die aufrufende Regel, bei
# Entscheidungen dazu, ob die eigene Partei das Gesetz eingebracht hat oder ein Partner. Ohne Wirkung auf das Spiel
_QTAG = [None]
def _quelle():
    import sys as _sq
    f = _sq._getframe(3); n = f.f_code.co_name
    if n == "_gesammelt": n = f.f_back.f_code.co_name
    if n == "_entscheidung": n = "entscheidung"
    return n + (":" + _QTAG[0] if _QTAG[0] and n == "entscheidung" else "")
def _q_merk(p, art, gegen, wert):
    if wert > 0:
        k = f"{art}|{gegen}|{_quelle()}"; d = p.setdefault("groll_q", {}); d[k] = d.get(k, 0.0) + wert
_ABSTIMMUNG = [False]   # 509, gerade wird eine Abstimmung verbucht
def groll_person(p, gegen, wert):
    _q_merk(p, "person", gegen, wert)
    if _ABSTIMMUNG[0]:   # 509 Anteil aus Abstimmungen getrennt, er sperrt keine Koalition
        a = p.setdefault("groll_abst", {}); a[gegen] = a.get(gegen, 0.0) + max(0.0, min(wert, 100.0 - p["groll_person"].get(gegen, 0.0)))
    p["groll_person"][gegen] = min(100.0, p["groll_person"].get(gegen, 0.0) + wert)
    p.setdefault("groll_max", {})[gegen] = max(p.get("groll_max", {}).get(gegen, 0.0), p["groll_person"][gegen])

def groll_partei(p, partei, wert):
    _q_merk(p, "partei", partei, wert)
    p["groll_partei"][partei] = min(100.0, p["groll_partei"].get(partei, 0.0) + wert)

def _stapel(werte):
    """v338 (Befund 110, Entscheidung vom 4. Dezember 2026) Groll aus einem Gesetz stapelt sich nicht über die Achsen. Die stärkste
    Achse zählt voll, jede weitere ein Viertel, wie bei roten Linien und Stimmung."""
    w = sorted((x for x in werte if x > 0), reverse=True)
    return (w[0] + 0.25 * sum(w[1:])) if w else 0.0

_ENT_TAG = {}
def _gesammelt(samm):
    for (pid, art, gegen), werte in samm.items():
        p_, wert = werte[0], _stapel(werte[1:])
        _QTAG[0] = _ENT_TAG.get((pid, gegen)) if art == "partei" else None   # nur Messung
        if wert <= 0: continue
        if art == "partei": groll_partei(p_, gegen, wert)
        else: groll_person(p_, gegen, wert)
    _QTAG[0] = None; _ENT_TAG.clear()

def _merk(samm, p, art, gegen, wert):
    k = (id(p), art, gegen)
    if k not in samm: samm[k] = [p]
    samm[k].append(wert)

# ---- Entscheidung gegen die eigene Position (Abstimmung) ----
# Groll gegen die eigene Partei aus ihren Entscheidungen zählt halb (S). Wer in der Partei bleibt, trägt ihre Linie mit, gegen fremde
# Parteien bleibt es beim vollen Wert. Mit dem vollen Wert bekam ein Politiker des Likud in der Regierung im Schnitt etwa 70 Punkte
# im Jahr, bei einem Abbau von 65 (prinzipientreu), der Likud verlor in vier Jahren 15 bis 20 Politiker (echt 1 bis 2)
EIGENE_PARTEI = 0.5
# Nachtrag 1 Punkt 2 zu Bericht v32 (Bericht v33, Eichung in vorhandenem Mechanismus, markiert (S)). Groll gegen die eigene Partei,
# wenn sie als Regierungspartei ein Zugeständnis an die Partner mitträgt (Koalitionsgesetz eines Partners, Gesetz eines Partners),
# zählt mit diesem Faktor. Das Doc unterscheidet hier nicht zwischen eigenem Antrieb und Zugeständnis, die Messung v335 zeigt aber,
# dass diese Quelle gut die Hälfte des Grolls der Likud-Abgänge liefert. Gemessen v337 (0,5) und v338 (0,25) gegen v335 (1,0).
# 0,5 senkt die Abgänge von Regev und Danon von 12 und 13 auf je 9 Läufe und lässt Sa'ar in 16 Läufen gehen, 0,25 hielte auch Sa'ar
# (8 Läufe) und verletzt damit die Gegenprobe Sa'ar 2020. Standard 0,5 (S, 268), Messwert KT_PARTNER_GROLL
PARTNER_GROLL = float(os.environ.get("KT_PARTNER_GROLL", "0.5"))
VOLLER_AUSSCHLAG = 25.0   # (S) Schritt auf der Achse, der vollen Groll bringt, wie das Inhaltsfenster

def _stufe_milieu(m, a):
    g = W.M.D["gewichte"].get(m, {}).get(a, 0); return 30 if g >= 30 else (15 if g >= 20 else 5)

def lage_bremse(s, g, m):
    """v336: Druck der Kennzahl, die das Gesetz verbessert, im Milieu m. Groll mal (1 minus Druck). Wer die Lage spürt,
    ärgert sich nicht über Ideologie (S)."""
    from . import land as LD
    if not m or m not in LD.MIL: return 1.0
    dr = LD.druck_milieu(s, m); best = 0.0
    for k, gs in LD.VERBESSERT.items():
        if k in dr and any(x == g for x, _ in gs): best = max(best, dr[k])
    return 1.0 - best

def einbringen_groll(s, g, d, f):
    """v338 (Lücke 36, Doc Austritt Zeile Groll) Bringt eine Partei das Gesetz selbst ein, zählt schon das Einbringen gegen sie voll."""
    ax = A.G[g]["achsen"]
    if not ax: return
    vorher, nach = {}, {}
    for a, e in ax.items():
        if e["betrag"]: from . import gesetze as _GZ; vorher[a] = e["start"]; nach[a] = _GZ.betrag_nach(g, a, e, d)   # v338 (Lücke 205)
        else:
            i = max(0, min(len(e["opts"]) - 1, e["start"] + d)); vorher[a] = e["opts"][e["start"]][1]; nach[a] = e["opts"][i][1]
    # v338 (Lücke 118) Groll gegen jede Partei, nicht nur die eigene. Einbringen zählt gegen die einbringende Partei bei allen Politikern
    einbringer = _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)])
    samm = {}
    for p in aktive(s):
        m = p["milieu"] if p["milieu"] in W.M.D["gewichte"] else None
        for a in ax:
            if abs(nach[a] - p["pos"][a]) <= abs(vorher[a] - p["pos"][a]): continue
            st = (_stufe_milieu(m, a) if m else 15) * lage_bremse(s, g, m)
            ziel = [p["partei"]] if p["fraktion"] == f else [x for x in einbringer if x]
            for x in ziel: _merk(samm, p, "partei", x, (EIGENE_PARTEI if x == p["partei"] else 1.0) * st * ENTSCH[p["typ"]] * ANTF[p["anteil"]])
    _gesammelt(samm)

def groll_gegen(s, g, d, parteien):
    """v338 (Abweichung 36, Doc Austritt Zeile Groll) eine Entscheidung einer Partei gegen seine Position (Zugeständnis in einer
    Verhandlung, neue Haltung) bringt jedem Politiker Groll gegen diese Partei, +30 auf einer Kernachse seines Milieus, +15 auf einer
    Nebenachse, +5 auf einer Randachse, mal Anteil wie beim Ärger und Typ wie bei Entscheidungen."""
    if g not in A.G or not A.G[g]["achsen"] or not d: return
    ax = A.G[g]["achsen"]; vorher, nach = {}, {}
    for a, e in ax.items():
        if e["betrag"]: from . import gesetze as _GZ; vorher[a] = e["start"]; nach[a] = _GZ.betrag_nach(g, a, e, d)   # v338 (Lücke 205)
        else:
            i = max(0, min(len(e["opts"]) - 1, e["start"] + d)); vorher[a] = e["opts"][e["start"]][1]; nach[a] = e["opts"][i][1]
    samm = {}
    for p in aktive(s):
        m = p["milieu"] if p["milieu"] in W.M.D["gewichte"] else None
        for a in ax:
            if abs(nach[a] - p["pos"][a]) <= abs(vorher[a] - p["pos"][a]): continue
            st = (_stufe_milieu(m, a) if m else 15) * lage_bremse(s, g, m)
            for x in parteien:
                if x: _merk(samm, p, "partei", x, (EIGENE_PARTEI * PARTNER_GROLL if x == p["partei"] else 1.0) * st * ENTSCH[p["typ"]] * ANTF[p["anteil"]])
    _gesammelt(samm)

ANLIEGEN_BEITRITT = "anliegen_beitritt" not in _AUS   # 286 (FJ, Folgeauftrag zu v34, Entscheidung 2, stärkere Fassung), Schalter KT_AUS=anliegen_beitritt
def beitritt_anliegen(s, f, halter, gesetz):
    """Folgeauftrag zu v33, Entscheidung 13 (FJ, Regel für alle Überzeugten, hinter KT_AN=anliegen_beitritt). Tritt eine Partei einer
    Regierung bei und kommt im Abkommen auf der Kernachse eines Überzeugten in ihr nichts für ihn heraus (kein Koalitionsgesetz der
    Partei auf dieser Achse, kein Ressort der Partei, das für diese Achse zuständig ist), zählt das für ihn wie ein Zugeständnis an die
    Partner (Groll gegen die eigene Partei wie in groll_gegen, Kernachse 30, eigene Partei mal EIGENE_PARTEI mal PARTNER_GROLL, mal Typ
    und Anteil). Kernachse ist hier sein Anliegen (252, die Achse mit der größten Abweichung von der Mitte seines Milieus)."""
    if not ANLIEGEN_BEITRITT or f not in _V.F: return
    ps = _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)])
    ress = [r for r, h in (halter or {}).items() if h == f and not str(r).startswith("_")]
    achsen_r = {_V.HAUPTACHSE.get(r) for r in ress}
    kg_ax = set(A.G[gesetz[1]]["achsen"]) if (gesetz and gesetz[0] == f and gesetz[1] in A.G) else set()
    samm = {}
    for p in aktive(s):
        if p["typ"] != "Überzeugter" or p["partei"] not in ps: continue
        a, d = anliegen(p)
        if not a or a in achsen_r or a in kg_ax: continue
        # 286 (Entscheidung 2, Folgeauftrag zu v34). Voller Wert einer Entscheidung gegen die Kernachse, 30 mal Typ mal Anteil (Levy 22,5),
        # vorher als Zugeständnis an Partner mal EIGENE_PARTEI mal PARTNER_GROLL (5,6). KT_AN=anliegen_schwach für die schwache Fassung
        _w = (EIGENE_PARTEI * PARTNER_GROLL if "anliegen_schwach" in _AN else 1.0) * 30 * ENTSCH[p["typ"]] * ANTF[p["anteil"]]
        _merk(samm, p, "partei", p["partei"], _w)
        # Vorschlag zu FAF (KT_AN=anliegen_chef). Wie bei einer Entscheidung gegen die Kernachse auch +15 gegen den eigenen Chef (mal
        # Übergangen nach Typ und Anteil), der sich langsam abbaut
        if "anliegen_chef" in _AN:
            ch = chef(s, p["partei"])
            if ch and ch is not p: _merk(samm, p, "person", ch["name"], 15 * UEBERG[p["typ"]] * ANTF[p["anteil"]])
        s.__dict__.setdefault("anliegen_log", []).append([s.datum.isoformat(), p["name"], p["partei"], a])
    _gesammelt(samm)

VERHASST_GROLL = "verhasst_groll" in (os.environ.get("KT_AN") or "").split(",")
def koalition_groll(s):
    """v338 (Lücke 36) Koalition mit einer Partei, die für das Milieu eines Politikers verhasst ist, auch als Tolerierer.
    +30 gegen die eigene Partei und +30 gegen ihren Chef, der mit ihr koaliert."""
    koal = tuple(s.regierung.get("koalition") or ()) + tuple(s.regierung.get("tolerierer") or ())
    for p in aktive(s):
        if p["fraktion"] not in koal or p["milieu"] not in A.REL: continue
        verhasst = [f for f in koal if f != p["fraktion"] and any(A.REL[p["milieu"]].get(z, 0) <= -2 for z in A.ZIEL.get(_V.HAUPT.get(f), []))]
        teil_ = 1.0
        from . import themen as _THv
        if VERHASST_GROLL and (_THv.VERHASST_GRENZE or _THv.VERHASST_LAGER):   # 414, für Politiker nur mit KT_AN=verhasst_groll (72 Läufe, Barkat verließ den Likud 2015 in 49, Austritte 798 statt 371)
            teil_ = max([_THv.verhasst_teil(p["milieu"], x) for f in koal if f != p["fraktion"] for x in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)]) if x] or [0.0])
            verhasst = teil_ > 0
        if not verhasst: continue
        groll_partei(p, p["partei"], 30 * ANTF[p["anteil"]] * teil_)
        ch = chef(s, p["partei"])
        if ch and ch is not p: groll_person(p, ch["name"], 30 * UEBERG[p["typ"]] * ANTF[p["anteil"]] * teil_)   # v338 (Lücke 230)

def entscheidung(s, g, vorher, dafuer):
    _ABSTIMMUNG[0] = True
    try: _entscheidung(s, g, vorher, dafuer)
    finally: _ABSTIMMUNG[0] = False

def _entscheidung(s, g, vorher, dafuer):
    """Ein Gesetz ist durch. Wer in einer Fraktion sitzt, die dafür stimmte, und auf einer Achse weiter weg ist als vorher,
    bekommt Groll gegen die Partei (Kern +30, Neben +15, Rand +5), Kernachse auch +15 gegen den Chef. Ebenso die Gruppen."""
    ax = A.G[g]["achsen"]
    nach = {a: (e["start"] if e["betrag"] else e["opts"][e["start"]][1]) for a, e in ax.items()}
    dafuer_p = [x for f_ in dafuer for x in _V.MITGLIEDER.get(f_, [_V.HAUPT.get(f_)]) if x]
    samm = {}
    for p in aktive(s):
        m = p["milieu"] if p["milieu"] in W.M.D["gewichte"] else None
        for a in ax:
            if abs(nach[a] - p["pos"][a]) <= abs(vorher[a] - p["pos"][a]): continue
            st = (_stufe_milieu(m, a) if m else 15) * lage_bremse(s, g, m)
            if p["fraktion"] not in dafuer:
                # v338 (Lücke 118) Groll gegen die fremden Parteien, die dafür stimmten
                for x in dafuer_p: _merk(samm, p, "partei", x, st * ENTSCH[p["typ"]] * ANTF[p["anteil"]])
                continue
            _eig = bool(dafuer and p["fraktion"] == dafuer[0])
            _merk(samm, p, "partei", p["partei"], EIGENE_PARTEI * (1.0 if _eig else PARTNER_GROLL) * st * ENTSCH[p["typ"]] * ANTF[p["anteil"]])
            _ENT_TAG[(id(p), p["partei"])] = "eigen" if _eig else "partner"   # nur Messung
            if st == 30:
                ch = chef(s, p["partei"])
                if ch and ch is not p: _merk(samm, p, "person", ch["name"], 15 * UEBERG[p["typ"]] * ANTF[p["anteil"]])
    _gesammelt(samm)
    # v338 (Lücke 36) Entscheidung gegen eine Kernachse durch eine Partei aus dem eigenen Lager, +15 gegen deren Chef
    for p in aktive(s):
        if not p["fraktion"] or p["fraktion"] in dafuer: continue
        m = p["milieu"] if p["milieu"] in W.M.D["gewichte"] else None
        if not m: continue
        kern = [a for a in ax if _stufe_milieu(m, a) == 30 and abs(nach[a] - p["pos"][a]) > abs(vorher[a] - p["pos"][a])]
        if not kern: continue
        for f in dafuer:
            if f in _V.F and _V.LAGER.get((p["fraktion"], f)):
                ch = chef(s, _V.HAUPT[f])
                if ch and ch is not p: groll_person(p, ch["name"], 15 * UEBERG[p["typ"]] * ANTF[p["anteil"]])   # v338 (Lücke 230)
    for f in dafuer:
        for m, netto in _gruppen_netto(s, f, g, vorher, nach).items():
            for an, kurz in ANT_KURZ.items():
                k = (f, m, kurz); s.gruppen_groll[k] = max(0.0, min(100.0, s.gruppen_groll.get(k, 0.0) + netto * ANTF[an]))

def _gruppen_netto(s, f, g, vorher, nach):
    """Groll der Gruppen von f je Milieu, wenn das Gesetz g von vorher nach nach geht (vor dem Faktor des Anteils)."""
    out = {}
    for m, w in mitglieder_milieu(f).items():   # v337 (68) Gruppen der Mitglieder statt der Wähler
        if w < 0.05 or m not in W.M.D["spannen"]: continue
        plus, minus = [], []
        for a in vorher:
            lo, hi = W.M.D["spannen"][m][a][:2]; c = (lo + hi) / 2
            aus = abs(nach[a] - c) - abs(vorher[a] - c)
            if aus == 0: continue
            # nach Ausschlag wie die Laune der Wähler (Doc), ein Schritt zurück zur Gruppe baut Groll ab, halb so stark wie Freude
            # halb so groß ist wie Ärger (v337, 68b)
            st = _stufe_milieu(m, a) * min(1.0, abs(aus) / VOLLER_AUSSCHLAG) * (lage_bremse(s, g, m) if aus > 0 else 0.5)
            if _V.HAUPT.get(f) in rat(s): st *= 0.5   # v338 (Lücke 96) mit Rat zählt der Groll der Gruppen halb
            (plus if aus > 0 else minus).append(st)
        netto = _stapel(plus) - _stapel(minus)   # v338 (Befund 110) je Gesetz ohne Stapeln über die Achsen
        if netto != 0: out[m] = netto
    return out

def gruppen_kosten(s, f, g, d):
    """Kosten eines Schritts d beim Gesetz g bei den eigenen Gruppen, auf der Skala des Einbringens (eine Kernachse zählt 3, Doc
    Druck durch schlechte Kennzahlen, Zeile Regierung). Größter Groll einer Gruppe ab 10 % der Mitglieder durch 10. Gruppen
    unter 10 % bilden keinen Flügel und zählen nicht."""
    from . import gesetze as GZ
    ax = A.G[g]["achsen"]
    if not ax: return 0.0
    vorher, nach = {}, {}
    for a, e in ax.items():
        if e["betrag"]: vorher[a], nach[a] = e["start"], GZ.betrag_nach(g, a, e, d)
        else:
            i = max(0, min(len(e["opts"]) - 1, e["start"] + d)); vorher[a], nach[a] = e["opts"][e["start"]][1], e["opts"][i][1]
    netto = _gruppen_netto(s, f, g, vorher, nach)
    grs = gruppen(f); ges = sum(w for _, _, w in grs) or 1
    lang = {v: k for k, v in ANT_KURZ.items()}
    return max([netto.get(m, 0.0) * ANTF[lang[a]] for m, a, w in grs if w / ges >= 0.10] + [0.0]) / 10.0

# ---- Woche ----
def woche(s, rnd):
    # v338 (Abweichung 64) ±10 % je Jahr Lebenserwartung des Milieus gegen den Schnitt des Landes (nach Wahlberechtigten)
    schnitt = None
    if getattr(s, "leben", None):
        gw_ = {m: sum(R["wb"] * R["anteile"].get(m, 0) for R in W.M.D["regionen"].values()) for m in s.leben}
        schnitt = sum(s.leben[m] * gw_[m] for m in s.leben) / (sum(gw_.values()) or 1)
    for p in aktive(s):
        a = alter(s, p)
        pt = next(x for gr, x in TOD if a < gr)
        if schnitt is not None and p["milieu"] in s.leben:
            pt *= max(0.3, 1 - 0.1 * (s.leben[p["milieu"]] - schnitt))
        if rnd.random() < wochen_chance(pt):
            p["status"] = "tot"; s.melde(f"{p['name']} ({p['partei']}) stirbt mit {a}" if p.get("partei") else f"{p['name']} stirbt mit {a}")
            if p["chef"]: nachfolge(s, p["partei"], rnd, alt=p)
            continue
        if a >= 70 and p["amt"] is None and not p["chef"]:
            q = next(x for gr, x in RUHE if a < gr) * RUHE_TYP.get(p["typ"], 1) * (2 if p["partei"] is None else 1)
            if rnd.random() < 1 - (1 - q) ** (1 / 4): p["status"] = "ruhestand"; s.melde(f"{p['name']} geht in den Ruhestand"); continue
        og = obergrenze(p); b = p["bek"]
        cen = (getattr(s, "fin", {}).get(p["partei"]) or {}).get("center", 0) if p["partei"] else 0
        bek_wochen(p, 1 + 0.25 * cen, rnd)   # v338 (Lücken 65, 143, 161) Center, jede Woche zählt wie 1,25 oder 1,5 Wochen
        # 237 (Entscheidung von Pascal im Folgeauftrag zu v28, Punkt 2). Wer eines der höchsten Ämter innehatte (Ministerpräsident, Präsident,
        # Generalstabschef, Verteidigung, Finanzen, Äußeres), behält seinen Höchstwert der Bekanntheit. Messschalter KT_AUS=spitzen_bek
        if p.get("amt") in SPITZENAEMTER or p.get("herkunft") == "Generalstab": p["spitzenamt"] = p.get("spitzenamt") or p.get("amt") or "Generalstabschef"
        if b > og and rnd.random() < 2 / 52 and b - 1 >= 0.8 * p["max_bek"] and not (SPITZEN_BEK and p.get("spitzenamt")): p["bek"] -= 1
        p["max_bek"] = max(p["max_bek"], p["bek"])
        # Abbau: Partei −5 je 4 Wochen (pragmatisch doppelt, kompromisslos halb), Personen −0,5 nach nachtragend
        fa = {"pragmatisch": 2, "prinzipientreu": 1, "kompromisslos": .5}[p["anteil"]]
        for k in p["groll_partei"]: p["groll_partei"][k] = max(0.0, p["groll_partei"][k] - 1.25 * fa)
        for k in p["groll_person"]:
            rest = 0.5 * p.get("groll_max", {}).get(k, p["groll_person"][k]) if p["nachtragend"] == "nachtragend" else 0.0
            fa_ = {"pragmatisch": 2.0, "prinzipientreu": 1.0, "kompromisslos": 0.5}[p["anteil"]]   # v338 (Lücke 96)
            alt_ = p["groll_person"][k]
            p["groll_person"][k] = max(rest, alt_ - 0.125 * NACHTR[p["nachtragend"]] * fa_)
            if alt_ > 0 and k in p.get("groll_abst", {}): p["groll_abst"][k] *= p["groll_person"][k] / alt_
        for k in list(p.get("groll_kommunal") or {}):   # v338 (Abweichung 244) kommunaler Pokergroll baut gleich ab
            p["groll_kommunal"][k] = min(p["groll_kommunal"][k], p["groll_person"].get(k, 0.0))
    for k in list(s.gruppen_groll):
        fa = {"prag": 2, "prinz": 1, "kompr": .5}[k[2]]
        s.gruppen_groll[k] = max(0.0, s.gruppen_groll[k] - 1.25 * fa)
    # v338 (Lücke 124) Prüfungen, die im Doc alle 4 Wochen stehen, laufen jede Woche mit umgerechneten Chancen
    from . import parteien as _PAr; _PAr.richtung(s, rnd)   # v338 (Befund 113) Streit um das Zielmilieu vor den Austritten
    amtszeit_pruefen(s, rnd)
    austritte(s); herausforderungen(s, rnd); fluegel_anfuehrer(s, rnd); fluegel(s, rnd); gruendungen(s, rnd); gruendung_luecke(s, rnd); eintritte(s)
    rabbiner(s)   # v338 der Rabbiner folgt seinem Politiker
    zugang(s, rnd)

def bek_wochen(p, wochen, rnd):
    """v338 (Lücke 143, Doc Bekanntheit) Mit Posten (der Chef zählt wie ein Amt) gelten beide Chancen bis zur Grenze des Postens, ohne
    Posten nur die Chance 1 zu 52 bis 30. Wochen über 1 (Center, Großveranstaltungen) zählen als mehr Chancen."""
    og = obergrenze(p); b = p["bek"]
    if b >= og: return
    posten = bool(p.get("amt")) or p.get("chef")
    ch = (next(x for gr, x in BEK if b < gr) if b < 99 else 0) if posten else 0.0
    q = 1 - (1 - ch) * (1 - 1 / 52)
    if rnd.random() < 1 - (1 - q) ** wochen: p["bek"] += 1

def passt(p, partei):
    """Liegt die Partei in seinen Schmerzgrenzen (Übergang: gewichteter Abstand bis 50) und ist sein Groll unter 30?"""
    if p["groll_partei"].get(partei, 0) >= 30 or partei not in A.POS: return False
    m = p["milieu"]; g = W.M.D["gewichte"].get(m, {"S": 20, "N": 20, "R": 20, "W": 20, "F": 20})
    d = sum(g.get(a, 0) * abs(A.POS[partei][a] - p["pos"][a]) for a in "SNRWF") / max(1, sum(g.values()))
    return d <= 30

def _dbg_ruhig(s, fn):
    """Nur Messung. Führt eine Ausgabe zur Fehlersuche aus, ohne den Lauf zu verändern (Zufall des Spiels, Probeumfragen, Stand des
    Wählermodells werden danach zurückgesetzt). Vorher zog DBG-AUSTRITT eine Probeumfrage mit Zufall, der Lauf mit Ausgabe war ein
    anderer als ohne (Bericht v31)."""
    import copy
    z = s.zufall.getstate(); ph = dict(_PROBE_HUERDE); R0, TF0 = getattr(W.M, "R", None), W.TEILUNG_F[0]
    try: fn()
    finally: s.zufall.setstate(z); _PROBE_HUERDE.clear(); _PROBE_HUERDE.update(ph); W.M.R = R0; W.TEILUNG_F[0] = TF0

def _austritt_log(s, p, ch, g, art):
    """Bericht v33, Punkt B, nur Messung. Jeder Austritt mit den Quellen seines Grolls gegen Partei und Chef (brutto, vor dem Abbau)."""
    q = {k: round(v, 1) for k, v in (p.get("groll_q") or {}).items() if k.split("|")[1] in (p["partei"], ch["name"] if ch else None)}
    s.__dict__.setdefault("austritt_log", []).append([s.datum.isoformat(), p["name"], p["partei"], p["typ"], p["anteil"], round(g), art,
        round(p["groll_partei"].get(p["partei"], 0), 1), round(p["groll_person"].get(ch["name"], 0), 1) if ch else 0.0, q])

FBM_AUSSICHT = "austritt_aussicht" not in _AUS
# 341 (Folgeauftrag zu v44, Punkt 2, Vorschlag hinter Schalter KT_AN=neuheit_abspaltung, S 0,5). Eine Abspaltung erbt die Hälfte der Bindung
# ihrer Gruppen, das Gesicht ist den Wählern aus der alten Partei bekannt, der Neuheitsbonus gilt bei ihr halb. Doc-Prüfpunkt Bennett und
# Shaked Ende 2018, neue Partei etwa 3 % (im Spiel 7 bis 10 % an der ersten Wahl danach)
NEU_ABSPALTUNG = 0.5 if "neuheit_abspaltung" in _AN else 1.0
# 343 (Nachtrag 1 zu v44, Punkt 2, Vorschlag hinter Schalter KT_AN=neuheit_gesicht, S 0,5). Neuheit gehört zu einem neuen Gesicht. Wer schon
# in einer Partei war (Abspaltung, früheres Mitglied), bekommt den Neuheitsbonus halb, ein Neuling in der Politik ganz (Gantz 2019 gegen
# Bennett und Shaked 2018, Minister, Neue Rechte 3,22 %, und Sa'ar 2020, Neue Hoffnung 6 Sitze an der Wahl)
# 283 im neuen Wahlmodell im Standard. Abgelehnt war es, weil Gantz oft erst zu Kulanu ging und dann als bekannt galt, das gibt es seit 259 nicht mehr
NEU_GESICHT = "neuheit_gesicht" in _AN or (W._WN.AN and "neuheit_gesicht" not in _AUS)
def neu_gesicht(p):
    if not NEU_GESICHT or p is None: return 1.0
    return 0.5 if (p.get("partei") or p.get("ex_partei")) else 1.0
def austritte(s):
    _HEUTE[0] = s.datum.isoformat()
    for p in aktive(s):
        if not p["partei"] or p["chef"] or p["amt"] in (None,) and False: pass
        if not p["partei"] or p["chef"] or (p["amt"] and p["amt"] not in ("Bürgermeister",)): continue
        # 336 (FBM, Entscheidung Pascal 15. Dezember 2026, Doc Sperre „darf Mitglied bleiben“). Aus Groll geht nur, wer anderswo mehr
        # erwartet (Amt, Kandidatur, Spitze). Ein Gesperrter kann nirgends Chef, Kandidat oder Minister werden, er hat anderswo keine
        # Aussicht und bleibt. Sein Groll bleibt nach seinem Typ. Messschalter KT_AUS=austritt_aussicht
        if FBM_AUSSICHT and gesperrt_heute(p): continue
        ch = chef(s, p["partei"])
        g = p["groll_partei"].get(p["partei"], 0) + (p["groll_person"].get(ch["name"], 0) if ch else 0)
        mit, ohne = AUSTRITT[p["typ"]]
        if g < mit: continue
        # Folgeauftrag zu v13, T (Vorschlag des Nutzers, Entscheidung offen). Groll gegen den Chef nach einer verlorenen Herausforderung
        # führt allein nicht zum Austritt, nur zusammen mit Groll gegen die Partei. Vorbilder Shaffir (blieb bis 2019), Peretz 2017,
        # Sa'ar (ging ein Jahr nach Dezember 2019). Schalter KT_AUS=niederlage_bleibt
        if ch and p.get("niederlage_gegen") == ch["name"] and p["groll_partei"].get(p["partei"], 0) < 1 and "niederlage_bleibt" not in W._os_aus(): continue
        # v338 (Lücke 232) ein Überzeugter mit Bekanntheit ab 50 fordert heraus statt auszutreten, solange in seiner Partei keine
        # Ruhe nach einer Herausforderung gilt und er nicht auf die nächste Wahl wartet
        # 263 (Berichtigung, Widerspruch zwischen Doc und Code, Doc Gegen den Chef, Zeile Überzeugter). Er fordert heraus statt
        # auszutreten, wenn sein Groll gegen die eigene Partei mindestens 60 ist, so steht die Bedingung im Doc und in herausforderungen.
        # Der Code sperrte den Austritt schon, wenn Groll gegen Partei und Chef zusammen 60 erreichten. Lag der Groll vor allem beim Chef,
        # kam weder Herausforderung noch Austritt (Ya'alon 2016 mit Groll 74 gegen Netanyahu). Schalter KT_AUS=ueberz_heraus nur zum Vergleich
        if p["typ"] == "Überzeugter" and p["bek"] >= 50 and not (s.ruhe_bis.get(p["partei"], s.datum) > s.datum) and not p.get("wartet") \
                and A.TYP.get(p["partei"]) != "Personen" and p["partei"] not in rat(s) \
                and ("ueberz_heraus" in _AUS or p["groll_partei"].get(p["partei"], 0) >= 60): continue
        # v338 (Lücke 231) Alternative nach den Regeln für den Eintritt, Summe beim Beitritt ab 0 (Strippenzieher 5), die Partei nimmt
        # ihn, eine Partei mit Rat nimmt niemanden aus einer anderen Partei. Oder er kann gründen
        werte = []
        for q in A.POS:
            if q == p["partei"] or not FRAKTION_DER_PARTEI.get(q) or q in rat(s): continue
            v = summe_beitritt(s, p, q)
            if v is not None and v >= (5 if p["typ"] == "Strippenzieher" else 0) and (_nimmt(s, q, p) if not SP.ist(q) else not _abgelehnt(s, p, q)): werte.append((v, q))
        # Wer selbst gründen kann, wägt die beste Alternative gegen die eigene Partei ab, wie beim Anwerben (Vorschlag, Entscheidung
        # offen, 5. Dezember 2026). Vorher ging jeder mit einer Alternative dorthin, auch wer eine eigene Partei tragen könnte
        if _os_pm.environ.get("KT_DBG_GRUEND") == p["name"]: _dbg_ruhig(s, lambda: print("DBG-AUSTRITT", s.datum, p["partei"], "Groll", round(g), "Wert", round(gruend_wert(p), 1), "Hürde", round(huerden_chance(p), 2), "Sitze", round(erwartete_sitze(p), 1), "jetzige", summe_beitritt(s, p, p["partei"]), "Angebot", round(bestes_angebot(s, p), 1), "Alternativen", werte[:3], flush=True))
        # 239 c (Doc Gründung durch Parteilose, Zeitpunkt). Gründen kann er nur im letzten Jahr vor einer Wahl. Davor ist die eigene
        # Partei keine Alternative beim Austritt, er geht mit einer anderen Partei oder ab dem Groll ohne Alternative. Vorher traten
        # Danon und Regev im Frühjahr 2015 aus, um 2019 zu gründen. Schalter KT_AUS=austritt_fenster
        _fenster = "austritt_fenster" in _AUS or not _ABWAEGUNG or (s.termine.get("knesset") and (s.termine["knesset"] - s.datum).days <= 365)
        # 248 c (Folgeauftrag zu v30, Punkt A). Auch der Wechsel ist eine Abwägung, er geht nur zu einer Partei, die ihm mehr wert ist als
        # seine jetzige mit ihrer Aufstiegsaussicht. Der Austritt ohne Alternative ab dem Groll bleibt (Abgang aus Kränkung, AX)
        if AUFSTIEG and werte:
            wj_ = wert_jetzige(s, p)
            if wj_ is not None: werte = [x for x in werte if x[0] > wj_]
        if werte and _fenster and kann_gruenden(p) and gruend_wert(p) >= max(werte)[0]: werte = []   # 239, kann_gruenden vergleicht mit der jetzigen Partei
        if werte and SP.ist(max(werte)[1]): bewerbung(s, p, max(werte)[1], f"Groll in {p['partei']}"); continue   # der Spieler entscheidet in seinem nächsten Zug
        if werte:
            ziel = max(werte)[1]
            _austritt_log(s, p, ch, g, "wechsel")
            from . import ansehen as _ANw; _ANw.wechselt_partei(p)   # 69
            s.melde(f"{p['name']} wechselt von {p['partei']} zu {ziel} (Groll {round(g)})")
            p["ex_partei"] = p["partei"]; p["ex"] = True
            p["partei"] = ziel; p["fraktion"] = FRAKTION_DER_PARTEI.get(ziel)
        elif _fenster and kann_gruenden(p):
            _austritt_log(s, p, ch, g, "gruenden")
            s.melde(f"{p['name']} tritt aus {p['partei']} aus, um zu gründen (Groll {round(g)})"); p["ex_partei"] = p["partei"]; p["partei"] = None; p["fraktion"] = None; p["ex"] = True
        elif ohne is not None and g >= ohne and (not FBM_AUSSICHT or kann_gruenden(p)):
            # 336. Ohne Alternative geht er nur noch mit der Aussicht, später selbst zu gründen (Spitze), nicht mehr aus Kränkung allein
            _austritt_log(s, p, ch, g, "ohne")
            s.melde(f"{p['name']} tritt aus {p['partei']} aus (Groll {round(g)})"); p["ex_partei"] = p["partei"]; p["partei"] = None; p["fraktion"] = None; p["ex"] = True

# 199 (DA, Entscheidung von Pascal vom 8. Dezember 2026, 17:00 Uhr, Werte S). Rückhalt in der eigenen Partei, ein eigener Wert für die
# Abstimmung in der Partei. Er startet aus den Startdaten (Netanyahu 80, Umfragen unter Mitgliedern des Likud im November 2019 81 bis
# 89 %, Vorwahl am 26. Dezember 2019 72,5 %), sonst gleich der Beliebtheit. Er bewegt sich mit allem, was die Beliebtheit bewegt
# (Wahlergebnis gegen die Umfragen, Fehltritte), nur nicht mit Verfahren und Abnutzung (133, 194). Gegen einen Chef mit hohem
# Rückhalt (ab RUECKHALT_HOCH) zählt die Herkunft eines Herausforderers nicht. Schalter KT_AUS=rueckhalt
RUECKHALT_HOCH = 70.0
def _abgelehnt(s, p, partei):
    """Hat der Spieler diese Bewerbung abgelehnt, bewirbt er sich ein halbes Jahr nicht wieder (Vorschlag, S)."""
    return (getattr(s, "bewerbung_nein", {}) or {}).get((p["name"], partei), s.datum) > s.datum
def bewerbung(s, p, partei, grund):
    SP.frage_spaeter(s, partei, "bewerbung", "Anwerben", {"politiker": p["name"], "von": p["partei"], "anlass": grund}, ["aufnehmen", "ablehnen"], standard="ablehnen",
                     wochen=4, schluessel=p["name"], intern={"politiker": p["name"], "von": p["partei"]})

def rueckhalt(p):
    r = p["bel"] - (p.get("ruhe_recht", 0.0) + (p.get("stoss_recht", 0.0) if "partei_recht_stoss" not in _AUS else 0.0) if "partei_recht" not in _AUS else 0.0) \
        + (p.get("abnutzung", 0.0) if "partei_abnutzung" not in _AUS else 0.0)
    if "rueckhalt" not in _AUS: r = max(1.0, min(99.0, r + p.get("rueckhalt_plus", 0.0)))
    return r

def zustimmung(p, m, a_kurz, groll=0.0, stripp=False, partei=None, ohne_herkunft=False):
    # Politikerwert durch 5 (S, vorher durch 10). Bekanntheit und Ansehen zählen so mehr als Milieu und Anteil. Mit durch 10 lagen
    # der Ministerpräsident (Wert 411) und ein Minister (362) nur 5 Punkte auseinander, bei ±5 Zufall je Gruppe, der Chef des Likud
    # wurde im Mittel 1,6 mal je Lauf gestürzt, Netanyahu in 12 von 18 Läufen (echt nie)
    # Entscheidung W (Folgeauftrag zu v14). In der Abstimmung über den Vorsitz zählt Bekanntheit einfach und Beliebtheit dreifach (S),
    # statt des Politikerwerts (3 mal Bekanntheit plus 2 mal Beliebtheit). Unter Parteimitgliedern kennt man alle. Schalter vorsitz_wert
    # Entscheidung Z a (Folgeauftrag zu v15). Die Beliebtheit zählt nur so weit, wie einer bekannt ist, Unbekannte sind weder beliebt
    # noch verhasst. Ansehen = 50 + (Beliebtheit − 50) mal Bekanntheit durch 100 (S), Bekanntheit einfach, Ansehen dreifach
    # Folgeauftrag zu v16, Z b (von Pascal entschieden, AJ, 7. Dezember 2026). In der Abstimmung der eigenen Partei zählen Ermittlung
    # und Anklage nicht und die Abnutzung im Amt nicht. Vorbild Likud 2019, Netanyahu 72 % trotz Anklage. Schalter zum Vergleich
    # KT_AUS=partei_recht und KT_AUS=partei_abnutzung
    # 194 (Berichtigung zu 133, 8. Dezember 2026). 133 nimmt die Stöße aus Ermittlung, Anklage, Einstellung und Freispruch aus dieser
    # Abstimmung aus. Abgezogen wurde nur das Viertel, das in den Ruhewert geht, die übrigen drei Viertel zählten weiter, bis sie
    # abgeklungen waren (nach einer Anklage 7,5 Punkte). Jetzt zählt der ganze Stoß nicht. Schalter KT_AUS=partei_recht_stoss
    bel_ = rueckhalt(p)   # 199 (DA), vorher die Beliebtheit ohne Verfahren und Abnutzung
    ans_ = 50 + (bel_ - 50) * p["bek"] / 100 if "ansehen_bek" not in W._os_aus() else bel_
    wert_ = pw(p) if "vorsitz_wert" in W._os_aus() else (p["bek"] + 3 * ans_) * 5 / 4
    # Entscheidung AE (Folgeauftrag zu v16). Gleiches Milieu 10 und gleicher Anteil 5 Punkte statt 20 und 10 (S), seit 106 zählt die
    # Nähe zur Partei, die Herkunft soll nicht doppelt zählen. Schalter KT_AUS=herkunft_halb
    hk_ = 0.0 if ohne_herkunft else (1.0 if "herkunft_halb" in W._os_aus() else 0.5)
    z = wert_ / 5 + hk_ * (20 if p["milieu"] == m else 0) + hk_ * (10 if ANT_KURZ.get(p["anteil"]) == a_kurz else 0) - groll / 2
    return z + (10 if stripp else 0) + naehe_gruppe(p, m, partei)

def naehe_gruppe(p, m, partei):
    """Folgeauftrag zu v11, Punkt 0 b. Die Gruppen einer Partei stimmen auch danach, wie nah ihnen der Kandidat in der Sache steht.
    Dieselben Größen wie die Zeile Nähe beim Beitritt, 20 mal (1 − Abstand durch 50), zwischen −20 und +20 (S). Abstand ist der
    Abstand seiner Position zur Position der Partei, je Achse mit dem Gewicht des Milieus der Gruppe (mit der Mitte des Milieus statt
    der Partei lag Zandberg bei den Gruppen von Meretz bei 0,9, die Mitglieder einer Partei stehen nicht in der Mitte ihres Milieus). Vorher zählten nur Politikerwert,
    gleiches Milieu und gleicher Anteil, ein bekannter Überläufer vom anderen Flügel gewann jede Vorsitzwahl."""
    if "naehe_vorsitz" in W._os_aus() or partei not in A.POS or m not in W.M.D["gewichte"] or "pos" not in p: return 0.0
    g = W.M.D["gewichte"][m]; tot = sum(g.get(a, 0) for a in "SNRWF") or 1.0
    d = sum(g.get(a, 0) * abs(A.POS[partei][a] - p["pos"][a]) for a in "SNRWF") / tot
    return max(-20.0, min(20.0, 20 * (1 - d / 50)))

GEW_MITGL = {"prag": 0.7, "prinz": 1.0, "kompr": 1.5}   # Aktive sind ideologischer als Wähler (Doc Mitglieder)
def mitglieder_milieu(f, partei=None):
    """v337 (68) Milieuanteile unter den Mitgliedern der Fraktion (Doc, Flügel bilden sich aus Gruppen der Mitglieder).
    Ohne Finanzdaten die Wählermischung."""
    from . import finanzen as FI
    s = FI._S[0]
    if f not in _V.HAUPT: return {}
    if s is not None and getattr(s, "fin", None):
        tot = {}
        for p in ([partei] if partei else _V.MITGLIEDER.get(f, [_V.HAUPT[f]])):   # 20 mit partei nur die eigenen Mitglieder
            for m, x in (s.fin.get(p, {}).get("mitglieder") or {}).items(): tot[m] = tot.get(m, 0.0) + x
        t = sum(tot.values())
        if t > 0: return {m: x / t for m, x in tot.items()}
    L = _V.FRAKTIONEN[f][2] if f in _V.FRAKTIONEN else None
    return dict(A.WZ.get(L, {}) or {})

def _anteile_partei(f, partei, m):
    """141 Wie pragmatisch oder kompromisslos die Anhänger der Partei in diesem Milieu sind, bei einer Fraktion nach Mitgliedern gemittelt."""
    from . import finanzen as FI
    s = FI._S[0]; land = W.M.D["anteile"].get(m, {}); tot = {}; t = 0.0
    for p in ([partei] if partei else _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)])) if s is not None else ():
        k = (getattr(s, "fin", None) or {}).get(p) or {}; n = (k.get("mitglieder") or {}).get(m, 0.0); x = (k.get("anteile") or {}).get(m)
        if not n: continue
        if x is None: g = sum(land.get(a, 0) for a in ("prag", "prinz", "kompr")) or 1; x = {a: land.get(a, 0) / g for a in ("prag", "prinz", "kompr")}
        for a, v in x.items(): tot[a] = tot.get(a, 0.0) + n * v
        t += n
    return {a: v / t for a, v in tot.items()} if t else land
def gruppen(f, partei=None):
    """v338 (Lücke 148, Doc Gruppe) eine Gruppe je Milieu und Anteil, wenn sie mindestens 5 % der Mitglieder ausmacht, sonst geht
    sie in der nächsten Gruppe ihres Milieus auf (kompromisslos in prinzipientreu, pragmatisch in prinzipientreu, Ü)."""
    roh = []
    for m, w in mitglieder_milieu(f, partei).items():
        an = _anteile_partei(f, partei, m)
        gew = {a: an.get(a, 0) * GEW_MITGL[a] for a in ("prag", "prinz", "kompr")}; t = sum(gew.values()) or 1
        for a in ("prag", "prinz", "kompr"): roh.append([m, a, w * gew[a] / t])
    ges = sum(x[2] for x in roh) or 1
    NAECHST = {"prag": ["prinz", "kompr"], "kompr": ["prinz", "prag"], "prinz": ["prag", "kompr"]}
    for x in sorted(roh, key=lambda x: x[2]):
        if 0 < x[2] < 0.05 * ges:
            for b in NAECHST[x[1]]:
                y = next((y for y in roh if y[0] == x[0] and y[1] == b and y[2] >= 0.05 * ges), None)
                if y: y[2] += x[2]; x[2] = 0.0; break
    return [(m, a, w) for m, a, w in roh if w > 0]

MP_BONUS = 15.0   # (S)
def abstimmung(s, partei, a, b, rnd, abzug=True):
    """Gruppen stimmen ab (Chef). a ist der Amtsinhaber, b der Herausforderer. True, wenn b gewinnt."""
    f = FRAKTION_DER_PARTEI.get(partei); stb = 0.0; ges = 0.0
    for m, an, w in gruppen(f):
        gg = s.gruppen_groll.get((f, m, an), 0.0) if abzug else 0.0
        # Wahlbilanz des Chefs. Wer bei der letzten Wahl Sitze gewonnen hat, hat die Partei hinter sich, je Sitz 1 Punkt Zustimmung,
        # höchstens 15 (S). Verlorene Sitze ziehen nichts ab, sie machen den Chef schon schwach und laden so zur Herausforderung
        # ein (Doc Gegen den Chef). Mit Abzug entschied die Bilanz die Abstimmung allein, Netanyahu (Wert 78) verlor nach 7 bis 15
        # verlorenen Sitzen gegen Nachrücker mit Wert 71. Nur bei einer Herausforderung, nicht bei der Nachfolge
        bil = max(0.0, min(15.0, _sitz_bilanz(s, partei))) if abzug else 0.0
        # Bonus für den amtierenden Ministerpräsidenten (von Pascal entschieden, Folgeauftrag zu v7, Punkt 8, Wert S). Mit ihm verlöre
        # die Partei das Amt, er bekommt so viel wie nach einem Wahlsieg höchstens (15 Punkte). Gilt für jeden, der das Amt hält
        mp = MP_BONUS if (abzug and a.get("amt") == "Ministerpräsident" and "mp_bonus" not in W._os_aus()) else 0.0
        # Umfragebilanz (Folgeauftrag zu v10, Punkt 1). Ist der Chef nach den Umfragen schwach (Schnitt ein Viertel unter dem letzten
        # Ergebnis), zieht jeder in den Umfragen verlorene Sitz 1 Punkt ab, höchstens 15 (S), Spiegelbild der Wahlbilanz. Vorher
        # entschied allein der Politikerwert, ein Chef mit Bekanntheit 90 gewann jede Abstimmung, auch nach 11 verlorenen Sitzen
        # Z b geprüft (Folgeauftrag zu v15). Der Stand der Umfragen steht seit 104 auch in der Beliebtheit, dort aber nur mit 0,5 je
        # Sitz. Die Überschneidung ist klein (etwa 3 von bis zu 15 Punkten), die Umfragebilanz bleibt deshalb an
        if abzug and "umfrage_bilanz" not in W._os_aus():
            from . import beliebtheit as _BLv; bil -= min(15.0, _BLv.umfrage_verlust(s, partei))
        za = zustimmung(a, m, an, gg, partei=partei) + bil + mp + _TR.z(s, partei) + rnd.uniform(-5, 5); zb = zustimmung(b, m, an, 0, b["typ"] == "Strippenzieher", partei=partei) + (_TR.z_person(s, partei, b) if abzug else 0.0) + rnd.uniform(-5, 5)   # 354
        ges += w; stb += w if zb > za else 0
    return stb > ges / 2

STICHWAHL_AB = 0.40   # (Ü) Satzung der Arbeitspartei, 2011 und 2017 gewann niemand 40 %, die beiden Besten gingen in die Stichwahl
AMTSZEIT_GRENZE = {"Ra'am": 3}   # (Ü) Satzung, höchstens drei Wahlperioden in der Knesset. Jede Partei kann eine Grenze haben
PERIODEN_START = {"Masud Ghnaim": 1}   # (Ü) abgeschlossen die 18. Knesset, die 19. läuft im Januar 2015 und zählt mit der Wahl 2015. Nur für Parteien mit Grenze nötig
RAT_VORSPRUNG = 5.0   # (S)
PERIODE_ZAEHLT_AB = 730   # (S) Tage, eine Wahlperiode zählt ab der Hälfte der regulären Dauer

def rat_wert(s, partei, p):
    """154, BJ. Der Rat wertet nach demselben Maß wie die Mitglieder (Bekanntheit einfach, Ansehen dreifach, Nähe zur Partei),
    gemittelt über die Gruppen der Partei, ohne Zufall. Er stimmt nicht ab, er setzt den mit dem höchsten Wert an die Spitze."""
    f = FRAKTION_DER_PARTEI.get(partei); grs = gruppen(f) if f else []
    ges = sum(w for _, _, w in grs)
    if not ges: return zustimmung(p, None, None, partei=partei)
    return sum(w * zustimmung(p, m, an, partei=partei) for m, an, w in grs) / ges

CHANCE_MIN = float(_os_.environ.get("KT_CHANCE_MIN", "0.4"))   # (S), Messwert KT_CHANCE_MIN (Bericht v32) erwarteter Anteil der Mitglieder, ab dem ein Herausforderer antritt (wie die Schwelle für die erste Runde)
def aussicht(s, partei, ch, p):
    """205. Erwarteter Anteil der Mitglieder für den Herausforderer p gegen den Chef ch, mit denselben Größen wie die Wahl des
    Vorsitzes. Je Gruppe die Chance, dass sein Wert mit den beiden Würfen (je −5 bis +5) über dem des Chefs liegt."""
    f = FRAKTION_DER_PARTEI.get(partei); grs = gruppen(f) if f else []
    if not grs: return 1.0
    bil = max(0.0, min(15.0, _sitz_bilanz(s, partei)))
    mp = MP_BONUS if (ch.get("amt") == "Ministerpräsident" and "mp_bonus" not in W._os_aus()) else 0.0
    if "umfrage_bilanz" not in W._os_aus():
        from . import beliebtheit as _BLv; bil -= min(15.0, _BLv.umfrage_verlust(s, partei))
    hoch = "rueckhalt" not in _AUS and rueckhalt(ch) >= RUECKHALT_HOCH
    tot = ges = 0.0
    for m, an, w in grs:
        zc = zustimmung(ch, m, an, s.gruppen_groll.get((f, m, an), 0.0), partei=partei) + bil + mp + _TR.z(s, partei)
        zp = zustimmung(p, m, an, 0, p["typ"] == "Strippenzieher", partei=partei, ohne_herkunft=hoch) + _TR.z_person(s, partei, p)   # 354
        if VORSITZ_ANTEILE: tot += w * _anteil2(zp - zc); ges += w; continue   # 251 (EU)
        x = max(-10.0, min(10.0, zp - zc))
        tot += w * ((x + 10) ** 2 / 200 if x <= 0 else 1 - (10 - x) ** 2 / 200); ges += w
    return tot / ges if ges else 1.0

# 251 (EU, von Pascal entschieden, Folgeauftrag zu v31). Die Wahl des Vorsitzes vergibt die Stimmen jeder Gruppe in Anteilen wie bei den
# Wählern (Logit über die Zustimmung, mit den Würfen je −5 bis +5), nicht die ganze Gruppe an den Besten. Breite VORSITZ_T 60 (S),
# geeicht an Sa'ar gegen Netanyahu im Dezember 2019 (echt 27,5 %, im Spiel Abstand der Zustimmung je Gruppe −49 bis −70, Mittel
# etwa −60, ergibt etwa 27 %). Die Aussicht des Herausforderers ist derselbe Anteil am erwarteten Abstand. Schalter KT_AUS=vorsitz_anteile
VORSITZ_ANTEILE = "vorsitz_anteile" not in _AUS
VORSITZ_T = float(_os_.environ.get("KT_VORSITZ_T", "60"))
def _anteil2(x):
    import math
    return 1.0 / (1.0 + math.exp(-x / VORSITZ_T))

def vorsitzwahl(s, partei, kand, rnd, amt=None):
    """154, von Pascal entschieden (BJ). Eine Regel für alle Parteien. Antreten dürfen alle aktiven Politiker der Partei, auch ein
    Bürgermeister. Gewertet wird nach AJ. Bei einer Partei mit Rat entscheidet der Rat nach demselben Maß. Sonst stimmen die Gruppen
    der Mitglieder ab, jede für den Kandidaten mit der höchsten Zustimmung. Wer 40 % erreicht und vorn liegt, ist gewählt, sonst
    Stichwahl der beiden Besten (Ü, Vorbild Arbeitspartei 2017, Peretz 32,7, Gabbay 27,0, Herzog 16,7, Stichwahl Gabbay 52,2).
    amt ist der amtierende Chef, wenn er herausgefordert wird, er trägt Bilanz, Groll der Gruppen und den Bonus des
    Ministerpräsidenten wie bisher. Gibt den Sieger und die Anteile der ersten Runde zurück."""
    kand = list(kand)
    if len(kand) == 1: return kand[0], {kand[0]["name"]: 1.0}
    if partei in rat(s):
        w_ = {p["name"]: rat_wert(s, partei, p) for p in kand}
        return max(kand, key=lambda p: w_[p["name"]]), w_
    f = FRAKTION_DER_PARTEI.get(partei); grs = gruppen(f) if f else []
    if not grs: return max(kand, key=lambda p: zustimmung(p, None, None, partei=partei)), {}
    bil = 0.0; mp = 0.0
    if amt is not None:
        bil = max(0.0, min(15.0, _sitz_bilanz(s, partei)))
        mp = MP_BONUS if (amt.get("amt") == "Ministerpräsident" and "mp_bonus" not in W._os_aus()) else 0.0
        if "umfrage_bilanz" not in W._os_aus():
            from . import beliebtheit as _BLv; bil -= min(15.0, _BLv.umfrage_verlust(s, partei))
    _hoch = amt is not None and "rueckhalt" not in _AUS and rueckhalt(amt) >= RUECKHALT_HOCH   # 199, Herkunft zählt nicht gegen ihn
    _spur = _os_.environ.get("KT_SPUR_VORSITZ") and amt is not None   # nur Messung (FBU, Folgeauftrag zu v46), Bestandteile der Zustimmung
    def _teile(p, m, an):
        """Bestandteile der Zustimmung wie in zustimmung, nur für die Spur."""
        bel_ = rueckhalt(p); ans_ = 50 + (bel_ - 50) * p["bek"] / 100 if "ansehen_bek" not in W._os_aus() else bel_
        hk_ = 0.0 if (p is not amt and _hoch) else (1.0 if "herkunft_halb" in W._os_aus() else 0.5)
        t = {"wert": (p["bek"] + 3 * ans_) * 5 / 4 / 5, "milieu": hk_ * (20 if p["milieu"] == m else 0), "anteil": hk_ * (10 if ANT_KURZ.get(p["anteil"]) == an else 0),
             "naehe": naehe_gruppe(p, m, partei)}
        if p is amt: t.update(groll=-s.gruppen_groll.get((f, m, an), 0.0) / 2, bilanz=bil, mp=mp, treue=_TR.z(s, partei))
        else: t["stripp"] = 10.0 if p["typ"] == "Strippenzieher" else 0.0; t["treue_person"] = _TR.z_person(s, partei, p)
        return t
    if _spur:
        _gs = sum(w for _, _, w in grs) or 1.0; _sp = {}
        for p in kand:
            acc = {}
            for m, an, w in grs:
                for k, v in _teile(p, m, an).items(): acc[k] = acc.get(k, 0.0) + w * v / _gs
            _sp[p["name"]] = {k: round(v, 1) for k, v in acc.items()}
        s.__dict__.setdefault("vorsitz_spur", []).append((s.datum.isoformat(), partei, amt["name"], _sp))
    def runde(feld):
        st = {p["name"]: 0.0 for p in feld}; ges = 0.0
        for m, an, w in grs:
            best = None; bz = None; zs_ = []
            for p in feld:
                if p is amt: z = zustimmung(p, m, an, s.gruppen_groll.get((f, m, an), 0.0), partei=partei) + bil + mp + _TR.z(s, partei)
                else: z = zustimmung(p, m, an, 0, p["typ"] == "Strippenzieher", partei=partei, ohne_herkunft=_hoch) + _TR.z_person(s, partei, p)   # 354, früherer Chef mit seiner Treue
                z += rnd.uniform(-5, 5)
                zs_.append(z)
                if bz is None or z > bz: best, bz = p, z
            if VORSITZ_ANTEILE:   # 251, die Gruppe teilt sich nach Anteilen
                import math
                ex_ = [math.exp((z - bz) / VORSITZ_T) for z in zs_]; se_ = sum(ex_)
                for p, e in zip(feld, ex_): st[p["name"]] += w * e / se_
                ges += w; continue
            st[best["name"]] += w; ges += w
        return {k: v / (ges or 1) for k, v in st.items()}
    a1 = runde(kand); rang = sorted(kand, key=lambda p: -a1[p["name"]])
    def _aus(sieger):   # 354, wer die Wahl des Vorsitzes verliert, gegen den hat die Partei entschieden, seine Treue ist weg
        for p in kand:
            if p is not sieger: _TR.verloren(s, partei, p["name"])
        return sieger
    if a1[rang[0]["name"]] >= STICHWAHL_AB or len(kand) == 2:
        # bei zweien entscheidet die Mehrheit, bei Gleichstand bleibt der Amtsinhaber
        if len(kand) == 2 and a1[rang[0]["name"]] == a1[rang[1]["name"]] and amt in kand: return _aus(amt), a1
        return _aus(rang[0]), a1
    a2 = runde(rang[:2])
    return _aus(rang[1] if a2[rang[1]["name"]] > a2[rang[0]["name"]] else rang[0]), a1

def _im_haus(p): return p.get("im_haus", p["name"] in PERIODEN_START)
def amtszeit_voll(s, p):
    """154 (BJ). Begrenzung der Amtszeit als Eigenschaft der Partei (Ü Ra'am, Satzung, drei Wahlperioden). Wer die Grenze mit der
    laufenden Wahlperiode erreicht, tritt bei der nächsten Wahl nicht mehr an. Eine Wahlperiode zählt ab 2 Jahren (S), sonst
    hätte Abbas nach den kurzen Wahlperioden 2019 und 2020 schon 2021 nicht mehr antreten dürfen (er trat an). Weil es im Modell
    keine einzelnen Abgeordneten gibt, zählt nur, wer die Partei als Chef in die Wahl geführt hat, dazu die Startdaten (Ü)."""
    g = AMTSZEIT_GRENZE.get(p.get("partei"))
    if not g or "amtszeit_grenze" in _AUS: return False
    n = p.get("perioden", PERIODEN_START.get(p["name"], 0))
    lw = getattr(s, "letzte_wahl", None) or datetime.date(2013, 1, 22)
    lauf = 1 if ((s.termine.get("knesset") or s.datum) - lw).days >= PERIODE_ZAEHLT_AB and _im_haus(p) else 0
    return n + lauf >= g

def perioden_zaehlen(s):
    """154 Nach der Auszählung einer Knessetwahl, vor dem neuen Datum der letzten Wahl. Wer die Partei als Chef in die abgelaufene
    Wahlperiode geführt hat, hat eine Periode mehr. Wer nicht mehr antreten durfte, scheidet aus."""
    lw = getattr(s, "letzte_wahl", None) or datetime.date(2013, 1, 22)
    sp = getattr(s, "sitze_parteien", None) or {}
    for p in aktive(s):
        if p.get("partei") not in AMTSZEIT_GRENZE: continue
        if _im_haus(p) and (s.datum - lw).days >= PERIODE_ZAEHLT_AB: p["perioden"] = p.get("perioden", PERIODEN_START.get(p["name"], 0)) + 1
        p["im_haus"] = bool(p.get("chef")) and sp.get(p["partei"], 0) > 0
        if p.get("tritt_nicht_an") and not p.get("chef"):
            p["status"] = "ruhestand"; p["amt"] = None; s.melde(f"{p['name']} scheidet nach der Satzung von {p['partei']} aus der Knesset aus")

def amtszeit_pruefen(s, rnd):
    """154 Im Jahr vor der Wahl. Ein Chef, der nicht mehr antreten darf, gibt den Vorsitz ab, die Partei bestimmt den Nachfolger.
    Er bleibt Mitglied, nach der Wahl hat er keinen Sitz mehr (Ghnaim blieb in der Islamischen Bewegung aktiv)."""
    t = s.termine.get("knesset")
    if not t or (t - s.datum).days > 365 or "amtszeit_grenze" in _AUS: return
    for p in aktive(s):
        if p.get("partei") in AMTSZEIT_GRENZE and not p.get("tritt_nicht_an") and amtszeit_voll(s, p):
            p["tritt_nicht_an"] = True
            if p.get("chef"):
                p["chef"] = False; s.melde(f"{p['name']} darf nach der Satzung von {p['partei']} nicht mehr antreten und gibt den Vorsitz ab")
                nachfolge(s, p["partei"], rnd, alt=p)

def buergermeister_in_knesset(s):
    """154 (BJ). Ein Bürgermeister, der Chef seiner Partei wird, bleibt beides, bis er in die Knesset einzieht. Eine Frist für den
    Rücktritt vor der Kandidatur gibt es für Bürgermeister nicht, verboten ist seit 1996 nur, beide Ämter zugleich zu halten (Ü).
    Zieht seine Partei in die Knesset ein, gibt er das Amt ab und geht in die nationale Politik. Danach kandidiert er nicht mehr
    für ein kommunales Amt."""
    sp = getattr(s, "sitze_parteien", None) or {}
    for p in aktive(s):
        if p.get("chef") and p.get("amt") == "Bürgermeister" and sp.get(p["partei"], 0) > 0:
            p["amt"] = None; p["kein_kommunal"] = True
            s.melde(f"{p['name']} gibt das Bürgermeisteramt ab und geht in die nationale Politik")
            from . import kommunal as _KO
            r = next((r_ for r_, b in (getattr(s, "buergermeister", {}) or {}).items() if b and b.get("name") == p["name"]), None)
            if r: _KO.neuer_buergermeister(s, r, p["partei"])

def rat(s):
    """v338 (Lücke 41) Parteien mit religiösem Rat, zum Start Shas und UTJ. Der Rat hängt an der Partei. 211 (Entscheidung von Pascal
    vom 8. Dezember 2026, 22:39 Uhr), Ra'am hat keinen Rat mehr. Die Ausnahme passte nicht zum Doc, ein neuer Rat entsteht nur bei
    einer ultraorthodoxen Protestpartei, eine islamische Partei könnte im Spiel nie einen bekommen. Ra'am wählt den Chef wie alle
    Parteien (AJ), nimmt Politiker aus anderen Parteien auf und bleibt Klientelpartei. Die Begrenzung der Amtszeit (154) bleibt.
    Für die Wähler zählt dazu jede Partei, in der ein Politiker mit eigenem Rabbiner ist (geistige Führung, siehe rabbiner)."""
    if not hasattr(s, "rat"): s.rat = {"Shas", "UTJ"} | ({"Ra'am"} if W._mm.RAAM_RAT else set())
    import kern.modell as _MM
    # Laufzeit: nur die Politiker mit Rabbiner durchsehen (gleiches Ergebnis). Die Auswahl gilt, solange die Zahl der Politiker gleich
    # bleibt, wer einen Rabbiner neu bekommt (Gründung mit Rat), setzt sie zurück
    pol_ = getattr(s, "politiker", [])
    c_ = getattr(s, "_rabb_pol", None)
    if c_ is None or c_[0] != len(pol_) or c_[2] is not pol_: c_ = s._rabb_pol = (len(pol_), [p for p in pol_ if p.get("rabbiner")], pol_)
    ziel = set(s.rat) | {p["rabbiner_bei"] for p in c_[1] if p.get("rabbiner") and p.get("rabbiner_bei")}
    if _MM.RAT != ziel: _MM.RAT.clear(); _MM.RAT.update(ziel)
    return s.rat

def rabbiner(s):
    """v338 (Entscheidung vom 4. Dezember 2026) Ein Rabbiner hängt an einer Person, nicht an der Partei. Seine Anhänger sind ein
    Teil der Bindung der Partei, in der dieser Politiker ist. Wechselt er die Partei, geht der Rabbiner mit und mit ihm seine
    Bindung, höchstens so viel, wie die alte Partei dort noch hat. Ohne Partei hält er sie, bis er wieder in einer ist. Hört er
    auf, fällt der Rabbiner weg und seine Anhänger sind ungebunden. Zum Start Meir Mazuz bei Eli Yishai (Yachad)."""
    for p in getattr(s, "politiker", []):
        if not p.get("rabbiner"): continue
        bei = p.get("rabbiner_bei")
        if "rabbiner_vg" not in p:   # Start, die Bindung der Partei in den Milieus ihrer Zielmilieus ist die seiner Anhänger
            p["rabbiner_bei"] = bei = p["partei"]
            p["rabbiner_vg"] = {m: W.bindung_menge(m, bei) for m in W._mm.ZIELMILIEUS.get(bei, [])}
        if p["status"] != "aktiv":
            if bei:
                for m, x in p["rabbiner_vg"].items(): W.bindung_plus(m, bei, -min(x, W.bindung_menge(m, bei)))
            s.melde(f"Rabbiner {p['rabbiner']} fällt mit {p['name']} weg")
            p["rabbiner"] = None; p["rabbiner_bei"] = None; p["rabbiner_vg"] = {}
            continue
        if p["partei"] == bei: continue
        neu_ = {}
        for m, x in p["rabbiner_vg"].items():
            y = min(x, W.bindung_menge(m, bei)) if bei else x
            if bei: W.bindung_plus(m, bei, -y)
            if p["partei"]: W.bindung_plus(m, p["partei"], y)
            neu_[m] = y
        p["rabbiner_vg"] = neu_; p["rabbiner_bei"] = p["partei"]
        if p["partei"]: s.melde(f"Rabbiner {p['rabbiner']} geht mit {p['name']} zu {p['partei']}")
    rat(s)

def gruppen_groll_plus(s, f, m, a, w):
    """v338 (Lücke 249, Doc 1570) Groll einer Gruppe gegen die eigene Partei, in Parteien mit Rat halb, gedeckelt bei 100."""
    if f in _V.HAUPT and _V.HAUPT[f] in rat(s): w *= 0.5
    s.gruppen_groll[(f, m, a)] = max(0.0, min(100.0, s.gruppen_groll.get((f, m, a), 0.0) + w))

def chef_wechsel(s, partei, alt, neu_):
    """v338 (Lücke 41) Der neue Chef übernimmt das Amt des alten. Gruppen, die weder Milieu noch Anteil des Neuen teilen, +15 Groll.
    Wechsel beim Ministerpräsidenten löst eine Nachverhandlung aus."""
    if alt and alt.get("amt") and alt["amt"] not in ("Staatspräsident",):
        if neu_.get("amt") == "Bürgermeister" and "chefwahl_alle" not in _AUS: pass   # 154 (BJ) er bleibt Bürgermeister bis zum Einzug in die Knesset, der Alte behält sein Amt (S)
        else:
            if neu_.get("amt") == "Bürgermeister": s.melde(f"{neu_['name']} gibt das Bürgermeisteramt ab und geht in die nationale Politik")
            neu_["amt"], alt["amt"] = alt["amt"], None
    f = FRAKTION_DER_PARTEI.get(partei)
    if f:
        kurz = {"pragmatisch": "prag", "prinzipientreu": "prinz", "kompromisslos": "kompr"}[neu_["anteil"]]
        for m, a, w in gruppen(f):
            if m != neu_["milieu"] and a != kurz: gruppen_groll_plus(s, f, m, a, 15)   # v338 (Lücke 249)
    koal = s.regierung.get("koalition") or ()
    if koal and _V.HAUPT.get(koal[0]) == partei: s.nachverhandeln = True
    from . import parteien as _PA; _PA.programmwechsel(s, nur=partei, nach_chefwechsel=True)   # v338 (Lücke 147)
    if A.TYP.get(partei) == "Personen":
        import kern.modell as MM
        if neu_.get("milieu") in W.M.D["spannen"]:
            z = ziele_aus_chef(neu_)
            from . import spieler as _SPz
            if _SPz.ist(partei): _a = list(MM.ZIELMILIEUS.get(partei) or []); _PA.ziele_melden(s, partei, [m for m in z if m not in _a], [m for m in _a if m not in z])   # 451
            MM.ZIELMILIEUS[partei] = list(z); A.D["ZIEL"][partei] = list(z)   # v338 (Lücke 90)
        from . import parteien; parteien.typ_neu(s, partei, "Chefwechsel")

def nachfolge(s, partei, rnd, alt=None):
    # Der Zurückgetretene oder Gestürzte tritt nicht zu seiner eigenen Nachfolge an. Vorher nahm die Nachfolge ihn wieder, weil er nicht
    # mehr Chef war und den höchsten Politikerwert hatte („Herzog tritt nach der Niederlage zurück“, direkt danach „Herzog wird Chef“)
    ps = sorted([p for p in aktive(s, partei) if not p["chef"] and p is not alt and not (p.get("sperre_bis") and s.datum.isoformat() < p["sperre_bis"])
                 and not p.get("tritt_nicht_an")], key=lambda p: -pw(p))
    if not ps:
        if alt is not None and not alt.get("chef") and alt.get("status") == "aktiv" and alt.get("partei") == partei:
            if SPERRE_CHEF_ALLE and _gesperrt(s, alt):
                # 406, ein Gesperrter bleibt nicht Chef, auch wenn niemand sonst da ist. Der Bedarf liefert einen Chef aus seinem Milieu
                # (Ü wie beim Anführer einer Abspaltung ohne Anführer)
                from . import personen as _pe
                m_ = alt["milieu"] if alt.get("milieu") in W.M.D["spannen"] else next(iter(W.M.D["spannen"]))
                _pe._neuer(s, rnd, m_, "Bedarf"); q_ = s.politiker[-1]
                q_["partei"] = partei; q_["fraktion"] = FRAKTION_DER_PARTEI.get(partei, alt.get("fraktion")); q_["jahrgang"] = min(q_["jahrgang"], s.datum.year - 35)
                q_["chef"] = True; s.melde(f"{q_['name']} wird Chef von {partei}"); chef_wechsel(s, partei, alt, q_)
            else: alt["chef"] = True   # niemand sonst da, er bleibt
        return
    alt = alt or next((x for x in s.politiker if x.get("partei") == partei and x.get("chef")), None)
    if "chefwahl_alle" in _AUS:   # alte Regel zum Vergleich, die zwei mit dem höchsten Politikerwert, mit Rat der höchste
        if partei in rat(s) or A.TYP.get(partei) == "Personen" or len(ps) == 1: neu_ = ps[0]
        else:
            neu_ = ps[1] if abstimmung(s, partei, ps[0], ps[1], rnd, abzug=False) else ps[0]
            _v_ = ps[0] if neu_ is ps[1] else ps[1]; groll_person(_v_, neu_["name"], 15 * UEBERG[_v_["typ"]] * ANTF[_v_["anteil"]])
    elif A.TYP.get(partei) == "Personen": neu_ = max(ps, key=lambda p: zustimmung(p, None, None, partei=partei))   # der Gründer ist weg, der Angesehenste folgt
    else:
        # 154 (BJ) alle treten an, gewertet nach AJ, mit Rat entscheidet der Rat nach demselben Maß
        neu_, ant_ = vorsitzwahl(s, partei, ps, rnd)
        if partei not in rat(s) and len(ps) > 1:
            _v_ = max((p for p in ps if p is not neu_), key=lambda p: ant_.get(p["name"], 0.0))   # der Zweite der ersten Runde (Lücke 230)
            groll_person(_v_, neu_["name"], 15 * UEBERG[_v_["typ"]] * ANTF[_v_["anteil"]])
    if SP.ist(partei) and partei not in rat(s) and len(ps) > 1:
        # der Spieler bestimmt den Chef selbst, der Vorschlag der Mitglieder steht dabei (Doc Chef, Zeile Spielerpartei)
        name_, _ = SP.frage_jetzt(partei, "nachfolge", "Politiker", {"kandidaten": [p["name"] for p in ps], "vorschlag": neu_["name"], "bisher": alt["name"] if alt else None}, [p["name"] for p in ps])
        neu_ = next(p for p in ps if p["name"] == name_)
    if alt: alt["chef"] = False
    neu_["chef"] = True; s.melde(f"{neu_['name']} wird Chef von {partei}")
    chef_wechsel(s, partei, alt, neu_)

def entlassen(s, partei, q):
    """Der Spieler entlässt einen Politiker ohne Amt (Doc Groll gegen Personen, +40 gegen den Chef). Seine Gruppe bekommt +15 Groll wie bei
    einem Chefwechsel (S, das Doc nennt keine Zahl)."""
    from . import ansehen as _ANe; _ANe.entlassen(s, partei, q)   # 69
    ch = chef(s, partei); f = FRAKTION_DER_PARTEI.get(partei)
    if ch: groll_person(q, ch["name"], 40 * UEBERG[q["typ"]] * ANTF[q["anteil"]])
    if f: gruppen_groll_plus(s, f, q["milieu"], ANT_KURZ[q["anteil"]], 15)
    s.zusagen = [z for z in getattr(s, "zusagen", []) if z.get("person") != q["name"]]
    q["ex_partei"] = partei; q["partei"] = None; q["fraktion"] = None; q["ex"] = True; q.pop("fluegel_anfuehrer", None)
    s.melde(f"{partei} entlässt {q['name']}")

def chef_absetzen(s, partei, q):
    """Der Spieler setzt einen anderen Chef ein (Doc Chef, Zeile Spielerpartei), danach ein Jahr Ruhe."""
    ch = chef(s, partei); s.ruhe_bis[partei] = s.datum + datetime.timedelta(days=365)
    if ch: ch["chef"] = False; groll_person(ch, q["name"], 40 * UEBERG[ch["typ"]] * ANTF[ch["anteil"]])
    q["chef"] = True; s.melde(f"{q['name']} wird Chef von {partei}"); chef_wechsel(s, partei, ch, q)

def ohne_ministeramt(s, q):
    """214 (Pascal, 31. Dezember 2026) Wen das Höchstgericht von der Wahl ausschließt, der bekommt bis zur nächsten Wahl auch kein Ministerium."""
    return q.get("amt_sperre", -1) >= getattr(s, "wahlen_gezaehlt", 0)
def ministerplatz(s, p):
    """214 Der wievielte seiner Partei wäre er, wenn sie Ministerien bekommt, und mit wie vielen rechnet sie nach ihren Sitzen (0, wenn sie keine hat)."""
    n = (getattr(s, "sitze_parteien", None) or {}).get(p.get("partei"), 0); rang = sorted((q for q in aktive(s, p["partei"]) if alter(s, q) >= 21 and not _gesperrt(s, q)), key=lambda q: (not q["chef"], -pw(q)))
    return next((i + 1 for i, q in enumerate(rang) if q is p), len(rang)), (max(1, round(n / 61 * len(A.RESSORTS))) if n else 0)
def _gesperrt(s, q): return bool(q.get("sperre_bis")) and s.datum.isoformat() < q["sperre_bis"]

def chef_nach_wahl(s, rnd):
    """v338 (Lücke 41) Nach jeder Knessetwahl. Ein Loyalist tritt zurück, wenn die Partei mindestens ein Drittel ihrer Sitze verliert.
    Bei einer Partei mit Rat setzt der Rat den mit dem höchsten Politikerwert an die Spitze."""
    h = getattr(s, "sitze_hist", None) or []
    for partei in sorted({p["partei"] for p in aktive(s) if p["partei"]}):
        ch = chef(s, partei)
        if partei in rat(s):
            ps = sorted([q for q in aktive(s, partei) if not _gesperrt(s, q)], key=lambda p: -pw(p))   # v338 (Lücke 187)
            if "chefwahl_alle" not in _AUS and ps:   # 154 (BJ) der Rat wertet nach AJ und Nähe, nicht nach dem Politikerwert
                ps = [q for q in ps if not q.get("tritt_nicht_an")] or ps
                ps.sort(key=lambda p: -rat_wert(s, partei, p))
                # der Rat tauscht einen Chef nur gegen einen, der klar vorn liegt, mehr als 5 Punkte (S, die Spanne des Zufalls bei den Mitgliedern)
                if ch in ps and rat_wert(s, partei, ps[0]) <= rat_wert(s, partei, ch) + RAT_VORSPRUNG: ps.remove(ch); ps.insert(0, ch)
            if ps and ch is not ps[0]:
                if ch: ch["chef"] = False
                ps[0]["chef"] = True; s.melde(f"Der Rat setzt {ps[0]['name']} an die Spitze von {partei}"); chef_wechsel(s, partei, ch, ps[0])
            continue
        if ch and not SP.ist(partei) and ch["typ"] == "Loyalist" and len(h) >= 2 and h[-2].get(partei, 0) >= 3 and h[-1].get(partei, 0) <= h[-2][partei] * 2 / 3:
            ch["chef"] = False; s.melde(f"{ch['name']} tritt nach der Niederlage als Chef von {partei} zurück"); nachfolge(s, partei, rnd, alt=ch)
            n = chef(s, partei)
            if n and ch.get("amt") and not n.get("amt"): pass

def rat_ablegen(s, rnd):
    """Zufallsereignis 2 % je Jahr für Parteien mit Rat, zu deren Zielmilieus die Ultraorthodoxen nicht gehören. Politiker der
    Partei aus den Zielmilieus bekommen Groll wie bei einer Entscheidung gegen eine Kernachse (Ü: +30 mal Anteil)."""
    for partei in sorted(rat(s)):
        if "Ultraorthodoxe" in (A.ZIEL.get(partei) or []) or SP.ist(partei): continue
        if rnd.random() < 0.02: rat_weg(s, partei)

def rat_weg(s, partei):
    """Die Partei legt ihren Rat ab, für Computer und Spieler dieselben Folgen."""
    s.rat.discard(partei); s.melde(f"{partei} legt den Rat ab")
    for p in aktive(s, partei):
        if p["milieu"] in (A.ZIEL.get(partei) or []): groll_partei(p, partei, 30 * ANTF[p["anteil"]])
    # v338 (Lücke 144) prinzipientreue und kompromisslose Wähler der Zielmilieus verlieren ein Viertel ihrer Bindung
    # (seit der Bindung je Anteil und Flügel genau diese Gruppen, vorher Ü über den Wert des Milieus)
    import numpy as _np
    for m in A.ZIEL.get(partei) or []:
        if (m, partei) in W.PAARE:
            w = W.fl_werte(m, partei); w[[W.ANT.index("prinz"), W.ANT.index("kompr")]] *= 0.75
            W.fl_setzen(m, partei, w)

def rat_gruendet(s, partei):
    """Legt der Spieler den Rat einer Partei der Ultraorthodoxen ab, gründet der Rat sofort eine neue (Doc Rat ablegen). Gleiche Position
    und Zielmilieus, 98 % der Bindung der Ultraorthodoxen, in den übrigen Milieus die Hälfte bei Prinzipientreuen und Kompromisslosen (Ü für
    den Teil, der zum Flügel passt), alle ultraorthodoxen Politiker außer dem Chef. Sitze gehen nach dem Anteil an den Mitgliedern mit."""
    import numpy as _np
    UO = "Ultraorthodoxe"; f = FRAKTION_DER_PARTEI[partei]; L = next((L for L, x in FRAKTION_DER_LISTE.items() if x == f and L in s.sitze), None)
    if L is None: s.sitze[partei] = s.sitze.get(partei, 0); L = partei
    rat(s); s.rat.discard(partei); s.melde(f"{partei} legt den Rat ab"); rat(s)
    grs = gruppen(f); wing = [g for g in grs if g[0] == UO or g[1] in ("prinz", "kompr")]
    if not any(g[0] == UO for g in wing): wing.append((UO, "prinz", 1.0))
    kand = [p for p in aktive(s, partei) if p["milieu"] == UO and not p["chef"] and not _gesperrt(s, p)]
    fuehrer = max(kand, key=pw) if kand else None
    vorher = {p for p in W.PARTEIEN}
    _spaltung(s, s.zufall, f, L, grs, wing, fuehrer=fuehrer, ziel=list(A.ZIEL.get(partei) or []), pos=dict(A.POS[partei]), alle=UO)
    name = next(p for p in W.PARTEIEN if p not in vorher)
    alt = W.fl_werte(UO, partei) + W.fl_werte(UO, name); W.fl_setzen(UO, name, alt * 0.98); W.fl_setzen(UO, partei, alt * 0.02)
    s.rat.add(name); rat(s); return name

def _sitz_bilanz(s, partei):
    h = getattr(s, "sitze_hist", None) or []
    if not h: return 0.0
    if len(h) < 2:
        # nach der ersten Wahl im Spiel sind die Sitze vom Stichtag Januar 2015 der Bezug. Vorher galt jede Partei nach der Wahl 2015
        # als unverändert, auch der Wahlsieger hatte keine Schonfrist
        from . import finanzen as _FI
        return h[-1].get(partei, 0) - _FI.STICHTAG_2015.get(partei, 0)
    return h[-1].get(partei, 0) - h[-2].get(partei, 0)

def gegenwert(p):
    """239. Womit er eine Gründung vergleicht, das beste echte Angebot und seine jetzige Partei (Doc Gründung durch Parteilose,
    Abwägung). Ohne Abwägung (KT_AUS=gruend_abwaegung) das feste Angebot 20 wie vorher."""
    s = _SPIEL[0]
    if not _ABWAEGUNG or s is None: return 20.0
    ref = bestes_angebot(s, p)
    if p.get("partei"):
        v = wert_jetzige(s, p) if AUFSTIEG else summe_beitritt(s, p, p["partei"])   # 248 c, die jetzige Partei zählt immer mit
        if v is not None: ref = max(ref, v)
    return ref

_HEUTE = [None]   # 330, Datum des laufenden Spiels für die Prüfung der Sperre (gesetzt in austritte, gruendungen, herausforderungen, richtung)
# 406 (Folgeauftrag zu v63, Punkt 1 a, Berichtigung nach Doc Sperre und 330). Ein Gesperrter wird auf keinem Weg Chef, auch nicht als
# Anführer eines Flügels, der sich abspaltet, als Gründer einer Protestpartei, bei der Fusion oder wenn ein Loyalist die Spitze anbietet.
# Messschalter KT_AUS=sperre_chef_alle
SPERRE_CHEF_ALLE = "sperre_chef_alle" not in _AUS
def gesperrt_heute(p):
    """330 (Folgeauftrag zu v43, Punkt 2, Berichtigung, Doc Sperre). Ein gesperrter Politiker darf nicht Chef einer Partei sein, also auch
    keine gründen und keine Abspaltung als Chef anführen. Er darf Mitglied bleiben."""
    if "sperre_gruenden" in _AUS: return False
    return bool(p.get("sperre_bis") and _HEUTE[0] and _HEUTE[0] < p["sperre_bis"])
def kann_gruenden(p):
    """Wie bei der Gründung durch Parteilose, Wert der eigenen Partei über dem besten Angebot und der jetzigen Partei (239)."""
    if p.get("knesset_nein") and "knesset_nein" not in _AUS: return False   # 163 (BT)
    if gesperrt_heute(p): return False   # 330
    w = gruend_wert(p)
    return w > 0 and w > gegenwert(p)

PERSON_RUHIG = "person_ruhig" not in _AUS   # 469, Messschalter KT_AUS=person_ruhig
def herausforderungen(s, rnd):
    _HEUTE[0] = s.datum.isoformat()
    """v338 (Lücke 40, Doc Gegen den Chef und Sperren). Ruhe ein Jahr nach jeder Herausforderung, der Verlierer wartet bis zur
    nächsten Knessetwahl, Schonfrist im ersten Jahr nach einem Wahlsieg, in einer Personenpartei keine Herausforderung."""
    for p in s.politiker: p.pop("will_fuehren", None)
    # v338 (Lücke 124) wöchentlich, die Chance je 4 Wochen umgerechnet
    nw = getattr(s, "wahlen_gezaehlt", 0)
    # Entscheidung U (Folgeauftrag zu v13). Zwischen dem Ereignis Listen (16 Wochen vor der Wahl) und der Wahl stehen Liste und Spitze
    # fest, dann gibt es keine Herausforderung. Schalter KT_AUS=sperre_listen
    t_ = s.termine.get("knesset")
    if t_ and (t_ - datetime.timedelta(weeks=LISTEN_WOCHEN) <= s.datum or listen_fest(s)) and s.datum <= t_ and "sperre_listen" not in W._os_aus(): return   # 240, zum Start fest
    for partei in sorted({p["partei"] for p in aktive(s) if p["partei"]}):
        if s.ruhe_bis.get(partei, s.datum) > s.datum: continue
        if partei in rat(s):
            # v338 (Lücke 41) Partei mit Rat, keine Herausforderung, der Herausforderer verhält sich wie in einer Personenpartei
            pass
        ch = chef(s, partei)
        if not ch: continue
        bil = _sitz_bilanz(s, partei)
        lw = getattr(s, "letzte_wahl", None)
        if bil > 0 and lw and s.datum < lw + datetime.timedelta(days=365): continue   # Schonfrist nach Wahlsieg
        from . import beliebtheit as _BLs
        schwach = bil < 0 or _BLs.umfrage_schwach(s, partei)   # auch nach Umfragen (Folgeauftrag zu v9, Punkt 6)
        kand = sorted([q for q in aktive(s, partei) if not _gesperrt(s, q) or q is ch], key=lambda p: -pw(p))   # v338 (Lücke 187) Gesperrte fordern nicht heraus
        favorit = next((p for p in kand if p is not ch), None)
        def _will(p):
            """Chance je 4 Wochen, mit der dieser Politiker den Chef herausfordert, 0, wenn er nicht will oder wartet."""
            w = p.get("wartet")
            if p is ch or w is True or (isinstance(w, int) and w >= nw) or p.get("tritt_nicht_an"): return 0.0
            t = p["typ"]
            if t == "Egoist" and p["bek"] >= 0.8 * ch["bek"] and (schwach or ch["bel"] < p["bel"]): return .25
            # Entscheidung N (Folgeauftrag zu v12). Ist der Chef schwach, reicht dem Volkstribun wie Egoist und Karrierist, dass er
            # beliebter ist als der Chef, sonst 10 Punkte über ihm. Vorbild Peretz 2017. Schalter KT_AUS=tribun_schwach
            if t == "Volkstribun" and (p["bel"] >= ch["bel"] + 10 or (schwach and p["bel"] > ch["bel"] and "tribun_schwach" not in W._os_aus())): return .10
            if t == "Überzeugter" and p["groll_partei"].get(partei, 0) >= 60 and p["bek"] >= 50: return .10
            if t == "Karrierist" and (schwach or ch["bel"] < p["bel"]) and p is favorit and pw(p) >= 0.8 * pw(ch): return .15
            if t == "Strippenzieher" and p["bek"] >= 40:
                f = FRAKTION_DER_PARTEI.get(partei); grs = gruppen(f) if f else []
                ges = sum(w_ for _, _, w_ in grs) or 1
                if sum(w_ for m, a, w_ in grs if s.gruppen_groll.get((f, m, a), 0) >= 40) >= ges / 2: return .15
            return 0.0
        if PERSON_RUHIG and (A.TYP.get(partei) == "Personen" or partei in rat(s)):
            # 469 (Pascal, 26. Dezember 2026) die Partei gehört dem Chef oder der Rat bestimmt ihn, eine Herausforderung bringt nichts. Wer führen
            # will, gründet selbst, sobald das geht und sich lohnt (gruendungen), sonst bleibt er ohne Forderung und ohne Groll
            for p in kand:
                if _will(p) > 0: p["will_fuehren"] = True
            continue
        for p in kand:
            if p is ch: continue
            t = p["typ"]; q = _will(p)
            if not (q and rnd.random() < 1 - (1 - q) ** 0.25): continue   # v338 (Lücke 124) je Woche
            # 205 (Entscheidung von Pascal vom 8. Dezember 2026, 19:56 Uhr, Schwelle S). Ein Herausforderer tritt nur an, wenn er eine
            # echte Chance hat, in allen Parteien mit einer Wahl des Vorsitzes. Er rechnet die Abstimmung vorher durch
            if "herausf_chance" not in _AUS and A.TYP.get(partei) != "Personen" and partei not in rat(s) and aussicht(s, partei, ch, p) < CHANCE_MIN: continue
            s.ruhe_bis[partei] = s.datum + datetime.timedelta(days=365)
            if A.TYP.get(partei) == "Personen" or partei in rat(s): herausforderung_ablehnen(s, partei, ch, p); break
            if SP.ist(partei):   # der Spieler nimmt an oder lehnt ab (Doc Chef, Zeile Spielerpartei)
                SP.frage_spaeter(s, partei, "herausforderung", "Politiker", {"herausforderer": p["name"], "chef": ch["name"], "aussicht": SP.farbe_chance(1 - aussicht(s, partei, ch, p))},
                                 ["annehmen", "ablehnen"], pflicht=True, schluessel="herausforderung",
                                 intern={"herausforderer": p["name"], "chef": ch["name"], "feld": [x["name"] for x in kand if x is not ch and x is not p and _will(x) > 0], "schwach": bool(schwach)}); break
            if "chefwahl_alle" in _AUS:
                feld = [ch, p]; _ant = {}; sieger = p if abstimmung(s, partei, ch, p, rnd) else ch
                _TR.verloren(s, partei, (ch if sieger is p else p)["name"])   # 354
            else:
                # 154 (BJ) kommt es zur Wahl, treten alle an, die es nach ihrem Typ wollen (von Pascal entschieden, BO).
                # Vorbild Arbeitspartei 2017, fünf Kandidaten, der Amtsinhaber Herzog schied in der ersten Runde aus
                feld = [ch, p] + [x for x in kand if x is not ch and x is not p and _will(x) > 0]
                sieger, _ant = vorsitzwahl(s, partei, feld, rnd, amt=ch)
            vorsitz_ergebnis(s, partei, ch, p, feld, sieger, _ant, schwach)
            break

def herausforderung_ablehnen(s, partei, ch, p):
    _gr = ", Grund " + fordern_grund(s, partei, ch, p)
    # der Chef lehnt eine Wahl des Vorsitzes ab, mit Alternative tritt der Herausforderer aus, sonst Groll
    alt = [x for x in A.POS if x != partei and FRAKTION_DER_PARTEI.get(x) and (summe_beitritt(s, p, x) or -1) >= 0]
    if alt or kann_gruenden(p):   # v338 (Lücke 139) oder er kann gründen
        s.melde(f"{p['name']} verlangt eine Wahl des Vorsitzes von {partei}, {ch['name']} lehnt ab, {p['name']} tritt aus" + _gr)
        p["ex_partei"] = p["partei"]; p["partei"] = None; p["fraktion"] = None; p["ex"] = True; p["amt"] = None
    else:
        groll_person(p, ch["name"], 30 * UEBERG[p["typ"]] * ANTF[p["anteil"]])   # v338 (Lücke 139) mit seinen Faktoren
        s.melde(f"{p['name']} verlangt eine Wahl des Vorsitzes von {partei}, {ch['name']} lehnt ab" + _gr)

def fordern_grund(s, partei, ch, p):
    """470 Warum er den Chef herausfordert, für die Meldung. Dieselben Bedingungen wie in herausforderungen."""
    from . import beliebtheit as _B
    if p["typ"] == "Überzeugter": return "Groll"
    if p["typ"] == "Strippenzieher": return "Basis"
    if _sitz_bilanz(s, partei) < 0: return "Sitze"
    if _B.umfrage_schwach(s, partei): return "Umfragen"
    return "Beliebtheit"

def vorsitz_ergebnis(s, partei, ch, p, feld, sieger, _ant, schwach):
    """Folgen einer Wahl des Vorsitzes nach einer Herausforderung, für Computer und Spieler."""
    t = p["typ"]; nw = getattr(s, "wahlen_gezaehlt", 0)
    gew = sieger is not ch
    s.__dict__.setdefault("herausf_log", []).append((s.datum.isoformat(), partei, p["name"], t, ch["name"], bool(schwach), round(p["bel"]), round(ch["bel"]), bool(gew), sieger["name"], len(feld), round(100 * _ant.get(p["name"], 0.0), 1), round(100 * _ant.get(ch["name"], 0.0), 1)))   # nur Messung, mit den Anteilen der ersten Runde (251)
    _gr = ", Grund " + fordern_grund(s, partei, ch, p)
    for x in feld:
        if x is ch or x is sieger: continue
        x["wartet"] = nw; groll_person(x, sieger["name"], 30 * UEBERG[x["typ"]] * ANTF[x["anteil"]])   # v338 (Lücke 230)
        if not gew: x["niederlage_gegen"] = ch["name"]; groll_person(ch, x["name"], 30 * UEBERG[ch["typ"]] * ANTF[ch["anteil"]])
    if gew:
        ch["chef"] = False; sieger["chef"] = True; groll_person(ch, sieger["name"], 30 * UEBERG[ch["typ"]] * ANTF[ch["anteil"]])   # v338 (Lücke 230)
        s.melde(f"{sieger['name']} stürzt {ch['name']} als Chef von {partei}" + (f" (herausgefordert von {p['name']})" if sieger is not p else "") + _gr); chef_wechsel(s, partei, ch, sieger)
        ch["wartet"] = nw
    else:
        s.melde(f"{p['name']} fordert {ch['name']} an der Spitze von {partei} heraus und verliert" + _gr)

def fluegel_anfuehrer(s, rnd):
    """v338 (Lücke 264, Doc Abspaltung Zeilen Auslöser und Anführer) ab Groll 40 ist ein Flügel sichtbar und hat einen Anführer, den
    bekanntesten Politiker der Partei aus einer seiner Gruppen vom Typ Egoist, Überzeugter oder Volkstribun. Gibt es keinen, wird
    der Bedarf aus einer Gruppe des Flügels sein Anführer (Ü statt des nächsten Nachwuchses). Ein Flügel je Fraktion (Ü)."""
    fl = {}
    for (f, m, a), g in s.gruppen_groll.items():
        if g >= 40 and f in _V.HAUPT: fl.setdefault(f, []).append((m, a))
    for f in list(fl):   # 167 ein Flügel ist erst ab 10 % der Mitglieder einer, dieselbe Schwelle wie bei der Abspaltung
        grs_ = gruppen(f); ges_ = sum(w for _, _, w in grs_) or 1
        if sum(w for m, a, w in grs_ if (m, a) in fl[f]) / ges_ < 0.10: fl.pop(f)
    for p in aktive(s):
        if p.get("fluegel_anfuehrer") and p["fluegel_anfuehrer"] not in fl: p.pop("fluegel_anfuehrer", None)
    for f, grs in fl.items():
        mitgl = _V.MITGLIEDER.get(f, [_V.HAUPT[f]])
        if any(p.get("fluegel_anfuehrer") == f and p["partei"] in mitgl for p in aktive(s)): continue
        kand = [p for p in aktive(s) if p["partei"] in mitgl and (p["milieu"], ANT_KURZ.get(p["anteil"])) in grs
                and p["typ"] in ("Egoist", "Überzeugter", "Volkstribun") and not p["chef"] and not (SPERRE_CHEF_ALLE and _gesperrt(s, p))]   # 406
        if kand: q = max(kand, key=lambda p: p["bek"])
        else:
            from . import personen
            m, a = grs[0]
            if m not in W.M.D["spannen"]: continue
            personen._neuer(s, rnd, m, "Bedarf"); q = s.politiker[-1]
            q["anteil"] = LANG.get(a, "prinzipientreu"); q["typ"] = rnd.choice(["Egoist", "Überzeugter", "Volkstribun"])
            if summe_beitritt(s, q, _V.HAUPT[f]) is None: s.politiker.pop(); continue   # 167 auch ein neu entstandener kommt nicht an der Beitrittsgrenze vorbei
            q["partei"] = _V.HAUPT[f]; q["fraktion"] = f
        q["fluegel_anfuehrer"] = f; s.melde(f"{q['name']} führt einen Flügel in {_V.HAUPT[f]} an")

def fluegel(s, rnd):
    """Gruppen mit Groll ab 80 spalten sich mit 5 % je Punkt über 79 ab (Abspaltung). Übergang: die neue Fraktion
    nimmt ihre Sitze mit, als eigene Partei im Wählermodell kommt sie erst mit dem dynamischen Parteiensystem."""
    for (f, m, an), g in list(s.gruppen_groll.items()):
        g = s.gruppen_groll.get((f, m, an), 0.0)
        if g < 80 or rnd.random() >= 1 - (1 - min(1.0, 0.05 * (g - 79))) ** 0.25: continue   # v338 (Lücke 124) je Woche
        grs = gruppen(f); ges = sum(w for _, _, w in grs) or 1
        anteil = sum(w for mm, aa, w in grs if s.gruppen_groll.get((f, mm, aa), 0) >= 80) / ges
        L = next((L for L, x in FRAKTION_DER_LISTE.items() if x == f), None)
        if anteil < 0.10 or zu_viele_parteien():   # v338 (Lücke 104) ab 20 Parteien treten die Politiker einzeln aus
            # v337 (68) Ein Flügel unter 10 % der Mitglieder gründet keine Partei, seine Politiker treten einzeln aus (S)
            mitgl = _V.MITGLIEDER.get(f, [_V.HAUPT[f]])
            fl = {(mm, aa) for mm, aa, w in grs if s.gruppen_groll.get((f, mm, aa), 0) >= 80}
            for p in aktive(s):
                if p["partei"] in mitgl and not p["chef"] and (p["milieu"], {"pragmatisch": "prag", "prinzipientreu": "prinz", "kompromisslos": "kompr"}[p["anteil"]]) in fl:
                    s.melde(f"{p['name']} tritt aus {p['partei']} aus"); p["ex_partei"] = p["partei"]; p["partei"] = None; p["fraktion"] = None; p["ex"] = True; p["amt"] = None
            for k in [k for k in s.gruppen_groll if k[0] == f and s.gruppen_groll[k] >= 80]: s.gruppen_groll[k] = 0.0
            continue
        # v338 (Lücke 37) nur passende Gruppen bilden einen Flügel, ihre Milieus stehen nicht bei −1 oder −2 und jede liegt in den
        # Schmerzgrenzen der anderen (Mitte der Spanne, Ü)
        def passt_g(m1, m2):
            if m1 == m2: return True
            if A.REL[m1].get(m2, 0) <= -1: return False
            mid = lambda x: {a: (W.M.D["spannen"][x][a][0] + W.M.D["spannen"][x][a][1]) / 2 for a in "SNRWF"}
            return all(W.M.D["spannen"][m2][a][0] <= mid(m1)[a] <= W.M.D["spannen"][m2][a][1] for a in "SNRWF")
        wing = [(mm, aa, w) for mm, aa, w in grs if s.gruppen_groll.get((f, mm, aa), 0) >= 80 and passt_g(m, mm)]
        anteil = sum(w for _, _, w in wing) / ges
        wing_mil = {mm for mm, _, _ in wing}
        if not wing: continue   # keine passende Gruppe, kein Flügel (vorher Absturz mit leerem Flügel, Verlaufstest v57 Startwert 2)
        _spaltung(s, rnd, f, L, grs, wing)

def geht_mit(q, fuehrer, alt_partei):
    """Entscheidung AV. Ginge dieser Politiker mit, wenn der Anführer mit seinem Flügel geht. Dieselben Regeln nach Typ wie in
    _spaltung (Doc Als Politiker unter dem Chef, Spalte Abspaltung). Die neue Partei steht dabei auf der Position des Anführers, der
    Karrierist wäre als bekannter Mitstreiter der Erste nach ihm (Ü)."""
    if q["typ"] in ("Egoist", "Volkstribun", "Strippenzieher"): return False
    if q["typ"] == "Loyalist":
        pos_alt = A.POS.get(alt_partei) or {}
        if not pos_alt: return False
        gw_ = {a: STUFE_W.get(_stufe_milieu(q["milieu"], a), 1) if q["milieu"] in W.M.D["gewichte"] else 1 for a in "SNRWF"}
        sg_ = sum(gw_.values())
        dn = sum(gw_[a] * abs(q["pos"][a] - fuehrer["pos"].get(a, 0)) for a in "SNRWF") / sg_ - 20
        da = sum(gw_[a] * abs(q["pos"][a] - pos_alt.get(a, 0)) for a in "SNRWF") / sg_
        return dn < da
    return True
RAT_MIT = "rat_mit" not in (os.environ.get("KT_AUS") or "").split(",")   # 520, Messschalter

def _spaltung(s, rnd, f, L, grs, wing, fuehrer=None, ziel=None, pos=None, alle=None):
    """Abspaltung eines Flügels als neue Partei (aus fluegel herausgelöst, v338 Befund 113). fuehrer und ziel setzt die Spaltung im
    Streit um die Richtung (parteien.richtung), sonst wie bisher. pos und alle setzt die Partei des Rats (rat_gruendet), alle ist das
    Milieu, dessen Politiker sämtlich mitgehen, die übrigen bleiben."""
    ges = sum(w for _, _, w in grs) or 1
    anteil = sum(w for _, _, w in wing) / ges
    wing_mil = {mm for mm, _, _ in wing}
    n = s.sitze.get(L, 0); mit = round(anteil * n)
    if mit < max(2, min(4, n / 3)): mit = 0      # darunter bleiben die Sitze bei der alten Partei, nur die Politiker gehen
    mitgl = _V.MITGLIEDER.get(f, [_V.HAUPT[f]])
    wing_gr = {(mm, aa) for mm, aa, _ in wing}   # v338 (Lücke 250) Anführer aus einer Gruppe des Flügels (Milieu und Anteil)
    kand = [p for p in aktive(s) if p["partei"] in mitgl and (p["milieu"], ANT_KURZ.get(p["anteil"])) in wing_gr and p["typ"] in ("Egoist", "Überzeugter", "Volkstribun") and not p["chef"] and not (SPERRE_CHEF_ALLE and _gesperrt(s, p))]   # 406
    fuehrer = fuehrer or next((p for p in aktive(s) if p.get("fluegel_anfuehrer") == f and p["partei"] in mitgl and not p["chef"] and not (SPERRE_CHEF_ALLE and _gesperrt(s, p))), None) \
        or (max(kand, key=lambda p: p["bek"]) if kand else None)   # v338 (Lücke 264) der Anführer des Flügels
    if fuehrer is None:
        # ohne Anführer liefert der Bedarf einen Politiker aus einer Gruppe des Flügels (Doc Abspaltung)
        # v338 (Lücke 127) Bedarf aus einer Gruppe des Flügels, Bekanntheit 30 bis 50, Beliebtheit 45 bis 65, Mindestalter 35
        from . import personen
        gm, ga, _ = max(wing, key=lambda x: x[2])
        personen._neuer(s, rnd, gm, "Bedarf"); fuehrer = s.politiker[-1]
        fuehrer["anteil"] = LANG[ga]; fuehrer["bek"] = rnd.randint(30, 50); fuehrer["bel"] = rnd.randint(45, 65)
        fuehrer["max_bek"] = fuehrer["bek"]; fuehrer["ruhe"] = float(fuehrer["bel"])
        fuehrer["jahrgang"] = min(fuehrer["jahrgang"], s.datum.year - 35)
        fuehrer["typ"] = rnd.choice(["Egoist", "Überzeugter", "Volkstribun"]); fuehrer["partei"] = _V.HAUPT[f]
    kopfname = fuehrer["name"].split()[-1]
    name = f"Partei {kopfname}"; k_ = 2
    while name in s.sitze or name in _V.F or name in W.PARTEIEN: name = f"Partei {kopfname} {k_}"; k_ += 1   # gleicher Nachname
    s.sitze[L] = n - mit; s.sitze[name] = mit; s.abspaltungen.append((s.datum.isoformat(), name, mit))
    s.__dict__.setdefault("streit_ereignisse", []).append((_V.HAUPT[f], 40.0))   # Frage FH, Abspaltung +40 bei der Mutterpartei
    fl = [(mm, aa) for mm, aa, w in wing]
    for mm, aa in fl: s.gruppen_groll[(f, mm, aa)] = 0.0
    # 520 (Entscheidung vom 26. Dezember 2026). Gehen bei den Ultraorthodoxen die Prinzipientreuen und Kompromisslosen, nehmen sie einen
    # eigenen Rat und die halbe Bindung mit, sonst bleibt es beim Rabbiner und einem Fünftel
    streng = _V.HAUPT[f] in rat(s) and RAT_MIT and sum(w for mm, aa, w in wing if mm == "Ultraorthodoxe" and aa in ("prinz", "kompr")) > sum(w for _, _, w in wing) / 2
    neue_partei_anlegen(s, name, f, fl, fuehrer, gew={(mm, aa): w for mm, aa, w in wing}, ziel=ziel, pos_fest=pos, eigener_rat=streng)
    if streng: rat(s); s.rat.add(name); rat(s)
    # v338 (Entscheidung vom 4. Dezember 2026) der Rat bleibt bei der Mutter. Wer sich von einer Partei mit Rat abspaltet, bringt
    # einen eigenen Rabbiner mit, dessen Anhänger die Bindung sind, die zur neuen Partei gewandert ist (siehe rabbiner)
    if _V.HAUPT[f] in rat(s) and fuehrer:
        fuehrer["rabbiner"] = f"Rabbiner von {fuehrer['name']}"; fuehrer["rabbiner_bei"] = name; s._rabb_pol = None
        fuehrer["rabbiner_vg"] = {m: W.bindung_menge(m, name) for m in dict.fromkeys(mm for mm, aa in fl)}
    alt_partei = fuehrer["partei"]
    if fuehrer:
        war_chef = bool(fuehrer.get("chef")) and fuehrer.get("partei") == alt_partei   # v338 (Befund 113) der Chef selbst geht mit
        ch = None if war_chef else chef(s, fuehrer["partei"])
        if war_chef: nachfolge(s, alt_partei, rnd, alt=fuehrer)   # erst den Nachfolger in der alten Partei bestimmen
        fuehrer["partei"] = name; fuehrer["fraktion"] = name; fuehrer["chef"] = True; fuehrer["amt"] = None
        if ch: groll_person(ch, fuehrer["name"], 30 * UEBERG[ch["typ"]] * ANTF[ch["anteil"]])   # v338 (Lücke 230)
    # v338 (Lücke 37) Politiker der Flügelgruppen gehen nach Typ mit, Loyalisten nach dem Abstand (Flügelgruppe 20 Punkte näher)
    pos_neu = A.POS.get(name) or {}
    pos_alt = A.POS.get(alt_partei) or {}
    zweit = 0
    for q in aktive(s):
        if q is fuehrer or q["partei"] not in mitgl or q.get("chef"): continue
        if alle:
            if q["milieu"] == alle: q["partei"] = name; q["fraktion"] = name if mit else q["fraktion"]; q["amt"] = None if q.get("amt") != "Bürgermeister" else q["amt"]; zweit = max(zweit, q["bek"])
            continue
        gk = (q["milieu"], {"pragmatisch": "prag", "prinzipientreu": "prinz", "kompromisslos": "kompr"}[q["anteil"]])
        if gk not in fl: continue
        if q["typ"] == "Loyalist" and pos_neu and pos_alt:
            # v338 (Lücke 250) gewichteter Abstand nach den Stufen seines Milieus
            gw_ = {a: STUFE_W.get(_stufe_milieu(q["milieu"], a), 1) if q["milieu"] in W.M.D["gewichte"] else 1 for a in "SNRWF"}
            sg_ = sum(gw_.values())
            dn = sum(gw_[a] * abs(q["pos"][a] - pos_neu.get(a, 0)) for a in "SNRWF") / sg_ - 20
            da = sum(gw_[a] * abs(q["pos"][a] - pos_alt.get(a, 0)) for a in "SNRWF") / sg_
            if dn >= da: continue
        # v338 (Abweichung 37, Doc Als Politiker unter dem Chef, Spalte Abspaltung) Egoist und Volkstribun führen an oder gründen
        # allein, der Strippenzieher vermittelt und bleibt meist, der Karrierist geht nur, wenn ihm die neue Partei ein Amt bietet
        # (Ü, sie bekommt eine eigene Fraktion und er wäre dort der Erste nach dem Anführer), der Überzeugte geht
        if q["typ"] in ("Egoist", "Volkstribun", "Strippenzieher"): continue
        if q["typ"] == "Karrierist" and (not mit or zweit >= q["bek"]): continue
        q["partei"] = name; q["fraktion"] = name if mit else q["fraktion"]; q["amt"] = None; zweit = max(zweit, q["bek"])
    # Typ nach Bekanntheitsabstand, ab doppelt so bekannt wie der Zweite eine Personenpartei
    # v338 (Lücke 128) sonst Brücke, Klientel oder Programm nach der Reihenfolge unter Parteitypen
    if fuehrer["bek"] >= 2 * max(1, zweit): A.D["TYP"][name] = "Personen"
    else:
        A.D["TYP"][name] = "Programm"; from . import parteien as _PA; _PA.typ_neu(s, name, "Abspaltung")
    # Mitglieder der Flügelmilieus gehen mit (Ü je Milieu, Anteil der Flügelgruppen am Milieu)
    fin = getattr(s, "fin", {})
    from . import finanzen as FI
    neu_f = FI._konto(name, s)
    neu_f["konto"] += max(0.0, 4 * (52000 * s.preis - 100 * s.beitrag))   # v338 (Lücke 235) Startgeld wie jede neue Partei
    if alt_partei in fin:
        alt_f = fin[alt_partei]
        for mm in sorted(wing_mil):
            tot_m = sum(w for x, _, w in grs if x == mm) or 1; ant_m = sum(w for x, _, w in wing if x == mm) / tot_m
            n_m = alt_f["mitglieder"].get(mm, 0) * ant_m
            alt_f["mitglieder"][mm] = alt_f["mitglieder"].get(mm, 0) - n_m; neu_f["mitglieder"][mm] = neu_f["mitglieder"].get(mm, 0) + n_m
    s.melde(f"{name} spaltet sich ab von {_V.HAUPT.get(f, f)}, {mit} Sitze")
    if SP.ist(alt_partei):   # 241 (Pascal, 31. Dezember 2026) der Spieler wählt, mit welcher der beiden er weiterspielt
        SP.frage_spaeter(s, alt_partei, "abspaltung", "Parteizentrale", {"alt": alt_partei, "neu": name, "chef_alt": (chef(s, alt_partei) or {}).get("name"), "chef_neu": fuehrer["name"],
                           "sitze_alt": int(round((getattr(s, "sitze_parteien", None) or {}).get(alt_partei, 0))), "sitze_neu": int(mit)}, ["bleiben", "wechseln"], standard="bleiben", wochen=4, intern={"neu": name})
    if f in (s.regierung.get("koalition") or ()): s.melde("Koalition verliert Sitze durch die Abspaltung")

# ---- Zugang über die Partei (Zugang und Abgang) ----
TYP_ANTEIL = {"pragmatisch": [("Loyalist", 30), ("Karrierist", 40), ("Egoist", 10), ("Überzeugter", 5), ("Volkstribun", 5), ("Strippenzieher", 10)],
              "prinzipientreu": [("Loyalist", 35), ("Karrierist", 20), ("Egoist", 10), ("Überzeugter", 25), ("Volkstribun", 5), ("Strippenzieher", 5)],
              "kompromisslos": [("Loyalist", 20), ("Karrierist", 5), ("Egoist", 10), ("Überzeugter", 40), ("Volkstribun", 20), ("Strippenzieher", 5)]}
NACHTR_TYP = {"Loyalist": (50, 40, 10), "Strippenzieher": (50, 40, 10), "Karrierist": (40, 50, 10), "Überzeugter": (20, 50, 30), "Volkstribun": (10, 40, 50), "Egoist": (10, 30, 60)}
LANG = {"prag": "pragmatisch", "prinz": "prinzipientreu", "kompr": "kompromisslos"}

def zugang(s, rnd):
    """Jede Partei hat je Jahr 2 % je Sitz, solange sie weniger Politiker hat als die Hälfte ihrer Sitze, mindestens 1."""
    # v338 (Lücke 236) je Partei, auch Partner gemeinsamer Fraktionen, Sitze aus der Knesset, ohne Sitze nach der Umfrage
    from . import finanzen as _FI
    psz = _FI.partei_sitze(s); ups = getattr(s, "umfrage_partei_sitze", {}) or {}
    for partei in list(A.POS):
        f = FRAKTION_DER_PARTEI.get(partei)
        if not f or f not in _V.HAUPT: continue
        n = psz.get(partei, 0) or round(ups.get(partei, 0))
        if not n: continue
        zahl = len([p for p in aktive(s) if p["partei"] == partei])
        if zahl >= max(1, n // 2) or rnd.random() >= wochen_chance(min(0.99, 0.02 * n)): continue
        grs = gruppen(f)
        if not grs: continue
        m, a, _ = rnd.choices(grs, [w for _, _, w in grs])[0]
        ant = LANG[a]; typ = rnd.choices([t for t, _ in TYP_ANTEIL[ant]], [x for _, x in TYP_ANTEIL[ant]])[0]
        lo = {ax: W.M.D["spannen"][m][ax][:2] for ax in "SNRWF"}
        pos = {ax: max(lo[ax][0], min(lo[ax][1], A.POS[partei][ax] + rnd.uniform(-15, 15) + rnd.uniform(-15, 15))) for ax in "SNRWF"}
        # v338 (Lücke 63) Heimatregion nach der Stärke der Partei in den Regionen (Ü über das Milieu in der Region)
        regs = list(W.M.D["regionen"]); heimat = rnd.choices(regs, [W.M.D["regionen"][r]["wb"] * W.M.D["regionen"][r]["anteile"].get(m, 0) + 1e-9 for r in regs])[0]
        p = dict(name=f"Nachwuchs {partei} {s.datum.isoformat()}", partei=partei, posten="kein", milieu=m, heimat=heimat, jahrgang=s.datum.year - 21 - rnd.randint(0, 7) - rnd.randint(0, 7),
                 typ=typ, anteil=ant, nachtragend=rnd.choices(["versöhnlich", "normal", "nachtragend"], NACHTR_TYP[typ])[0], bek=rnd.randint(1, 10), bel=rnd.randint(40, 60),
                 pos=pos, status="aktiv", amt=None, chef=False, max_bek=0, groll_partei={}, groll_person={}, fraktion=f)
        p.setdefault("ruhe", float(p["bel"])); p.setdefault("abnutzung", 0.0); s.politiker.append(p); s.melde(f"Nachwuchs bei {partei} ({m}, {ant}, {typ})")


def _gruppen_pos(m, a, ax):
    """Position einer Gruppe auf einer Achse, Pragmatische in der Mitte der Spanne, Kompromisslose an dem Ende, das weiter von 0
    weg liegt, Prinzipientreue dazwischen (Ü, Doc Position beim Weg Milieu)."""
    lo, hi = W.M.D["spannen"][m][ax][:2]; mid = (lo + hi) / 2; ende = hi if abs(hi) >= abs(lo) else lo
    return {"prag": mid, "prinz": (mid + ende) / 2, "kompr": ende}.get(a, mid)

def neue_partei_anlegen(s, name, f, fluegel_gruppen, fuehrer, gew=None, ziel=None, pos_fest=None, eigener_rat=False):
    """Neue Partei aus dem Flügel (Abspaltung). v338 (Lücke 127) Position ist das gewichtete Mittel der Gruppen nach ihrem Gewicht
    unter den Mitgliedern, Zielmilieus sind ihre Milieus, Stufen und Kerninteressen wie die Mutter."""
    from . import regierung as R
    mutter = _V.HAUPT[f]; mils = sorted({m for m, a in fluegel_gruppen})
    gr_mils = list(mils)
    if ziel: mils = sorted(set(ziel))   # v338 (Befund 113, Entscheidung 4.12.) genau die Zielmilieus, um die gestritten wurde
    gw = {(m, a): (gew or {}).get((m, a), 1.0) for m, a in fluegel_gruppen}; tg = sum(gw.values()) or 1
    pos = {ax: sum(w * _gruppen_pos(m, a, ax) for (m, a), w in gw.items()) / tg for ax in "SNRWF"}
    if pos_fest: pos = dict(pos_fest)
    # v338 (Entscheidung vom 4. Dezember 2026) aus einer Partei mit Rat folgen nur die Anhänger des eigenen Rabbiners, 1/5 statt der
    # Hälfte der Bindung (S, Yachad 2015 mit 0,2 gegen Shas 0,7 bei den Ultraorthodoxen)
    _f_unmut = W.unmut_faktor() if W.NEU_UNMUT else None   # 350, vor dem Einfügen
    W.neue_partei(name, pos, mils, mutter=mutter, gruppen_milieus=gr_mils, bindung_anteil=0.2 if mutter in rat(s) and not eigener_rat else 0.5, gruppen=list(fluegel_gruppen))   # 349
    if fuehrer:
        import kern.modell as MM
        MM.KANDIDATEN[name] = (fuehrer["name"], fuehrer["bek"], fuehrer["bel"], fuehrer["milieu"])
        W.PARTEI_ASC[name] = W.neuheitsbonus(fuehrer["bek"], fuehrer["bel"], fuehrer["name"]) * NEU_ABSPALTUNG * neu_gesicht(fuehrer)   # Neuheitsbonus (Entscheidung vom 8. Dezember 2026), 341, 343
        if W.PARTEI_ASC[name]: W.NEU_REST[name] = W.PARTEI_ASC[name]
        if _f_unmut is not None and W.PARTEI_ASC[name] > 0:   # 350, Sog je Gruppe statt Ausgangswert für alle
            _a = W.PARTEI_ASC[name]; W.PARTEI_ASC[name] = 0.0; W.NEU_REST.pop(name, None)
            W.NEU_SOG[name] = {"f": _f_unmut, "schnell": _a * W.NEU_SCHNELL_TEIL, "rest": _a * (1.0 - W.NEU_SCHNELL_TEIL)}; W.neu_sog_log(name, _a, _f_unmut)
        chefd = {"name": fuehrer["name"], "typ": fuehrer["typ"], "anteil": fuehrer["anteil"], "nachtragend": fuehrer["nachtragend"]}
    else:
        chefd = dict(_V.CH[f])
    mix = {m: (1.0 / len(mils) if m in mils else 0.0) for m in A.MIL}
    kern_ab = max("SNRWF", key=lambda a: abs(pos[a] - A.POS[mutter][a])) if mutter in A.POS else None
    streit = next(((getattr(s, "letzter_aerger", {}) or {}).get(m, (None,))[0] for m in mils if (getattr(s, "letzter_aerger", {}) or {}).get(m)), None)
    R.neue_fraktion(name, name, name, pos, stufen_neu(pos, mils, kern_ab), "Personen" if fuehrer else "Programm", mils, chefd, mix, mutter=mutter, streit=streit)   # v338 (Lücken 86, 89)
    FRAKTION_DER_PARTEI[name] = name
    s.listen = getattr(s, "listen", {L: list(ps) for L, ps in W._START_LISTEN.items()}); s.listen[name] = [name]
    W.setze_listen(s.listen)

# ---- Gründung durch Parteilose und aus einem Milieu (Dynamisches Parteiensystem) ----
def _probe_an(name, position, ziel, mutter=None):
    """Meldet die Probepartei für die Dauer der Probeumfrage mit Position, Zielmilieus und Stufen an und setzt ihre Haltung zu den
    Kerninteressen wie bei einer Gründung (parteien.haltung_neu)."""
    from . import parteien as PA
    A.POS[name] = {a: float(position[a]) for a in "SNRWF"}; A.ZIEL[name] = list(ziel)
    A.D["ST"][name] = stufen_neu(A.POS[name], list(ziel), None)
    PA.haltung_neu(name, mutter)
def _probe_aus(name):
    A.POS.pop(name, None); A.ZIEL.pop(name, None); A.D["ST"].pop(name, None)
    for g in A.KI: A.KI[g].pop(name, None)
    A.wr_leeren()
W.PROBE_AN[0] = _probe_an; W.PROBE_AUS[0] = _probe_aus

# 242 d (Folgeauftrag 2 zu v29, Punkt 1d, Prüfung Doc gegen Code v1 Zeile 24, Widerspruch zwischen Doc und Code). Lücke nach dem Doc
# (Neugründung aus einem Milieu). Je Milieu und Anteil die Wähler ohne Partei in ihren Schmerzgrenzen, die deshalb zu Hause bleiben,
# umgerechnet in Sitze (Wähler mit ihrer Beteiligung gegen alle Wähler), nahe Gruppen zählen zusammen, andere Anteile desselben Milieus
# und Milieus mit Verhältnis +1 oder +2, wenn ihre Mitten in den Schmerzgrenzen der jeweils anderen Gruppe liegen (Kern- und
# Nebenachsen nach Anteil, Randachse ohne Grenze). Vorher Gewicht der Gruppe an allen Wahlberechtigten und Spannen statt Schmerzgrenzen.
# Schalter KT_AN=luecke_doc (nach Messung Standard)
LUECKE_DOC = "luecke_doc" not in _AUS   # Standard seit Bericht v30, Messschalter KT_AUS=luecke_doc
def _in_schmerz(m, a, pos):
    import kern.modell as _MMl
    mi = _mitte(m)
    for ax in "SNRWF":
        st = _stufe_milieu(m, ax); st_ = "kern" if st == 30 else ("neben" if st == 15 else None)
        if st_ and abs(pos[ax] - mi[ax]) > _MMl.SCHMERZ[st_][a]: return False
    return True
def nahe_gruppen(g0):
    m0, a0 = g0
    out = []
    for (m, a) in W.GRUPPEN:
        if m == m0: out.append((m, a)); continue
        if A.REL[m0].get(m, 0) < 1: continue
        if _in_schmerz(m0, a0, _mitte(m)) and _in_schmerz(m, a, _mitte(m0)): out.append((m, a))
    return out

def luecke(s):
    """Je Gruppe der Anteil der Wähler, für den keine Partei in den Schmerzgrenzen liegt, in Sitzen (Übergang: Gewicht der Gruppe im Land)."""
    V = W.V; ok = V["ok"]; wts = V["wts"]; out = {}
    tot = sum(R["wb"] for R in W.M.D["regionen"].values())
    if LUECKE_DOC:
        D = W.M.D; bet = D["beteiligung"]
        gw = {(m, a): sum(R["wb"] * R["anteile"][m] for R in D["regionen"].values()) * D["anteile"][m][a] for (m, a) in W.GRUPPEN}
        waehler = sum(gw[g] * bet[g[0]].get(g[1], 1.0) for g in gw) or 1.0
        for g, (m, a) in enumerate(W.GRUPPEN):
            keiner = float(((~ok[g].any(0)) * wts[g]).sum())
            out[(m, a)] = keiner * gw[(m, a)] * bet[m].get(a, 1.0) / waehler * 120
        return out
    for g, (m, a) in enumerate(W.GRUPPEN):
        keiner = float(((~ok[g].any(0)) * wts[g]).sum())
        wb = sum(R["wb"] * R["anteile"][m] for R in W.M.D["regionen"].values()) * W.M.D["anteile"][m][a]
        out[(m, a)] = keiner * wb / tot * 120
    return out

LUECKE_UNMUT = float(__import__("os").environ.get("KT_LUECKE_UNMUT", "1.0"))
def luecke_unmut(s):
    """303 (Eichrunde 1.2, Vorschlag) Im neuen Wahlmodell sperrt keine Partei mehr jemanden aus, die Lücke aus unvertretenen Wählern ist deshalb
    immer fast 0, und es gab nie eine Protestpartei. Zur Lücke zählen jetzt auch Wähler, die mit ihrer Partei unzufrieden und nicht fest an
    sie gebunden sind, Anteil der Partei mal Unzufriedenheit (höchstens 1) mal (1 minus Bindung), in Sitzen."""
    Z = W.ZUSATZ; R = W.M.R
    if not W._WN.AN or not LUECKE_UNMUT or Z is None or R is None or Z.shape[1] != len(W.PARTEIEN) or R["share_P"].shape[1] != len(W.PARTEIEN): return {}
    D = W.M.D; g_l = W._WN.gewicht_land(); np = W.np; out = {}
    gw = {(m, a): g_l[m] * D["anteile"][m].get(a, 0.0) * D["beteiligung"][m].get(a, 1.0) for m, a in W.GRUPPEN}; t = sum(gw.values()) or 1.0
    for g, (m, a) in enumerate(W.GRUPPEN):
        b = np.array([min(1.0, float(np.mean(W.fl_werte(m, p)[W._mm.ANT.index(a)]))) if (m, p) in W.PAARE else 0.0 for p in W.PARTEIEN])
        out[(m, a)] = LUECKE_UNMUT * float((R["share_P"][g] * np.clip(-Z[g], 0.0, 1.0) * (1.0 - b)).sum()) * gw[(m, a)] / t * 120
    return out

NEIGUNG = {"Loyalist": 0.0, "Karrierist": 0.5, "Egoist": 2.0, "Überzeugter": 1.0, "Volkstribun": 1.5, "Strippenzieher": 0.5}
AEMTERGEWICHT = {"Karrierist": 1.5, "Egoist": 1.5, "Strippenzieher": 1.5}
# 255 (Berichtigung, Widerspruch zwischen Doc und Code). Das Ämtergewicht kommt aus der Tabelle Was die Typen tun (AMT_TYP, Karrierist 2,
# Egoist 1,5, Strippenzieher 1,5, Loyalist 1, Überzeugter und Volkstribun 0,5), für Parteivorsitz und Spitze beim Egoisten 3 statt 1,5 mal 3.
# Vorher galt hier eine eigene Tabelle (1,5 für Karrierist, Egoist, Strippenzieher, sonst 1). Schalter KT_AUS=aemter_doc
AEMTER_DOC = "aemter_doc" not in _AUS
def ag_amt(typ): return AMT_TYP.get(typ, 1.0) if AEMTER_DOC else AEMTERGEWICHT.get(typ, 1.0)
def ag_spitze(typ):
    if AEMTER_DOC: return 3.0 if typ == "Egoist" else AMT_TYP.get(typ, 1.0)
    return AEMTERGEWICHT.get(typ, 1.0) * (3 if typ == "Egoist" else 1)

def zu_viele_parteien():
    """v338 (Lücke 104) höchstens 20 Parteien gleichzeitig (ruhende zählen nicht)."""
    from . import buendnis
    # 236 (Entscheidung von Pascal im Folgeauftrag zu v28, Punkt 1). Keine Grenze mehr, schwache Parteien lösen sich über den vorhandenen
    # Mechanismus auf. Die alte Grenze von 20 nur noch zum Messen mit KT_AN=partei_grenze (Messwert KT_PARTEIEN_MAX)
    if not PARTEI_GRENZE: return False
    return len([p for p in W.PARTEIEN if p not in buendnis.RUHEND]) >= PARTEIEN_MAX
import os as _os_pm
PARTEIEN_MAX = int(_os_pm.environ.get("KT_PARTEIEN_MAX", "20"))
PARTEI_GRENZE = "partei_grenze" in (_os_pm.environ.get("KT_AN") or "").split(",")
SPITZEN_BEK = "spitzen_bek" not in (_os_pm.environ.get("KT_AUS") or "").split(",")   # 237
SPITZENAEMTER = ("Ministerpräsident", "Wechsel-Ministerpräsident", "Staatspräsident", "Verteidigung", "Finanzen", "Außen")
_ZIELE_TOL = "ziele_toleranz" in (_os_pm.environ.get("KT_AN") or "").split(",")

GRUEND_BEK = int(__import__("os").environ.get("KT_GRUEND_BEK", "60"))   # EJ (von Pascal entschieden, Folgeauftrag zu v30). 60 wie im Doc, nur die Bedingung, bekannt genug zu sein. Gebremst wird über die Abwägung. Messwert KT_GRUEND_BEK
_PROBE_HUERDE = {}
# 192 (CS, Entscheidung von Pascal vom 8. Dezember 2026, Werte S). Der Entschluss zur Gründung rechnet mit den erwarteten Sitzen am Wahltag,
# einschließlich des Neuheitsbonus, der bis dahin verfällt. Wer heute gründet, hat am Wahltag noch 0,5 hoch (Wochen bis zur Wahl durch
# Halbwertszeit) davon. Wer einen Bonus hätte und rechnet (jeder Typ außer dem Überzeugten), gründet deshalb erst, wenn Warten nichts
# mehr bringt, höchstens 2 Wochen vor dem Ereignis Listen (dann kostet der frühere Tag höchstens 5 % des Bonus, Halbwertszeit sechs Monate), bei einer
# vorgezogenen Wahl also gleich nach dem Beschluss. Vorbilder Gantz (27. Dezember 2018), Bennett und Shaked (29. Dezember 2018), drei
# und fünf Tage nach der Auflösung vom 24. Dezember, und Sa'ar (8. Dezember 2020, zwei Wochen vor der Auflösung, als sie absehbar war).
# Gegenprobe Lapid, im Spiel ein Überzeugter, gründete im April 2012, neun Monate vor der Wahl. Schalter KT_AUS=gruend_wahltag
GRUEND_SPAET = float(_os_pm.environ.get("KT_GRUEND_SPAET", "2" if _LISTEN_ALT else "8"))   # 240, bis 8 Wochen vor dem Ereignis Listen, etwa 15 vor der Wahl   # Messwert KT_GRUEND_SPAET (Folgeauftrag zu v28, Schritt 2b)
def neuheit_am_wahltag(s):
    t = s.termine.get("knesset") if s is not None else None
    if t is None or "gruend_wahltag" in _AUS: return 1.0
    # 258 Ist die Wahl noch weit, gründet er erst kurz vor dem Ereignis Listen (192) und rechnet deshalb mit dem Bonus von dann. Vorher sah
    # Gantz 2018 keine Chance für eine eigene Partei und ließ sich von Kulanu oder der Arbeitspartei anwerben
    return 0.5 ** (max(0.0, min((t - s.datum).days / 7.0, LISTEN_WOCHEN + GRUEND_SPAET)) / (52.0 * W.NEU_HALB))
def wochen_bis_listen(s):
    t = s.termine.get("knesset")
    return ((t - datetime.timedelta(weeks=LISTEN_WOCHEN)) - s.datum).days / 7.0 if t else 0.0

def huerden_chance(p):
    """Chance, mit einer eigenen Partei über die Hürde zu kommen (Doc Gründung durch Parteilose, Abwägung, geschätzte Stärke aus
    eigenen Umfragen). Probeumfrage mit seiner Partei an seiner Position und ihm als Kandidaten, dazu der Messfehler der eigenen
    Umfrage (1.000 Befragte). Unsicherheit wie bei den Parteien, Messfehler und Bewegung bis zur Wahl (1,3 Punkte, S). Je Politiker
    höchstens alle 8 Wochen neu (Ü). Vorher stand hier eine Übergangsformel aus Bekanntheit und Ansehen."""
    import math
    s = _SPIEL[0]
    if s is None: return max(0.0, min(1.0, (pw(p) - 250) / 150))
    c = _PROBE_HUERDE.get(p["name"]); _bf = neuheit_am_wahltag(s)
    if c and c[0] <= s.datum and (s.datum - c[0]).days < 84 and (len(c) < 3 or abs(c[2] - _bf) <= 0.2 * max(c[2], 0.05)): return c[1]
    sp = W.M.D["spannen"]
    mils = ziele_aus_chef(p) if p["milieu"] in sp else sorted(m for m in sp if all(sp[m][ax][0] <= p["pos"][ax] <= sp[m][ax][1] for ax in "SNRWF"))
    ch = 0.0
    if mils:
        ls_ = getattr(s, "listen", None) or W._START_LISTEN
        try: a = W.probeumfrage(p["pos"], mils, (p["name"], p["bek"], p["bel"], p["milieu"]), None, (), ls_, bonus_faktor=_bf) / 120.0
        except AssertionError: a = 0.0
        mess = max(1e-6, __import__("kern.umfragen", fromlist=["x"]).fehler_land(a, 1000))   # 306
        a_m = max(0.0, a + s.zufall.gauss(0, mess))
        sd = math.hypot(100 * mess, 1.3)
        ch = 1 - 0.5 * (1 + math.erf((3.25 - 100 * a_m) / (sd * math.sqrt(2))))
    else: a_m = 0.0
    _PROBE_HUERDE[p["name"]] = (s.datum, ch, _bf, 120.0 * a_m)
    return ch

def erwartete_sitze(p):
    """239. Sitze, die er mit einer eigenen Partei am Wahltag erwartet, aus derselben Probeumfrage wie die Hürdenchance (mit allen
    anderen Parteien, Messfehler der eigenen Umfrage). Ist das Lager voll, bleiben ihm wenige."""
    huerden_chance(p)
    c = _PROBE_HUERDE.get(p["name"])
    return c[3] if c and len(c) > 3 else 0.0

# 239 (Entscheidung von Pascal im Folgeauftrag zu v29, Punkt 1, Widerspruch zwischen Doc und Code). Abwägung bei Gründungen nach dem Doc
# (Gründung durch Parteilose, Abwägung). Den Wert der eigenen Partei rechnet er wie die Summe beim Beitritt, Nähe voll (+20 mal
# Inhaltegewicht), Milieu +10 und die Aussicht als Chef, dazu die Spitze, alles mal der Chance über die Hürde, mal Gründungsneigung.
# Die Aussicht als Chef wächst mit den erwarteten Sitzen am Wahltag und der Chance aufs Mitregieren, wie in der Summe beim Beitritt
# (Sitze an 61 mal 10 Ressorts mal Chance zu regieren, der Chef nimmt eines). Er gründet, wenn das mehr ist als das beste echte Angebot
# einer Partei und seine jetzige Partei. Vorher Übergang, Milieu 10 plus Spitze mal Hürdenchance gegen ein festes Angebot von 20.
# Schalter KT_AUS=gruend_abwaegung
_ABWAEGUNG = "gruend_abwaegung" not in _AUS
def _chance_reg_neu(s, p):
    """239 (Ü). Chance zu regieren einer neuen Partei an seiner Position, wie die nächste Partei mit Sitzen (gleicher Kandidat), als
    Partner höchstens 0,5, Partei des Ministerpräsidenten wird sie nicht."""
    best = None
    for q in A.POS:
        f = FRAKTION_DER_PARTEI.get(q)
        if not f or not _V.SITZE.get(f) or q == p.get("partei"): continue
        d = sum(abs(A.POS[q][a] - p["pos"][a]) for a in "SNRWF")
        if best is None or d < best[0]: best = (d, q)
    if best and CHANCE_UMFRAGE: return _chance_reg(s, best[1])   # 242 b, wie die nächste Partei, ohne Deckel
    return min(0.5, _chance_reg(s, best[1])) if best else 0.2

def gruend_wert(p):
    """Wert einer eigenen Partei (Doc Gründung durch Parteilose, Abwägung), siehe 239."""
    nei = NEIGUNG.get(p["typ"], 1.0)
    if nei <= 0 or p["bek"] < GRUEND_BEK: return 0.0
    spitze = 20 * ag_spitze(p["typ"])   # 255
    if not _ABWAEGUNG: return (10 + spitze) * huerden_chance(p) * nei
    s = _SPIEL[0]
    h = huerden_chance(p)
    if s is None: return (20 * INHALT_TYP.get(p["typ"], 1) + 10 + spitze) * h * nei
    aemter = erwartete_sitze(p) / 61 * A.n_ressorts() * _chance_reg_neu(s, p)   # Punkt D, Zahl der Ressorts statt fest 10
    aussicht = 20 * AMT_TYP.get(p["typ"], 1) * min(1.0, aemter)
    if AUFSTIEG: spitze = spitze_wert(p, aemter)   # 248 a
    return (20 * INHALT_TYP.get(p["typ"], 1) + 10 + aussicht + spitze) * h * nei

# 248 (Folgeauftrag zu v30, Punkt A, von Pascal entschieden, Formen S). Abnehmender Ertrag der Spitze und Aufstiegsaussicht.
# a. Der Wert der Spitze wächst wie die Aussicht als Chef mit den erwarteten Ämtern der Partei (Sitzanteil an 61 mal 10 mal Chance
#    zu regieren, aus derselben Probeumfrage), voll ab einem erwarteten Ressort. Wer realistisch mitregiert, hat den vollen Wert, Chef
#    einer Partei mit 4 Sitzen und geringer Chance zu regieren ist weniger wert als Chef einer mit 30.
# b. Die Chance, Chef zu werden. Rang unter den möglichen Nachfolgern, 1 durch (1 plus Zahl der Mitglieder mit höherem Politikerwert),
#    mal (Abgang des Chefs plus (1 minus Abgang) mal Sieg in einer Wahl des Vorsitzes). Abgang nach dem Alter des Chefs, ab 65 je Jahr
#    1/30, höchstens 0,5. Sieg aus dem erwarteten Anteil der Mitglieder (aussicht, 205), 0 bei 30 %, 1 bei 70 %, linear. Eine
#    verlorene Wahl gegen diesen Chef viertelt die Chance. In einer Personenpartei, einer Partei mit Rat und für eine Partei, der er
#    erst beitreten würde, zählt nur der Abgang.
AUFSTIEG = "aufstieg" not in _AUS   # 248 im Standard (gemessen v307), Schalter KT_AUS=aufstieg
_CC = {}
def spitze_wert(p, aemter):
    return 20 * ag_spitze(p["typ"]) * min(1.0, max(0.0, aemter))   # 255

def chef_chance(s, p, partei):
    k = (s.datum, p["name"], partei)
    if k in _CC: return _CC[k]
    if len(_CC) > 20000: _CC.clear()
    ch = chef(s, partei)
    if ch is p: _CC[k] = 0.0; return 0.0
    hoeher = sum(1 for q in aktive(s, partei) if q is not p and q is not ch and pw(q) > pw(p))
    c = 1.0 / (1 + hoeher)
    if ch is not None:
        abgang = min(0.5, max(0.0, alter(s, ch) - 65) / 30)
        sieg = 0.0
        if A.TYP.get(partei) != "Personen" and partei not in rat(s) and p.get("partei") == partei:
            sieg = min(1.0, max(0.0, (aussicht(s, partei, ch, p) - 0.3) / 0.4))
        c *= abgang + (1 - abgang) * sieg
        if p.get("niederlage_gegen") == ch["name"]: c *= 0.25
    _CC[k] = c
    return c

def bestes_angebot(s, p):
    """239. Das beste echte Angebot einer Partei an ihn, Summe beim Beitritt mit der Zusage, die ihm die Partei beim Anwerben gäbe
    (Amt nach der Wahl, 20 mal Chance zu regieren, wenn keiner ihrer Leute Anspruch auf den Posten hat). Nur Parteien, die ihn nehmen
    würden (Vorauswahl, Chef und Rivalen, Rat nimmt niemanden aus einer anderen Partei). Ohne Angebot 0, er bleibt draußen."""
    from . import buendnis as _BUr
    best = 0.0
    for f in _V.F:
        partei = _V.HAUPT.get(f)
        if not partei or partei == p.get("partei") or not _V.SITZE.get(f) or partei not in A.POS or partei in _BUr.RUHEND: continue
        if (p.get("partei") or p.get("ex")) and partei in rat(s): continue
        ang = 20 * _chance_reg(s, partei) if _kostet(s, partei, p) == 0 else 0.0
        v = summe_beitritt(s, p, partei, ang)
        if v is None or v <= best or not _nimmt(s, partei, p): continue
        best = v
    return best

# Entscheidung offen (6. Dezember 2026). Spielraum 10 Punkte (S) an den Rändern der Spanne bei der Gründung durch Parteilose. Gemessen
# steht Gantz bei der Religion mit −40 genau am Rand des Säkularen Zentrums (−100 bis −40). Wandert die Spanne mit der Stimmung um
# 2 Punkte, gilt er nicht mehr als gründungsfähig und lässt sich trotz Wert 130 für die eigene Partei anwerben
SPANNE_TOL = 10.0
def will_eigene(p):
    """259 (Doc Anwerben, ein Star mit eigenem Ego geht nicht unter einen anderen, und Abwerben, den Egoisten nur für das Spitzenamt). Ein
    parteiloser Egoist, der mit einer eigenen Partei eher über die Hürde käme, geht in keine fremde. Vorher ging Barak in jedem Lauf direkt nach
    der Wahl 2015 zu Kulanu und Gantz 2018 zu Kulanu oder zur Arbeitspartei."""
    return p["typ"] == "Egoist" and p["partei"] is None and "will_eigene" not in _AUS and parteilos_gruendbar(p) and huerden_chance(p) >= 0.5
def parteilos_gruendbar(p):
    """Bedingung der Gründung durch Parteilose, Bekanntheit ab 60, kein Loyalist, eine Wählergruppe, in deren Spanne er liegt."""
    if p["partei"] is not None or p["bek"] < GRUEND_BEK or p["typ"] == "Loyalist": return False
    if p.get("knesset_nein") and "knesset_nein" not in _AUS: return False   # 163 (BT)
    return any(all(W.M.D["spannen"][m][ax][0] - SPANNE_TOL <= p["pos"][ax] <= W.M.D["spannen"][m][ax][1] + SPANNE_TOL for ax in "SNRWF") for m in W.M.D["spannen"])

# 252 (42, von Pascal entschieden, Folgeauftrag zu v31, Formen S). Ein Überzeugter gründet, wenn sein Anliegen in keiner Partei mit
# Sitzen Vorrang hat. Sein Anliegen ist die Achse, auf der er am weitesten von der Mitte der Spanne seines Milieus abweicht (Levy W,
# Lebenshaltungskosten). Eine Partei hat es vorn, wenn diese Achse ihre Kernachse ist (Stellenwert 3) oder eines ihrer drei Gesetze mit
# Vorrang auf dieser Achse liegt, sie dort auf seiner Seite steht (gleiche Richtung der Abweichung von der Mitte seines Milieus) und
# er ihr beitreten würde (Summe beim Beitritt nicht leer). Vorher maß die Bedingung die Position (keine Partei mit Sitzen innerhalb von
# 20 Punkten auf seinen Kernachsen). Schalter KT_AUS=ueberz_vorrang
UEBERZ_VORRANG = "ueberz_vorrang" not in _AUS
def anliegen(p):
    sp = W.M.D["spannen"].get(p["milieu"])
    if not sp: return None, 0
    dev = {a: p["pos"][a] - (sp[a][0] + sp[a][1]) / 2 for a in "SNRWF"}
    a = max("SNRWF", key=lambda x: abs(dev[x]))
    return a, dev[a]

def anliegen_vertreten(s, p):
    a, d = anliegen(p)
    if a is None or d == 0: return False
    sp = W.M.D["spannen"][p["milieu"]]; mitte = (sp[a][0] + sp[a][1]) / 2
    for f in _V.F:
        q = _V.HAUPT.get(f)
        if not _V.SITZE.get(f) or q not in A.POS or q == p.get("partei"): continue
        vorn = A.ST.get(q, {}).get(a) == 3 or any(A.wunsch(q, g)[2] == a for g in (_V.PRIO.get(f) or A.prioritaeten(q)))
        if not vorn or (A.POS[q][a] - mitte) * d <= 0: continue
        if summe_beitritt(s, p, q) is not None: return True
    return False

def gruendungen(s, rnd):
    """Gründung durch Parteilose. Eine Personenpartei braucht keine Lücke, die Lücke ist die Person selbst (v324).
    Abwägung nach dem Doc (239), Wert der eigenen Partei (gruend_wert) gegen das beste echte Angebot und die jetzige Partei (gegenwert)."""
    t = s.termine.get("knesset")
    if not t or (t - s.datum).days > 365: return                     # letztes Jahr vor einer Wahl oder vorgezogene Neuwahl
    if getattr(s, "gruendung_termin", None) != t: s.gruendung_termin = t; s.gruendungen = 0
    if (PARTEI_GRENZE and getattr(s, "gruendungen", 0) >= 2) or zu_viele_parteien(): return   # 236, Grenze je Legislatur nur mit KT_AN=partei_grenze
    if listen_fest(s): return
    if _os_pm.environ.get("KT_DBG_GRUEND"):
        _q = next((q for q in s.politiker if q["name"] == _os_pm.environ["KT_DBG_GRUEND"]), None)
        if _q: print("DBG-G0", s.datum, "partei", _q["partei"], "amt", _q["amt"], "bek", _q["bek"], "aktiv", _q in aktive(s), "Wochen", round(wochen_bis_listen(s), 1), flush=True)
    _HEUTE[0] = s.datum.isoformat()
    for p in sorted([p for p in aktive(s) if (p["partei"] is None or p.get("will_fuehren") and not p.get("chef")) and p["bek"] >= GRUEND_BEK and p["typ"] != "Loyalist" and p["amt"] is None and not gesperrt_heute(p)], key=lambda p: -p["bek"]):
        # 244 (Berichtigung, Doc 163). Wer Wahlen zur Knesset ablehnt, gründet keine Partei. Die Sperre stand nur in kann_gruenden und
        # parteilos_gruendbar, nicht hier. Vor 239 blieb Salah mit Wert unter 20 trotzdem draußen, seit 239 gründete er in 32 von 36 Läufen
        if p.get("knesset_nein") and "knesset_nein" not in _AUS: continue
        drin = [m for m in W.M.D["spannen"] if all(W.M.D["spannen"][m][ax][0] - SPANNE_TOL <= p["pos"][ax] <= W.M.D["spannen"][m][ax][1] + SPANNE_TOL for ax in "SNRWF")]
        if not drin: continue
        if p.get("abkuehlung") and str(s.datum) < p["abkuehlung"]: continue   # 3 Jahre Abkühlung nach Armee (Doc Quereinsteiger)
        if p["typ"] == "Überzeugter":
            if UEBERZ_VORRANG:
                if anliegen_vertreten(s, p): continue
            else:
                # v338 (Lücke 38) ein Überzeugter gründet nur, wenn keine Partei seine Kernachsen vertritt (innerhalb 20 Punkten, S)
                kern = [a for a, g in W.M.D["gewichte"].get(p["milieu"], {}).items() if g >= 30] or ["S"]
                if any(all(abs(A.POS[_V.HAUPT[f]][a] - p["pos"][a]) <= 20 for a in kern) for f in _V.F if _V.SITZE.get(f) and _V.HAUPT.get(f) in A.POS): continue
        # 192 (CS). Wer einen Neuheitsbonus hätte und kein Überzeugter ist, wartet bis kurz vor dem Ereignis Listen
        _spaet = "gruend_wahltag" not in _AUS and p["typ"] != "Überzeugter" and W.neuheitsbonus(p["bek"], p["bel"], p["name"]) > 0
        if _spaet and wochen_bis_listen(s) > GRUEND_SPAET: continue
        wert = gruend_wert(p)
        if _os_pm.environ.get("KT_DBG_GRUEND") == p["name"]: print("DBG-GRUEND", s.datum, "Wochen bis Listen", round(wochen_bis_listen(s), 1), "Wert", round(wert, 1), "Hürde", round(huerden_chance(p), 2), "Sitze", round(erwartete_sitze(p), 1), "Gegenwert", round(gegenwert(p), 1), "bek", p["bek"], "bel", p["bel"], flush=True)
        # Folgeauftrag zu v15, Punkt 1 (Vorschlag, Entscheidung offen). Die Chance auf den Entschluss im Jahr steigt mit dem Wert der
        # eigenen Partei, 50 % an der Schwelle 20 bis 100 % ab Wert 100 (S). Vorher fest 50 %, Gantz gründete mit Wert 190 und 95 %
        # Chance auf die Hürde in der Hälfte der Läufe nicht. Schalter KT_AUS=gruend_chance
        ch_j = 0.5 if "gruend_chance" in W._os_aus() else min(1.0, 0.5 + 0.5 * max(0.0, wert - 20) / 80)
        # Vorschlag (8. Dezember 2026, Frage CS, Wert S). Höchstens 95 % im Fenster. Mit 100 % ist die Chance schon in der ersten Woche
        # 100 %, der Entschluss verteilt sich dann nicht über die Zeit bis zum Ereignis Listen. Gemessen v177, Gantz gründet in 17 von
        # 25 Fällen am 5. November 2018, in der ersten Woche des Fensters (echt am 27. Dezember 2018, drei Tage nach der Auflösung).
        # Mit 95 % je Woche 8 % im regulären Fenster und 78 % in den zwei Wochen nach einer Auflösung. Gemessen v180 (36 Läufe), kein
        # Gewinn (gemeinsame Liste in 3 von 11 Läufen mit vorgezogener Wahl, vorher 3 von 13). Deshalb aus, Schalter KT_AN=gruend_verteilt
        if "gruend_verteilt" in _AN: ch_j = min(0.95, ch_j)
        ref_ = gegenwert(p)
        if _ABWAEGUNG and "gruend_chance" not in W._os_aus(): ch_j = min(1.0, 0.5 + 0.5 * max(0.0, wert - ref_) / 80)   # 239, Abstand zum Gegenwert statt zu 20
        if wert <= ref_ or rnd.random() > wochen_chance(ch_j, min(gruend_fenster(s), GRUEND_SPAET) if _spaet else gruend_fenster(s)): continue   # (S) Entschluss verteilt über die Zeit bis zum Ereignis Listen
        if p["partei"] is not None:   # 469 er verlässt seine Partei, um selbst eine zu führen
            s.melde(f"{p['name']} verlässt {p['partei']}, um selbst eine Partei zu führen")
            p.pop("will_fuehren", None); p["ex_partei"] = p["partei"]; p["partei"] = None; p["fraktion"] = None; p["ex"] = True
        mils = ziele_aus_chef(p) if p["milieu"] in W.M.D["spannen"] else (sorted(drin) if p["milieu"] not in drin else [p["milieu"]])   # v338 (Lücke 90)
        name = f"Partei {p['name'].split()[-1]}"
        k_ = 2
        while name in W.PARTEIEN or name in _V.F: name = f"Partei {p['name'].split()[-1]} {k_}"; k_ += 1   # gleicher Nachname
        W.neue_partei(name, p["pos"], mils, asc=W.neuheitsbonus(p["bek"], p["bel"], p["name"]) * neu_gesicht(p))   # Neuheitsbonus (Entscheidung vom 8. Dezember 2026), 343
        import kern.modell as MM
        MM.KANDIDATEN[name] = (p["name"], p["bek"], p["bel"], p["milieu"])
        from . import regierung as R
        mix = {m: (1.0 / len(mils) if m in mils else 0.0) for m in A.MIL}
        R.neue_fraktion(name, name, name, p["pos"], stufen_neu(p["pos"], mils), "Personen", mils,
                        {"name": p["name"], "typ": p["typ"], "anteil": p["anteil"], "nachtragend": p["nachtragend"]}, mix)
        FRAKTION_DER_PARTEI[name] = name; p["partei"] = name; p["fraktion"] = name; p["chef"] = True
        # v338 (Lücke 140) Neugründung durch einen früheren Parteifreund, +30 beim alten Chef gegen ihn
        cx = chef(s, p.get("ex_partei")) if p.get("ex_partei") else None
        if cx and cx is not p: groll_person(cx, p["name"], 30 * UEBERG[cx["typ"]] * ANTF[cx["anteil"]])   # v338 (Lücke 230)
        s.listen = getattr(s, "listen", {L: list(ps) for L, ps in W._START_LISTEN.items()}); s.listen[name] = [name]; W.setze_listen(s.listen)
        # v338 (Lücke 38) Gründung als Gruppe, Parteilose aus denselben Milieus in der Nähe (Abstand im Mittel unter 20, S) gehen mit
        for q in aktive(s):
            if q is p or q["partei"] is not None or q["milieu"] not in mils: continue
            if q.get("knesset_nein") and "knesset_nein" not in _AUS: continue   # 244 (Doc 163), geht auch nicht als Mitgründer mit
            if q.get("abkuehlung") and str(s.datum) < q["abkuehlung"]: continue   # die Abkühlung nach der Armee gilt auch für Mitgründer (Gantz ging sonst 2015 mit)
            # 238 (Berichtigung, Doc Gründung durch Parteilose, Abwägung, „Das gilt für jede Neugründung“). Ein Egoist oder Volkstribun, der
            # selbst gründen kann, geht nicht als Mitgründer unter einen anderen, wie beim Eintritt ohne Angebot (eintritte). Gemessen v264,
            # Lauf 1, Gantz ging im Mai 2019 mit Barak, eine Woche bevor er selbst gründen durfte. Schalter KT_AUS=mitgruender_wert
            if "mitgruender_wert" not in _AUS and q["typ"] in ("Egoist", "Volkstribun") and kann_gruenden(q): continue
            if sum(abs(q["pos"][a] - p["pos"][a]) for a in "SNRWF") / 5 < 20: q["partei"] = name; q["fraktion"] = name
        from . import finanzen as _FI; _FI.gruender(s, name, p["milieu"])   # v338 (Lücke 43)
        s.gruendungen = getattr(s, "gruendungen", 0) + 1; s.melde(f"{p['name']} gründet {name}"); return

def _in_spanne(m, pos):
    return all(W.M.D["spannen"][m][ax][0] <= pos[ax] <= W.M.D["spannen"][m][ax][1] for ax in "SNRWF")

def _mitte(m): return {ax: (W.M.D["spannen"][m][ax][0] + W.M.D["spannen"][m][ax][1]) / 2 for ax in "SNRWF"}

def gruendung_luecke(s, rnd):
    """v338 (Lücke 10, Doc Neugründung aus einem Milieu). Geprüft alle 4 Wochen im letzten Jahr vor einer Wahl, zusammen mit der
    Gründung durch Parteilose höchstens 2 je Legislatur. Lücke je Milieu und Anteil ohne Boykott, nahe Gruppen zählen zusammen
    (anderer Anteil desselben Milieus, Milieus mit Verhältnis +1 oder +2, deren Mitte in den Schmerzgrenzen des anderen liegt).
    Ab 4 Sitzen Lücke jedes Jahr 25 % je 4 Sitze, höchstens 75 %. Gründer zuerst ein Parteiloser aus der Lücke ab Bekanntheit 40,
    dann ein Politiker aus der Lücke mit Groll ab 30 gegen seine Partei, sonst ein neuer Quereinsteiger aus dem Milieu."""
    t = s.termine.get("knesset")
    if not t or (t - s.datum).days > 365: return
    if getattr(s, "gruendung_termin", None) != t: s.gruendung_termin = t; s.gruendungen = 0
    if (PARTEI_GRENZE and getattr(s, "gruendungen", 0) >= 2) or zu_viele_parteien(): return   # 236, Grenze je Legislatur nur mit KT_AN=partei_grenze
    if listen_fest(s): return
    lu = {k: v for k, v in luecke(s).items() if k[1] in ("prag", "prinz", "kompr")}
    for k, v in luecke_unmut(s).items():   # 303
        if k in lu: lu[k] += v
    if not lu: return
    m0, a0 = max(lu, key=lambda k: sum(lu.get(g, 0.0) for g in nahe_gruppen(k)) if LUECKE_DOC else lu[k])
    nah = [m for m in W.M.D["spannen"] if m == m0 or (A.REL[m0].get(m, 0) >= 1 and _in_spanne(m0, _mitte(m)) and _in_spanne(m, _mitte(m0)))]
    sitze = sum(v for (m, a), v in lu.items() if m in nah)
    if LUECKE_DOC:   # 242 d, nahe Gruppen je Milieu und Anteil
        ng = nahe_gruppen((m0, a0)); nah = sorted({m for m, a in ng})
        sitze = sum(lu.get(g, 0.0) for g in ng)
    if sitze < 4: return
    p_jahr = min(0.75, 0.25 * sitze / 4)
    if rnd.random() >= 1 - (1 - p_jahr) ** (1 / 52): return   # v338 (Lücke 124) je Woche
    w = {m: sum(v for (x, a), v in lu.items() if x == m and (not LUECKE_DOC or (x, a) in ng)) for m in nah}; tot = sum(w.values()) or 1
    pos = {ax: sum(w[m] * _mitte(m)[ax] for m in nah) / tot for ax in "SNRWF"}
    kand = [q for q in aktive(s) if q["partei"] is None and q["bek"] >= 40 and q["milieu"] in nah
            and not (q.get("knesset_nein") and "knesset_nein" not in _AUS) and not (SPERRE_CHEF_ALLE and _gesperrt(s, q))]   # 244 (Doc 163), 406
    if not kand:
        kand = [q for q in aktive(s) if q["partei"] and q["milieu"] in nah and q["groll_partei"].get(q["partei"], 0) >= 30 and not q.get("chef") and not (SPERRE_CHEF_ALLE and _gesperrt(s, q))]
    if kand: g = max(kand, key=lambda q: q["bek"])
    else:
        from . import personen
        personen._neuer(s, rnd, m0, "Medien"); g = s.politiker[-1]
        g["bek"] = rnd.randint(40, 60); g["typ"] = rnd.choice(["Volkstribun", "Überzeugter"])
    alt = g["partei"]
    if alt:
        s.melde(f"{g['name']} tritt aus {alt} aus"); g["amt"] = None
    alt_x = alt or g.get("ex_partei")
    cx = chef(s, alt_x) if alt_x else None
    if cx and cx is not g: groll_person(cx, g["name"], 30 * UEBERG[cx["typ"]] * ANTF[cx["anteil"]])   # v338 (Lücke 140) früherer Parteifreund +30
    mils = sorted(m for m in nah if w[m] > 0) or [m0]
    name = f"Partei {g['name'].split()[-1]}"
    if name in W.PARTEIEN: name = f"Partei {m0} {s.datum.year}"
    if name in W.PARTEIEN: return
    W.neue_partei(name, pos, mils, asc=W.neuheitsbonus(g["bek"], g["bel"], g["name"]) * neu_gesicht(dict(g, partei=alt) if alt else g))   # Neuheitsbonus (Entscheidung vom 8. Dezember 2026), 343
    import kern.modell as MM
    MM.KANDIDATEN[name] = (g["name"], g["bek"], g["bel"], g["milieu"])
    from . import regierung as R
    typ = "Personen" if g["bek"] >= 60 else "Protest"   # (S) doppelt so bekannt wie der Zweite, bei der Gründung gibt es keinen Zweiten
    if typ == "Protest" and m0 == "Ultraorthodoxe" and a0 in ("prinz", "kompr"): rat(s); s.rat.add(name); rat(s)   # v338 (Lücke 144) Rat
    mix = {m: (1.0 / len(mils) if m in mils else 0.0) for m in A.MIL}
    R.neue_fraktion(name, name, name, pos, stufen_neu(pos, mils), typ, mils,
                    {"name": g["name"], "typ": g["typ"], "anteil": g["anteil"], "nachtragend": g["nachtragend"]}, mix)
    FRAKTION_DER_PARTEI[name] = name; g["partei"] = name; g["fraktion"] = name; g["chef"] = True
    s.listen = getattr(s, "listen", None) or {L: list(ps) for L, ps in W._START_LISTEN.items()}; s.listen[name] = [name]; W.setze_listen(s.listen)
    from . import finanzen as _FI; _FI.gruender(s, name, g["milieu"])   # v338 (Lücke 43)
    import kern.modell as _MM2
    if g["milieu"] == m0 and not any(m0 in (z or []) for p_, z in _MM2.ZIELMILIEUS.items() if p_ != name):
        W.BINDUNG_SCHNELL[(m0, name)] = 2   # v338 (Lücke 103)
    s.gruendungen = getattr(s, "gruendungen", 0) + 1
    s.melde(f"{g['name']} gründet {name} für eine Lücke von {sitze:.1f} Sitzen ({m0})")

def stufen_neu(pos, mils, kern=None):
    """v338 (Lücke 89, Doc Stufen der Achsen je Partei) Kernachse ist die Achse der Abspaltung, sonst die am stärksten gewichtete Achse
    der Zielmilieus. Randachse ist von den übrigen die, auf der die Position am nächsten an der Mitte liegt, alle anderen Neben."""
    if kern is None:
        kern = max("SNRWF", key=lambda a: sum(W.M.D["gewichte"].get(m, {}).get(a, 0) for m in mils))
    rest = [a for a in "SNRWF" if a != kern]
    rand = min(rest, key=lambda a: abs(pos[a]))
    return {a: (3 if a == kern else (1 if a == rand else 2)) for a in "SNRWF"}

def ziele_aus_chef(q):
    """v338 (Lücke 90, Doc Personenpartei) Sein Milieu ist gesetzt, weitere bis 3 nach seinem Anteil, wenn seine Werte auf deren
    Kern- und Nebenachsen in ihrer Spanne liegen. Pragmatisch ab Verhältnis 0, prinzipientreu +1 und +2, kompromisslos nur +2."""
    m0 = q["milieu"]; ab = {"pragmatisch": 0, "prinzipientreu": 1, "kompromisslos": 2}[q["anteil"]]
    out = [m0]
    kand = sorted([m for m in W.M.D["spannen"] if m != m0 and A.REL.get(m0, {}).get(m, -2) >= ab], key=lambda m: -A.REL[m0][m])
    for m in kand:
        if len(out) >= 3: break
        wichtig = [a for a, g in W.M.D["gewichte"][m].items() if g >= 20]
        # Frage EG (Folgeauftrag zu v27, Schritt 2, Standard aus, an mit KT_AN=ziele_toleranz). Derselbe Spielraum an den Rändern der
        # Spanne wie bei der Bedingung der Gründung (SPANNE_TOL, 10). Gantz liegt bei den Russischsprachigen mit Nation 40 auf dem Rand,
        # die Spanne rückt bis 2019 mit der Stimmung leicht nach oben, und er verliert das Milieu um Bruchteile eines Punkts
        tol_ = SPANNE_TOL if _ZIELE_TOL else 0.0
        if all(W.M.D["spannen"][m][a][0] - tol_ <= q["pos"][a] <= W.M.D["spannen"][m][a][1] + tol_ for a in wichtig): out.append(m)
    return out

def milieu_vertreten(s):
    """460 (Doc Kandidaten aus dem Milieu, „Gründet sich eine Partei für das Milieu, fällt die Regel von selbst weg“) gilt sofort, nicht erst ab
    der ersten Wahl. Dazu die schnelle Bindung für eine Neugründung aus einem unvertretenen Milieu, die bisher nur Computerparteien bekamen."""
    import kern.modell as MM
    ziele = {p: set(z or []) for p, z in MM.ZIELMILIEUS.items()}
    for m in [m for m in MM.LISTEN_MILIEU if any(m in z for z in ziele.values())]: MM.LISTEN_MILIEU.pop(m, None)
    da = s.__dict__.setdefault("bindung_geprueft", [])
    for p in getattr(s, "eigene_parteien", None) or ():
        if p in da: continue
        da.append(p); c = chef(s, p); m = c["milieu"] if c else None
        if m in ziele.get(p, ()) and not any(m in z for q, z in ziele.items() if q != p): W.BINDUNG_SCHNELL[(m, p)] = 2

def milieu_kandidaten(s):
    """v338 (Lücke 66, Doc Kandidaten aus dem Milieu) Für ein Milieu ohne eigene Partei öffnet sich die Liste einer Partei, die einen
    Politiker aus dem Milieu mit Bekanntheit ab 10 im Personal hat. Neu bestimmt nach der ersten Wahl im Spiel (Ü einmal je Listenereignis)."""
    import kern.modell as MM
    if getattr(s, "wahlen_gezaehlt", 0) < 1: return
    eigene = {z for zs in MM.ZIELMILIEUS.values() for z in (zs or [])}
    listen = getattr(s, "listen", None) or W._START_LISTEN
    for m in W.MIL:
        if m in eigene: MM.LISTEN_MILIEU.pop(m, None); continue
        gesp = lambda q: q.get("sperre_bis") and s.datum.isoformat() < q["sperre_bis"]   # v338 (Lücke 163) Gesperrte zählen nicht
        neu = [L for L, ps in listen.items() if any(q["milieu"] == m and q["bek"] >= 10 and not gesp(q) for p in ps for q in aktive(s, p))]
        MM.LISTEN_MILIEU[m] = neu

def haredisch(partei):
    """103. Haredische Parteien stellen für Ämter nur Haredim."""
    return A.TYP.get(partei) == "Klientel" and "Ultraorthodoxe" in (A.ZIEL.get(partei) or [])

def bedarf(s, partei, region=None, regierung=True):
    """v338 (Lücken 63, 142, Doc Zugang und Abgang) Bedarf wie Weg Partei. Milieu und Anteil nach ihren Wählern (Ü Zielmilieus nach
    Anteil der Wahlberechtigten), Heimat nach ihrer Stärke in den Regionen oder die Region des kommunalen Postens, Alter
    Mindestalter 35 für Regierungsposten (sonst 21) plus zwei Würfe 0 bis 7, Position der Partei plus je Achse zwei Würfe von −15
    bis +15, begrenzt auf die Spanne des Milieus. Parteinachwuchs ist nie Ausreißer."""
    rnd = s.zufall
    ziel = [m for m in (A.ZIEL.get(partei) or []) if m in W.M.D["spannen"]] or [W.MIL[0]]
    if haredisch(partei): ziel = ["Ultraorthodoxe"]   # 103
    regs = list(W.M.D["regionen"])
    if region is None:
        region = rnd.choices(regs, [sum(W.M.D["regionen"][r]["wb"] * W.M.D["regionen"][r]["anteile"].get(m, 0) for m in ziel) + 1e-9 for r in regs])[0]
    Rg = W.M.D["regionen"][region]
    m = rnd.choices(ziel, [Rg["anteile"].get(x, 0) + 1e-9 for x in ziel])[0]
    ak = rnd.choices(["prag", "prinz", "kompr"], [W.M.D["anteile"][m].get(a, 0) for a in ("prag", "prinz", "kompr")])[0]
    ant = LANG[ak]
    typ = rnd.choices([t for t, _ in TYP_ANTEIL[ant]], [x for _, x in TYP_ANTEIL[ant]])[0]
    sp = W.M.D["spannen"][m]; basis = A.POS.get(partei) or {a: (sp[a][0] + sp[a][1]) / 2 for a in "SNRWF"}
    pos = {a: max(sp[a][0], min(sp[a][1], basis[a] + rnd.uniform(-15, 15) + rnd.uniform(-15, 15))) for a in "SNRWF"}
    q = dict(name=f"Bedarf {partei} {s.datum.isoformat()} {len(s.politiker)}", partei=partei, posten="kein", milieu=m, heimat=region,
             jahrgang=s.datum.year - (35 if regierung else 21) - rnd.randint(0, 7) - rnd.randint(0, 7), typ=typ, anteil=ant,
             nachtragend=rnd.choices(["versöhnlich", "normal", "nachtragend"], NACHTR_TYP[typ])[0], bek=rnd.randint(1, 10),
             bel=rnd.randint(40, 60), pos=pos, status="aktiv", amt=None, chef=False, max_bek=0, groll_partei={}, groll_person={},
             fraktion=FRAKTION_DER_PARTEI.get(partei), lebenslauf=[], herkunft="Bedarf", ausreisser_nie=True)
    q["ruhe"] = float(q["bel"]); q["abnutzung"] = 0.0; q["max_bek"] = q["bek"]
    s.politiker.append(q)
    return q

def listenaufstellung(s):
    """v338 (Lücke 92, Doc Listenschlüssel, Flügel und Listenaufstellung). Vor jeder Knessetwahl setzt der Chef die Liste nach seinem
    Führungsstil. Ausgleichend (Loyalist, Überzeugter, Strippenzieher) proportional nach Gruppen. Gefolgsleute zuerst (Karrierist,
    Volkstribun) gibt der eigenen Gruppe die Hälfte mehr (S). Hart (Egoist) halbiert die Plätze der Gruppen seiner Rivalen (S).
    Gruppen unter ihrem Anteil bekommen Groll, 30 mal fehlender Anteil (S), darüber verlieren sie 10 (S). Mit Rat zählt der Groll halb."""
    kurz = {"pragmatisch": "prag", "prinzipientreu": "prinz", "kompromisslos": "kompr"}
    for partei in sorted({p["partei"] for p in aktive(s) if p["partei"]}):
        ch = chef(s, partei); f = FRAKTION_DER_PARTEI.get(partei)
        if not ch or not f: continue
        grs = gruppen(f); tot = sum(w for _, _, w in grs) or 0
        if not tot: continue
        anteil = {(m, a): w / tot for m, a, w in grs}
        eigene = (getattr(s, "aufstellung", {}) or {}).get(partei) if SP.ist(partei) else None
        plaetze = dict(anteil); eigen = (ch["milieu"], kurz[ch["anteil"]])
        if SP.ist(partei):   # ohne eigene Aufstellung nach Anteil, dann ist niemand sauer
            if eigene: plaetze = {k: float(eigene.get(k, 0.0)) for k in anteil}
            if not eigene or sum(plaetze.values()) <= 0:
                if not (getattr(s, "sichere_plaetze", {}) or {}).get(partei): continue
                plaetze = dict(anteil)
        elif ch["typ"] in ("Karrierist", "Volkstribun") and eigen in plaetze: plaetze[eigen] *= 1.5
        elif ch["typ"] == "Egoist":
            for q in aktive(s, partei):
                if q is not ch and pw(q) >= 0.8 * pw(ch):
                    k = (q["milieu"], kurz[q["anteil"]])
                    if k in plaetze: plaetze[k] *= 0.5
        else: continue
        t2 = sum(plaetze.values()) or 1
        # v338 (Abweichung 9) sichere Plätze aus Anschluss oder festem Schlüssel einer Fusion gelten als Mindestanteil der Gruppen
        sicher = (getattr(s, "sichere_plaetze", {}) or {}).pop(partei, None)
        if sicher:
            plaetze = {k: v / t2 for k, v in plaetze.items()}
            for k, v in sicher.items():
                if k in plaetze: plaetze[k] = max(plaetze[k], v)
            t2 = sum(plaetze.values()) or 1
        # v338 (Abweichung 92) Listenplätze je Gruppe merken, nach der Wahl bekommt jede Gruppe die Sitze ihrer Plätze
        s.__dict__.setdefault("listen_plaetze", {})[f] = {k: v / t2 for k, v in plaetze.items()}
        fak = 0.5 if partei in rat(s) else 1.0
        for k, v in plaetze.items():
            v /= t2; d = v - anteil.get(k, 0.0); g = (f, k[0], k[1])
            if d < -0.005: s.gruppen_groll[g] = min(100.0, s.gruppen_groll.get(g, 0.0) + 30 * (-d / anteil[k]) * fak)
            elif d > 0.005: s.gruppen_groll[g] = max(0.0, s.gruppen_groll.get(g, 0.0) - 10 * fak)

def groll_in_verhandlungen(s):
    """Groll zwischen Chefs für die Koalitionssperre ab 60 (Groll gegen Personen) in die Daten der Verhandlungen übernehmen.
    Die Verhandlungen kennen den Chef je Fraktion über CH[f]["name"]."""
    G = A.D["GROLL"]; G.clear(); GS = A.D.setdefault("GROLL_STREIT", {}); GS.clear()
    for p in aktive(s):
        for b, v in p["groll_person"].items():
            if v > 0: G[f"{p['name']}|{b}"] = v
            w_ = v - p.get("groll_abst", {}).get(b, 0.0)   # 509 ohne den Anteil aus Abstimmungen
            if w_ > 0: GS[f"{p['name']}|{b}"] = w_
    for f in _V.F:
        ch = chef(s, _V.HAUPT[f])
        if ch: _V.CH[f] = dict(_V.CH[f], name=ch["name"], typ=ch["typ"], anteil=ch["anteil"], nachtragend=ch.get("nachtragend", "normal"))
    # v338 (Abweichung 177) auch die Chefs je Partei für die Mitglieder gemeinsamer Fraktionen in der Sondierung (D["CHEFS"])
    for partei in list(A.D["CHEFS"]):
        ch = chef(s, partei)
        if ch: A.D["CHEFS"][partei] = dict(A.D["CHEFS"][partei], name=ch["name"], typ=ch["typ"], anteil=ch["anteil"], nachtragend=ch.get("nachtragend", "normal"))
    # v338 (Lücke 177) auch die Chefs je Partei für Block 3 (Listen, Fusion) aus dem laufenden Spiel
    import sys as _sy
    B = _sy.modules.get("block3")
    if B is not None:
        for p in list(B.CH):
            ch = chef(s, p)
            if ch: B.CH[p] = dict(B.CH[p], name=ch["name"], typ=ch["typ"], anteil=ch["anteil"], nachtragend=ch.get("nachtragend", "normal"))

BINDUNG_TYP = {"Loyalist": 2.0, "Karrierist": 0.5, "Egoist": 1.0, "Überzeugter": 2.0, "Volkstribun": 1.0, "Strippenzieher": 1.0}
INHALT_TYP = {"Loyalist": 1, "Karrierist": 0.5, "Egoist": 0.5, "Überzeugter": 2, "Volkstribun": 1, "Strippenzieher": 1}
AMT_TYP = {"Loyalist": 1, "Karrierist": 2, "Egoist": 1.5, "Überzeugter": 0.5, "Volkstribun": 0.5, "Strippenzieher": 1.5}
STUFE_W = {30: 3, 15: 2, 5: 1}

# 242 b (Folgeauftrag 2 zu v29, Punkt 1b, Prüfung Doc gegen Code v1 Zeile 2, Widerspruch zwischen Doc und Code). Chance zu regieren
# nach dem Doc (Summe beim Beitritt, Zeile Chance zu regieren). Die Chance aus dem Messfehler der Umfrage wie bei der Hürde, dass die
# Parteien in der ersten Wahl eines Kandidaten zusammen auf 61 Sitze kommen. Sie gilt für seine eigene Partei und jede Partei in seiner
# ersten Wahl, wer in beiden steht, zählt beide zusammen (höchstens 1). Erste Wahl (Ü) heißt, nach der öffentlichen Schätzung
# (milieus.koalition_wahrscheinlich, wie bei der erwarteten Koalition 68) geht sie eher in seine Regierung als nicht. Sitze aus der
# letzten öffentlichen Umfrage, nach einer Wahl bis zur Regierung aus dem Ergebnis. Dieselbe Rechnung gilt beim Anwerben, beim
# Beitritt, bei Gründungen (Aussicht als Chef, 239) und im Neuwahlanreiz (dort mit den eigenen erwarteten Sitzen). Vorher feste
# Stufen 1, 0,5 und 0,2. Schalter KT_AN=chance_umfrage (nach Messung Standard)
CHANCE_UMFRAGE = "chance_umfrage" not in _AUS   # Standard seit Bericht v30, Messschalter KT_AUS=chance_umfrage
_CR_CACHE = {}
_CK_CACHE = {}
def sitze_fraktionen(s):
    """Sitze je Fraktion aus der letzten öffentlichen Umfrage, nach einer Wahl bis zur Regierung aus dem Ergebnis."""
    if not s.regierung.get("koalition") and getattr(s, "sitze", None):
        out = {}
        for L, n in s.sitze.items():
            f = FRAKTION_DER_LISTE.get(L)
            if f: out[f] = out.get(f, 0) + n
        if out: return out
    out = {}
    for p, n in (getattr(s, "umfrage_partei_sitze", None) or {}).items():
        f = FRAKTION_DER_PARTEI.get(p)
        if f: out[f] = out.get(f, 0) + n
    return out
def _erste_wahl(s, f, k):
    if f == k: return True
    from . import milieus as _MIc
    return _MIc.koalition_wahrscheinlich(s, f, k) > 0.5
def chance_kandidat(s, k, sitze_f=None):
    """Chance, dass die Parteien in der ersten Wahl des Kandidaten k auf 61 Sitze kommen (Messfehler wie bei der Hürde, 1.000 Befragte,
    Bewegung bis zur Wahl 1,3 Punkte)."""
    import math
    sitze_f = sitze_fraktionen(s) if sitze_f is None else sitze_f
    # Laufzeit (Bericht v32, Schritt 8): je Woche, Kandidat, Sitzen, Regierung und Beziehungen gemerkt, wie chance_regieren
    ck_ = (id(s), s.datum, k, tuple(sorted(sitze_f.items())), tuple(s.regierung.get("koalition") or ()), len(getattr(s, "koal_geschichte", ()) or ()))
    if ck_ in _CK_CACHE: return _CK_CACHE[ck_]
    if len(_CK_CACHE) > 5000: _CK_CACHE.clear()
    S = sum(n for f, n in sitze_f.items() if f in _V.F and _erste_wahl(s, f, k))
    P = max(1e-6, min(1 - 1e-6, S / 120.0))
    sd = 1.2 * math.hypot(100 * 1.4 * math.sqrt(P * (1 - P) / 1000), 1.3)
    r_ = 0.5 * (1 + math.erf((S - 60.5) / (sd * math.sqrt(2))))
    _CK_CACHE[ck_] = r_
    return r_
def chance_regieren(s, f, sitze_f=None):
    """Chance der Fraktion f zu regieren, Summe über die Kandidaten, in deren erster Wahl sie steht, höchstens 1."""
    if f is None or not _V.KANDIDAT: return 0.2
    key = (s.datum, f, None if sitze_f is None else tuple(sorted(sitze_f.items())))
    if key in _CR_CACHE: return _CR_CACHE[key]
    if len(_CR_CACHE) > 5000: _CR_CACHE.clear()
    sf = sitze_fraktionen(s) if sitze_f is None else sitze_f
    x = min(1.0, sum(chance_kandidat(s, k, sf) for k in _V.KANDIDAT if f in _V.F and _erste_wahl(s, f, k)))
    _CR_CACHE[key] = x
    return x

def _chance_reg(s, partei):
    """Ü: Partei des Ministerpräsidenten 1, Kandidat oder sein Lager 0,5, sonst 0,2 (S). Mit 242 b aus der Umfrage."""
    f = FRAKTION_DER_PARTEI.get(partei)
    if CHANCE_UMFRAGE and f in _V.F: return chance_regieren(s, f)
    koal = s.regierung.get("koalition") or ()
    if f and koal and f == koal[0]: return 1.0
    if f and (f in _V.KANDIDAT or any(_V.LAGER.get((f, k)) for k in _V.KANDIDAT)): return 0.5
    return 0.2

SITZ_AUFGABE = float(_os_.environ.get("KT_SITZ_AUFGABE") or 0.8)   # (S) Kosten der Aufgabe des Sitzes je Punkt Bekanntheit, Unbekannte wenig, Bekannte viel. 283 (Nachtrag 1 zu v33) geeicht 0,8 statt 0,2, KT_SITZ_AUFGABE=0.2 für den alten Stand
def sitz_binden(s, start=False):
    """Entscheidung R (Folgeauftrag zu v13), Wechsel zwischen den Wahlen nach echtem Recht. Gebunden ist, wer bei der letzten
    Knessetwahl Mitglied einer Partei war, die Sitze gewonnen hat, und kein kommunales Amt hat. Zum Start gelten die Startsitze."""
    sp = getattr(s, "sitze_parteien", None) or {}
    for p in getattr(s, "politiker", []):
        pa = p.get("partei"); f = FRAKTION_DER_PARTEI.get(pa) if pa else None
        hat = (sp.get(pa, 0) > 0) if (sp and not start) else bool(f and _V.SITZE.get(f, 0) > 0)
        p["gebunden"] = pa if (pa and hat and p.get("amt") != "Bürgermeister") else None

# 284 (Nachtrag 1 zu v33, Berichtigung nach dem Doc zu 115). Gebunden bleibt, wer bei der letzten Wahl Mitglied einer Partei mit Sitzen
# war, auch nach dem Austritt. Vorher fiel die Bindung mit dem Austritt weg, über Austritt und späteren Beitritt war der Wechsel frei
# (Ya'alon zu Kulanu in 9 von 36 Läufen in v372). Die Rückkehr in die eigene Partei ist kein Wechsel. Schalter KT_AUS=sitz_austritt
SITZ_AUSTRITT = "sitz_austritt" not in (_os_.environ.get("KT_AUS") or "").split(",")
def gebunden(p, ziel=None):
    if SITZ_AUSTRITT and ziel is not None: return bool(p.get("gebunden")) and ziel != p["gebunden"]
    return bool(p.get("partei")) and p.get("gebunden") == p["partei"]

GRENZE_POLITIKER = {"kern": {"prag": 40, "prinz": 30}, "neben": {"prag": 60, "prinz": 45}}   # 177 (Pascal, 31. Dezember 2026), vorher 60, 40, 70, 50
WECHSEL_ANTEIL = 0.03; AMT_BEKANNT = 40   # 137, die Partei muss sein Milieu auch erreichen, und ein Ministeramt verspricht man nur Bekannten
def milieu_anteil(s, partei, m):
    """Anteil der Partei an den Wählern des Milieus nach der letzten Umfrage, None ohne Umfrage."""
    wp = getattr(s, "wahl_milieu_partei", None) or {}; t = sum(d.get(m, 0.0) for d in wp.values())
    return wp.get(partei, {}).get(m, 0.0) / t if t > 0 else None
def summe_beitritt(s, p, partei, angebot=0.0):
    if p.get("knesset_nein") and "knesset_nein" not in _AUS: return None   # 163 (BT)
    return _summe_beitritt(s, p, partei, angebot)
def wert_jetzige(s, p):
    """248 c. Wert der jetzigen Partei in der Abwägung (Summe beim Beitritt mit Aufstiegsaussicht). Die Schwelle Groll ab 30 gilt nur
    für den Beitritt, ein Mitglied rechnet seine Partei mit dem Groll durch 4 wie jede Summe. None ohne Partei."""
    if not p.get("partei") or (p.get("knesset_nein") and "knesset_nein" not in _AUS): return None
    return _summe_beitritt(s, p, p["partei"], eigen=True)

def gegen_alle_anliegen(m, partei):
    """499. Will die Partei bei jedem Kerninteresse der Gruppe m das Gegenteil? Haltungen wie bei den Wählern aus der Tabelle, eine neue
    Partei erbt die ihrer Mutterpartei."""
    from .modell import KURZ
    ki = [k for k in W.M.D["kerninteressen"] if m in k["milieus"]]
    if not ki: return False
    mutter = A.D.get("MUTTER", {}); q = partei
    for _ in range(6):
        kz = KURZ.get(q, q)
        if kz in ki[0]["parteien"]: return all(k["parteien"].get(kz, 0) * k.get("haltung_milieu", 0) < 0 for k in ki)
        q = mutter.get(q)
        if not q: break
    return False

TYP_GRENZE = {"Überzeugter": 25, "Loyalist": 40, "Volkstribun": 40, "Strippenzieher": 60, "Karrierist": 60, "Egoist": 60}   # 71
def _summe_beitritt(s, p, partei, angebot=0.0, eigen=False):
    """v338 (Lücke 39, Doc Summe beim Beitritt). None heißt, er kommt nicht (Groll ab 30, Milieu −1 oder −2 außer Pragmatische)."""
    if partei not in A.POS or (p["groll_partei"].get(partei, 0) >= 30 and not eigen): return None
    m = p["milieu"]; ziel = A.ZIEL.get(partei) or []
    m_lager = p.get("fremdes_milieu") or m   # v338 (Lücke 63) beim Ausreißer zählt für die Vorauswahl das fremde Milieu
    rel = sum(A.REL[m_lager].get(z, 0) for z in ziel) / len(ziel) if ziel and m_lager in A.REL else 0.0
    if rel <= -1 and p["anteil"] != "pragmatisch": return None
    if A.TYP.get(partei) == "Klientel" and m not in ziel: return None
    if partei != p.get("partei") and m_lager not in ziel:   # 137
        an_ = milieu_anteil(s, partei, m_lager)
        if an_ is not None and an_ < WECHSEL_ANTEIL: return None
    # 499. Wer die Partei wechselt, geht in keine, die bei allen Kerninteressen seiner Gruppe das Gegenteil will, egal welches Amt sie bietet
    if partei != p.get("partei") and gegen_alle_anliegen(m_lager, partei): return None
    gew = {a: STUFE_W.get(_stufe_milieu(m, a), 1) if m in W.M.D["gewichte"] else 1 for a in "SNRWF"}
    d = sum(gew[a] * abs(A.POS[partei][a] - p["pos"][a]) for a in "SNRWF") / sum(gew.values())
    # v338 (Lücke 233) Vorauswahl für alle Anteile, die Partei liegt von seiner Position aus in den Schmerzgrenzen seines Milieus und
    # Anteils, Kernachse 80, 60, 40 und Nebenachse 90, 70, 50 (pragmatisch, prinzipientreu, kompromisslos), Randachse ohne
    if m in W.M.D["gewichte"]:
        import kern.modell as _MM
        ak = ANT_KURZ.get(p["anteil"], "prinz")
        for a in "SNRWF":
            gw_ = W.M.D["gewichte"][m].get(a, 0); st_ = "kern" if gw_ >= 30 else ("neben" if gw_ >= 20 else None)
            if not st_: continue
            dist_ = abs(A.POS[partei][a] - p["pos"][a])
            # Entscheidung M (Folgeauftrag zu v12). Für den Wechsel eines Politikers in eine andere Partei gelten engere Grenzen als
            # für Wähler, Pragmatische 60, Prinzipientreue 40 auf Kernachsen, je 10 mehr auf Nebenachsen (S), Kompromisslose nur, wenn
            # die Partei in der Spanne ihres Milieus liegt. Die eigene Partei und die Schmerzgrenzen der Wähler bleiben wie bisher
            if partei != p.get("partei") and "grenze_politiker" not in W._os_aus():
                if ak == "kompr":
                    sp_ = W.M.D["spannen"].get(m, {}).get(a)
                    if sp_ and not (sp_[0] <= A.POS[partei][a] <= sp_[1]): return None
                elif dist_ > GRENZE_POLITIKER[st_][ak]: return None
                if dist_ > TYP_GRENZE.get(p["typ"], 60) + (0 if st_ == "kern" else 10): return None   # 71 die strengere Grenze gilt
            elif dist_ > _MM.SCHMERZ[st_][ak]: return None
    naehe = max(-20.0, min(20.0, 20 * (1 - d / 50))) * INHALT_TYP.get(p["typ"], 1)
    if d > 50 and angebot > 0: angebot = 0.0   # 37 in einer völlig unpassenden Partei zählt ein Amtsversprechen nicht
    s_ = naehe + 5 * rel
    # Entscheidung R. Wer gebunden ist und allein in eine Partei mit Sitzen wechselt, bekäme dort bis zur nächsten Wahl kein Amt und
    # dürfte nicht für sie antreten. Er muss dafür seinen Sitz aufgeben, das kostet ihn nach seiner Bekanntheit (S). Der Weg in eine
    # Partei ohne Sitze (eigene Gründung, neue Partei) bleibt frei, ebenso Abspaltung eines Flügels und gemeinsame Liste.
    # Schalter KT_AUS=sitz_recht
    if gebunden(p, partei) and partei != p["partei"] and "sitz_recht" not in W._os_aus():
        fz_ = FRAKTION_DER_PARTEI.get(partei)
        if fz_ and _V.SITZE.get(fz_, 0) > 0: s_ -= SITZ_AUFGABE * p["bek"]
    f = FRAKTION_DER_PARTEI.get(partei); sitze = _V.SITZE.get(f, 0) if f else 0
    aemter = sitze / 61 * A.n_ressorts() * _chance_reg(s, partei)   # Punkt D, Zahl der Ressorts statt fest 10
    rang = sum(1 for q in aktive(s, partei) if q is not p and pw(q) > pw(p))
    aussicht = 20 * AMT_TYP.get(p["typ"], 1) if rang + 1 < aemter else 0.0
    # 248 b (Folgeauftrag zu v30, Punkt A, von Pascal entschieden, Form S). Aussicht auf ein Amt abgestuft nach Rang statt ganz oder
    # gar nicht, aemter durch (Rang plus 1), höchstens 1. Wer knapp hinter den erwarteten Ämtern steht, rückt bei der nächsten Wahl
    # oder einer Umbildung nach. Schalter KT_AUS=aufstieg
    if AUFSTIEG and not aussicht and aemter > 0: aussicht = 20 * AMT_TYP.get(p["typ"], 1) * min(1.0, aemter / (rang + 1))
    # v338 (Lücke 126/141, Doc Aussicht) eine Kandidatur bei einer Kommunalwahl zählt +10, wenn er dort der stärkste Kandidat wäre
    if not aussicht and p["bek"] <= 50 and p.get("heimat") and not any(q is not p and q.get("heimat") == p["heimat"] and pw(q) > pw(p) and q["bek"] <= 50 and not q.get("amt") for q in aktive(s, partei)):
        aussicht = 10 * AMT_TYP.get(p["typ"], 1)
    s_ += max(aussicht, angebot * AMT_TYP.get(p["typ"], 1))
    # 248 b zweiter Teil. Chance, später Chef dieser Partei zu werden, mal dem Wert der Spitze dieser Partei nach 248 a
    if AUFSTIEG and not p.get("chef"): s_ += chef_chance(s, p, partei) * spitze_wert(p, aemter)
    if partei == p["partei"]: s_ += 10 * BINDUNG_TYP.get(p["typ"], 1)
    # v338 (Lücke 141) Parteizentrale, kleiner Bonus (S, +1 je Stufe über 1)
    fz = (getattr(s, "fin", {}) or {}).get(partei)
    if fz: s_ += fz.get("zentrale", 1) - 1
    ch = chef(s, partei)
    s_ -= (p["groll_partei"].get(partei, 0) + (p["groll_person"].get(ch["name"], 0) if ch else 0)) / 4
    return s_

def _nah(ch, p):
    """v338 (Lücke 263, Doc 1245) inhaltlich nahe heißt Nähe ab +10 nach den Stufen des Milieus des Chefs, also gewichteter
    Abstand bis 25 wie in summe_beitritt."""
    m = ch.get("milieu")
    gew = {a: STUFE_W.get(_stufe_milieu(m, a), 1) if m in W.M.D["gewichte"] else 1 for a in "SNRWF"}
    return sum(gew[a] * abs(ch["pos"][a] - p["pos"][a]) for a in "SNRWF") / sum(gew.values()) <= 25

def _bringt(p): return p["bek"] / 20 * 5   # erwartete Sitze aus der Mobilisierung mal 5 (Ü Bekanntheit durch 20)

def _kostet(s, partei, p):
    """v338 (Lücke 130, Doc Anwerben Computer) nimmt der Neue einem eigenen Politiker einen Posten weg, kostet er dessen Groll
    (kein Amt trotz Anspruch +30 mal Typ und Anteil) geteilt durch 4."""
    f = FRAKTION_DER_PARTEI.get(partei); sitze = _V.SITZE.get(f, 0) if f else 0
    aemter = sitze / 61 * A.n_ressorts() * _chance_reg(s, partei)   # Punkt D, Zahl der Ressorts statt fest 10
    eigene = sorted([q for q in aktive(s, partei) if not q.get("chef")], key=lambda q: -pw(q))
    rang = sum(1 for q in eigene if pw(q) > pw(p))
    if rang + 1 >= aemter: return 0.0
    k = int(aemter) - 1
    if k < 0 or k >= len(eigene): return 0.0
    q = eigene[k]
    return 30 * UEBERG[q["typ"]] * ANTF[q["anteil"]] / 4

def _nimmt(s, partei, p):
    """Chef und Rivalen beim Anwerben. Rivale ist, wer mindestens 80 % vom Politikerwert des Chefs hat und nicht loyal ist.
    v338 (Lücken 129, 130) Karrierist und Strippenzieher rechnen Sitze mal 5 gegen 20 mal Ämtergewicht mal Chance der Herausforderung,
    der Loyalist nimmt ohne Abzug. Immer gilt, er muss mehr bringen, als der Groll der Übergangenen durch 4 kostet."""
    if _bringt(p) <= _kostet(s, partei, p): return False
    ch = chef(s, partei)
    if not ch or pw(p) < 0.8 * pw(ch) or p["typ"] == "Loyalist": return True
    t = ch["typ"]
    if t in ("Egoist", "Volkstribun"): return False
    if t in ("Karrierist", "Strippenzieher"):
        chance = pw(p) / (pw(p) + pw(ch))   # (Ü) Chance, dass der Neue herausfordert und gewinnt
        return _bringt(p) > 20 * AMT_TYP.get(t, 1) * chance
    if t == "Überzeugter": return _nah(ch, p)   # v338 (Lücke 263) gewichtet nach den Stufen des Chefs
    return True

def spitze_anbieten(s, partei, p):
    """v338 (Lücke 129, Doc Wechsel an der Spitze) ein Loyalist als Chef bietet einem Neuen mit höherem Politikerwert, der ihm
    inhaltlich nahe steht, die Spitze an. Der Neue nimmt an, wenn die Spitze (+20 mal Ämtergewicht, beim Egoisten dreifach) ihm etwas
    bringt. Der alte Chef hat keinen Groll und bleibt loyal."""
    ch = chef(s, partei)
    if not ch or ch is p or ch["typ"] != "Loyalist" or pw(p) <= pw(ch) or SP.ist(partei): return
    if SPERRE_CHEF_ALLE and _gesperrt(s, p): return   # 406
    if not _nah(ch, p): return   # v338 (Lücke 263)
    ch["chef"] = False; p["chef"] = True; ch["loyal_zu"] = p["name"]
    s.melde(f"{ch['name']} bietet {p['name']} die Spitze von {partei} an, {p['name']} wird Chef")
    chef_wechsel(s, partei, ch, p)

def eintritte(s):
    """v338 (Lücke 39) Parteilose suchen alle 4 Wochen in den 26 Wochen vor dem Ereignis Listen die Partei mit der höchsten Summe
    beim Beitritt ab 0, mit verdecktem Wert je Paar. Parteien mit Rat nehmen niemanden, der schon in einer anderen Partei war (Ü:
    Shas und UTJ nehmen keine Parteilosen). Dazu wirbt der Computer jederzeit, wenn er weniger Politiker hat als die Hälfte seiner Sitze."""
    t = s.termine.get("knesset")
    vd = s.__dict__.setdefault("verdeckt_beitritt", {})
    def hv(p, q):
        k = (p["name"], q)
        if k not in vd: vd[k] = 0.5 * (s.zufall.uniform(-10, 10) + s.zufall.uniform(-10, 10))
        return vd[k]
    fenster = False
    if t:
        listen_ev = t - datetime.timedelta(weeks=LISTEN_WOCHEN)   # 240, Anwerben in den 26 Wochen vor dem Ereignis Listen
        fenster = listen_ev - datetime.timedelta(weeks=26) <= s.datum <= listen_ev and not listen_fest(s)   # 240, zum Start fest
    if fenster:
        for p in aktive(s):
            if p["partei"] is not None or p["amt"] == "Staatspräsident": continue
            if p.get("abkuehlung") and str(s.datum) < p["abkuehlung"]: continue
            if p["typ"] in ("Egoist", "Volkstribun") and kann_gruenden(p): continue   # ohne Angebot nur, wenn er nicht gründen kann
            werte = []
            for q in A.POS:
                if not FRAKTION_DER_PARTEI.get(q) or (q in rat(s) and p.get("ex")): continue   # Rat nimmt niemanden aus einer anderen Partei
                v = summe_beitritt(s, p, q)
                if v is not None and v + hv(p, q) >= (5 if p["typ"] == "Strippenzieher" else 0): werte.append((v + hv(p, q), q))
            for v, ziel in sorted(werte, reverse=True):
                if SP.ist(ziel):   # er bewirbt sich, und der Spieler nimmt ihn an oder lehnt ab
                    if _abgelehnt(s, p, ziel): continue
                    bewerbung(s, p, ziel, "sucht eine Partei"); break
                if not _nimmt(s, ziel, p): continue
                p["partei"] = ziel; p["fraktion"] = FRAKTION_DER_PARTEI.get(ziel); s.melde(f"{p['name']} tritt {ziel} bei")
                spitze_anbieten(s, ziel, p); break
    # Partei wirbt (Computer), höchstens einer je Partei und Jahr (S)
    s.geworben = getattr(s, "geworben", {})
    if getattr(s, "wahlen_gezaehlt", 0) < 1: return   # (S) die Startdaten 2015 gelten bis zur ersten Wahl
    for f in _V.F:
        partei = _V.HAUPT.get(f)
        if not partei or not _V.SITZE.get(f) or partei not in A.POS: continue
        from . import buendnis as _BUr
        if SP.ist(partei): continue   # der Spieler wirbt selbst
        if partei in _BUr.RUHEND: continue   # v338 (Befund 107) eine angeschlossene oder aufgelöste Partei wirbt niemanden mehr
        # v338 (Abweichung 130, 39) auch mit genug Personal, wenn ein bekannter Politiker passt (S bekannt ab 60)
        nur_bekannte = len(aktive(s, partei)) >= _V.SITZE[f] / 2
        if s.geworben.get(partei) and s.datum < s.geworben[partei]: continue
        angebot = 20 * _chance_reg(s, partei)          # Zusage eines Amts nach der Wahl
        best = None
        for p in aktive(s):
            if p["partei"] == partei or p["amt"] or p.get("chef") or p["amt"] == "Staatspräsident": continue
            if nur_bekannte and p["bek"] < 60: continue
            if (p["partei"] or p.get("ex")) and partei in rat(s): continue          # Partei mit Rat nimmt niemanden aus einer anderen Partei
            if p.get("geworben_bis") and s.datum < p["geworben_bis"]: continue
            if p.get("abkuehlung") and str(s.datum) < p["abkuehlung"]: continue   # 3 Jahre Abkühlung nach der Armee
            # v338 (Abweichung 37, Spalte Abwerben) Loyalist und Überzeugter lassen sich kaum abwerben, der Egoist nur für das Spitzenamt
            if p["partei"] and p["typ"] in ("Loyalist", "Überzeugter", "Egoist"): continue
            # v338 (Lücke 263) eine Zusage nur für einen Posten, auf den keiner seiner Leute Anspruch hat
            ang_p = angebot if _kostet(s, partei, p) == 0 and p["bek"] >= AMT_BEKANNT else 0.0   # 137
            neu = summe_beitritt(s, p, partei, ang_p)
            if neu is None: continue
            # Doc Gründung durch Parteilose, Abwägung. Wer selbst gründen kann, nimmt ein Angebot nur an, wenn es mehr wert ist als
            # die eigene Partei. So geht ein Star mit eigenem Ego nicht unter einen anderen (Doc Anwerben), er wartet auf das
            # letzte Jahr vor der Wahl und gründet
            if _os_pm.environ.get("KT_DBG_GRUEND") == p["name"]: _dbg_ruhig(s, lambda: print("DBG-ANWERB", s.datum, partei, "neu", round(neu, 1), "gruendbar", parteilos_gruendbar(p), "Wert", round(gruend_wert(p), 1), flush=True))
            if will_eigene(p): continue   # 259
            if parteilos_gruendbar(p) and gruend_wert(p) > (0 if _ABWAEGUNG else 20) and gruend_wert(p) >= neu: continue   # 239
            alt = summe_beitritt(s, p, p["partei"]) if p["partei"] else 0.0
            alt = alt if alt is not None else -99
            v = neu + hv(p, partei) - alt
            if v >= 0 and neu + hv(p, partei) >= 0 and _nimmt(s, partei, p) and (best is None or p["bek"] > best[1]["bek"]): best = (v, p, ang_p)
        if best:
            p = best[1]; s.geworben[partei] = s.datum + datetime.timedelta(days=365)
            geworben(s, p, partei, "Amt" if best[2] > 0 else None)
            spitze_anbieten(s, partei, p)


def geworben(s, p, partei, zusage):
    """Ein geworbener Politiker tritt über, für Computer und Spieler. zusage ist Amt (nach der Wahl), Kandidatur, ein freies Ressort für
    ein Amt sofort oder None."""
    von = p["partei"]
    p["partei"] = partei; p["fraktion"] = FRAKTION_DER_PARTEI.get(partei)
    p["geworben_bis"] = s.datum + datetime.timedelta(days=2 * 365)
    if zusage in ("Amt", "Kandidatur"): s.zusagen = getattr(s, "zusagen", []) + [{"partei": partei, "partner": partei, "person": p["name"], "art": zusage, "seit": s.datum}]
    elif zusage: p["amt"] = zusage
    s.melde(f"{partei} wirbt {p['name']}" + (f" von {von}" if von else "") + (" mit der Zusage einer Kandidatur" if zusage == "Kandidatur" else " mit der Zusage eines Amts" if zusage else ""))   # 496 ohne Zusage steht auch keine da

def freie_ressorts(s, partei):
    """Ressorts der Partei, für die sie gerade keinen Minister hat, sie sind sofort zu vergeben."""
    f = FRAKTION_DER_PARTEI.get(partei); mitgl = _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)])
    return [r for r, h in sorted((s.regierung.get("ressorts") or {}).items()) if h == f and not any(p.get("amt") == r and p["partei"] in mitgl for p in aktive(s))]

KEIN_ANGEBOT = {"keins": 0.0, "amt_sofort": 20.0, "amt_zusage": None, "kandidatur": 10.0}
def werbe_grund(s, p, partei):
    """Grund, warum die Partei ihm kein Angebot machen kann, sonst None (Doc Anwerben)."""
    if p is None or p["status"] != "aktiv": return "politiker_unbekannt"
    if p["partei"] == partei: return "schon_in_der_partei"
    if p.get("amt"): return "hat_ein_amt"
    if p.get("chef"): return "ist_chef"
    if (p["partei"] or p.get("ex")) and partei in rat(s): return "rat_nimmt_niemanden"
    if p.get("abkuehlung") and str(s.datum) < p["abkuehlung"]: return "abkuehlung"
    if p.get("geworben_bis") and s.datum < p["geworben_bis"]: return "gerade_gewechselt"
    if (getattr(s, "angebot_am", None) or {}).get((partei, p["name"])) == s.datum: return "schon_gefragt"
    return None

def werbe_wert(s, p, partei, angebot):
    """Summe ohne verdeckten Wert für ein Angebot dieser Art, als Unterschied zu dem, was er hat. None heißt, er kommt nicht."""
    # Loyalist, Überzeugter und Egoist lassen sich nicht aus einer Partei werben (Abweichung 37), wie beim Computer
    if p["partei"] and p["typ"] in ("Loyalist", "Überzeugter", "Egoist"): return None
    a = 20 * _chance_reg(s, partei) if angebot == "amt_zusage" else KEIN_ANGEBOT[angebot]
    neu_ = summe_beitritt(s, p, partei, a)
    if neu_ is None: return None
    if will_eigene(p): return None   # 259
    if parteilos_gruendbar(p) and gruend_wert(p) > (0 if _ABWAEGUNG else 20) and gruend_wert(p) >= neu_: return None
    alt = summe_beitritt(s, p, p["partei"]) if p["partei"] else 0.0
    return min(neu_, neu_ - (alt if alt is not None else -99)) - (5 if p["typ"] == "Strippenzieher" else 0)

def gruppen_sitze(s):
    """v338 (Abweichung 92, Doc Gruppe Sitze nach der Wahl) nach jeder Knessetwahl bekommt jede Gruppe die Sitze, die ihren
    Listenplätzen entsprechen, verteilt nach dem größten Rest."""
    s.gruppen_sitze = {}
    for f, pl in (getattr(s, "listen_plaetze", {}) or {}).items():
        n = _V.SITZE.get(f, 0)
        if not n or not pl: continue
        roh = {k: v * n for k, v in pl.items()}; ganz = {k: int(x) for k, x in roh.items()}
        rest = n - sum(ganz.values())
        for k in sorted(roh, key=lambda k: -(roh[k] - ganz[k]))[:max(0, rest)]: ganz[k] += 1
        for (m, a), x in ganz.items(): s.gruppen_sitze[(f, m, a)] = x

STREIT_HALB = 26.0   # Wochen bis zur Hälfte (S)
def streit_woche(s):
    """Frage FH, Vorschlag hinter KT_AN=streit (S). Streit je Partei, Herausforderung +30, Abspaltung +40, Austritt einer bekannten
    Person (Bekanntheit ab 50, allein oder mit weniger als der Hälfte der Fraktion, keine Fusion) +15, halbiert sich in 6 Monaten."""
    if not W.STREIT_AN: return
    f = 0.5 ** (1.0 / STREIT_HALB)
    for k in list(W.STREIT):
        W.STREIT[k] *= f
        if W.STREIT[k] < 0.5: del W.STREIT[k]
    hl = getattr(s, "herausf_log", []); i0 = s.__dict__.get("_streit_h", 0)
    for x in hl[i0:]: W.STREIT[x[1]] = min(100.0, W.STREIT.get(x[1], 0.0) + 30.0)
    s._streit_h = len(hl)
    for par, w in s.__dict__.get("streit_ereignisse", []): W.STREIT[par] = min(100.0, W.STREIT.get(par, 0.0) + w)
    s.streit_ereignisse = []
    alt = s.__dict__.get("_streit_m")
    neu = {p["name"]: p["partei"] for p in aktive(s) if p.get("partei")}
    if alt is not None:
        groesse = {}
        for n_, par in alt.items(): groesse[par] = groesse.get(par, 0) + 1
        weg = {}
        for p in aktive(s):
            a_ = alt.get(p["name"])
            if a_ and p.get("partei") != a_ and p["bek"] >= 50: weg.setdefault(a_, []).append(p)
        for par, ps in weg.items():
            if par not in neu.values(): continue   # Partei aufgelöst oder fusioniert, kein Streit
            if len(ps) >= 0.5 * groesse.get(par, 1): continue
            W.STREIT[par] = min(100.0, W.STREIT.get(par, 0.0) + 15.0 * len(ps))
    s._streit_m = neu

