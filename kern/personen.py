"""Block I (Skandale, gute Taten, PR-Aktionen, Großspenden, Quereinsteiger, Lebenslauf und Chroniken) und
Block G (Präsidentenwahl), Doc v336. Alle Zahlen (S) wie im Doc. Ü: der Staatskontrolleur prüft einmal im Jahr im Januar,
der Rang beim Wegloben ist der Politikerwert, die Heimatregion der Quereinsteiger nach der Größe des Milieus dort."""
import os
import datetime, sys
from . import waehler as W, finanzen as FI, spieler as SP
from .politiker import person, aktive, chef, pw, alter, nachfolge, wochen_chance

A = sys.modules["abgeleitet"]
RISIKO = {"Loyalist": .5, "Karrierist": 1, "Egoist": 1.5, "Überzeugter": .5, "Volkstribun": 1.5, "Strippenzieher": 2}
# v338 (Lücke 188) nur Ressorts, Minister aus Zusagen, Ministerpräsident und Wechsel-Ministerpräsident
MINISTER = lambda p: bool(p.get("amt")) and (p["amt"] in A.RESSORTS or p["amt"] in ("Minister", "Ministerpräsident", "Wechsel-Ministerpräsident"))

def neu(s):
    _SPIEL[0] = s
    s.verfahren = []      # [name, stufe, bis, ...]
    s.chroniken = {"Partei": {}, "Regierungen": [], "Ämter": []}
    s.spenden = []        # (partei, jahr) angenommen
    s.generalstab_naechst = datetime.date(2019, 1, 15)   # Eisenkot bis Januar 2019
    s.praesident = "Reuven Rivlin"; s.praesident_bis = datetime.date(2021, 7, 7); s.praesident_lager = "rechts"
    for p in s.politiker: p.setdefault("lebenslauf", [])
    q = next((p for p in s.politiker if p["name"] == "Benny Gantz"), None)
    if q: q["abkuehlung"] = "2018-02-16"

def lauf(s, p, text):
    p.setdefault("lebenslauf", []).append((s.datum.isoformat(), text))

def chronik(s, partei, text):
    s.chroniken["Partei"].setdefault(partei, []).append((s.datum.isoformat(), text))

def gesperrt(s, p):
    return p.get("sperre_bis") and s.datum.isoformat() < p["sperre_bis"]

def _bel(p, d):
    from . import beliebtheit
    from . import land as _LD
    s = _SPIEL[0]
    # v338 (Lücke 48, Abweichung 48) Medienaufsicht dämpft Skandale, nur bei Politikern der Regierungsparteien
    if d < 0 and s is not None and _in_regierung(s, p): d *= _LD.daempfung_medien(s)
    beliebtheit.stoss(p, d)
_SPIEL = [None]
# 364 (Vorschlag zu Frage FCH, Folgeauftrag zu v48 Punkt 1 c, Schalter KT_AN=anklage_liberal, Wert S). Wer auf Freiheit und Ordnung klar
# liberal steht (Position bis LIBERAL_GRENZE), zählt gegen einen angeklagten Chef (ab der Ankündigung, 191) als außerhalb seines Lagers,
# beim Abzug in der Regierungsbildung (178) und bei der Lagerregel über die Koalitionssperre (362). Vorbild Gantz und Lapid 2019 bis 2021
ANKLAGE_LIBERAL = "anklage_liberal" in (os.environ.get("KT_AN") or "").split(",")
LIBERAL_GRENZE = float(os.environ.get("KT_LIBERAL_GRENZE") or -25)
def angeklagt_name(name):
    s = _SPIEL[0]
    return bool(s and name and any(v[0] == name and v[1] in ("Anklage", "Ankündigung") for v in getattr(s, "verfahren", [])))
# 386 (Folgeauftrag zu v55, Punkt 1 c, Ergänzung zu 364, Schalter KT_AN=sperre_ermittlung). 364 gilt gegen den Ministerpräsidenten
# schon ab einer Ermittlung, für jeden Ministerpräsidenten. Echt schlossen Gabbay, Lapid und Gantz Netanyahu im Januar 2019 aus, vor der
# Ankündigung der Anklage (28. Februar 2019), wegen der laufenden Ermittlungen und der Empfehlungen der Polizei 2018. Der Abzug in der
# Regierungsbildung (178) bleibt bei der Ankündigung
SPERRE_ERMITTLUNG = "sperre_ermittlung" in (os.environ.get("KT_AN") or "").split(",")
def ermittelt_mp(name):
    s = _SPIEL[0]
    if not (s and name and any(v[0] == name and v[1] == "Ermittlung" for v in getattr(s, "verfahren", []))): return False
    return any(x["name"] == name and x.get("amt") == "Ministerpräsident" for x in s.politiker)
def liberal_gegen(name_p, name_q):
    """364. Steht der Politiker name_p auf Freiheit und Ordnung klar liberal und ist name_q angeklagt."""
    s = _SPIEL[0]
    if not (ANKLAGE_LIBERAL and s and name_p and name_q and name_p != name_q): return False
    if not (angeklagt_name(name_q) or (SPERRE_ERMITTLUNG and ermittelt_mp(name_q))): return False
    p = next((x for x in s.politiker if x["name"] == name_p), None)
    return bool(p and p["pos"].get("F", 0.0) <= LIBERAL_GRENZE)
ANKLAGE_REST = float(os.environ.get("KT_ANKLAGE_REST", "0.2"))   # (S) was von einem Verfahren bei zufriedenen eigenen Leuten ankommt
def recht_faktor(s, p, m):
    """264 (Regel von Pascal, 31. Dezember 2026) Wer mit der Politik der Partei zufrieden ist, dem ist ein Verfahren gegen ihren Politiker eher
    egal. Gilt in den Zielmilieus seiner Partei, dort nach der Zufriedenheit mit ihr, ab 0 kommt nur ein Fünftel an, ab −0,3 alles."""
    import numpy as np
    if s is None or m not in _ziele(p.get("partei")) or p["partei"] not in W.PARTEIEN: return 1.0
    Z = W.ZUSATZ; j = W.PARTEIEN.index(p["partei"]); z = 0.0
    if Z is not None and np.ndim(Z) == 2 and np.shape(Z)[1] > j:
        an = W.M.D["anteile"][m]; t = sum(an.get(a, 0.0) for a in W.ANT) or 1.0
        z = sum(an.get(a, 0.0) * float(Z[W.GRUPPEN.index((m, a)), j]) for a in W.ANT) / t
    return ANKLAGE_REST + (1.0 - ANKLAGE_REST) * max(0.0, min(1.0, -z / 0.3))
def _bel_recht(p, d):
    """Folgeauftrag zu v16, Z b (Vorschlag, Entscheidung offen). Stöße aus Ermittlung, Anklage, Einstellung und Freispruch werden
    zusätzlich in p["ruhe_recht"] verbucht (Teil im Ruhewert), damit die Abstimmung der eigenen Partei sie weglassen kann."""
    r0 = p.get("ruhe", p["bel"]); b0 = p["bel"]
    if d < 0 and W._WN.AN and p.get("bel_start"):
        from . import beliebtheit, land as _LD
        s = _SPIEL[0]; k = max(0.0, min(100.0, float(p.get("bek") or 0))) / 100 * (_LD.daempfung_medien(s) if s is not None and _in_regierung(s, p) else 1.0)
        for m in W.MIL: beliebtheit.stoss_milieu(p, m, d * k * recht_faktor(s, p, m))
    else: _bel(p, d)
    p["ruhe_recht"] = p.get("ruhe_recht", 0.0) + p.get("ruhe", p["bel"]) - r0
    # 194 (Berichtigung zu 133). Der Stoß selbst wird auch verbucht, nicht nur sein Viertel im Ruhewert. Dieser Teil klingt mit der
    # Rückkehr zum Ruhewert ab (kern/beliebtheit.py)
    p["stoss_recht"] = p.get("stoss_recht", 0.0) + (p["bel"] - b0) - (p.get("ruhe", p["bel"]) - r0)

def _in_regierung(s, p):
    from .regierung import _V as _V_
    reg = getattr(s, "regierung", None) or {}
    ps = {q for f in (reg.get("koalition") or ()) for q in _V_.MITGLIEDER.get(f, [_V_.HAUPT.get(f)])}
    return p.get("partei") in ps

def _partner_zufriedenheit(s, partei, d):
    from .regierung import FRAKTION_DER_LISTE
    from .politiker import FRAKTION_DER_PARTEI
    f = FRAKTION_DER_PARTEI.get(partei)
    if f not in (s.regierung.get("koalition") or ()): return   # nur wenn seine Partei mitregiert
    for q in getattr(s, "zufrieden", {}) or {}:
        if q != f: s.zufrieden[q] = max(0.0, s.zufrieden[q] + d)

def _ziele(partei): return W._mm.ZIELMILIEUS.get(partei, []) if hasattr(W, "_mm") else []

# (Ü) Netanyahu, Geschenke von Milchan und Packer über Jahre bis 2016 (Fall 1000), Gespräche mit Mozes 2008 bis 2014 (Fall 2000),
# Bezeq und Walla ab Dezember 2012 (Fall 4000), Ermittlung ab Dezember 2016. Deri, Ermittlung wegen Steuervergehen ab 2016, Vergleich 2022
ALTLAST = ("Benjamin Netanyahu", "Aryeh Deri")
# 196 (CY, Entscheidung von Pascal vom 8. Dezember 2026, 16:07 Uhr, Werte S). Eine Altlast bringt ihre eigene Stärke der Beweise mit,
# die Chance auf Einstellung der Ermittlung ist 1 minus diese Stärke statt der allgemeinen Hälfte. Netanyahu 0,8 (drei Kronzeugen bis
# 2018, Harow, Filber, Hefetz, Empfehlung der Polizei in allen drei Fällen), Deri 0,5 (die schweren Vorwürfe fielen weg, übrig blieb
# der Vergleich wegen Steuervergehen). Gegenprobe ohne Altlast Lieberman, der große Fall wurde im Dezember 2012 mangels Beweisen
# eingestellt, der kleine kam zur Anklage. Schalter KT_AUS=altlast_beweise
ALTLAST_BEWEISE = {"Benjamin Netanyahu": 0.8, "Aryeh Deri": 0.5}
ALTLAST_JAHR = 0.3   # (S)
import os as _os_e; ERM_MP = float(_os_e.environ.get("KT_ERM_MP", "5"))   # (S)
ERM_PARTNER = float(_os_e.environ.get("KT_ERM_PARTNER", "10"))   # (S) 201 gemessen mit 5 (v195), ohne Wirkung auf die frühen Wahlen, zurückgenommen
import os as _os_p; _AUS_P = set(filter(None, _os_p.environ.get("KT_AUS", "").split(","))); _AN_P = set(filter(None, _os_p.environ.get("KT_AN", "").split(",")))
def skandale(s, rnd):
    from . import land as LD
    for p in aktive(s):
        r = RISIKO.get(p["typ"], 1)
        # Fehltritt und gute Tat
        if rnd.random() < wochen_chance(0.02 * p["bek"] / 50 * r):
            d = -rnd.randint(5, 15); _bel(p, d); lauf(s, p, f"Fehltritt, Beliebtheit {d}")
        if rnd.random() < wochen_chance(0.02 * p["bek"] / 50):
            d = rnd.randint(5, 15) * (1.5 if p["typ"] == "Volkstribun" else 1); _bel(p, d); lauf(s, p, f"gute Tat, Beliebtheit +{d:g}")
        # Ermittlung
        if any(v[0] == p["name"] for v in s.verfahren): continue
        # 157 (BG, von Pascal entschieden) Altlast aus den Startdaten. Die Taten liegen vor 2015, offen ist nur, wann sie auffallen.
        # Chance 30 % im Jahr (S), danach läuft das Verfahren nach den normalen Regeln. Schalter KT_AUS=altlast
        if p.get("altlast", p["name"] in ALTLAST) and "altlast" not in _AUS_P:
            if rnd.random() < wochen_chance(ALTLAST_JAHR): p["altlast"] = False; p["altlast_verfahren"] = True; ermittlung(s, p, rnd)
            continue
        amt = 4 if MINISTER(p) else (2 if p.get("amt") == "Bürgermeister" else 1)
        # 346 (Nachtrag 2 zu Folgeauftrag zu v44, Punkt 1 b, Vorschlag hinter Schalter KT_AN=ein_fall, Standard offen). Läuft gegen
        # den Politiker schon ein Verfahren, wird eine neue Ermittlung Teil desselben Falls, ohne neuen Stoß (echt Netanyahu vier
        # Akten 2016 bis 2019, eine Anklage im November 2019)
        if rnd.random() < wochen_chance(0.005 * amt * r):
            if not ("ein_fall" in _AN_P and any(v[0] == p["name"] for v in s.verfahren)): ermittlung(s, p, rnd)
    # Verfahren weiterführen
    for v in list(s.verfahren):
        p = next((x for x in s.politiker if x["name"] == v[0]), None)
        if not p: s.verfahren.remove(v); continue
        if s.datum.isoformat() < v[2]: continue
        if v[1] == "Ermittlung":
            # 196 (CY), bei einer Altlast nach der Stärke ihrer Beweise, sonst die Hälfte
            ein_ = (1.0 - ALTLAST_BEWEISE.get(p["name"], 0.5)) if (p.get("altlast_verfahren") and "altlast_beweise" not in _AUS_P) else .5
            if rnd.random() < ein_:
                p["altlast_verfahren"] = False
                _bel_recht(p, 5); s.verfahren.remove(v); s.melde(f"Ermittlung gegen {p['name']} eingestellt"); lauf(s, p, "Ermittlung eingestellt")
            elif "ankuendigung" in _AUS_P: anklage(s, p, v, rnd)
            else:
                # 191 (CV, Entscheidung von Pascal vom 8. Dezember 2026, Dauer S). Zwischen Ermittlung und Anklage liegt die
                # Ankündigung der Anklage, der Beschuldigte hat das Recht auf eine Anhörung. Sie dauert 6 bis 12 Monate (echt bei
                # Netanyahu 28. Februar bis 21. November 2019, knapp 9 Monate). Der Abzug von 60 für Parteien außerhalb des Lagers
                # (Punkt 21, 178) gilt ab hier. Schalter KT_AUS=ankuendigung
                v[1] = "Ankündigung"; v[2] = (s.datum + datetime.timedelta(days=rnd.randint(180, 365))).isoformat()
                s.melde(f"Ankündigung der Anklage gegen {p['name']} (Anhörung)"); lauf(s, p, "Ankündigung der Anklage")
        elif v[1] == "Ankündigung": anklage(s, p, v, rnd)
        elif v[1] == "Anklage":
            if rnd.random() < .3:
                _bel_recht(p, 10); s.verfahren.remove(v); s.melde(f"Freispruch für {p['name']}"); lauf(s, p, "Freispruch")
                tribun(s, p)   # v338 (Lücke 201) beim Volkstribun auch beim Urteil Freispruch
            else:
                sperre(s, p, 7, "Verurteilung"); s.verfahren.remove(v)
                tribun(s, p)
                begnadigung(s, p, rnd, nach_urteil=True)
        # Vergleich, der Computer nach Typ (Ü: Loyalist und Strippenzieher nehmen ihn ein Jahr nach der Anklage)
        if v in s.verfahren and v[1] == "Anklage" and p["typ"] in ("Loyalist", "Strippenzieher") and rnd.random() < 1 / 52:
            sperre(s, p, 7, "Vergleich"); s.verfahren.remove(v)

def ermittlung(s, p, rnd):
    bis = s.datum + datetime.timedelta(days=rnd.randint(365, 3 * 365))
    s.verfahren.append([p["name"], "Ermittlung", bis.isoformat()])
    _bel_recht(p, -5); s.melde(f"Ermittlung gegen {p['name']} ({p['partei']})"); lauf(s, p, "Ermittlung")
    if MINISTER(p):
        from . import land as LD; LD._wichtig(s, "F", 0.15)   # v337 (Lücke 6) Korruptionsskandal in der Regierung (S)
        from . import milieus as _MI; _MI.stroemung(s, "F", -3)   # v338 (Lücke 27) Richtung liberal (S)
    # 164 (BQ, Folgeauftrag zu v22). Bei der Ermittlung gegen den Ministerpräsidenten verlieren die Partner ERM_MP statt 10 (S,
    # gemessen mit 10, 5 und 0). Gegenprobe Februar 2018, die Polizei empfahl die Anklage, Kahlon und Bennett blieben
    # 201 (unkritisch, Wert S, gebaut und markiert, als Frage DF vorgelegt). Auch bei jeder anderen Ermittlung verlieren die Partner
    # 5 statt 10, wie seit 164 beim Ministerpräsidenten. Gemessen Lauf 12, drei Ermittlungen in sieben Monaten (Bennett, Netanyahu,
    # Elkin) drücken Shas und UTJ nach dem Gesetz Konversion von 73 auf 34, der Likud wirft sie hinaus. Echt blieb die Koalition
    # bei den Ermittlungen gegen Deri (ab 2016) und gegen den Koalitionsvorsitzenden Bitan (Dezember 2017) zusammen. KT_ERM_PARTNER
    # 216 (DL, Entscheidung von Pascal vom 8. Dezember 2026, 23:13 Uhr). Die Partner verlieren Zufriedenheit einmal je Fall und erst bei
    # der Anklage, nicht schon bei der Ermittlung. Der Wert 5 bei einer Ermittlung gegen den Ministerpräsidenten (164, BQ) entfällt.
    # Gegenprobe, die Koalition 2015 hielt bei den Ermittlungen gegen Deri (ab 2016), Bitan (Dezember 2017) und Netanyahu (ab Dezember
    # 2016). Messschalter KT_AUS=anklage_einmal stellt den alten Abzug bei der Ermittlung her
    if p.get("partei") and "anklage_einmal" in _AUS_P: _partner_zufriedenheit(s, p["partei"], -(ERM_MP if p.get("amt") == "Ministerpräsident" else ERM_PARTNER))

def anklage(s, p, v, rnd):
    # 193 (Punkt 6 der Antworten vom 8. Dezember 2026, Auftrag von Pascal, an echten Fällen geeicht, Werte S, als Frage CW vorgelegt).
    # Von der Anklage bis zum Urteil 1 bis 10 Jahre, kurze Verfahren häufiger (gleich verteilt im Logarithmus, die Hälfte unter 3,2
    # Jahren), vorher 2 bis 4 Jahre. Echte Fälle Lieberman etwa 1 Jahr, Katsav knapp 2, Olmert 2,2 und knapp 3, Deri etwa 6, Netanyahu
    # seit November 2019 über 7 Jahre ohne Urteil. Schalter KT_AUS=urteil_dauer
    tage_ = rnd.randint(2 * 365, 4 * 365) if "urteil_dauer" in _AUS_P else int(365 * 10 ** rnd.random())
    v[1] = "Anklage"; v[2] = (s.datum + datetime.timedelta(days=tage_)).isoformat()
    _bel_recht(p, -10 * (0.5 if p["typ"] == "Volkstribun" else 1)); s.melde(f"Anklage gegen {p['name']}"); lauf(s, p, "Anklage")
    if p.get("partei"): _partner_zufriedenheit(s, p["partei"], -10)   # 216, einmal je Fall, für jeden Politiker der Koalition einschließlich des Ministerpräsidenten
    if MINISTER(p) and p["amt"] != "Ministerpräsident":
        s.melde(f"{p['name']} muss als {p['amt']} gehen (Deri-Regel)"); lauf(s, p, f"Rücktritt als {p['amt']}"); p["amt"] = None
    tribun(s, p)
    if p["typ"] in ("Egoist", "Volkstribun"): begnadigung(s, p, rnd, nach_urteil=False)

def _gegen(partei):
    from .politiker import FRAKTION_DER_PARTEI
    return FRAKTION_DER_PARTEI.get(partei) or partei

def tribun(s, p):
    """Freude und Ärger gelten der Partei des Volkstribuns, nicht der Regierung (Ü, das Doc nennt kein Ziel)."""
    if p["typ"] != "Volkstribun" or not p.get("partei"): return
    from . import land as LD
    g = _gegen(p["partei"]); feinde = set()
    for m in _ziele(p["partei"]):
        LD.freude(s, m, 5, g)
        feinde.update(x for x in W.MIL if A.REL[m].get(x, 0) <= -1)
    for x in sorted(feinde): LD.aerger(s, x, 5, g)

def sperre(s, p, jahre, grund):
    p["sperre_bis"] = (s.datum + datetime.timedelta(days=365 * jahre)).isoformat()
    s.melde(f"{p['name']} ist {jahre} Jahre gesperrt ({grund})"); lauf(s, p, f"gesperrt bis {p['sperre_bis'][:4]} ({grund})")
    # v338 (Lücke 248) zuerst die Nachfolge, damit der neue Chef das Amt des alten übernimmt, danach das Amt löschen. Das
    # Bürgermeisteramt ist kein Parteiamt und fällt vorher weg
    if p.get("amt") == "Bürgermeister": p["amt"] = None
    if p.get("chef") and p.get("partei"):
        if grund == "Verurteilung": p["vorsitz_sperre"] = p["partei"]   # 371, merken für die Rückkehr bei Begnadigung
        p["chef"] = False; nachfolge(s, p["partei"], s.zufall, alt=p); chronik(s, p["partei"], f"Chef {p['name']} gesperrt")
    if MINISTER(p) or p.get("amt") == "Bürgermeister": p["amt"] = None

def begnadigung(s, p, rnd, nach_urteil):
    from . import land as LD
    q = (0.2 if nach_urteil else 0.05) * (2 if getattr(s, "praesident_lager", None) == _lager(p) else 1)
    if rnd.random() < q:
        p.pop("sperre_bis", None); s.verfahren = [v for v in s.verfahren if v[0] != p["name"]]
        s.melde(f"Präsident {s.praesident} begnadigt {p['name']}"); lauf(s, p, "begnadigt")
        _gnade_rueckkehr(s, p)
        g = _gegen(p.get("partei") or "")
        LD.aerger(s, "Säkulares Zentrum", 7.5, g)
        for m in _ziele(p.get("partei") or ""): LD.freude(s, m, 5, g)

# 371 (FCO, Entscheidung Pascal vom 18. Dezember 2026). Ein Chef, der den Vorsitz nur durch die Sperre nach einem Urteil verloren hat,
# kehrt bei einer Begnadigung sofort in den Vorsitz zurück, mit seiner Treue als Person (354, 337, die Treue kommt über den Eintrag des
# früheren Chefs zurück). Der Nachfolger bekommt Groll wie bei einer gebrochenen Zusage (+60 mal Faktor des Typs und des Anteils). Läuft
# die Sperre ohne Begnadigung aus, gilt das nicht. Gilt für alle Parteien. Messschalter KT_AUS=gnade_rueckkehr
GNADE_RUECKKEHR = "gnade_rueckkehr" not in _AUS_P
def _gnade_rueckkehr(s, p):
    partei = p.pop("vorsitz_sperre", None)
    if not GNADE_RUECKKEHR or not partei or p.get("partei") != partei or p.get("status") != "aktiv" or p.get("chef"): return
    from .politiker import chef_wechsel, groll_person, UEBERG, ANTF
    cur = chef(s, partei)
    if cur is not None and cur is not p:
        cur["chef"] = False
        groll_person(cur, p["name"], 60 * UEBERG[cur["typ"]] * ANTF[cur["anteil"]])
    p["chef"] = True; s.melde(f"{p['name']} kehrt nach der Begnadigung als Chef von {partei} zurück"); chronik(s, partei, f"{p['name']} kehrt nach der Begnadigung zurück")
    chef_wechsel(s, partei, cur, p)

def _lager(p): return "rechts" if p["pos"]["S"] >= 50 else "links"

_BUEHNE = "tribun_buehne" in (__import__("os").environ.get("KT_AN") or "").split(",")   # Frage EK
def pr_aktionen(s, rnd):
    from . import land as LD
    t = s.termine.get("knesset")
    vorwahl = t and t - s.datum <= datetime.timedelta(weeks=16)
    for p in aktive(s):
        if p["typ"] != "Volkstribun": continue
        if rnd.random() >= (4 if vorwahl else 2) / 52: continue   # v337 (66, Vorschlag) halb so oft wie im Doc (S)
        # v338 (Entscheidung vom 4. Dezember 2026, O1) Bekanntheit nur bis zur Grenze seines Postens, darüber wirkt sie nur als Thema
        from .politiker import obergrenze as _og
        og_ = _og(p)
        # Frage EK (Folgeauftrag zu v28, Schritt 3, Standard aus, an mit KT_AN=tribun_buehne). In unruhigen Zeiten (Unruhen eines Milieus
        # oder Sicherheitslage im Mittel ab 50, S) bekommt ein Volkstribun der harten Linie (Sicherheit ab 80) Bühne in den Medien über
        # die Grenze seines Postens hinaus, bis 60 (S). Vorbild Ben Gvir, ohne Sitz in der Knesset landesweit bekannt, nach den Unruhen
        # in den gemischten Städten im Mai 2021 erst recht. Gegen die Entscheidung O2 (Marzel ohne Sitz nicht über 30), deshalb Frage
        if _BUEHNE and p["pos"].get("S", 0) >= 80 and (getattr(s, "unruhen", None) or (getattr(s, "lage", None) and sum(s.lage.values()) / len(s.lage) >= 50)):
            og_ = max(og_, 60)
        bek_ = p["bek"]
        if p["bek"] < og_: p["bek"] = min(og_, p["bek"] + (2 if p["bek"] >= 60 else 3))
        import os
        aus = os.environ.get("KT_AUS", "")
        g = _gegen(p.get("partei") or ""); feinde = set()
        # Ü: Freude und Ärger aus PR-Aktionen gelten der Partei des Tribuns (das Doc nennt kein Ziel)
        for m in ([] if "pr_laune" in aus else _ziele(p.get("partei") or "")):
            LD.freude(s, m, 1, g)   # v337 (66, Vorschlag) Freude 1 statt 3, Ärger 1,5 statt 4,5 (S)
            feinde.update(x for x in W.MIL if A.REL[m].get(x, 0) <= -1)
        for x in sorted(feinde): LD.aerger(s, x, 1 * 1.5, g)
        if p["bek"] >= 60:
            from . import themen
            gew = W.M.D["gewichte"][p["milieu"]]; ax = max(gew, key=gew.get)   # Kernachse seines Milieus
            best, abst = None, -1.0
            for g, d in A.G.items():
                e = d["achsen"].get(ax)
                if not e: continue
                wert = e["start"] if e["betrag"] else e["opts"][e["start"]][1]
                if e["betrag"]: continue
                if abs(wert - p["pos"][ax]) > abst: best, abst = g, abs(wert - p["pos"][ax])
            # v337 (66, Vorschlag) höchstens ein Thema aus PR-Aktionen zugleich
            if best and "pr_thema" not in aus and not any(t[1] == "PR" for t in s.themen): themen.setze_thema(s, best, "PR", 4)
            s.melde(f"PR-Aktion von {p['name']}")
        from . import spieler as _SPp
        if _SPp.ist(p.get("partei")):   # 482 die eigene Partei immer, mit der Wirkung (Doc PR-Aktionen unter Bekanntheit 60)
            if p["bek"] < 60: s.melde(f"PR-Aktion von {p['name']}, Bekanntheit {bek_:.0f} auf {p['bek']:.0f}" + (f", mehr geht auf seinem Posten nicht" if p["bek"] >= og_ else ""))
        if MINISTER(p) and (gew_ax := max(W.M.D["gewichte"][p["milieu"]], key=W.M.D["gewichte"][p["milieu"]].get)) in ("N", "S"):
            from . import rotelinien
            st = rotelinien._staerke(s, 1)
            if st:
                if "Hamas" in s.bedrohung: LD.reiz_bedrohung(s, "Hamas", st, rot=True, ausloeser="PR-Aktion")   # v338 (Befund 98)
                if "Ägypten und Jordanien" in s.beziehung: s.beziehung["Ägypten und Jordanien"]["reize"].append([-st, False, "PR-Aktion"])

def spende_annehmen(s, p, betrag): s.fin[p]["konto"] += betrag; FI.buchen(s, s.fin[p], "spende", betrag); s.spenden.append((p, s.datum.year))

def angeklagt(s, p): return any(v[0] == p["name"] and v[1] in ("Ankündigung", "Anklage") for v in s.verfahren)
def nominierbar(s, partei=None):
    """Wer für die Präsidentenwahl in Frage kommt (Doc Präsidentenwahl). Ohne Partei die Parteilosen. 220 niemand mit laufender Anklage."""
    return [p for p in aktive(s) if p.get("partei") == partei and not angeklagt(s, p) and not p.get("amt") and not p.get("chef") and alter(s, p) >= 60 and p["bek"] >= 50
            and p["typ"] not in ("Egoist", "Volkstribun") and not gesperrt(s, p)]

SPENDE_FUND = float(__import__("os").environ.get("KT_SPENDE_FUND", "0.10")); SPENDE_FUND_AUFFAELLIG = 0.30; SPENDE_JAHRE = 4
def grossspenden(s, rnd):
    """277 (Pascal, 31. Dezember 2026, der Kontrolleur findet gefühlt alles) Jede Spende wird genau einmal geprüft, im Januar danach. Vorher lief sie
    durch zwei Prüfungen mit je 30 %, mehrere Funde einer Partei zählten einzeln, und wer erwischt wurde, nahm einfach weiter an. Gemessen
    waren das 2 bis 3 Funde im Jahr, jetzt etwa einer in zwei Jahren. Jetzt 10 % je Spende, 30 %, wenn die Partei in den letzten 4 Jahren schon auffiel (S). Zufriedene eigene
    Wähler nehmen es kaum übel, wie bei Anklagen (264)."""
    fund = s.__dict__.setdefault("spende_fund", {}); auffaellig = lambda p: s.datum.year - fund.get(p, -99) <= SPENDE_JAHRE
    koal = set()
    from .regierung import _V
    for f in (s.regierung.get("koalition") or ()): koal.update(_V.MITGLIEDER.get(f, [_V.HAUPT[f]]))
    for p in list(s.fin):
        if rnd.random() >= (2 if p in koal else 1) / 52: continue   # etwa einmal im Jahr, Regierung doppelt
        ch = chef(s, p)
        if SP.ist(p):   # der Spieler entscheidet, was sein Chef täte, zählt nicht
            x = rnd.uniform(0.2, 1.0) * s.fin_einheit
            SP.frage_spaeter(s, p, "grossspende", "Finanzen", {"betrag": round(x)}, ["annehmen", "ablehnen"], standard="ablehnen", wochen=4, intern={"betrag": x})
        elif ch and ch["typ"] in ("Egoist", "Strippenzieher") and not auffaellig(p): spende_annehmen(s, p, rnd.uniform(0.2, 1.0) * s.fin_einheit)
    if s.datum.month == 1 and s.datum.day <= 7:
        alt = [x for x in s.spenden if x[1] < s.datum.year]; s.spenden[:] = [x for x in s.spenden if x[1] >= s.datum.year]
        for p in dict.fromkeys(q for q, _ in alt):
            n = sum(q == p for q, _ in alt)
            if rnd.random() >= 1 - (1 - (SPENDE_FUND_AUFFAELLIG if auffaellig(p) else SPENDE_FUND)) ** n: continue   # ein Bericht je Partei, auch bei mehreren Spenden
            fund[p] = s.datum.year; s.melde(f"Staatskontrolleur findet eine Großspende bei {p}")
            if p in s.fin: x = 0.15 * 0.72 * s.fin_einheit * (FI.partei_sitze(s).get(p, 0) + 1); s.fin[p]["konto"] -= x; FI.buchen(s, s.fin[p], "strafe", -x)
            ch = chef(s, p)
            # 109 der Fund schadet sichtbar, dem Chef, bei den eigenen Gruppen und bei den Partnern, für Spieler und Computer gleich
            from . import land as LD
            if ch: _bel_recht(ch, -10); lauf(s, ch, "unerlaubte Großspende aufgedeckt")
            from .modell import ZIELMILIEUS
            for m in ZIELMILIEUS.get(p, []): LD.aerger(s, m, 5 * (recht_faktor(s, ch, m) if ch else 1.0), _gegen(p))
            _partner_zufriedenheit(s, p, -5)
            if ch and rnd.random() < .3 and not any(v[0] == ch["name"] for v in s.verfahren): ermittlung(s, ch, rnd)

def quereinsteiger(s, rnd):
    """Weg Milieu, etwa ein neuer Politiker je 2,5 Mio. Menschen im Jahr, jeder Dritte ein bekannter Quereinsteiger.
    Geprüft alle 4 Wochen. Dazu der Generalstabschef alle 4 Jahre mit zwei Dritteln."""
    for m in W.MIL:   # v338 (Lücke 124) wöchentlich, Chance je Woche
        menschen = sum(R["wb"] * R["anteile"][m] for R in W.M.D["regionen"].values()) * 1.5   # Wahlberechtigte zu Menschen (S)
        if rnd.random() >= menschen / 2.5e6 / 52: continue
        bekannt = rnd.random() < 1 / 3
        herkunft = rnd.choices(["Armee", "Medien", "Wirtschaft"], [40, 30, 30])[0] if bekannt else None
        if herkunft == "Armee" and m in ("Ultraorthodoxe", "Arabische Bürger"): herkunft = "Medien"
        _neuer(s, rnd, m, herkunft)
    if s.datum >= s.generalstab_naechst:
        s.generalstab_naechst = s.datum + datetime.timedelta(days=4 * 365)
        if rnd.random() < 2 / 3: _neuer(s, rnd, rnd.choice(["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle"]), "Generalstab")

MIND = {"Armee": 50, "Medien": 35, "Wirtschaft": 40, "Generalstab": 55, None: 21, "Bedarf": 18}
# 237 Generalstabschef Bekanntheit 85 bis 95 statt 70 bis 80 (Ü, Folgeauftrag zu v28, Quelle im Bericht v29)
BEK = {"Armee": (30, 60), "Medien": (40, 80), "Wirtschaft": (20, 50), "Generalstab": (85, 95), None: (1, 10), "Bedarf": (1, 10)}

def _neuer(s, rnd, m, herkunft):
    from .politiker import TYP_ANTEIL, NACHTR_TYP, LANG
    ant_kurz = rnd.choices(["prag", "prinz", "kompr"], [W.M.D["anteile"][m].get(a, 0) for a in ("prag", "prinz", "kompr")])[0]
    ant = LANG[ant_kurz]
    typ = rnd.choices([t for t, _ in TYP_ANTEIL[ant]], [x for _, x in TYP_ANTEIL[ant]])[0]
    sp = W.M.D["spannen"][m]
    pos = {}
    # v338 (Lücke 63) jeder zehnte Neue auf dem Weg Milieu ist ein Ausreißer, Kern- und Nebenachsen aus einem fremden Milieu der Region
    fremd = None
    regionen = list(W.M.D["regionen"])
    heimat = rnd.choices(regionen, [W.M.D["regionen"][r]["wb"] * W.M.D["regionen"][r]["anteile"][m] + 1e-9 for r in regionen])[0]
    if herkunft != "Bedarf" and rnd.random() < 0.1:
        r0 = heimat   # v338 (Lücke 160) ein anderes Milieu aus seiner Region
        andere = [x for x in W.MIL if x != m]
        fremd = rnd.choices(andere, [W.M.D["regionen"][r0]["anteile"][x] + 1e-9 for x in andere])[0]
    for ax in "SNRWF":
        if fremd and W.M.D["gewichte"][fremd].get(ax, 0) >= 20: lo, hi = W.M.D["spannen"][fremd][ax][:2]
        else: lo, hi = sp[ax][:2]
        if ant == "pragmatisch": pos[ax] = (lo + hi) / 2 + rnd.uniform(-0.2, 0.2) * (hi - lo)
        elif ant == "kompromisslos": pos[ax] = hi - rnd.uniform(0, 0.2) * (hi - lo) if abs(hi) >= abs(lo) else lo + rnd.uniform(0, 0.2) * (hi - lo)
        else: pos[ax] = rnd.uniform(lo, hi)
    lo_b, hi_b = BEK[herkunft]
    name = f"{'Quereinsteiger' if herkunft else 'Neu'} {m} {s.datum.isoformat()}"
    # 267 (Berichtigung, Problemliste 58). Zwei am selben Tag im selben Milieu hießen gleich, Groll gegen Personen, Zusagen und Sperren
    # laufen über den Namen. Ein Zähler macht den Namen eindeutig, ohne Zufallszug. Schalter KT_AUS=namen_eindeutig
    if "namen_eindeutig" not in _AUS_P:
        _da = {q["name"] for q in s.politiker}; _n = 2; _b = name
        while name in _da: name = f"{_b} {_n}"; _n += 1
    p = dict(name=name, partei=None, posten="kein", milieu=m, heimat=heimat, jahrgang=s.datum.year - MIND[herkunft] - rnd.randint(0, 7) - rnd.randint(0, 7),
             typ=typ, anteil=ant, nachtragend=rnd.choices(["versöhnlich", "normal", "nachtragend"], NACHTR_TYP[typ])[0],
             bek=rnd.randint(lo_b, hi_b), bel=rnd.randint(45, 65) if herkunft else rnd.randint(40, 60), pos=pos, status="aktiv", amt=None,
             chef=False, max_bek=0, groll_partei={}, groll_person={}, fraktion=None, lebenslauf=[], herkunft=herkunft)
    if herkunft in ("Armee", "Generalstab"): p["abkuehlung"] = (s.datum + datetime.timedelta(days=3 * 365)).isoformat()
    p["ruhe"] = float(p["bel"]); p["abnutzung"] = 0.0   # v338 Felder der Beliebtheit gleich beim Anlegen
    if fremd: p["fremdes_milieu"] = fremd
    s.politiker.append(p)
    if herkunft: s.melde(f"Neuer Quereinsteiger aus {herkunft} ({m})")

# ---- Präsidentenwahl (Block G) ----
def praesidentenwahl(s, rnd):
    from .regierung import _V
    from . import koalition as KO
    if not getattr(s, "praesident_bis", None): return
    nom = s.praesident_bis - datetime.timedelta(weeks=8); wahl = s.praesident_bis - datetime.timedelta(weeks=4)
    ende = s.datum + datetime.timedelta(days=6)
    if s.datum <= nom <= ende: _nominierung(s, rnd)
    if getattr(s, "praes_melden", False) and not any(f["art"] == "nominierung" for f in getattr(s, "fragen", None) or []): _kandidaten_melden(s)   # 219 erst, wenn auch die Spieler entschieden haben
    if s.datum <= wahl <= ende and getattr(s, "praes_kandidaten", None): _wahl(s, rnd)

def _nominierung(s, rnd):
    from .regierung import _V
    s.praes_kandidaten = {}
    for f, n in _V.SITZE.items():
        if n < 10: continue
        partei = _V.HAUPT[f]
        ks = nominierbar(s, partei)
        if SP.fuehrt(f):   # Nominierung in seinem nächsten Zug, die Wahl folgt 4 Wochen später
            # 196 jede geeignete Person, auch aus einer anderen Partei der eigenen Fraktion oder ohne Partei
            alle_ = [k for q in _V.MITGLIEDER.get(f, [partei]) for k in nominierbar(s, q)] + nominierbar(s)
            namen_ = list(dict.fromkeys(k["name"] for k in sorted(alle_, key=pw, reverse=True)))
            if namen_: SP.frage_spaeter(s, SP.fuehrt(f), "nominierung", "Praesident", {"kandidaten": namen_, "wahl": s.praesident_bis - datetime.timedelta(weeks=4)},
                                        namen_ + ["niemand"], standard="niemand", wochen=3, schluessel="nominierung")
            continue
        if not ks: ks = [max(nominierbar(s), key=pw)] if nominierbar(s) else []   # 196 ohne eigenen Kandidaten eine angesehene Person ohne Partei
        if not ks: continue
        ch = chef(s, partei)
        # v338 (Lücke 87) Führungsstil. Hart (Egoist) nimmt den Rivalen mit dem meisten Groll gegen den Chef, Gefolgsleute zuerst
        # (Karrierist, Volkstribun) einen aus der eigenen Gruppe, ausgleichend den höchsten Politikerwert
        if ch and ch["typ"] == "Egoist":
            k = max(ks, key=lambda p: p["groll_person"].get(ch["name"], 0) + pw(p) / 100)
        elif ch and ch["typ"] in ("Karrierist", "Volkstribun"):
            k = max(ks, key=lambda p: (1 if (p["milieu"], p["anteil"]) == (ch["milieu"], ch["anteil"]) else 0, pw(p)))
        else: k = max(ks, key=pw)
        s.praes_kandidaten[f] = k["name"]
    s.praes_melden = True
    if not any(f["art"] == "nominierung" for f in getattr(s, "fragen", None) or []): _kandidaten_melden(s)

def _kandidaten_melden(s):
    """219 alle Kandidaten und wer sie nominiert, mehrere Fraktionen können dieselbe Person nominieren"""
    s.praes_melden = False; je = {}
    for f, n in (getattr(s, "praes_kandidaten", None) or {}).items(): je.setdefault(n, []).append(f)
    if je: s.melde("Präsidentenwahl, Kandidaten " + "; ".join(f"{n} ({', '.join(fs)})" for n, fs in je.items()))

def _wahl(s, rnd):
    from .regierung import _V
    if getattr(s, "praes_melden", False): _kandidaten_melden(s)
    kand = {}; stuetzt = {}   # 196 wer dieselbe Person nominiert, stützt sie
    for f, n in s.praes_kandidaten.items():
        q = person(s, n)
        if not q or q.get("status") != "aktiv" or angeklagt(s, q) or gesperrt(s, q): continue
        erster = next((k for k, x in kand.items() if x == n), None)
        if erster is None: kand[f] = n; stuetzt[f] = f
        else: stuetzt[f] = erster
    runde = 0
    while kand:
        runde += 1; stimmen = {k: 0.0 for k in kand}
        for f, n in _V.SITZE.items():
            if not n: continue
            chef_ = SP.fuehrt(f)
            if chef_:   # 196 die Fraktion eines Spielers stimmt, wie er es sagt
                a_ = SP.frage_jetzt(chef_, "praesident_wahl", "Praesident", {"kandidaten": [[x, k] for k, x in kand.items()], "runde": runde, "sitze": n}, list(kand.values()) + ["enthaltung"])[0]
                w_ = next((k for k, x in kand.items() if x == a_), None)
                if w_ is not None: stimmen[w_] += n
                continue
            erste = max(kand, key=lambda k: 100 if k == f or stuetzt.get(f) == k else _V.BW.get((f, k), 0))
            stimmen[erste] += n
            # Abweichler in der geheimen Wahl, unzufriedene Partner zu einem Fünftel (S)
            z = (getattr(s, "zufrieden", {}) or {}).get(f)
            if z is not None and z < 40 and len(kand) > 1:
                zweite = max((k for k in kand if k != erste), key=lambda k: _V.BW.get((f, k), 0))
                stimmen[erste] -= 0.2 * n; stimmen[zweite] += 0.2 * n
            # v338 (Lücke 87) verärgerte Flügel, jede Gruppe mit Groll ab 40 (S) weicht mit ihrem Sitzanteil mal Groll/100 ab
            if len(kand) > 1:
                from . import politiker as _PO
                grs = _PO.gruppen(f); ges = sum(w for _, _, w in grs) or 1
                ab = sum(w / ges * min(1.0, s.gruppen_groll.get((f, m, a), 0) / 100) for m, a, w in grs
                         if s.gruppen_groll.get((f, m, a), 0) >= 40) * n
                if ab > 0:
                    zweite = max((k for k in kand if k != erste), key=lambda k: _V.BW.get((f, k), 0))
                    ab = min(ab, stimmen[erste]); stimmen[erste] -= ab; stimmen[zweite] += ab
        sieger = max(stimmen, key=stimmen.get)
        if stimmen[sieger] >= 61 or len(kand) <= 2 and stimmen[sieger] > sum(stimmen.values()) / 2 or len(kand) == 1:
            name = kand[sieger]; p = next(x for x in s.politiker if x["name"] == name)
            alt = next((x for x in s.politiker if x["name"] == s.praesident), None)
            if alt: alt["status"] = "ruhestand"; alt["amt"] = None; lauf(s, alt, "Ruhestand nach der Präsidentschaft")
            lauf(s, p, f"Staatspräsident, vorher {p['partei'] or 'parteilos'}"); p["partei"] = None; p["fraktion"] = None; p["amt"] = "Staatspräsident"
            s.praesident = name; s.praesident_lager = _lager(p); s.praesident_bis = s.datum + datetime.timedelta(days=7 * 365)
            s.chroniken["Ämter"].append((s.datum.isoformat(), f"Staatspräsident {name}"))
            s.melde(f"{name} wird Staatspräsident ({round(stimmen[sieger])} Stimmen)"); s.praes_kandidaten = None
            return
        kand.pop(min(stimmen, key=stimmen.get))

def vor_startwahl(s):
    """338 (Folgeauftrag zu v44, Punkt 5, Berichtigung, Standard, Messschalter KT_AUS=start_ruhig). Keine Zufallsereignisse vor der Startwahl. Doc Startbild und Ergebnis 2015, „die Startwahl
    bleibt genau“. Das echte Ergebnis enthält den echten Wahlkampf schon, Zufallsereignisse zwischen Start und Startwahl kommen oben drauf."""
    return "start_ruhig" not in (os.environ.get("KT_AUS") or "").split(",") and not any(x.startswith("Knessetwahl") for _, x in s.chronik)

def woche(s, rnd):
    import os
    aus = set(filter(None, os.environ.get("KT_AUS", "").split(",")))
    if vor_startwahl(s): praesidentenwahl(s, rnd); return
    if "skandale" not in aus: skandale(s, rnd)
    if "pr" not in aus: pr_aktionen(s, rnd)
    if "spenden" not in aus: grossspenden(s, rnd)
    if "quer" not in aus: quereinsteiger(s, rnd)
    praesidentenwahl(s, rnd)
