"""Historische Ereignisse 2015 bis 2019 im Modus historisch (Liste 2015 bis 2026). Innenpolitik ist nicht vorgegeben.
Stärken wie bei den roten Linien, 1 bewegt einen Wert um 5 Punkte, 2 um 15, 3 um 30."""
import datetime
from . import land as LD, spieler as SP, ansehen as _ANS
D = datetime.date

def _gesetz_stufe(g):
    A = LD.A
    if g not in A.G or not A.G[g]["achsen"]: return None
    e = next(iter(A.G[g]["achsen"].values())); return e["start"]

def _republikaner(s): return s.status["washington"] == "Republikaner"
def _kein_frieden(s): return _gesetz_stufe("Friedensverhandlungen mit der Autonomiebehörde") != 0   # Option 0 ist ja

def atomabkommen(s):
    s.status["atomabkommen"] = True
    # v338 (Lücke 80) Streit mit Obama, gemeinsame Sorge mit den Golfstaaten, Thema Iran hebt die Wichtigkeit der Sicherheit (S)
    LD.reiz_beziehung(s, "USA", -1); LD.reiz_beziehung(s, "Golfstaaten", 1); LD._wichtig(s, "S", 0.1)
    # schaltet das Gesetz Haltung zum Atomabkommen frei, der Computer nimmt die Option nächst am Ministerpräsidenten (Ü)
    import json, os, copy
    g = "Haltung zum Atomabkommen"
    if g not in LD.A.G:
        e = copy.deepcopy(json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "gesetze.json"), encoding="utf-8"))[g])
        kopf = (s.regierung.get("koalition") or ("Likud",))[0]
        ps = LD.A.POS[LD._V.HAUPT[kopf]]["S"]
        e["achsen"]["S"]["start"] = min(range(2), key=lambda i: abs(e["achsen"]["S"]["opts"][i][1] - ps))
        LD.A.G[g] = e; s.start_achsen[g] = {"S": e["achsen"]["S"]["start"]}
        s.melde(f"Haltung zum Atomabkommen: {e['achsen']['S']['opts'][e['achsen']['S']['start']][0]}")
    s.melde("Atomabkommen mit dem Iran")

def messerwelle(s):
    LD.reiz_bedrohung(s, "Judäa und Samaria", 25); s.melde("Welle von Messer- und Autoangriffen, Thema Todesstrafe für Terroristen")
    from . import themen; themen.setze_thema(s, "Todesstrafe", "Ereignis", 8)   # v338 (Lücke 106)

def eu_kennzeichnung(s): LD.reiz_beziehung(s, "EU", -1); s.melde("EU kennzeichnet Siedlungswaren")

import os as _os
MODUS = _os.environ.get("KT_MODUS", "historisch")   # v338 (Lücke 81) historisch, locker oder aus

def us_wahl(s, sieger):
    """v338 (Lücke 81) im Modus historisch gewinnt bis 2024, wer wirklich gewann, sonst der Zufall. Nach einer Amtszeit behält die
    regierende Partei das Weiße Haus mit 70 %, nach zwei oder mehr mit 20 %."""
    if MODUS != "historisch" or s.datum.year > 2024:
        amt = s.status.get("washington"); n = s.status.get("us_amtszeiten", 1)
        q = 0.7 if n <= 1 else 0.2
        if s.status.get("us_krieg_amt") is not None and s.status["us_krieg_amt"] == s.status.get("washington_amt", 0): q /= 2   # v338 (Lücke 150)
        bleibt = s.zufall.random() < q
        sieger = amt if bleibt else ("Republikaner" if amt == "Demokraten" else "Demokraten")
    s.status["us_amtszeiten"] = s.status.get("us_amtszeiten", 1) + 1 if sieger == s.status.get("washington") else 1
    s.status["washington_neu"] = sieger; s.melde(f"Wahl in den USA, Sieger {sieger}")
def us_amtswechsel(s):
    s.status["washington_amt"] = s.status.get("washington_amt", 0) + 1     # jede Amtseinführung zählt als neue Regierung
    if "washington_neu" in s.status: s.status["washington"] = s.status.pop("washington_neu")

def res2334(s):
    LD.reiz_beziehung(s, "EU", -1); s.melde("Resolution 2334 im Sicherheitsrat, Thema Siedlungen")
    from . import themen; themen.setze_thema(s, "Baubudget für Gemeinden in Judäa und Samaria", "Ereignis", 8)   # v338 (Lücke 80)

def _baustopp(s):
    """v338 (Lücke 80) Baustopp heißt, das Baubudget für Judäa und Samaria liegt bei höchstens der Hälfte des Starts (S)."""
    return "Baubudget für Gemeinden in Judäa und Samaria" in LD.A.G and LD.verhaeltnis(s, "Baubudget für Gemeinden in Judäa und Samaria") <= 0.5

def flugzeug(s): LD.reiz_beziehung(s, "Russland", -2); s.melde("Russisches Flugzeug über Syrien abgeschossen")

def tempelberg(s):
    LD._anschlag_aerger(s, 20, "Judäa und Samaria"); LD.reiz_beziehung(s, "Ägypten und Jordanien", -1)
    # v338 (Lücke 80) Entscheidung abbauen oder halten, nach der Linie des Ministerpräsidenten bei Sicherheit (ab 60 halten, S)
    koal = s.regierung.get("koalition") or ()
    halten = bool(koal) and LD.A.POS[LD._V.HAUPT[koal[0]]]["S"] >= 60
    if koal and SP.fuehrt(koal[0]): halten = SP.frage_jetzt(SP.fuehrt(koal[0]), "tempelberg", "Nachrichten", {"ereignis": "tempelberg"}, ["halten", "abbauen"])[0] == "halten"
    if halten:
        LD.reiz_beziehung(s, "Ägypten und Jordanien", -1); LD.reiz_bedrohung(s, "Judäa und Samaria", 5)
    else:
        for m in ("Nationalreligiöse", "Traditionelle"): LD.aerger(s, m, 2.5)
    _ANS.tempelberg(s, halten)   # 69
    LD.stimmung_arab(s, 15.0 if halten else 5.0)   # v338 (Befund 100) eigener Auslöser der arabischen Bürger
    s.melde("Krise um Metalldetektoren am Tempelberg, die Regierung " + ("hält an ihnen fest" if halten else "baut sie ab"))

def jerusalem(s, text):
    LD.reiz_beziehung(s, "USA", 1); LD.reiz_bedrohung(s, "Judäa und Samaria", 5); LD.reiz_beziehung(s, "Autonomiebehörde", -1)
    s.melde(text)

def marsch(s): LD.reiz_bedrohung(s, "Hamas", 15); s.melde("Marsch der Rückkehr an der Grenze zu Gaza")
def golan(s): LD.reiz_beziehung(s, "USA", 1); s.melde("USA erkennen den Golan als israelisch an")

LISTE = [
    (D(2015, 7, 14), lambda s: True, atomabkommen),
    (D(2015, 9, 30), lambda s: True, lambda s: (s.status.__setitem__("russland_syrien", True), s.melde("Russland greift in Syrien ein"))),
    (D(2015, 10, 1), lambda s: LD.bedrohung(s, "Judäa und Samaria") >= 30, messerwelle),
    (D(2015, 11, 11), lambda s: not _baustopp(s), eu_kennzeichnung),          # v338 (Lücke 80) Bedingung kein Baustopp
    (D(2016, 11, 8), lambda s: True, lambda s: us_wahl(s, "Republikaner")),
    (D(2016, 12, 23), lambda s: not _republikaner(s) and _kein_frieden(s), res2334),
    (D(2017, 1, 20), lambda s: True, us_amtswechsel),
    (D(2017, 7, 14), lambda s: LD.bedrohung(s, "Judäa und Samaria") >= 30, tempelberg),
    (D(2017, 12, 6), _republikaner, lambda s: jerusalem(s, "USA erkennen Jerusalem als Hauptstadt an")),
    (D(2018, 3, 30), lambda s: _gesetz_stufe("Abriegelung von Gaza") not in (None, 0), marsch),
    (D(2018, 5, 14), _republikaner, lambda s: (jerusalem(s, "US-Botschaft zieht nach Jerusalem"), LD._anschlag_aerger(s, 20, "Hamas"))),   # v338 (Lücke 80) Zwischenfälle der Hamas am selben Tag
    (D(2018, 9, 17), lambda s: LD.kzk(s) or bool(LD.gegen(s, "Hisbollah") or LD.gegen(s, "Iran")), flugzeug),
    (D(2019, 3, 25), _republikaner, golan),
]


# ---- Ereignisse 2020 bis 2026 (Block K, Liste 2015 bis 2026) ----
def friedensinitiative(s, text="Friedensinitiative von außen"):
    LD._wichtig(s, "S", 0.2)
    from . import milieus as _MI; _MI.stroemung(s, "S", -5)   # v338 (Lücke 27) Richtung Verhandlungslösung (S)
    koal = s.regierung.get("koalition") or ()
    if not koal: return
    p = LD._V.HAUPT[koal[0]]; g = "Friedensverhandlungen mit der Autonomiebehörde"
    will = LD.A.haltung(p, g); e = LD.A.G[g]["achsen"]["S"]
    if e["start"] == 0:
        s.melde(f"{text}, die Regierung verhandelt schon"); return   # v338 (Lücke 192) laufende Verhandlungen, kein Abzug
    if e["start"] == 1 and will == -1:
        e["start"] = 0; s.melde(f"{text}, die Regierung nimmt Verhandlungen auf")
    else:
        LD.reiz_beziehung(s, "USA", -1); s.melde(f"{text}, die Regierung lehnt ab")

def _thema(s, g, quelle, wochen=8):
    from . import themen
    if g in LD.A.G: themen.setze_thema(s, g, quelle, wochen)

def _gaza_gross(s):
    e = LD.gegen(s, "Hamas")
    return bool(e) and e.get("ziel") == "Hamas" and e.get("umfang") in ("groß", "Kontrolle")

def soleimani(s): LD.reiz_bedrohung(s, "Iran", 5); s.melde("USA töten Soleimani")
def plan_2020(s): friedensinitiative(s, "Friedensplan der USA"); _thema(s, "Zukunft von Judäa und Samaria", "Ereignis")
def corona(s):
    s.land["welt"] += -4.0; s.melde("Corona, Weltwirtschaft Krise"); LD._wichtig(s, "W", 0.6)
    from . import milieus as _MI; _MI.stroemung(s, "W", -5)   # v338 (Lücke 27)
    # Ü: die Wichtigkeit der Wirtschaft steigt über ein Thema statt über einen eigenen Wichtigkeitswert
    _thema(s, "Mehrwertsteuer", "Ereignis", 26)
def abraham(s): LD.reiz_beziehung(s, "Golfstaaten", 2); s.melde("Annäherung der Golfstaaten")
def ukraine(s):
    s.welle = {"bis": s.datum + datetime.timedelta(days=365), "monat": 2500, "herkunft": "Russland, Ukraine, Belarus"}; s.land["welt"] += -0.5
    s.melde("Russland greift die Ukraine an, große Einwanderungswelle, Weltwirtschaft Talfahrt")
def inflation(s): s.land["inflation"] += 4.0; s.land["infl_schock"] = s.land.get("infl_schock", 0.0) + 4.0; s.melde("Inflation weltweit")   # v338 (Lücke 106) halbiert sich in einem Jahr
def anschlagswelle(s): LD.reiz_bedrohung(s, "Judäa und Samaria", 20); s.melde("Anschlagswelle in Judäa und Samaria")
def saudi_iran(s): LD.reiz_beziehung(s, "Golfstaaten", -1); s.melde("Saudi-Arabien und Iran nähern sich an")
def eu_minus(text): return lambda s: (LD.reiz_beziehung(s, "EU", -1), s.melde(text))
def assad(s): s.status["syrien"] = "nach dem Bürgerkrieg"; s.melde("Sturz Assads")
def zoelle(s): s.land["welt"] += -0.5; s.melde("Zölle der USA, Weltwirtschaft Talfahrt")
def sweida(s): s.melde("Kämpfe in Sweida")   # Ü, das Gesetz Schutz der Drusen und die Entscheidung Eingreifen fehlen in den Daten
def plan_2025(s): friedensinitiative(s, "Plan der USA für Gaza")

OKT7_VORB = 104   # (S) Wochen Vorbereitung vor dem Überfall
OKT7_REST = 0.1   # (S) Rest an Überraschung, auch bei höchster Aufklärung
def okt7_chance(s, e="Hamas"):
    """Änderung 151 (Entscheidung AY 2). Chance, dass der Überfall die Aufklärung überrascht. Voll bis Aufklärung 45, fällt bis 81
    auf den Rest von 10 % (S). Es zählt die Aufklärung gegen die Hamas, also gemindert, solange sie sich zurückhält. Doc, Aufklärung
    ist keine Garantie, ein Rest an Überraschung bleibt immer."""
    import os
    if "okt7_chance" in os.environ.get("KT_AUS", ""): return 1.0 if s.land["aufklaerung"] < 75 else 0.0
    return max(OKT7_REST, min(1.0, (85.0 - LD.aufklaerung_gegen(s, e)) / 40.0))
def ueberfall_woche(s):
    """159 (BC und BD, von Pascal entschieden). Der Überfall hat kein Datum mehr. Jede Woche geprüft. Eine Einheit mit Sollstärke
    (land.UEB_SOLL) beginnt die Vorbereitung, sobald ihre Fähigkeit die Sollstärke erreicht, und hält sich dabei zurück. Nach zwei
    Jahren (OKT7_VORB) schlägt sie zu, sobald die Bedrohung mindestens 55 beträgt. Überrascht sie die Aufklärung nicht, ist der Plan
    aufgedeckt, sie verliert 30 % ihrer Fähigkeit (S), fällt damit unter die Sollstärke und muss neu wachsen. Eine Regel „kommt nie
    wieder“ gibt es nicht mehr."""
    for e in LD.UEB_SOLL:
        b = s.bedrohung[e]; E = LD.gegen(s, e)
        if E and E["ziel"] == e and E["umfang"] in ("groß", "Kontrolle"): b.pop("vorb", None); b.pop("vorb_seit", None); continue
        if not b.get("vorb"):
            if b["basis"] >= LD.UEB_SOLL[e] and not (E and E["ziel"] == e): b["vorb"] = True; b["vorb_seit"] = s.datum
            continue
        if not b.get("vorb_seit"): b["vorb_seit"] = s.datum
        if (s.datum - b["vorb_seit"]).days < 7 * OKT7_VORB or LD.bedrohung(s, e) < 55 or (E and E["ziel"] == e): continue
        p_ = okt7_chance(s, e)   # vor dem Ende des Zurückhaltens gerechnet
        if e == "Hamas": s.status["okt7_p"] = round(p_, 2)
        b.pop("vorb", None); b.pop("vorb_seit", None)
        if s.zufall.random() < p_:
            st = 100.0
            _ANS.sicherheit(s, "versagen"); s.melde(f"Überfall der {e}, Stärke 100, Entführungen"); LD._anschlag_aerger(s, st, e)
            for m in LD.MIL:
                if m != "Arabische Bürger": s.reize.append([m, -0.15 * st, "regierung", 0.0, 1.0])
            s.versagen_bis = s.datum + datetime.timedelta(days=365)
            if e == "Hamas": s.status["okt7"] = s.datum
            else: s.status["ueberfall_" + e] = s.datum   # 167 (BS)
            if e == "Hamas" and LD.bedrohung(s, "Hisbollah") >= 50:
                LD.reiz_bedrohung(s, "Hisbollah", 15); s.status["zweite_front"] = True; s.melde("Hisbollah eröffnet eine zweite Front")
        else:
            # aufgedeckt, wie ein vereitelter großer Anschlag (Freude 0,1 mal Stärke, halbiert in 3 Wochen), dazu der Verlust an Fähigkeit
            b["basis"] *= 1.0 - LD.UEB_VERLUST
            _ANS.sicherheit(s, "vereitelt"); s.melde(f"Überfall der {e} vereitelt")
            if e == "Hamas": s.status["okt7_vereitelt"] = s.datum; s.status["okt7_versuche"] = s.status.get("okt7_versuche", 0) + 1
            for m in LD.MIL:
                if m != "Arabische Bürger": s.reize.append([m, 10.0, "regierung", 0.0, 3 / 52])

def hamas_vorbereitung(s):
    """Änderung 151 (Entscheidung AY 3). Zwei Jahre vor dem frühesten Tag des Überfalls beginnt die Hamas mit der Vorbereitung und
    hält sich zurück (S), bis der Überfall kommt oder das Fenster endet."""
    if not s.status.get("okt7_erledigt"): s.bedrohung["Hamas"]["vorb"] = True
def oktober7(s):
    """Kommt, wenn die Bedrohung durch die Hamas mindestens 55 liegt (S) und die Aufklärung überrascht wird (okt7_chance), sonst
    je 6 Monate später, höchstens 2 Jahre."""
    if s.status.get("okt7_erledigt"): return
    s.status["okt7_p"] = round(okt7_chance(s), 2)
    bereit = LD.bedrohung(s, "Hamas") >= 55
    if bereit and not s.zufall.random() < okt7_chance(s) and "okt7_chance" not in _os.environ.get("KT_AUS", ""):
        # die Aufklärung deckt den Plan auf, der Überfall ist vereitelt und kommt nicht wieder (wie ein vereitelter großer Anschlag,
        # Freude 0,1 mal Stärke, halbiert in 3 Wochen). Ist die Hamas nur noch nicht so weit, wartet sie wie bisher 6 Monate
        _ANS.sicherheit(s, "vereitelt"); s.melde("Überfall der Hamas vereitelt"); s.status["okt7_erledigt"] = True; s.status["okt7_vereitelt"] = s.datum; s.bedrohung["Hamas"].pop("vorb", None)
        for m in LD.MIL:
            if m != "Arabische Bürger": s.reize.append([m, 10.0, "regierung", 0.0, 3 / 52])
        return
    if bereit and (s.status.get("okt7_p", 0) > 0):
        s.bedrohung["Hamas"].pop("vorb", None)
        st = 100.0
        _ANS.sicherheit(s, "versagen"); s.melde("Überfall der Hamas, Stärke 100, Entführungen"); LD._anschlag_aerger(s, st, "Hamas")
        for m in LD.MIL:
            if m != "Arabische Bürger": s.reize.append([m, -0.15 * st, "regierung", 0.0, 1.0])
        s.versagen_bis = s.datum + datetime.timedelta(days=365); s.status["okt7_erledigt"] = True; s.status["okt7"] = s.datum
        if LD.bedrohung(s, "Hisbollah") >= 50:
            LD.reiz_bedrohung(s, "Hisbollah", 15); s.status["zweite_front"] = True; s.melde("Hisbollah eröffnet eine zweite Front")
    else:
        n = s.status.get("okt7_versuche", 0) + 1; s.status["okt7_versuche"] = n
        if MODUS == "locker" and s.datum + datetime.timedelta(days=182) > D(2025, 12, 31): s.status["okt7_erledigt"] = True; s.bedrohung["Hamas"].pop("vorb", None); return   # Fenster zu Ende
        if n <= 4: s.__dict__.setdefault("extra_ereignisse", []).append((s.datum + datetime.timedelta(days=182), lambda s: True, oktober7))   # v338 je Spiel, nicht in der Modulliste
        else: s.status["okt7_erledigt"] = True; s.bedrohung["Hamas"].pop("vorb", None)

LISTE += [
    (D(2020, 1, 3), _republikaner, soleimani),
    (D(2020, 1, 28), _republikaner, plan_2020),
    (D(2020, 2, 15), lambda s: True, corona),
    (D(2020, 8, 13), lambda s: (_gesetz_stufe("Zukunft von Judäa und Samaria") or 0) < 4, abraham),   # keine Annexion
    (D(2020, 11, 3), lambda s: True, lambda s: us_wahl(s, "Demokraten")),
    (D(2021, 1, 20), lambda s: True, us_amtswechsel),
    (D(2022, 2, 24), lambda s: True, ukraine),
    (D(2022, 3, 1), lambda s: True, inflation),
    (D(2022, 3, 22), lambda s: LD.bedrohung(s, "Judäa und Samaria") >= 30, anschlagswelle),
    (D(2023, 3, 10), lambda s: True, saudi_iran),
    (D(2023, 10, 7), lambda s: True, oktober7),
    (D(2024, 1, 26), _gaza_gross, eu_minus("Gerichtshof in Den Haag ordnet Maßnahmen an")),
    (D(2024, 5, 28), _gaza_gross, eu_minus("Spanien, Irland und Norwegen erkennen Palästina an")),
    (D(2024, 7, 19), lambda s: True, eu_minus("Gutachten des Gerichtshofs zur Besatzung")),
    (D(2024, 11, 5), lambda s: True, lambda s: us_wahl(s, "Republikaner")),
    (D(2024, 11, 21), _gaza_gross, eu_minus("Haftbefehle des Strafgerichtshofs")),
    (D(2024, 12, 8), lambda s: True, assad),
    (D(2025, 1, 20), lambda s: True, us_amtswechsel),
    (D(2025, 4, 2), lambda s: True, zoelle),
    (D(2025, 7, 14), lambda s: True, sweida),
    (D(2025, 9, 21), _gaza_gross, eu_minus("Frankreich, Großbritannien, Kanada und Australien erkennen Palästina an")),
    (D(2025, 9, 29), _gaza_gross, plan_2025),
]

WELLE_HERKUNFT = {   # Anteil, Milieus (Doc Herkunft der Welle)
    "Frankreich": (25, {"Traditionelle": 0.75, "Säkulares Zentrum": 0.25}), "übriges Westeuropa": (5, {"Säkulares Zentrum": 1.0}),
    "Russland, Ukraine, Belarus": (30, {"Russischsprachige": 1.0}),
    "USA, Großbritannien, Kanada": (20, {"Säkulares Zentrum": 0.75, "Nationalreligiöse": 0.25}),
    "Argentinien, Lateinamerika": (10, {"Säkulares Zentrum": 1.0}), "Äthiopien": (10, {"Traditionelle": 1.0})}

def modus_wechseln(s, neu):
    """Der Spieler stellt in den Optionen um (Doc Historische Ereignisse, Zeile Modus). Was schon geschehen ist, kommt kein zweites Mal,
    was im alten Modus schon vorbei ist, wird nicht nachgeholt."""
    global MODUS
    v = s.__dict__.setdefault("ereignis_versatz", {}); fertig = set(getattr(s, "ereignis_fertig", ()))
    for i, (d, _, _) in enumerate(LISTE + getattr(s, "extra_ereignisse", [])):
        if d + datetime.timedelta(weeks=v.get(i, 0) if MODUS == "locker" else 0) < s.datum: fertig.add(i)
    s.ereignis_fertig = sorted(fertig); MODUS = neu

def woche(s, rnd):
    zufall(s, rnd)
    if "ueberfall_zustand" not in _os.environ.get("KT_AUS", ""): ueberfall_woche(s)   # 159
    ende = s.datum + datetime.timedelta(days=6)
    # v338 (Lücke 81) Modus aus, nur die Wahlen in den USA, locker, Termin im Zeitfenster von ±12 Wochen (S, einmal gezogen)
    s.__dict__.setdefault("ereignis_versatz", {})
    for i, (d, bed, wirk) in enumerate(LISTE + getattr(s, "extra_ereignisse", [])):
        if i in getattr(s, "ereignis_fertig", ()): continue   # nach einem Wechsel des Modus schon geschehen
        us = wirk is us_amtswechsel or "us_wahl" in getattr(getattr(wirk, "__code__", None), "co_names", ())
        if MODUS == "aus" and not us: continue
        if MODUS == "locker" and not us:
            if i not in s.ereignis_versatz:
                # v338 (Lücke 158) der 7. Oktober im Zeitfenster 2022 bis 2025, sonst ±12 Wochen um den echten Termin
                if wirk is oktober7 and d == D(2023, 10, 7):
                    s.ereignis_versatz[i] = (D(2022, 1, 1) + datetime.timedelta(days=rnd.randint(0, 4 * 365 - 1)) - d).days // 7
                else: s.ereignis_versatz[i] = rnd.randint(-12, 12)
            d = d + datetime.timedelta(weeks=s.ereignis_versatz[i])
        # Änderung 151 (AY 3), zwei Jahre vor dem Tag des Überfalls beginnt die Vorbereitung (S), in jedem Modus am verschobenen Termin
        if wirk is oktober7 and "ueberfall_zustand" not in _os.environ.get("KT_AUS", ""): continue   # 159, der Überfall kommt aus dem Zustand (ueberfall_woche)
        if wirk is oktober7 and MODUS != "aus" and d - datetime.timedelta(weeks=OKT7_VORB) <= s.datum <= d and "vorb" not in s.bedrohung["Hamas"]: hamas_vorbereitung(s)
        if s.datum <= d <= ende and bed(s): wirk(s)
    # Ausstieg der USA aus dem Atomabkommen über die Zufallsregel, nur unter Republikanern
    if s.status["atomabkommen"] and _republikaner(s):
        st = _gesetz_stufe("Haltung zum Atomabkommen")
        p = 0.6 if st == 0 else 0.3          # bekämpfen verdoppelt die Chance (S)
        if rnd.random() < 1 - (1 - p) ** (1 / 52):
            s.status["atomabkommen"] = False; s.melde("USA steigen aus dem Atomabkommen aus")
            # v338 (Lücke 219) das Gesetz Haltung zum Atomabkommen öffnet sich neu, der Computer wählt wieder nach dem
            # Ministerpräsidenten (Ü wie beim Freischalten, die Regel nach Parteityp fehlt im Doc)
            g = "Haltung zum Atomabkommen"
            if g in LD.A.G and s.regierung.get("koalition"):
                e = LD.A.G[g]["achsen"]["S"]; ps = LD.A.POS[LD._V.HAUPT[s.regierung["koalition"][0]]]["S"]
                e["start"] = min(range(len(e["opts"])), key=lambda i: abs(e["opts"][i][1] - ps)); s.start_achsen[g] = {"S": e["start"]}
                s.melde(f"Haltung zum Atomabkommen neu: {e['opts'][e['start']][0]}")


# ---- Zufallsereignisse (Strömungen und Ereignisse, Schritt 9c) ----
def zufall(s, rnd):
    from . import personen as _PEz
    if _PEz.vor_startwahl(s): return   # 338, Schalter KT_AN=start_ruhig
    L = s.land
    for name, wert in (("Weltwirtschaft Talfahrt", -0.5), ("Weltwirtschaft Aufwind", 0.5), ("Weltwirtschaft Krise", -4.0), ("Weltwirtschaft Boom", 2.0)):
        if rnd.random() < 1 / 400:
            # 325 läuft schon eine Weltkrise oder ein Boom, kommt keine zweite obendrauf. Vorher lagen in einem Lauf fünf Jahre Krise übereinander
            if abs(wert) >= 1 and abs(L["welt"]) > 1.0: continue
            L["welt"] += wert; s.melde(name); LD._wichtig(s, "W", 0.1 if abs(wert) < 1 else 0.4)
            if abs(wert) >= 1: from . import milieus as _MI; _MI.stroemung(s, "W", -5 if wert < 0 else 3)   # v338 Krise Sozialstaat, Boom Markt (S)
    if rnd.random() < 1 / 180:
        friedensinitiative(s)   # v338 (Lücke 192) über denselben Weg wie die historischen Initiativen
    if rnd.random() < 1 / 400 and not getattr(s, "welle", None):
        x = rnd.random(); g = 250 if x < 0.6 else (800 if x < 0.9 else 2500)
        # v338 (Abweichung 55) Herkunft der Welle nach der Tabelle
        herk = rnd.choices(list(WELLE_HERKUNFT), [w for w, _ in WELLE_HERKUNFT.values()])[0]
        s.welle = {"bis": s.datum + datetime.timedelta(days=365), "monat": g, "herkunft": herk}; LD._wichtig(s, "W", 0.1)
        s.melde(f"Einwanderungswelle, {g} im Monat für ein Jahr")
        from . import milieus as _MI; _MI.stroemung(s, "W", -3)   # v338 (Lücke 27) Richtung Sozialstaat (S)
    if getattr(s, "welle", None) and s.datum >= s.welle["bis"]: s.welle = None
    if rnd.random() < 1 / 26:
        from . import themen
        kand = [g for g in LD.A.G if LD.A.G[g]["achsen"] and next(iter(LD.A.G[g]["achsen"])) in ("R", "F")]
        # v338 (Lücke 73) das Gericht greift ein Gesetz auf, das weit von seiner Linie liegt (liberal und säkular), gewichtet nach dem Abstand
        def weit(g_):
            a_, e_ = next(iter(LD.A.G[g_]["achsen"].items()))
            v_ = e_["start"] if e_["betrag"] else e_["opts"][e_["start"]][1]
            return max(1.0, v_ + 60)
        g = "Wehrdienst für Ultraorthodoxe" if "Wehrdienst für Ultraorthodoxe" in kand and rnd.random() < 0.5 else rnd.choices(kand, [weit(x) for x in kand])[0]
        s.melde("Urteil des Höchstgerichts"); themen.setze_thema(s, g, "Urteil", 4)


# v338 (Lücke 81) Wahlen in den USA ab 2028 alle vier Jahre nach Zufall, Amtswechsel im Januar
for _j in range(2028, 2061, 4):
    LISTE.append((D(_j, 11, 7), lambda s: True, lambda s: us_wahl(s, None)))
    LISTE.append((D(_j + 1, 1, 20), lambda s: True, us_amtswechsel))
